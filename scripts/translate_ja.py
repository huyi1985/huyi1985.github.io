#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
translate_ja.py — 批量机翻：中文文章 → 日文页面（走 articles_db 登记）

流程（每篇 ja_needs_translate=1 的已发布文章）：
  1. OpenAI 翻译日文标题与正文 markdown（保留图片引用/链接/代码块原样）
  2. 中文标签 → 日文标签（复用既有日文标签词表）
  3. 调 articles_db.py set-page-ja 写 md.d/posts/<bundle>/index.ja.md + 回填 ja_url + 置 flag=0
     → 天然断点续传：flag=0 下次自动跳过

配置：config.d/openai.yaml（api_key / model / 可选 ja_model / 可选 base_url），
     环境变量 OPENAI_API_KEY / OPENAI_MODEL_JA / OPENAI_MODEL 优先。缺 key 直接报错退出。

用法：
    python3.11 scripts/translate_ja.py --limit 3        # 试跑 3 篇
    python3.11 scripts/translate_ja.py                  # 全量（跳过 flag=0）
    python3.11 scripts/translate_ja.py --titles "标题A" "标题B"
    python3.11 scripts/translate_ja.py --dry-run        # 只打印计划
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
    model = (os.environ.get("OPENAI_MODEL_JA") or cfg.get("ja_model")
             or os.environ.get("OPENAI_MODEL") or cfg.get("model") or "gpt-4o-mini")
    return {
        "key": (key or "").strip(),
        "model": model,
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
    "Chinese markdown article into natural, fluent Japanese. Rules:\n"
    "- Keep ALL markdown structure: headings, lists, code blocks (do NOT translate code), links, images.\n"
    "- Keep image paths and URLs EXACTLY as-is (they look like imgN.ext or https://... or full URLs).\n"
    "- Keep HTML comments as-is.\n"
    "- Natural Japanese suitable for a tech-history blog; preserve tone (humorous tech-history writing).\n"
    "- Use standard Japanese technical terms; keep product names and proper nouns in their usual form.\n"
    "- Output ONLY the translated markdown, no preamble."
)
TITLE_SYS = (
    "Translate the following Chinese article title to a natural Japanese title. "
    "Keep product names and proper nouns in their usual form. Reply ONLY with the title."
)


def make_slug(cfg: dict, title: str) -> str:
    raw = chat(cfg, SLUG_SYS, title)
    slug = re.sub(r"[^a-z0-9-]+", "-", raw.lower()).strip("-")[:60]
    return re.sub(r"-{2,}", "-", slug)


def split_chunks(body: str, limit: int = 9000) -> list[str]:
    """按段落边界分块，但代码块（``` 围栏）整块不拆。"""
    units, cur, in_fence, buf = [], "", False, ""
    for para in body.split("\n\n"):
        if in_fence:
            buf += "\n\n" + para
            if para.count("```") % 2 == 1:
                in_fence = False
                units.append(buf)
                buf = ""
            continue
        if para.count("```") % 2 == 1:
            if cur:
                units.append(cur)
                cur = ""
            in_fence = True
            buf = para
            continue
        # 累加段落直到超过 limit
        if cur and len(cur) + len(para) + 2 > limit:
            units.append(cur)
            cur = para
        else:
            cur = (cur + "\n\n" + para) if cur else para
    if buf:
        units.append(buf)
    if cur:
        units.append(cur)
    # 把小单元合并成不超过 limit 的块（除非单元本身超长）
    chunks, cur = [], ""
    for u in units:
        if cur and len(cur) + len(u) + 2 > limit:
            chunks.append(cur)
            cur = u
        else:
            cur = (cur + "\n\n" + u) if cur else u
    if cur:
        chunks.append(cur)
    return chunks


def translate_tags(cfg: dict, zh_tags: list[str], vocab_ja: list[str]) -> list[str]:
    """中文标签 → 日文标签（复用既有日文标签词表）。"""
    if not zh_tags:
        return []
    if all(all(ord(ch) < 128 for ch in t) for t in zh_tags):
        return zh_tags
    sys_p = (
        "Translate Chinese/bilingual tags of a computer-history blog into Japanese tags. "
        "Use natural Japanese terms (kanji/katakana) when they exist; keep product names and proper nouns "
        "in their usual form (e.g. C++, Unix, Windows). Prefer an existing tag from the vocabulary when it has "
        "the same meaning; otherwise a short Japanese term (1-3 words). "
        "Reply ONLY with a JSON array of strings, same length and order as input. Vocabulary: "
        + json.dumps(vocab_ja, ensure_ascii=False)
    )
    raw = chat(cfg, sys_p, json.dumps(zh_tags, ensure_ascii=False))
    m = re.search(r"\[.*\]", raw, re.S)
    if not m:
        raise RuntimeError(f"标签翻译解析失败: {raw[:120]}")
    out = json.loads(m.group(0))
    if not isinstance(out, list) or len(out) != len(zh_tags):
        raise RuntimeError(f"标签翻译数量不符: {raw[:120]}")
    return [str(x).strip() for x in out]


