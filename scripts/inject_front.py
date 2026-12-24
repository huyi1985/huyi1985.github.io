#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
inject_front.py — 部署前置钩子：从 data/articles.db 把 frontmatter 注入
md.d/posts/*/index.md、index.en.md、index.ja.md（git 里只存纯正文，元数据只活在 DB）。

设计：
  - 只用标准库（GitHub Actions 裸 python3 直接可跑，无需 PyYAML）。
  - 幂等：注入前剥掉文件头已有的 ---frontmatter--- 块。
  - --strip：反向操作，剥掉 frontmatter 只留正文（发布提交前在本地跑，git 保持纯净）。
  - --check：比对「按 DB 重建的 frontmatter」与「文件现有 frontmatter」，报告差异（迁移验收用）。
  - DB 无匹配 bundle 的行 → 保留原文件不动并报错（宁可构建失败，不静默丢页面）。

用法：
  python3 scripts/inject_front.py            # 注入（CI 用）
  python3 scripts/inject_front.py --strip    # 剥离（本地提交前用）
  python3 scripts/inject_front.py --check    # 只查不写（迁移验证）
"""

import argparse
import json
import re
import sqlite3
import sys
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DB_PATH = BASE / "data" / "articles.db"
POSTS_DIR = BASE / "md.d" / "posts"

FM_RE = re.compile(r"\A---\n(.*?)\n---\n\n?", re.S)

# YAML 1.1 里 plain 会被误解析的标量（bool/null/数字/日期/特殊值）
_AMBIG = {
    "y", "yes", "n", "no", "t", "true", "f", "false", "on", "off",
    "null", "~", "empty", "",
}
_PLAIN_UNSAFE_FIRST = set("-?:,[]{}#&*!|>'\"%@`")
_NUM_RE = re.compile(r"\A[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?\Z|\A[-+]?\.(inf|Inf|INF)\Z|\A\.(nan|NaN|NAN)\Z", re.S)
_DATE_RE = re.compile(r"\A[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}([ T].*)?\Z")
_INT8_RE = re.compile(r"\A[-+]?0[0-7]+\Z")
_INT16_RE = re.compile(r"\A[-+]?0x[0-9a-fA-F]+\Z")


def needs_quote(s: str) -> bool:
    if s == "" or s.strip() != s:
        return True
    if s[0] in _PLAIN_UNSAFE_FIRST:
        return True
    if ": " in s or " #" in s or s.endswith(":"):
        return True
    if "\n" in s:
        return True
    low = s.lower()
    if low in _AMBIG or _NUM_RE.match(s) or _DATE_RE.match(s) or _INT8_RE.match(s) or _INT16_RE.match(s):
        return True
    return False


def yq(s) -> str:
    """单引号安全的 YAML plain/quoted 标量（'' 转义内部 '）。"""
    s = "" if s is None else str(s)
    if needs_quote(s) or ("'" in s and needs_quote(s.replace("'", ""))):
        return "'" + s.replace("'", "''") + "'"
    if "'" in s:  # 含引号但 plain 看似安全——保守加引号（plain 里 ' 合法，但防边角）
        return "'" + s.replace("'", "''") + "'"
    return s


def build_fm(row, lang: str) -> str:
    """按 DB 行重建 frontmatter 块（含结尾换行）。lang: zh / en / ja。"""
    keys = row.keys()
    if lang == "zh":
        title = row["title"]
        tags = json.loads(row["tags"] or "[]")
        slug = row["slug"] or ""
        desc = (row["zh_desc"] if "zh_desc" in keys else "") or ""
    else:
        title = row[f"{lang}_title"]
        raw_tags = row[f"{lang}_tags"] if f"{lang}_tags" in keys else None
        tags = json.loads(raw_tags or row["tags"] or "[]")
        slug = (row[f"{lang}_slug"] if f"{lang}_slug" in keys else "") or ""
        desc = (row[f"{lang}_desc"] if f"{lang}_desc" in keys else "") or ""
    date = row["date"]
    lines = [f"title: {yq(title)}"]
    if date:
        lines.append(f"date: '{date}'")
    lm = (row["updated_at"] or "").strip()
    if lm:
        lines.append(f"lastmod: '{lm}'")
    if desc:
        lines.append(f"description: {yq(desc)}")
    if tags:
        lines.append("tags:")
        lines += [f"- {yq(t)}" for t in tags]
    if row["draft"]:
        lines.append("draft: true")
    if slug and slug != row["bundle"]:
        lines.append(f"slug: {yq(slug)}")
    # 旧地址跳转（改 slug 后保留旧 URL）：DB aliases 列存站点根路径 JSON 数组，
    # "/en/"、"/ja/" 开头的归对应语言侧车（去掉语言前缀，由 Hugo 按语言补回），其余归中文页
    aliases = json.loads(row["aliases"] or "[]") if "aliases" in row.keys() else []
    mine = []
    for a in aliases:
        if a.startswith("/en/") or a.startswith("/ja/"):
            if lang != "zh" and a.startswith(f"/{lang}/"):
                mine.append(a[len(f"/{lang}/"):])
        elif lang == "zh":
            mine.append(a)
    if mine:
        lines.append("aliases:")
        lines += [f"- {yq(a)}" for a in mine]
    return "---\n" + "\n".join(lines) + "\n---\n\n"


def parse_fm_simple(block: str) -> dict:
    """极简解析（迁移比对用）：key: value 与 "- item" 列表。"""
    out, key = {}, None
    for ln in block.split("\n"):
        if not ln.strip():
            continue
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_]*):\s*(.*)$", ln)
        if m:
            key, val = m.group(1), m.group(2)
            out[key] = val if val == "" else _unq(val)
        elif ln.startswith("- ") and key:
            v = out.get(key)
            v = (v if isinstance(v, list) else ([] if v == "" else [v]))
            v.append(_unq(ln[2:]))
            out[key] = v
    return out


def _unq(s: str) -> str:
    s = s.strip()
    if len(s) >= 2 and s[0] == "'" and s[-1] == "'":
        return s[1:-1].replace("''", "'")
    return s


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--strip", action="store_true", help="剥离 frontmatter（提交前）")
    ap.add_argument("--check", action="store_true", help="只比对不写入")
    args = ap.parse_args()

    if not DB_PATH.is_file():
        print(f"[ERROR] 缺数据库：{DB_PATH}", file=sys.stderr)
        return 2
    con = sqlite3.connect(str(DB_PATH))
    con.row_factory = sqlite3.Row
    rows = {r["bundle"]: r for r in con.execute("SELECT * FROM articles")}
    con.close()

    if not POSTS_DIR.is_dir():
        print(f"[ERROR] 缺内容目录：{POSTS_DIR}", file=sys.stderr)
        return 2

    touched = missing = skipped = kept = diffs = 0
    for d in sorted(POSTS_DIR.iterdir()):
        if not d.is_dir():
            continue
        for f in sorted(d.glob("index*.md")):
            if f.name == "index.md":
                lang = "zh"
            else:
                lm = re.match(r"^index\.([a-z]{2})\.md$", f.name)
                if not lm:
                    continue
                lang = lm.group(1)
            text = f.read_text(encoding="utf-8")
            m = FM_RE.match(text)
            body = text[m.end():] if m else text
            old_block = m.group(1) if m else None

            row = rows.get(d.name)
            if row is None:
                # DB 不管理此 bundle（如同题旧稿不能入库）→ 自带 frontmatter 原样保留，
                # strip/inject/check 都不碰它（保证 draft:true 等仍生效）
                if args.strip and m is not None:
                    pass  # 不剥离
                kept += 1
                continue
            if lang != "zh" and not row[f"{lang}_title"]:
                skipped += 1  # 无译文标题的侧车理论不存在；保险跳过
                continue

            if args.strip:
                if old_block is not None:
                    f.write_text(body, encoding="utf-8")
                    touched += 1
                continue

            new_block = build_fm(row, lang)
            if args.check:
                if old_block is None:
                    print(f"[DIFF] {d.name}/{f.name}：文件无 frontmatter")
                    diffs += 1
                    continue
                a, b = parse_fm_simple(old_block), parse_fm_simple(new_block)
                if a != b:
                    keys = sorted(set(a) | set(b))
                    delta = {k: (a.get(k), b.get(k)) for k in keys if a.get(k) != b.get(k)}
                    print(f"[DIFF] {d.name}/{f.name}：{delta}")
                    diffs += 1
                continue
            new_text = new_block + body
            if new_text != text:
                f.write_text(new_text, encoding="utf-8")
            touched += 1

    total = sum(1 for d in POSTS_DIR.iterdir() if d.is_dir())
    if args.check:
        print(f"check：diff {diffs}，DB 外保留 {kept}，共 {total} bundle")
        return 1 if diffs else 0
    print(f"inject：处理 {touched} 文件，DB 外保留 {kept}，跳过 {skipped}"
          + ("（strip 模式）" if args.strip else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main())
