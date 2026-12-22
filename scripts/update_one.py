#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
update_one.py — 单篇文章更新并发布

用法：
    python3.11 scripts/update_one.py "20240725 Linux 中还有哆啦A梦中出现过的蒸汽机车"
    python3.11 scripts/update_one.py "2024/20240725 Linux 中还有哆啦A梦中出现过的蒸汽机车"
    python3.11 scripts/update_one.py "20240725*"

参数可以是 tmp 下文章目录的名字（目录名 / 相对 tmp 或 tmp/可发布 的路径 / glob），
脚本会定位唯一目录，只处理这一篇文章，依次执行：
  1) collect_posts.py：对 md 执行 space.py 规范化 → 写入 raw_md.d（沿用既有 raw 名/日期）
  2) download_images.py --only：只下载/改写这一篇的图片
  3) build_md_d.py --only：只重建这一篇的 bundle（不清空其它文章）
  4) 同步 data/articles.db 的标题/日期（保留 tags、slug、英文等字段）
  5) inject_front.py --strip：剥离 frontmatter（git 保持纯正文）
  6) git add 该 bundle + articles.db → commit → push（push main 触发 Pages 部署）

可选参数：
    --md NAME      目录内有多个 md 时，显式指定主 md 文件名
    --no-commit    只处理文件，不 git commit
    --no-push      只 commit，不 push
    --dry-run      只打印定位结果，不做修改