def clean_title(raw: str) -> str:
    t = raw.strip().strip("\"'“”「」").strip()
    return re.sub(r"\s+", " ", t)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0, help="本次最多翻 N 篇")
    ap.add_argument("--titles", nargs="*", help="指定标题（覆盖 needs-translate 列表）")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--sleep", type=float, default=1.0, help="每篇间隔秒（限速）")
    ap.add_argument("--model", help="覆盖配置里的模型名")
    args = ap.parse_args()

    cfg = load_cfg()
    if args.model:
        cfg["model"] = args.model
    if not cfg["key"]:
        print(f"[ERROR] 缺 OpenAI key：请在 {CONFIG_FILE} 配 api_key（或环境变量 OPENAI_API_KEY）", file=sys.stderr)
        return 1

    out = subprocess.run([PY, "-I", str(DB_TOOL), "needs-translate", "--lang", "ja"],
                         capture_output=True, text=True).stdout
    items = json.loads(out) if out.strip().startswith("[") else []
    if args.titles:
        by_title = {x["title"]: x for x in items}
        todo = []
        for t in args.titles:
            if t in by_title:
                todo.append(by_title[t])
            else:
                print(f"[WARN] 不在日文待翻译列表：{t!r}")
    else:
        todo = items
    if args.limit:
        todo = todo[: args.limit]
    print(f"待翻译（ja）{len(todo)} 篇（model={cfg['model']}）")

    # 既有日文标签词表（用于中文标签转日文时保持用词一致；随翻译进度增长）
    import sqlite3 as _sq
    _con = _sq.connect(str(BASE / "data" / "articles.db"))
    vocab_ja = sorted({
        t for (tg,) in _con.execute("SELECT ja_tags FROM articles WHERE ja_tags IS NOT NULL")
        for t in json.loads(tg)
    })
    _con.close()

    done = failed = 0
    for item in todo:
        title = item["title"]
        body = item["body_md"]
        if args.dry_run:
            print(f"  [PLAN] {title}（{len(body)} 字）")
            continue
        try:
            # ja 页在 bundle 内（i18n 同名配对），URL=/ja/<zh-slug>/ → 复用中文 slug，不再机翻
            slug = item["zh_url"].strip("/").split("/")[-1]
            if not slug or "%" in slug:  # 无 slug 的老文章（percent-URL）：机翻一个
                slug = make_slug(cfg, title)
            if not slug:
                raise RuntimeError("空 slug")
            ja_title = clean_title(chat(cfg, TITLE_SYS, title))
            # 长文分块（~9000 字符一块，代码块整块不拆）
            chunks = split_chunks(body, 9000)
            if len(chunks) > 1:
                print(f"    （长文 {len(body)} 字，分 {len(chunks)} 块）")
            parts = []
            for i, c in enumerate(chunks):
                parts.append(chat(cfg, TR_SYS, c))
                if i + 1 < len(chunks):
                    time.sleep(args.sleep)
            ja_body = "\n\n".join(parts)
            # 日文标签：中文标签转日文并复用既有词表
            ja_tags = translate_tags(cfg, item.get("tags") or [], vocab_ja)
            tmp = Path("/tmp/translate_ja_body.md")
            tmp.write_text(ja_body, encoding="utf-8")
            r = subprocess.run(
                [PY, "-I", str(DB_TOOL), "set-page-ja", title,
                 "--slug", slug, "--ja-title", ja_title,
                 "--body-file", str(tmp), "--date", item.get("date") or "",
                 "--ja-tags", json.dumps(ja_tags, ensure_ascii=False)],
                capture_output=True, text=True,
            )
            if r.returncode != 0:
                raise RuntimeError(r.stderr.strip() or r.stdout.strip())
            done += 1
            print(f"  ✓ {title} → /ja/{slug}/（bundle 内 index.ja.md）")
        except Exception as e:
            failed += 1
            print(f"  ✗ {title}: {e}", file=sys.stderr)
        time.sleep(args.sleep)

    print(f"完成 {done}，失败 {failed}。失败或剩余的 flag 仍为 1，重跑自动续传。")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
