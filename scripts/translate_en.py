#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
translate_en.py — 批量机翻：中文文章 → 英文页面（走 articles_db 登记）

流程（每篇 en_needs_translate=1 的文章）：
  1. OpenAI 生成 en_slug（kebab-case，与既有 slug 不冲突）
  2. OpenAI 翻译标题与正文 markdown（保留图片引用/链接/代码块原样）
  3. 调 articles_db.py set-page 写 md.d/en/<slug>.md + 回填 url_en + 置 flag=0
     → 天然断点续传：flag=0 下次自动跳过

配置：config.d/openai.yaml（api_key / model / 可选 base_url），
     环境变量 OPENAI_API_KEY / OPENAI_MODEL 优先。缺 key 直接报错退出。

用法：
    python3.11 scripts/translate_en.py --limit 3        # 试跑 3 篇
    python3.11 scripts/translate_en.py                  # 全量（跳过 flag=0）
    python3.11 scripts/translate_en.py --titles "标题A" "标题B"
    python3.11 scripts/translate_en.py --dry-run        # 只打印计划
"""

import argparse
import json
import os
import re
import subprocess
import sys
import time
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE / "config.d" / "openai.yaml"
DB_TOOL = BASE / "scripts" / "articles_db.py"
PY = sys.executable


def load_cfg() -> dict:
    cfg = {}
    if CONFIG_FILE.is_file():
        try:
            import yaml
            cfg = yaml.safe_load(CONFIG_FILE.read_text(encoding="utf-8")) or {}
        except Exception as e:
            print(f"[WARN] 读 {CONFIG_FILE} 失败: {e}")
    key = os.environ.get("OPENAI_API_KEY") or cfg.get("api_key") or cfg.get("old_api_key")
    return {
        "key": (key or "").strip(),
        "model": os.environ.get("OPENAI_MODEL") or cfg.get("model") or "gpt-4o-mini",
        "base_url": (cfg.get("base_url") or "https://api.openai.com/v1").rstrip("/"),
    }


def chat(cfg: dict, system: str, user: str, temperature: float | None = None, retries: int = 3) -> str:
    # gpt-5.5/5.6/6.x 系列只接受默认 temperature（传 0.3 直接 400），故默认不传
    body = {
        "model": cfg["model"],
        "messages": [{"role": "system", "content": system}, {"role": "user", "content": user}],
    }
    if temperature is not None:
        body["temperature"] = temperature
    payload = json.dumps(body).encode()
    req = urllib.request.Request(
        cfg["base_url"] + "/chat/completions", data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {cfg['key']}"},
    )
    last = None
    for i in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.load(r)
            return data["choices"][0]["message"]["content"].strip()
        except Exception as e:
            last = e
            time.sleep(3 * (i + 1))
    raise RuntimeError(f"OpenAI 调用失败: {last}")


SLUG_SYS = "You convert article titles to URL slugs. Reply ONLY with the slug: lowercase kebab-case ASCII, max 60 chars, no quotes."
TR_SYS = (
    "You are a professional translator for a computer-history blog. Translate the given "
    "Chinese markdown article into English. Rules:\n"
    "- Keep ALL markdown structure: headings, lists, code blocks (do NOT translate code), links, images.\n"
    "- Keep image paths and URLs EXACTLY as-is (they look like imgN.ext or https://... or full URLs).\n"
    "- Keep HTML comments as-is.\n"
    "- Natural, fluent English; preserve tone (humorous tech-history writing).\n"
    "- Output ONLY the translated markdown, no preamble."
)


def make_slug(cfg: dict, title: str) -> str:
    raw = chat(cfg, SLUG_SYS, title)
    slug = re.sub(r"[^a-z0-9-]+", "-", raw.lower()).strip("-")[:60]
    return re.sub(r"-{2,}", "-", slug)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="本次最多翻 N 篇")
    ap.add_argument("--titles", nargs="*", help="指定标题（覆盖 needs-translate 列表）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--sleep", type=float, default=1.0, help="每篇间隔秒（限速）")
    args = ap.parse_args()

    cfg = load_cfg()
    if not cfg["key"]:
        print(f"[ERROR] 缺 OpenAI key：请在 {CONFIG_FILE} 配 api_key（或环境变量 OPENAI_API_KEY）", file=sys.stderr)
        return 1

    if args.titles:
        out = subprocess.run([PY, "-I", str(DB_TOOL), "needs-translate"],
                             capture_output=True, text=True).stdout
        items = json.loads(out) if out.strip().startswith("[") else []
        by_title = {x["title"]: x for x in items}
        todo = []
        for t in args.titles:
            if t in by_title:
                todo.append(by_title[t])
            else:
                print(f"[WARN] 不在待翻译列表：{t!r}")
    else:
        out = subprocess.run([PY, "-I", str(DB_TOOL), "needs-translate"],
                             capture_output=True, text=True).stdout
        todo = json.loads(out)
    if args.limit:
        todo = todo[: args.limit]
    print(f"待翻译 {len(todo)} 篇（model={cfg['model']}）")

    done = failed = 0
    for item in todo:
        title = item["title"]
        body = item["body_md"]
        if args.dry_run:
            print(f"  [PLAN] {title}（{len(body)} 字）")
            continue
        try:
            # en 页在 bundle 内（i18n 同名配对），URL=/en/<zh-slug>/ → 复用中文 slug，不再机翻
            slug = item["zh_url"].strip("/").split("/")[-1]
            if not slug or "%" in slug:  # 无 slug 的老文章（percent-URL）：机翻一个
                slug = make_slug(cfg, title)
            if not slug:
                raise RuntimeError("空 slug")
            en_title = chat(cfg, "Translate the following Chinese article title to a natural English title. Reply ONLY with the title.", title)
            # 长文分块（~9000 字符一块，代码块/图片不跨块简单处理：按段落边界切）
            chunks, cur = [], ""
            for para in body.split("\n\n"):
                if len(cur) + len(para) > 9000 and cur:
                    chunks.append(cur)
                    cur = para
                else:
                    cur = (cur + "\n\n" + para) if cur else para
            if cur:
                chunks.append(cur)
            if len(chunks) > 1:
                print(f"    （长文 {len(body)} 字，分 {len(chunks)} 块）")
            parts = []
            for i, c in enumerate(chunks):
                parts.append(chat(cfg, TR_SYS, c))
                if i + 1 < len(chunks):
                    time.sleep(args.sleep)
            en_body = "\n\n".join(parts)
            tmp = Path("/tmp/translate_en_body.md")
            tmp.write_text(en_body, encoding="utf-8")
            r = subprocess.run(
                [PY, "-I", str(DB_TOOL), "set-page", title,
                 "--slug", slug, "--en-title", en_title,
                 "--body-file", str(tmp), "--date", item.get("date") or ""],
                capture_output=True, text=True,
            )
            if r.returncode != 0:
                raise RuntimeError(r.stderr.strip() or r.stdout.strip())
            done += 1
            print(f"  ✓ {title} → /en/{slug}/（bundle 内 index.en.md）")
        except Exception as e:
            failed += 1
            print(f"  ✗ {title}: {e}", file=sys.stderr)
        time.sleep(args.sleep)

    print(f"完成 {done}，失败 {failed}。失败或剩余的 flag 仍为 1，重跑自动续传。")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
