#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
edit_tags.py — 交互式修改文章标签。输入中文标题（支持模糊搜索选择），
改 DB + 同步 bundle frontmatter；locked=1 的文章默认拒绝修改（需 --force）。

用法：
  python3.11 scripts/edit_tags.py                  # 交互式：搜索标题 → 选 → 编辑
  python3.11 scripts/edit_tags.py "标题"            # 直接定位（精确标题）
  python3.11 scripts/edit_tags.py --suggest "关键词" # 看现网有哪些相关标签可选

编辑操作（进入某篇文章后）：
  数字 1,2,3     删除对应编号的标签
  +xxx 或 xxx    追加标签（- 转空格保留，自动小写化提示但不强制）
  空格分隔整行    用该行标签整体替换现有标签
  s              按正文关键词命中给建议（复用 build_md_d 的 keywords.yaml）
  q / 回车        保存退出；n 放弃退出
"""

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import articles_db as adb  # noqa: E402


def norm(s: str) -> str:
    return re.sub(r"\s+", "", unicodedata.normalize("NFKC", s)).lower()


def pick_article(conn, query: str | None):
    rows = conn.execute("SELECT title, tags, locked, offline FROM articles ORDER BY date DESC").fetchall()
    if query:
        exact = [r for r in rows if r["title"] == query]
        if exact:
            return exact[0]
        nq = norm(query)
        hits = [r for r in rows if nq in norm(r["title"])]
        if not hits:
            hits = [r for r in rows if all(w in norm(r["title"]) for w in nq.split())]
    else:
        while True:
            nq = norm(input("输入标题关键词搜索（回车列全部前 30）：")).strip()
            if not nq:
                hits = rows[:30]
            else:
                hits = [r for r in rows if nq in norm(r["title"])]
            if len(hits) == 1:
                return hits[0]
            if not hits:
                print("  没有匹配，换个关键词")
                continue
            break
    if len(hits) > 20:
        print(f"  匹配 {len(hits)} 条，请先缩小关键词")
        return None
    for i, r in enumerate(hits, 1):
        flag = "🔒" if r["locked"] else ("⛔下线" if r["offline"] else "  ")
        print(f"  {i:>2}. {flag} {r['title']}")
    sel = input(f"选择序号 1-{len(hits)}（回车取消）：").strip()
    if not sel.isdigit() or not (1 <= int(sel) <= len(hits)):
        return None
    return hits[int(sel) - 1]


def tag_suggest_from_body(bundle: str) -> list[str]:
    try:
        import build_md_d as bmd
    except Exception:
        return []
    idx = adb.POSTS_DIR / bundle / "index.md"
    if not idx.is_file():
        return []
    text = idx.read_text(encoding="utf-8", errors="replace")
    _, body = bmd.parse_front(text)
    kws = bmd.load_keywords()
    return bmd.match_keywords(body, kws)[:8] if kws else []


def edit_flow(conn, row) -> int:
    title = row["title"]
    r = conn.execute("SELECT * FROM articles WHERE title=?", (title,)).fetchone()
    tags = json.loads(r["tags"] or "[]")
    print(f"\n《{title}》  当前标签：{tags or '（无）'}")
    if r["locked"]:
        print("  ⚠️ 该文章已锁定（locked=1）：标签约定不变。确认要改请用 --force 重跑。")
        if "--force" not in sys.argv:
            return 1
    while True:
        cmd = input("编辑（数字=删 / +词=加 / 整行=替换 / s=建议 / n=放弃 / 回车=保存）：").strip()
        if cmd.lower() in ("", "q"):
            break
        if cmd.lower() == "n":
            print("已放弃，未保存")
            return 0
        if cmd.lower() == "s":
            sug = tag_suggest_from_body(r["bundle"])
            cur = {norm(t) for t in tags}
            news = [t for t in sug if norm(t) not in cur]
            print(f"  正文关键词建议：{news or '（无新命中）'}（可复制后用 +词 添加）")
            continue
        if re.fullmatch(r"\d+", cmd):
            i = int(cmd) - 1
            if 0 <= i < len(tags):
                print(f"  删除：{tags.pop(i)}")
            else:
                print(f"  编号超出范围（现有 {len(tags)} 个）")
            continue
        if cmd.startswith("+"):
            for t in cmd[1:].split():
                if norm(t) not in {norm(x) for x in tags}:
                    tags.append(t)
                    print(f"  + {t}")
            continue
        if " " in cmd or len(cmd.split()) > 1:
            tags = cmd.split()
            print(f"  整体替换为：{tags}")
            continue
        # 单词也当追加
        if norm(cmd) not in {norm(x) for x in tags}:
            tags.append(cmd)
            print(f"  + {cmd}")

    tags_json = json.dumps(tags, ensure_ascii=False)
    if tags_json == (r["tags"] or "[]"):
        print("标签未变化")
        return 0
    conn.execute("UPDATE articles SET tags=?, updated_at=? WHERE title=?", (tags_json, adb.now_iso(), title))
    conn.commit()
    # 同步 bundle frontmatter（yaml 数组重写）
    idx = adb.POSTS_DIR / r["bundle"] / "index.md"
    if idx.is_file():
        t = idx.read_text(encoding="utf-8")
        m = re.match(r"\A---\n(.*?)\n---\n", t, re.S)
        if m:
            fm = m.group(1)
            if re.search(r"(?m)^tags:", fm):
                # 逐行重建 tags 块（原块 = tags: 行 + 其后连续的 "- " 行）
                lines, out, in_tags = fm.split("\n"), [], False
                for ln in lines:
                    if ln.startswith("tags:"):
                        in_tags = True
                        if tags:
                            out.append("tags:")
                            out += [f"- {x}" for x in tags]
                        continue
                    if in_tags:
                        if ln.startswith("- "):
                            continue
                        in_tags = False
                    out.append(ln)
                fm = "\n".join(out)
            elif tags:
                fm = "tags:\n" + "\n".join(f"- {x}" for x in tags) + "\n" + fm
            idx.write_text("---\n" + fm + "\n---\n" + t[m.end():], encoding="utf-8")
            print(f"已保存：DB + bundle frontmatter → {tags}")
        else:
            # 正文已无 frontmatter（元数据只活在 DB，inject_front.py 部署前注入）
            print(f"已保存 DB（bundle 为无 frontmatter 正文，注入时生效）→ {tags}")
    else:
        print(f"已保存 DB（bundle 文件不存在，跳过 frontmatter）：{tags}")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("title", nargs="?", help="中文标题（精确或关键词）")
    ap.add_argument("--suggest", metavar="KW", help="列出标签库中含 KW 的现有标签")
    ap.add_argument("--force", action="store_true", help="允许修改锁定文章")
    args = ap.parse_args()

    conn = adb.connect()
    try:
        if args.suggest:
            rows = conn.execute("SELECT tags FROM articles WHERE tags IS NOT NULL").fetchall()
            pool = set()
            for r in rows:
                pool.update(json.loads(r["tags"] or "[]"))
            kw = norm(args.suggest)
            print("\n".join(sorted(t for t in pool if kw in norm(t))) or "（无匹配标签）")
            print(f"（全站标签共 {len(pool)} 个）")
            return 0
        row = pick_article(conn, args.title)
        if row is None:
            print("未选择文章")
            return 1
        return edit_flow(conn, row)
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
