#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
gen_desc.py — 批量生成 meta description（Bing §13：避免全站重复描述）

对每篇文章：取正文（bundle 无 frontmatter 文件）截断后交 LLM 写一句
110-155 字符的描述；中文写 zh_desc，已翻译的顺带写 en_desc。
结果经 articles_db.py set-desc 入库（updated_at 变化 → 注入的 lastmod 同步刷新）。
断点续跑：zh_desc 非空跳过（--redo 强制）。

用法：
    python3.11 scripts/gen_desc.py --limit 5          # 试跑
    python3.11 scripts/gen_desc.py                    # 全量
    python3.11 scripts/gen_desc.py --titles "A" "B"
    python3.11 scripts/gen_desc.py --lang en-only     # 只补英文描述
"""

import argparse
import json
import re
import sqlite3
import subprocess
import sys
import time
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(BASE / "scripts"))
from translate_en import load_cfg, chat  # noqa: E402

DB_PATH = BASE / "data" / "articles.db"
POSTS = BASE / "md.d" / "posts"
DB_TOOL = BASE / "scripts" / "articles_db.py"

SYS_ZH = (
    "你是网站 SEO 编辑。为用户提供的中文文章写一条 meta description："
    "一句话、忠实概括文章主题与看点、吸引点击但不夸张、不出现“本文”“这篇文章”字样、"
    "不加引号、长度 110-155 个汉字以内。只输出描述本身。"
)
SYS_EN = (
    "You are an SEO editor. Write ONE meta description sentence for the given English article: "
    "faithful summary with a hook, no clickbait, no quotes, 110-155 characters. Output only the description."
)


def excerpt(path: Path, n: int = 2600) -> str:
    if not path.is_file():
        return ""
    t = path.read_text(encoding="utf-8", errors="replace")
    t = re.sub(r"\A---\n.*?\n---\n", "", t, flags=re.S)  # 容错：万一还带 frontmatter
    t = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", t)            # 去图片
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)        # 链接留文字
    t = re.sub(r"`{3}.*?`{3}", "(代码略)", t, flags=re.S)
    return t.strip()[:n]


def set_desc(title: str, lang: str, text: str) -> bool:
    r = subprocess.run(
        [sys.executable, "-I", str(DB_TOOL), "set-desc", title, "--lang", lang, "--text", text],
        capture_output=True, text=True,
    )
    if r.returncode != 0:
        print(f"  [ERR] set-desc: {r.stderr.strip() or r.stdout.strip()}")
        return False
    return True


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--titles", nargs="*")
    ap.add_argument("--sleep", type=float, default=1.0)
    ap.add_argument("--lang", choices=["both", "en-only"], default="both")
    args = ap.parse_args()

    cfg = load_cfg()
    if not cfg["key"]:
        print("[ERROR] 缺 OpenAI key（config.d/openai.yaml 或 OPENAI_API_KEY）", file=sys.stderr)
        return 2

    con = sqlite3.connect(str(DB_PATH))
    con.row_factory = sqlite3.Row
    q = "SELECT * FROM articles WHERE offline=0 AND draft=0"
    if args.titles:
        q += " AND title IN (%s)" % ",".join("?" * len(args.titles))
        rows = con.execute(q, args.titles).fetchall()
    else:
        rows = con.execute(q).fetchall()
    con.close()

    done = skipped = failed = 0
    for r in rows:
        if args.limit and done >= args.limit:
            break
        bundle, title = r["bundle"], r["title"]
        need_zh = args.lang == "both" and not (r["zh_desc"] or "").strip()
        need_en = (r["en_title"] or "").strip() and not (r["en_desc"] or "").strip()
        if not need_zh and not need_en:
            skipped += 1
            continue
        try:
            if need_zh:
                body = excerpt(POSTS / bundle / "index.md")
                if not body:
                    print(f"  [SKIP] {title}：正文为空")
                    skipped += 1
                    continue
                d = chat(cfg, SYS_ZH, f"标题：{title}\n\n正文节选：\n{body}")
                d = re.sub(r'^["“”]|["“”]$', "", d).strip()
                if not d:
                    raise RuntimeError("空描述")
                if not set_desc(title, "zh", d):
                    raise RuntimeError("写库失败")
                print(f"  ✓ zh {title[:30]} → {d[:42]}…")
                time.sleep(args.sleep)
            if need_en:
                body = excerpt(POSTS / bundle / "index.en.md")
                if body:
                    d = chat(cfg, SYS_EN, f"Title: {r['en_title']}\n\nExcerpt:\n{body}")
                    d = re.sub(r'^"|"$', "", d).strip()
                    if d and set_desc(title, "en", d):
                        print(f"  ✓ en {title[:30]} → {d[:50]}…")
                time.sleep(args.sleep)
            done += 1
        except Exception as e:
            failed += 1
            print(f"  ✗ {title[:40]}: {e}")
    print(f"完成 {done}，跳过 {skipped}，失败 {failed}")
    return 0 if failed == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