"""

import argparse
import fnmatch
import json
import re
import shutil
import sqlite3
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import yaml

BASE = Path(__file__).resolve().parent.parent
TMP = BASE / "tmp"
PUB = TMP / "可发布"
RAW_DIR = BASE / "raw_md.d"
POSTS_DIR = BASE / "md.d" / "posts"
ASSETS_DIR = BASE / "md.d" / "assets"
DB_PATH = BASE / "data" / "articles.db"
SCRIPTS = BASE / "scripts"
PY = shutil.which("python3.11") or sys.executable


def log(msg: str) -> None:
    print(msg, flush=True)


def run(cmd: list[str]) -> None:
    log("$ " + " ".join(cmd))
    r = subprocess.run(cmd, cwd=str(BASE))
    if r.returncode != 0:
        raise SystemExit(f"[ERROR] 命令失败（exit {r.returncode}）：{' '.join(cmd)}")


def parse_front(text: str) -> dict:
    if not text.startswith("---\n"):
        return {}
    end = text.find("\n---", 4)
    if end == -1:
        return {}
    try:
        fm = yaml.safe_load(text[4:end]) or {}
    except Exception:
        return {}
    return fm if isinstance(fm, dict) else {}


def load_raw_index() -> list[dict]:
    """扫描 raw_md.d/*.md 的 frontmatter，返回 [{path, stem, title, date, source}]。"""
    out = []
    if not RAW_DIR.is_dir():
        return out
    for f in sorted(RAW_DIR.glob("*.md")):
        fm = parse_front(f.read_text(encoding="utf-8", errors="replace"))
        if not fm:
            continue
        out.append({
            "path": f,
            "stem": f.stem,
            "title": str(fm.get("title") or "").strip(),
            "date": str(fm.get("date") or "").strip(),
            "source": str(fm.get("source") or "").replace("\\", "/"),
        })
    return out


def load_db_rows() -> dict[str, dict]:
    if not DB_PATH.is_file():
        return {}
    con = sqlite3.connect(str(DB_PATH), timeout=30)
    con.row_factory = sqlite3.Row
    rows = {r["bundle"]: dict(r) for r in con.execute("SELECT * FROM articles")}
    con.close()
    return rows


def md_heading(md: Path) -> str:
    try:
        for line in md.read_text(encoding="utf-8", errors="replace").splitlines():
            if line.startswith("# "):
                return line[2:].strip()
    except OSError:
        pass
    return ""


def norm_title(s: str) -> str:
    """标题宽松比较：去空白、统一中英文引号、忽略大小写。"""
    s = str(s or "").strip().lower()
    s = re.sub(r'[\s“”„‟"\'‘’]+', "", s)
    return s


AUX_RE = re.compile(
    r"^(?:ref\b|code|bak\b|demo|transcript|history|so retro|简介|背景|资料|草稿|网友评论|英文)"
    r"|小红书|掘金|公众号|for\s*小红书",
    re.I,
)


def find_article_dir(arg: str) -> Path:
    """在 tmp 下定位文章目录。支持目录名 / 相对路径 / glob。"""
    arg = arg.strip().strip("/")
    dirs = []
    for d in TMP.rglob("*"):
        if not d.is_dir():
            continue
        rel = d.relative_to(TMP)
        if any(part.startswith(".") or part == "_bak" for part in rel.parts):
            continue
        if any(d.glob("*.md")):
            dirs.append(d)

    exact, globbed, substr = [], [], []
    is_glob = any(c in arg for c in "*?[")
    for d in dirs:
        rel_tmp = d.relative_to(TMP).as_posix()
        rel_pub = d.relative_to(PUB).as_posix() if PUB in d.parents else None
        names = [d.name, rel_tmp] + ([rel_pub] if rel_pub else [])
        if not is_glob:
            if arg in names:
                exact.append(d)
            elif any(arg in n for n in names):
                substr.append(d)
        else:
            if any(fnmatch.fnmatch(n, arg) for n in names):
                globbed.append(d)

    cands = exact or globbed
    if not cands and not is_glob and len(substr) == 1:
        cands = substr
    if not cands:
        raise SystemExit(f"[ERROR] tmp 下找不到匹配的文章目录：{arg!r}")
    if len(cands) > 1:
        lines = "\n".join(f"  - {d.relative_to(TMP)}" for d in cands)
        raise SystemExit(f"[ERROR] 匹配到多个目录，请写更精确的名字：\n{lines}")
    return cands[0]


def source_matches_dir(source: str, article_dir: Path, md: Path) -> bool:
    """raw frontmatter 的 source 是否指向当前 tmp 的这篇 md（兼容旧目录层级变化）。"""
    if not source:
        return False
    rel = md.relative_to(article_dir).as_posix()
    suffix = f"/{article_dir.name}/{rel}"
    return source.endswith(suffix) or source.endswith(f"{article_dir.name}/{rel}")


def pick_main_md(article_dir: Path, forced: str | None) -> tuple[Path, dict | None]:
    """选目录里的主 md，并尽量匹配已收集的 raw 文件。"""
    mds = sorted(p for p in article_dir.rglob("*.md")
                 if not any(part.startswith(".") or part == "_bak" for part in p.parts))
    if not mds:
        raise SystemExit(f"[ERROR] 目录里没有 md：{article_dir}")
    if forced:
        hit = [p for p in mds if p.name == forced]
        if not hit:
            raise SystemExit(f"[ERROR] 目录里找不到指定 md：{forced}")
        mds = hit

    raws = load_raw_index()
    rows = load_db_rows()
    db_titles = {r["title"] for r in rows.values()}
    db_norms = {norm_title(t): t for t in db_titles}
    raw_titles = {r["title"] for r in raws}
    dir_suffix = re.sub(r"^\d{8}\s*", "", article_dir.name).strip()

    scored = []
    for md in mds:
        heading = md_heading(md) or md.stem
        raw_hits = [r for r in raws if source_matches_dir(r["source"], article_dir, md)]
        # 多个 raw 匹配时优先库内已登记的文章
        raw_hit = None
        for r in raw_hits:
            if r["stem"] in rows:
                raw_hit = r
                break
        if raw_hit is None and raw_hits:
            raw_hit = raw_hits[0]

        score = 0
        if raw_hit:
            score += 50
            row = rows.get(raw_hit["stem"])
            if row:
                score += 60
                if norm_title(heading) == norm_title(row["title"]):
                    score += 60
        if heading in db_titles:
            score += 100
        elif norm_title(heading) in db_norms:
            score += 70
        if heading in raw_titles:
            score += 40
        if not md_heading(md):
            score -= 50
        if AUX_RE.search(md.stem):
            score -= 200
        if dir_suffix and (norm_title(heading) == norm_title(dir_suffix)
                           or norm_title(dir_suffix) in norm_title(heading)
                           or norm_title(heading) in norm_title(dir_suffix)):
            score += 30
        if md.stem == dir_suffix:
            score += 20
        scored.append((score, md, raw_hit, heading))

    scored.sort(key=lambda x: (-x[0], str(x[1])))
    best = scored[0]
    if len(scored) > 1 and scored[1][0] == best[0]:
        lines = "\n".join(f"  - {s[1].name}（{s[3] or '无标题'}）" for s in scored)
        raise SystemExit(f"[ERROR] 无法确定主 md，请用 --md 指定：\n{lines}")
    if best[0] < 0:
        lines = "\n".join(f"  - {s[1].name}（{s[3] or '无标题'}）" for s in scored)
        raise SystemExit(f"[ERROR] 没有识别出正文 md，请用 --md 指定：\n{lines}")
    log(f"文章目录：{article_dir.relative_to(TMP)}")
    log(f"主 md：{best[1].name} | 标题：{best[3] or '（无 # 标题）'} | 匹配 raw：{best[2]['stem'] if best[2] else '无（新文章）'}")
    return best[1], best[2]


def update_db(stem: str, title: str, date_str: str, raw_fm: dict) -> bool:
    """更新/插入 DB 记录：只改 title/date，保留 tags/slug/英文等既有字段。返回是否有变更。"""
    con = sqlite3.connect(str(DB_PATH), timeout=30)
    con.row_factory = sqlite3.Row
    changed = False
    try:
        row = con.execute("SELECT * FROM articles WHERE bundle=?", (stem,)).fetchone()
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        if row:
            if row["locked"]:
                raise SystemExit(f"[ERROR] 文章已锁定（locked=1），拒绝更新：{row['title']}")
            if row["title"] != title:
                conflict = con.execute(
                    "SELECT bundle FROM articles WHERE title=? AND bundle<>?", (title, stem)
                ).fetchone()
                if conflict:
                    raise SystemExit(
                        f"[ERROR] 标题冲突：{title!r} 已属于 {conflict['bundle']}，拒绝改名"
                    )
                con.execute(
                    "UPDATE articles SET title=?, updated_at=? WHERE bundle=?",
                    (title, now, stem),
                )
                changed = True
                log(f"DB：标题 {row['title']!r} → {title!r}")
            if date_str and row["date"] != date_str:
                con.execute(
                    "UPDATE articles SET date=?, updated_at=? WHERE bundle=?",
                    (date_str, now, stem),
                )
                changed = True
                log(f"DB：日期 {row['date']!r} → {date_str!r}")
            if row["title"] == title and (not date_str or row["date"] == date_str):
                log("DB：标题/日期无变化，保留原 tags/slug/英文等字段")
        else:
            conflict = con.execute("SELECT bundle FROM articles WHERE title=?", (title,)).fetchone()
            if conflict:
                raise SystemExit(
                    f"[ERROR] 标题冲突：{title!r} 已属于 {conflict['bundle']}，拒绝登记"
                )
            slug = str(raw_fm.get("slug") or "").strip() or None
            zh_url = f"/{slug}/" if slug else "/" + quote(stem, safe="") + "/"
            con.execute(
                "INSERT INTO articles (title,bundle,date,zh_url,zh_html,tags,slug,locked,"
                "draft,offline,en_needs_translate,updated_at) VALUES (?,?,?,?,?,?,?,0,0,0,1,?)",
                (title, stem, date_str or None, zh_url, f"md.d/posts/{stem}/index.md",
                 "[]", slug, now),
            )
            changed = True
            log(f"DB：新增文章记录 {title!r}（bundle={stem}）")
        con.commit()
    finally:
        con.close()
    return changed


def publish(stem: str, title: str, db_changed: bool, no_commit: bool, no_push: bool) -> None:
    paths = [f"md.d/posts/{stem}"]
    if db_changed:
        paths.append("data/articles.db")
    else:
        log("DB 无变更，本次不提交 data/articles.db（避免带入未提交的翻译进度）")
    run(["git", "add", "-A", *paths])
    st = subprocess.run(
        ["git", "status", "--porcelain", "--", *paths],
        cwd=str(BASE), capture_output=True, text=True,
    )
    if not st.stdout.strip():
        log("没有需要提交的变更。")
        return
    if no_commit:
        log("--no-commit：已 git add，不提交。")
        return
    msg = f"content: 更新《{title}》（update_one）\n\nCo-Authored-By: Claude Code <noreply@anthropic.com>\n"
    run(["git", "commit", "-m", msg, "--", *paths])
    if no_push:
        log("--no-push：已 commit，不推送。")
        return
    run(["git", "push"])
    log("已推送 main，等待 GitHub Pages 自动部署。")


def main() -> int:
    ap = argparse.ArgumentParser(description="单篇文章更新并发布（tmp 目录 → raw → bundle → DB → push）")
    ap.add_argument("target", help="tmp 下文章目录名/相对路径/glob（如 20240725 Linux... 或 2024/20240725*）")
    ap.add_argument("--md", metavar="NAME", default=None, help="目录内多个 md 时指定主 md 文件名")
    ap.add_argument("--dry-run", action="store_true", help="只打印定位结果，不执行")
    ap.add_argument("--no-commit", action="store_true", help="不 git commit")
    ap.add_argument("--no-push", action="store_true", help="commit 后不 push")
    args = ap.parse_args()

    article_dir = find_article_dir(args.target)
    md, raw_hit = pick_main_md(article_dir, args.md)
    title = md_heading(md) or md.stem
    stem = raw_hit["stem"] if raw_hit else None

    if args.dry_run:
        log(f"[dry-run] 目录={article_dir}")
        log(f"[dry-run] md={md}")
        log(f"[dry-run] 标题={title}")
        log(f"[dry-run] raw stem={stem or '（新文章，由 collect 生成）'}")
        return 0

    # 1) collect（内部先跑 space.py 规范化空格；--stem 沿用既有 raw 文件名/日期）
    collect_cmd = [PY, str(SCRIPTS / "collect_posts.py"), "--force", "--only", str(md.resolve())]
    if stem:
        collect_cmd += ["--stem", stem]
    run(collect_cmd)

    # 若为新文章，重新按 source 匹配找到刚生成的 raw
    raws = load_raw_index()
    if not stem:
        hits = [r for r in raws if source_matches_dir(r["source"], article_dir, md)]
        if len(hits) != 1:
            raise SystemExit(f"[ERROR] collect 后无法唯一确定 raw 文件（命中 {len(hits)} 个）")
        stem = hits[0]["stem"]
    raw_path = RAW_DIR / f"{stem}.md"
    if not raw_path.is_file():
        raise SystemExit(f"[ERROR] raw 文件不存在：{raw_path}")
    raw_fm = parse_front(raw_path.read_text(encoding="utf-8", errors="replace"))
    title = str(raw_fm.get("title") or title).strip()
    date_str = str(raw_fm.get("date") or "")[:10]

    # 2) 只下载这一篇的图片
    run([PY, str(SCRIPTS / "download_images.py"), "--only", stem])

    # 3) 只重建这一篇的 bundle
    run([PY, str(SCRIPTS / "build_md_d.py"), "--only", stem])
    if not (POSTS_DIR / stem).is_dir():
        raise SystemExit(f"[ERROR] build 后 bundle 不存在：{POSTS_DIR / stem}")

    # 4) 同步 DB 标题/日期
    db_changed = update_db(stem, title, date_str, raw_fm)

    # 5) 剥离 frontmatter（git 保持纯正文；CI 部署时按 DB 注入）
    run([PY, str(SCRIPTS / "inject_front.py"), "--strip"])

    # 6) 清理 download 阶段产生的临时图片池
    if ASSETS_DIR.is_dir():
        shutil.rmtree(ASSETS_DIR, ignore_errors=True)

    # 7) 发布
    publish(stem, title, db_changed, args.no_commit, args.no_push)
    return 0


if __name__ == "__main__":
    sys.exit(main())
