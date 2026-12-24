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
  0) 锁定检查：目标文章在 data/articles.db 中 locked=1 时直接拒绝（先 unlock 再更新）
  1) collect_posts.py：对 md 执行 space.py 规范化 → 写入 raw_md.d（沿用既有 raw 名/日期）
  2) download_images.py --only：只下载/改写这一篇的图片（图床 URL → /assets/xxx.webp）
  3) build_md_d.py --only：只重建这一篇的 bundle（图片分拣为 imgN.ext 相对引用、
     关键词提取 tags、写 index.md 与 zh_html 路径）
  4) 同步 data/articles.db：标题/日期；新文章补 tags/slug/zh_url/zh_html（保留既有译文与人工标签）
  5) 翻译：重置 en/ja 待翻译标记 → translate_en.py --titles → translate_ja.py --titles
     （生成/覆盖 bundle 内 index.en.md、index.ja.md，回填 en_*/ja_* 字段与 URL）
  6) gen_desc.py --titles：补缺失的 zh_desc / en_desc（best-effort）
  7) inject_front.py --strip：剥离 frontmatter（git 保持纯正文）
  8) git add 该 bundle + articles.db → commit → push（push main 触发 Pages 部署）

可选参数：
    --md NAME      目录内有多个 md 时，显式指定主 md 文件名
    --check-lock   只做定位 + 锁定检查，输出 JSON 后退出（不修改任何文件）
    --no-translate 跳过英文/日文翻译（仍重置标记？否：完全不动翻译状态）
    --no-desc      跳过 meta description 生成
    --no-commit    只处理文件，不 git commit
    --no-push      只 commit，不 push
    --dry-run      只打印定位结果，不做修改
"""

import argparse
import difflib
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


def db_lock_status(stem: str | None, title: str) -> dict:
    """检查目标文章在 SQLite 中的锁定状态（locked=1 冻结 URL/标签/渲染）。
    另检测数据库是否被其他进程占用（database is locked）。"""
    if not DB_PATH.is_file():
        return {"exists": False, "locked": False, "title": title, "bundle": stem}
    try:
        con = sqlite3.connect(str(DB_PATH), timeout=5)
        con.row_factory = sqlite3.Row
        try:
            row = None
            if stem:
                row = con.execute(
                    "SELECT title,bundle,locked,offline,draft FROM articles WHERE bundle=?", (stem,)
                ).fetchone()
            if row is None:
                row = con.execute(
                    "SELECT title,bundle,locked,offline,draft FROM articles WHERE title=?", (title,)
                ).fetchone()
            if row is None:
                return {"exists": False, "locked": False, "title": title, "bundle": stem}
            return {
                "exists": True, "locked": bool(row["locked"]),
                "offline": bool(row["offline"]), "draft": bool(row["draft"]),
                "title": row["title"], "bundle": row["bundle"],
            }
        finally:
            con.close()
    except sqlite3.OperationalError as e:
        return {"exists": False, "locked": False, "db_busy": True,
                "error": str(e), "title": title, "bundle": stem}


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
    # _?ref → 匹配 Ref.md / ref.md / _ref.md 等参考资料笔记（大小写不敏感）
    r"^(?:_?ref\b|code|bak\b|demo|transcript|history|so retro|简介|背景|资料|草稿|网友评论|英文)"
    r"|小红书|掘金|公众号|for\s*小红书",
    re.I,
)


def find_article_dir(arg: str) -> Path:
    """在 tmp 下定位文章目录。支持目录名 / 相对路径 / glob。"""
    arg = arg.strip().strip("/")
    # 兼容以 tmp/ 开头的路径（skill 文档声明支持相对 tmp/ 的路径）
    if arg == "tmp" or arg.startswith("tmp/"):
        arg = arg[4:].lstrip("/")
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


def _strip_fm(text: str) -> str:
    if text.startswith("---\n"):
        end = text.find("\n---", 4)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def _match_norm(text: str) -> str:
    """用于正文相似度比较：去掉图片路径与全部空白。"""
    text = _strip_fm(text)
    text = re.sub(r"!\[[^\]]*\]\([^)]+\)", "![IMG]", text)
    return re.sub(r"\s+", "", text)


def pick_main_md(article_dir: Path, forced: str | None) -> tuple[Path, str | None]:
    """选目录里的主 md，并匹配已有文章（优先 DB bundle；兼容目录改名/标题微调）。"""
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
    raw_titles = {r["title"] for r in raws}
    dir_suffix = re.sub(r"^\d{8}\s*", "", article_dir.name).strip()
    m = re.match(r"^(\d{8})", article_dir.name)
    dir_date = m.group(1) if m else ""
    body_cache: dict[str, str] = {}

    def bundle_body(bundle: str) -> str:
        if bundle not in body_cache:
            f = POSTS_DIR / bundle / "index.md"
            body_cache[bundle] = _match_norm(f.read_text(encoding="utf-8", errors="replace")) if f.is_file() else ""
        return body_cache[bundle]

    scored = []
    for md in mds:
        heading = md_heading(md) or md.stem
        nh = norm_title(heading)
        raw_hits = [r for r in raws if source_matches_dir(r["source"], article_dir, md)]
        raw_hit = None
        for r in raw_hits:
            if r["stem"] in rows:
                raw_hit = r
                break
        if raw_hit is None and raw_hits:
            raw_hit = raw_hits[0]

        # 候选 DB 文章：raw source 命中 / 标题相关 / 目录日期数字命中
        cand_bundles = set()
        if raw_hit:
            cand_bundles.add(raw_hit["stem"])
        for b, row in rows.items():
            nb = norm_title(row["title"])
            if nh and (nh == nb or nh in nb or nb in nh):
                cand_bundles.add(b)
            elif dir_date and (dir_date in b or dir_date in row["title"]):
                cand_bundles.add(b)

        tmp_norm = _match_norm(md.read_text(encoding="utf-8", errors="replace"))
        best_row = None
        best_row_score = -1.0
        for b in cand_bundles:
            row = rows.get(b)
            if not row:
                continue
            nb = norm_title(row["title"])
            rs = 0.0
            bb = bundle_body(b)
            if tmp_norm and bb:
                rs += difflib.SequenceMatcher(None, tmp_norm, bb, autojunk=False).ratio() * 100
            if nh and nb == nh:
                rs += 100
            elif nh and (nh in nb or nb in nh):
                rs += 40
            if raw_hit and raw_hit["stem"] == b:
                rs += 50
            if dir_date and (dir_date in b or dir_date in row["title"]):
                rs += 60
            if rs > best_row_score:
                best_row_score = rs
                best_row = row

        # 相似度太低视为新文章（避免误配）
        if best_row is not None and best_row_score < 60:
            best_row = None

        score = best_row_score if best_row is not None else 0.0
        if raw_hit:
            score += 30
        if heading in raw_titles:
            score += 20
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
        stem = best_row["bundle"] if best_row is not None else (raw_hit["stem"] if raw_hit else None)
        scored.append((score, md, stem, heading, best_row))

    scored.sort(key=lambda x: (-x[0], str(x[1])))
    best = scored[0]
    if len(scored) > 1 and scored[1][0] == best[0]:
        lines = "\n".join(f"  - {s[1].name}（{s[3] or '无标题'}）" for s in scored)
        raise SystemExit(f"[ERROR] 无法确定主 md，请用 --md 指定：\n{lines}")
    if best[0] < 0:
        lines = "\n".join(f"  - {s[1].name}（{s[3] or '无标题'}）" for s in scored)
        raise SystemExit(f"[ERROR] 没有识别出正文 md，请用 --md 指定：\n{lines}")
    log(f"文章目录：{article_dir.relative_to(TMP)}")
    log(f"主 md：{best[1].name} | 标题：{best[3] or '（无 # 标题）'} | 匹配文章：{best[2] or '无（新文章）'}")
    if best[4] and best[4].get("locked"):
        log(f"提示：目标文章在 DB 中 locked=1（{best[4]['title']}）")
    return best[1], best[2]

def update_db(stem: str, title: str, date_str: str, raw_fm: dict) -> bool:
    """更新/插入 DB 记录：
    - 既有文章：只同步标题/日期；tags 为空时用 bundle 里提取的标签补上（保留人工标签、
      slug、英文/日文等既有字段）
    - 新文章：写入 bundle frontmatter 的 title/date/tags/slug/draft，生成 zh_url/zh_html
    返回是否有变更。"""
    built_fm: dict = {}
    idx = POSTS_DIR / stem / "index.md"
    if idx.is_file():
        built_fm = parse_front(idx.read_text(encoding="utf-8", errors="replace"))
    built_tags = json.dumps(list(built_fm.get("tags") or []), ensure_ascii=False)
    built_slug = str(built_fm.get("slug") or "").strip() or None
    built_draft = 1 if built_fm.get("draft") is True else 0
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
            if not (row["tags"] or "").strip() or row["tags"] == "[]":
                if built_tags != "[]":
                    con.execute(
                        "UPDATE articles SET tags=?, updated_at=? WHERE bundle=?",
                        (built_tags, now, stem),
                    )
                    changed = True
                    log(f"DB：补标签 {built_tags}")
            if not changed:
                log("DB：标题/日期/标签无变化，保留原 tags/slug/英文/日文等字段")
        else:
            conflict = con.execute("SELECT bundle FROM articles WHERE title=?", (title,)).fetchone()
            if conflict:
                raise SystemExit(
                    f"[ERROR] 标题冲突：{title!r} 已属于 {conflict['bundle']}，拒绝登记"
                )
            slug = built_slug or str(raw_fm.get("slug") or "").strip() or None
            zh_url = f"/zh/{slug}/" if slug else "/zh/" + quote(stem, safe="") + "/"
            rel_html = f"md.d/posts/{stem}/index.md"
            con.execute(
                "INSERT INTO articles (title,bundle,date,zh_url,zh_html,tags,slug,locked,"
                "draft,offline,en_needs_translate,updated_at) VALUES (?,?,?,?,?,?,?,0,?,0,1,?)",
                (title, stem, date_str or None, zh_url, rel_html, built_tags, slug,
                 built_draft, now),
            )
            changed = True
            log(f"DB：新增文章记录 {title!r}（bundle={stem}，tags={built_tags}）")
        con.commit()
    finally:
        con.close()
    return changed


def reset_translate_flags(stem: str) -> bool:
    """把该文章标记为 en/ja 待翻译（内容已更新，需重译）。
    草稿/下线文章不翻译，返回 False。"""
    con = sqlite3.connect(str(DB_PATH), timeout=30)
    con.row_factory = sqlite3.Row
    try:
        row = con.execute(
            "SELECT title,draft,offline FROM articles WHERE bundle=?", (stem,)
        ).fetchone()
        if row is None:
            return False
        if row["draft"] or row["offline"]:
            log("DB：草稿/下线文章跳过英文/日文翻译")
            return False
        now = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
        con.execute(
            "UPDATE articles SET en_needs_translate=1, ja_needs_translate=1, updated_at=? WHERE bundle=?",
            (now, stem),
        )
        con.commit()
        return True
    finally:
        con.close()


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
    ap.add_argument("--check-lock", action="store_true", help="只做定位 + 锁定检查，输出 JSON 后退出")
    ap.add_argument("--no-translate", action="store_true", help="跳过英文/日文翻译")
    ap.add_argument("--no-desc", action="store_true", help="跳过 meta description 生成")
    ap.add_argument("--no-commit", action="store_true", help="不 git commit")
    ap.add_argument("--no-push", action="store_true", help="commit 后不 push")
    args = ap.parse_args()

    article_dir = find_article_dir(args.target)
    md, stem = pick_main_md(article_dir, args.md)
    title = md_heading(md) or md.stem

    status = db_lock_status(stem, title)
    if args.check_lock:
        print(json.dumps(status, ensure_ascii=False))
        return 4 if status.get("db_busy") else 0
    if status.get("db_busy"):
        raise SystemExit(
            "[ERROR] SQLite 数据库正被其他进程占用（database is locked），"
            "请等待占用进程结束（或先停止批量翻译）后重试"
        )
    if status.get("locked"):
        raise SystemExit(
            f"[ERROR] 文章在 DB 中 locked=1（{status['title']}），已冻结更新。"
            f"如确认要更新，请先解锁：python3.11 scripts/articles_db.py unlock \"{status['title']}\""
        )

    if args.dry_run:
        log(f"[dry-run] 目录={article_dir}")
        log(f"[dry-run] md={md}")
        log(f"[dry-run] 标题={title}")
        log(f"[dry-run] stem={stem or '（新文章，由 collect 生成）'}")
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

    # 4) 同步 DB 标题/日期/标签/slug/URL
    db_changed = update_db(stem, title, date_str, raw_fm)
    # 标题以 DB 为准（build 后的 bundle frontmatter 可能更新了标题）
    built_fm = parse_front((POSTS_DIR / stem / "index.md").read_text(encoding="utf-8", errors="replace"))
    title = str(built_fm.get("title") or title).strip()

    # 5) 翻译：内容已更新 → 重置 en/ja 标记 → 重译英文、日文（写 index.en.md / index.ja.md）
    translated = False
    if not args.no_translate and reset_translate_flags(stem):
        for script, label in (("translate_en.py", "英文"), ("translate_ja.py", "日文")):
            r = subprocess.run(
                [PY, str(SCRIPTS / script), "--titles", title, "--sleep", "0.3"],
                cwd=str(BASE),
            )
            if r.returncode != 0:
                raise SystemExit(
                    f"[ERROR] {label}翻译失败（exit {r.returncode}），未提交。"
                    "修复后重跑本命令（已完成的中文侧步骤可重复执行，幂等）。"
                )
        translated = True

    # 6) meta description（仅补缺失的 zh_desc / en_desc；失败不阻断发布）
    if not args.no_desc:
        r = subprocess.run(
            [PY, str(SCRIPTS / "gen_desc.py"), "--titles", title, "--sleep", "0.2"],
            cwd=str(BASE),
        )
        if r.returncode != 0:
            log("[WARN] gen_desc 未完成（不影响本次发布）")

    # 7) 剥离 frontmatter（git 保持纯正文；CI 部署时按 DB 注入）
    run([PY, str(SCRIPTS / "inject_front.py"), "--strip"])

    # 8) 清理 download 阶段产生的临时图片池
    if ASSETS_DIR.is_dir():
        shutil.rmtree(ASSETS_DIR, ignore_errors=True)

    # 9) 发布（翻译/描述改了 DB → 必须一并提交）
    publish(stem, title, db_changed or translated, args.no_commit, args.no_push)
    return 0


if __name__ == "__main__":
    sys.exit(main())
