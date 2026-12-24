#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
articles_db.py — 文章元数据 SQLite 数据库（data/articles.db）

中文标题为主键，记录：bundle 目录、date、zh_url、zh_html、tags、locked；
英文侧：en_title、en_slug、en_url、en_html、en_needs_translate。

locked=1 的语义（由 build_md_d.py / 本脚本 sync 强制执行）：
  - 不重新渲染其 HTML（bundle 内容冻结）
  - zh_url 不变
  - tags 不变

子命令：
  init                    建库建表
  sync                    扫 md.d/posts 同步中文侧（新增插入 / 未锁定更新 / 锁定仅补空字段；
                          offline=1 的 bundle 自动注入 draft）
  lock / unlock <title>   锁定/解锁（URL、标签、渲染冻结）
  offline / online <title> 下线=删 posts/raw 中文件（DB 留档），上线=重跑流水线
  needs-translate         列出 en_needs_translate=1 且未下线的文章 JSON（供翻译脚本消费）
  set-page <title>        翻译完成后写 bundle 内 index.en.md（Hugo i18n，/en/<slug>/）
  skip-en <title>         标记英文已处理但无需翻译（flag=0，不生成 en_url）
  list / show / stats     查看
  history / rollback      版本链查看 / 回滚

URL 约定：zh_url/en_url 仅存路径（/slug/、/en/slug/），域名由模板/indexnow 拼接。

用法：python3.11 scripts/articles_db.py <子命令> ...
"""

import argparse
import json
import re
import sqlite3
import sys
from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import quote

import yaml

BASE = Path(__file__).resolve().parent.parent
MD_DIR = BASE / "md.d"
POSTS_DIR = MD_DIR / "posts"
STATIC_DIR = MD_DIR / "static"
EN_DIR = MD_DIR / "en"  # [已弃用] 旧独立分区路线；现行=en 侧车文件 bundle/index.en.md
DATA_DIR = BASE / "data"
DB_PATH = DATA_DIR / "articles.db"
CONFIG_PATH = BASE / "config.toml"

SCHEMA = """
CREATE TABLE IF NOT EXISTS articles (
    title              TEXT PRIMARY KEY,          -- 中文标题
    bundle             TEXT NOT NULL UNIQUE,       -- md.d/posts 目录名
    date               TEXT,
    zh_url             TEXT NOT NULL,              -- /<slug-or-bundle>/（仅路径，不含域名）
    slug               TEXT,                       -- frontmatter slug（无则 URL 用 percent-encode bundle）
    zh_html            TEXT NOT NULL,              -- md.d/posts/<bundle>/index.md
    tags               TEXT,                       -- JSON 数组
    locked             INTEGER NOT NULL DEFAULT 0, -- 1=冻结 URL/标签/渲染
    offline            INTEGER NOT NULL DEFAULT 0, -- 1=已下线：文件删除，DB 留档
    draft              INTEGER NOT NULL DEFAULT 0, -- 1=草稿：inject 写 draft:true，Hugo 不发布
    en_title           TEXT,
    en_slug            TEXT,
    en_tags            TEXT,                       -- JSON 数组（英文页标签，NULL 时回退中文 tags）
    en_url             TEXT,                       -- /en/<en_slug>/（仅路径，不含域名）
    en_html            TEXT,                       -- md.d/posts/<bundle>/index.en.md
    en_needs_translate INTEGER NOT NULL DEFAULT 1, -- 0=跳过后续全量机翻
    zh_desc            TEXT,                       -- 中文页 meta description（gen_desc.py 生成）
    en_desc            TEXT,                       -- 英文页 meta description
    aliases            TEXT,                       -- 旧地址跳转 JSON 数组（站点根路径；/en/ 前缀=英文页别名，其余=中文页别名）
    updated_at         TEXT
);

-- 历史版本链：触发器在每次 INSERT/UPDATE/DELETE 时快照整行进 articles_history，
-- version 按 title 递增；rollback 可把任意 title 恢复到任意 version 的快照。
CREATE TABLE IF NOT EXISTS articles_history (
    id         INTEGER PRIMARY KEY AUTOINCREMENT,
    title      TEXT NOT NULL,
    version    INTEGER NOT NULL,                  -- 1=初始快照(INSERT 时行内容)，此后每次变更前旧行递增
    event      TEXT NOT NULL,                     -- INSERT/UPDATE/RENAME/DELETE（触发本快照的动作）
    snapshot   TEXT NOT NULL,                     -- 整行 JSON
    changed_at TEXT NOT NULL
);
CREATE INDEX IF NOT EXISTS idx_hist_title ON articles_history(title, version);

-- INSERT 时记 version 1（初始快照）；UPDATE/DELETE 记变更前旧行（回滚目标）。
CREATE TRIGGER IF NOT EXISTS trg_articles_ins AFTER INSERT ON articles BEGIN
    INSERT INTO articles_history(title, version, event, snapshot, changed_at)
    VALUES (NEW.title, 1, 'INSERT',
            json_object('title',NEW.title,'bundle',NEW.bundle,'date',NEW.date,'zh_url',NEW.zh_url,
                        'zh_html',NEW.zh_html,'tags',NEW.tags,'slug',NEW.slug,'locked',NEW.locked,'offline',NEW.offline,'draft',NEW.draft,'en_title',NEW.en_title,
                        'en_slug',NEW.en_slug,'en_tags',NEW.en_tags,'en_url',NEW.en_url,'en_html',NEW.en_html,
                        'en_needs_translate',NEW.en_needs_translate,'zh_desc',NEW.zh_desc,'en_desc',NEW.en_desc,'aliases',NEW.aliases,'updated_at',NEW.updated_at),
            strftime('%Y-%m-%dT%H:%M:%SZ','now'));
END;

-- UPDATE 记变更前旧行，挂在 OLD.title 名下（改名时版本链归旧标题）。
CREATE TRIGGER IF NOT EXISTS trg_articles_upd AFTER UPDATE ON articles BEGIN
    INSERT INTO articles_history(title, version, event, snapshot, changed_at)
    VALUES (OLD.title,
            (SELECT COALESCE(MAX(version),0)+1 FROM articles_history WHERE title=OLD.title),
            'UPDATE',
            json_object('title',OLD.title,'bundle',OLD.bundle,'date',OLD.date,'zh_url',OLD.zh_url,
                        'zh_html',OLD.zh_html,'tags',OLD.tags,'slug',OLD.slug,'locked',OLD.locked,'offline',OLD.offline,'draft',OLD.draft,'en_title',OLD.en_title,
                        'en_slug',OLD.en_slug,'en_tags',OLD.en_tags,'en_url',OLD.en_url,'en_html',OLD.en_html,
                        'en_needs_translate',OLD.en_needs_translate,'zh_desc',OLD.zh_desc,'en_desc',OLD.en_desc,'aliases',OLD.aliases,'updated_at',OLD.updated_at),
            strftime('%Y-%m-%dT%H:%M:%SZ','now'));
END;

CREATE TRIGGER IF NOT EXISTS trg_articles_del AFTER DELETE ON articles BEGIN
    INSERT INTO articles_history(title, version, event, snapshot, changed_at)
    VALUES (OLD.title,
            (SELECT COALESCE(MAX(version),0)+1 FROM articles_history WHERE title=OLD.title),
            'DELETE',
            json_object('title',OLD.title,'bundle',OLD.bundle,'date',OLD.date,'zh_url',OLD.zh_url,
                        'zh_html',OLD.zh_html,'tags',OLD.tags,'slug',OLD.slug,'locked',OLD.locked,'offline',OLD.offline,
                        'draft',OLD.draft,'en_title',OLD.en_title,
                        'en_slug',OLD.en_slug,'en_tags',OLD.en_tags,'en_url',OLD.en_url,'en_html',OLD.en_html,
                        'en_needs_translate',OLD.en_needs_translate,'zh_desc',OLD.zh_desc,'en_desc',OLD.en_desc,'aliases',OLD.aliases,'updated_at',OLD.updated_at),
            strftime('%Y-%m-%dT%H:%M:%SZ','now'));
END;
"""


def base_url() -> str:
    try:
        m = re.search(r'baseURL\s*=\s*"([^"]+)"', CONFIG_PATH.read_text(encoding="utf-8"))
        if m:
            return m.group(1)
    except OSError:
        pass
    return "https://qiwen.dev/"


def connect() -> sqlite3.Connection:
    DATA_DIR.mkdir(exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    conn.executescript(SCHEMA)
    migrate(conn)
    return conn


def migrate(conn: sqlite3.Connection) -> None:
    """旧库迁移：加 offline 列；URL 去掉域名只留路径；清历史遗留的 url_en 侧旧值格式。"""
    cols = {r["name"] for r in conn.execute("PRAGMA table_info(articles)")}
    if "offline" not in cols:
        conn.execute("ALTER TABLE articles ADD COLUMN offline INTEGER NOT NULL DEFAULT 0")
        conn.commit()
    if "draft" not in cols:
        conn.execute("ALTER TABLE articles ADD COLUMN draft INTEGER NOT NULL DEFAULT 0")
        conn.commit()
    if "slug" not in cols:
        conn.execute("ALTER TABLE articles ADD COLUMN slug TEXT")
        # 从现有 bundle frontmatter 回填 slug
        for r in conn.execute("SELECT bundle FROM articles"):
            idx = POSTS_DIR / r["bundle"] / "index.md"
            if idx.is_file():
                fm = parse_fm(idx.read_text(encoding="utf-8", errors="replace"))
                sl = str(fm.get("slug") or "").strip()
                if sl:
                    conn.execute("UPDATE articles SET slug=? WHERE bundle=?", (sl, r["bundle"]))
        conn.commit()
    if "zh_desc" not in cols:
        conn.execute("ALTER TABLE articles ADD COLUMN zh_desc TEXT")
        conn.execute("ALTER TABLE articles ADD COLUMN en_desc TEXT")
        conn.commit()
    if "en_tags" not in cols:
        conn.execute("ALTER TABLE articles ADD COLUMN en_tags TEXT")
        conn.execute("UPDATE articles SET en_tags=tags WHERE en_title IS NOT NULL AND en_tags IS NULL")
        conn.commit()
    # 旧触发器快照缺列（offline/draft/en_tags）→ 重建（IF NOT EXISTS 不更新已存在的触发器）
    trig_sql = "".join(r["sql"] or "" for r in conn.execute(
        "SELECT sql FROM sqlite_master WHERE type='trigger' AND name LIKE 'trg_articles_%'"))
    need_rebuild = ("'draft',NEW.draft" not in trig_sql or trig_sql.count("'draft',OLD.draft") < 2
                    or "'offline',OLD.offline" not in trig_sql or "'slug',NEW.slug" not in trig_sql or "'en_tags',NEW.en_tags" not in trig_sql or "'zh_desc',NEW.zh_desc" not in trig_sql or "'aliases',NEW.aliases" not in trig_sql)
    if need_rebuild:
        for name in ("trg_articles_ins", "trg_articles_upd", "trg_articles_del"):
            conn.execute(f"DROP TRIGGER IF EXISTS {name}")
        for stmt in re.findall(r'CREATE TRIGGER[^"]+?END;', SCHEMA):
            conn.execute(stmt)
        conn.commit()
        print("[migrate] 历史触发器已重建（快照含 offline/draft）")
    root = base_url().rstrip("/")
    if root:
        migrated = 0
        for col in ("zh_url", "en_url"):
            rows = conn.execute(f"SELECT title, {col} FROM articles WHERE {col} LIKE ?", (root + "/%",)).fetchall()
            for r in rows:
                conn.execute(f"UPDATE articles SET {col}=? WHERE title=?",
                             ("/" + r[col].removeprefix(root + "/"), r["title"]))
                migrated += 1
        if migrated:
            conn.commit()
            print(f"[migrate] {migrated} 条 URL 已去域名（保留路径）")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_fm(text: str) -> dict:
    m = re.match(r"\A---\n(.*?)\n---\n", text, re.S)
    if not m:
        return {}
    try:
        fm = yaml.safe_load(m.group(1))
        return fm if isinstance(fm, dict) else {}
    except yaml.YAMLError:
        return {}


def zh_url_for(fm: dict, bundle: str) -> str:
    """中文页 URL（仅路径，如 /zh/slug/；默认语言在 /zh/ 子目录，与 /en/ 对称）。"""
    slug = str(fm.get("slug") or "").strip()
    if slug:
        return "/zh/" + slug.strip("/") + "/"
    return "/zh/" + quote(bundle, safe="") + "/"


def iter_published():
    """产出 (bundle_dir, index_text, fm)。跳过无 index.md 的目录。"""
    for d in sorted(POSTS_DIR.iterdir()):
        idx = d / "index.md"
        if not d.is_dir() or not idx.is_file():
            continue
        text = idx.read_text(encoding="utf-8", errors="replace")
        yield d.name, text, parse_fm(text)


def cmd_init(conn, args):
    print(f"已建库：{DB_PATH}（表 articles 就绪）")
    return 0


def cmd_sync(conn, args):
    cur = conn.cursor()
    existing = {r["bundle"]: r for r in cur.execute("SELECT * FROM articles")}
    title_owner = {r["title"]: r["bundle"] for r in existing.values()}
    inserted = updated = frozen = skipped_draft = conflicts = 0
    for bundle, text, fm in iter_published():
        if bundle in existing and not fm:
            # 自 5b5447d：git 存无 frontmatter 正文，元数据只活在 DB → 在库 bundle 无事可做
            continue
        title = str(fm.get("title") or "").strip()
        if not title:
            print(f"  [SKIP] {bundle}：无 title")
            continue
        if fm.get("draft") is True:
            # 草稿（含下线前的重复旧版/素材）：登记/保持 draft=1，URL/tags 照常同步
            row_d = existing.get(bundle)
            slug_d = str(fm.get("slug") or "").strip() or None
            if row_d is None:
                if title_owner.get(title) and title_owner[title] != bundle:
                    print(f"  [SKIP-DRAFT] {bundle}：标题与在库文章重复（{title!r}），不登记，bundle 保留自带 frontmatter")
                    skipped_draft += 1
                    continue
                cur.execute(
                    "INSERT INTO articles (title,bundle,date,zh_url,zh_html,tags,slug,locked,draft,offline,en_needs_translate,updated_at)"
                    " VALUES (?,?,?,?,?,?,?,0,1,0,1,?)",
                    (title, bundle, date, url, rel_html, tags_json, slug_d, now_iso()),
                )
                title_owner[title] = bundle
                inserted += 1
            elif not row_d["draft"]:
                cur.execute("UPDATE articles SET draft=1, updated_at=? WHERE bundle=?", (now_iso(), bundle))
                updated += 1
            skipped_draft += 1
            continue
        tags = fm.get("tags") or []
        tags_json = json.dumps(list(tags), ensure_ascii=False)
        date = str(fm.get("date") or "")[:10] or None
        url = zh_url_for(fm, bundle)
        rel_html = f"md.d/posts/{bundle}/index.md"
        row = existing.get(bundle)
        if row is None:
            other = title_owner.get(title)
            if other:
                print(f"  [CONFLICT] 标题重复：{title!r} 已属于 {other}，跳过 {bundle}（请下线其一或改名）")
                conflicts += 1
                continue
            cur.execute(
                "INSERT INTO articles (title,bundle,date,zh_url,zh_html,tags,slug,locked,en_needs_translate,updated_at)"
                " VALUES (?,?,?,?,?,?,?,0,1,?)",
                (title, bundle, date, url, rel_html, tags_json, str(fm.get("slug") or "").strip() or None, now_iso()),
            )
            title_owner[title] = bundle
            inserted += 1
        elif row["locked"]:
            # 锁定：url/tags/渲染冻结；只补未设置的 date
            if row["date"] is None and date:
                cur.execute("UPDATE articles SET date=?, updated_at=? WHERE bundle=?", (date, now_iso(), bundle))
            frozen += 1
        else:
            slug_now = str(fm.get("slug") or "").strip() or None
            unchanged = (row["title"] == title and row["date"] == date and row["zh_url"] == url
                         and row["zh_html"] == rel_html and row["tags"] == tags_json
                         and (row["slug"] if "slug" in row.keys() else None) == slug_now)
            if not unchanged:
                cur.execute(
                    "UPDATE articles SET title=?, date=?, zh_url=?, zh_html=?, tags=?, slug=?, updated_at=? WHERE bundle=?",
                    (title, date, url, rel_html, tags_json, slug_now, now_iso(), bundle),
                )
                updated += 1
            title_owner[title] = bundle
    # 库里 bundle 已消失（被删 bundle）或已转 draft（下线）→ 删除记录
    offline_titles = {r["title"] for r in cur.execute("SELECT title FROM articles WHERE offline=1")}
    # offline 记录的 bundle 文件本就该不存在（下线已删）→ 不算孤儿
    gone = [b for b in existing if not (POSTS_DIR / b).is_dir()
            and existing[b]["title"] not in offline_titles]
    offlined = []
    for b in list(existing):
        idx = POSTS_DIR / b / "index.md"
        if idx.is_file() and parse_fm(idx.read_text(encoding="utf-8", errors="replace")).get("draft") is True \
                and existing[b]["title"] not in offline_titles:
            offlined.append(b)
        elif existing[b]["title"] in offline_titles and (POSTS_DIR / b).is_dir():
            # DB 说下线但 bundle 又出现了（误拷回/collect 复活）→ 删文件
            print(f"  [OFFLINE  ] {b}：{_purge_article_files(b)}")
    for b in gone + offlined:
        cur.execute("DELETE FROM articles WHERE bundle=?", (b,))
    conn.commit()
    print(f"sync 完成：新增 {inserted}，更新 {updated}，锁定跳过 {frozen}，"
          f"draft 跳过 {skipped_draft}，删除下线/孤儿 {len(gone) + len(offlined)}，标题冲突 {conflicts}")
    return 0


def _titles_arg(conn, titles):
    rows = []
    for t in titles:
        r = conn.execute("SELECT * FROM articles WHERE title=?", (t,)).fetchone()
        if r is None:
            print(f"[WARN] 库中无此文：{t!r}", file=sys.stderr)
        rows.append(r)
    return rows


def cmd_set_desc(conn, args):
    r = conn.execute("SELECT title FROM articles WHERE title=?", (args.title,)).fetchone()
    if r is None:
        print(f"[ERROR] 库中无此文：{args.title!r}", file=sys.stderr)
        return 1
    col = "en_desc" if args.lang == "en" else "zh_desc"
    conn.execute(f"UPDATE articles SET {col}=?, updated_at=? WHERE title=?",
                 (args.text.strip(), now_iso(), args.title))
    conn.commit()
    print(f"  {col} 已保存：{args.title}")
    return 0


def cmd_lock(conn, args):
    rows = _titles_arg(conn, args.titles)
    n = 0
    for r in rows:
        if r:
            conn.execute("UPDATE articles SET locked=1, updated_at=? WHERE title=?", (now_iso(), r["title"]))
            n += 1
            print(f"  已锁定：{r['title']}")
    conn.commit()
    print(f"锁定 {n} 篇")
    return 0 if n else 1


def cmd_unlock(conn, args):
    rows = _titles_arg(conn, args.titles)
    n = 0
    for r in rows:
        if r:
            conn.execute("UPDATE articles SET locked=0, updated_at=? WHERE title=?", (now_iso(), r["title"]))
            n += 1
            print(f"  已解锁：{r['title']}")
    conn.commit()
    return 0 if n else 1


def cmd_needs_translate(conn, args):
    rows = conn.execute(
        "SELECT * FROM articles WHERE en_needs_translate=1 AND offline=0 AND draft=0 ORDER BY date DESC"
    ).fetchall()
    out = []
    for r in rows:
        bundle_dir = POSTS_DIR / r["bundle"]
        idx = bundle_dir / "index.md"
        body = ""
        if idx.is_file():
            t = idx.read_text(encoding="utf-8", errors="replace")
            m = re.match(r"\A---\n.*?\n---\n", t, re.S)
            body = t[m.end():] if m else t
        out.append({
            "title": r["title"], "bundle": r["bundle"],
            "zh_url": r["zh_url"], "date": r["date"],
            "tags": json.loads(r["tags"] or "[]"),
            "body_md": body,
        })
    dest = Path(args.out) if args.out else None
    payload = json.dumps(out, ensure_ascii=False, indent=1)
    if dest:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(payload, encoding="utf-8")
        print(f"待翻译 {len(out)} 篇 → {dest}")
    else:
        print(payload)
    return 0


def cmd_set_page(conn, args):
    """翻译完成后：把英文正文写成 bundle 内 index.en.md（Hugo i18n 同名配对），
    自动发布到 /en/<zh-slug>/（slug 与中文页一致），并与中文页互认 Translations。
    图片相对引用（imgN.ext）与中文页同 bundle，天然有效，无需改写。"""
    r = conn.execute("SELECT * FROM articles WHERE title=?", (args.title,)).fetchone()
    if r is None:
        print(f"[ERROR] 库中无此文：{args.title!r}", file=sys.stderr)
        return 1
    bundle_dir = POSTS_DIR / r["bundle"]
    if not bundle_dir.is_dir():
        print(f"[ERROR] bundle 不存在：{bundle_dir}", file=sys.stderr)
        return 1
    body = Path(args.body_file).read_text(encoding="utf-8")
    # en 页 slug = 中文页 slug（URL 即 /en/<slug>/）；元数据只活在 DB，侧车写纯正文
    slug = (r["slug"] or "").strip() or args.slug.strip().strip("/")
    if args.en_tags:
        try:
            et = json.loads(args.en_tags)
            assert isinstance(et, list) and all(isinstance(x, str) for x in et)
        except (ValueError, AssertionError):
            print("[ERROR] --en-tags 需为 JSON 字符串数组，如 '[\"SQLite\",\"Database\"]'", file=sys.stderr)
            return 1
        en_tags = json.dumps(et, ensure_ascii=False)
    else:
        en_tags = r["en_tags"] or r["tags"]  # 缺省沿用现有英文标签/中文标签
    page = bundle_dir / "index.en.md"
    page.write_text(body.lstrip("\n"), encoding="utf-8")
    en_url = "/en/" + slug + "/"
    conn.execute(
        "UPDATE articles SET en_title=?, en_slug=?, en_tags=?, en_url=?, en_html=?, en_needs_translate=0, updated_at=?"
        " WHERE title=?",
        (args.en_title, slug, en_tags, en_url, f"md.d/posts/{r['bundle']}/index.en.md", now_iso(), args.title),
    )
    conn.commit()
    print(f"  EN 页面就绪：{page} → {en_url}")
    return 0


def _set_offline(conn, titles, val, verb):
    n = 0
    for t in titles:
        r = conn.execute("SELECT title FROM articles WHERE title=?", (t,)).fetchone()
        if r is None:
            print(f"[WARN] 库中无此文：{t!r}", file=sys.stderr)
            continue
        conn.execute("UPDATE articles SET offline=?, updated_at=? WHERE title=?", (val, now_iso(), r["title"]))
        n += 1
        print(f"  已{verb}：{r['title']}")
    conn.commit()
    print(f"{verb} {n} 篇")
    return 0 if n else 1


def _purge_article_files(bundle: str, dry: bool = False) -> str:
    """删 bundle 目录 + raw_md.d 同名 md。返回描述。"""
    import shutil
    d = POSTS_DIR / bundle
    raw = BASE / "raw_md.d" / f"{bundle}.md"
    parts = []
    if d.is_dir():
        if not dry:
            shutil.rmtree(d)
        parts.append(f"删 {d.relative_to(BASE)}")
    if raw.is_file():
        if not dry:
            raw.unlink()
        parts.append(f"删 {raw.relative_to(BASE)}")
    return "；".join(parts) or "（文件本就不存在）"


def cmd_offline(conn, args):
    """下线：从 md.d/posts 和 raw_md.d 删除文件（站点 404、流水线不再产出），
    DB 保留记录（offline=1，内容可从 git 历史找回）。"""
    rc = _set_offline(conn, args.titles, 1, "下线")
    for t in args.titles:
        r = conn.execute("SELECT bundle FROM articles WHERE title=? AND offline=1", (t,)).fetchone()
        if r:
            print(f"  {_purge_article_files(r['bundle'])}")
    return rc


def cmd_online(conn, args):
    """恢复上线：清 offline 标记。文件需重新走 collect/download/build（tmp 里放源文件）。"""
    rc = _set_offline(conn, args.titles, 0, "上线")
    for t in args.titles:
        print(f"  提示：{t} 需重跑 collect→download→build --limit N 生成 bundle")
    return rc


def cmd_skip_en(conn, args):
    r = conn.execute("SELECT * FROM articles WHERE title=?", (args.title,)).fetchone()
    if r is None:
        print(f"[ERROR] 库中无此文：{args.title!r}", file=sys.stderr)
        return 1
    conn.execute("UPDATE articles SET en_needs_translate=0, updated_at=? WHERE title=?", (now_iso(), args.title))
    conn.commit()
    print(f"  已标记跳过翻译：{args.title}")
    return 0


def cmd_list(conn, args):
    if args.all:
        rows = conn.execute("SELECT * FROM articles ORDER BY date DESC").fetchall()
        print(json.dumps([dict(r) for r in rows], ensure_ascii=False, indent=1))
        return 0
    n = conn.execute("SELECT COUNT(*) c FROM articles").fetchone()["c"]
    locked = conn.execute("SELECT COUNT(*) c FROM articles WHERE locked=1").fetchone()["c"]
    need = conn.execute("SELECT COUNT(*) c FROM articles WHERE en_needs_translate=1").fetchone()["c"]
    off = conn.execute("SELECT COUNT(*) c FROM articles WHERE offline=1").fetchone()["c"]
    print(f"文章 {n} 篇（锁定 {locked}，下线 {off}，待翻译 {need}）→ {DB_PATH}")
    return 0


def cmd_show(conn, args):
    r = conn.execute("SELECT * FROM articles WHERE title=?", (args.title,)).fetchone()
    if r is None:
        print(f"[ERROR] 无此文：{args.title!r}", file=sys.stderr)
        return 1
    print(json.dumps(dict(r), ensure_ascii=False, indent=1))
    return 0


def cmd_history(conn, args):
    rows = conn.execute(
        "SELECT version, event, changed_at, snapshot FROM articles_history WHERE title=? ORDER BY version",
        (args.title,),
    ).fetchall()
    if not rows:
        print(f"[ERROR] 无历史记录：{args.title!r}", file=sys.stderr)
        return 1
    out = []
    for r in rows:
        s = json.loads(r["snapshot"])
        out.append({"version": r["version"], "event": r["event"], "changed_at": r["changed_at"],
                    "zh_url": s.get("zh_url"), "tags": json.loads(s.get("tags") or "[]"),
                    "en_needs_translate": s.get("en_needs_translate")})
    print(json.dumps(out, ensure_ascii=False, indent=1))
    return 0


def cmd_rollback(conn, args):
    """把 title 恢复到指定 version 的快照（默认=最近变更前状态，即 MAX(version)）。"""
    if args.version is None:
        r = conn.execute("SELECT MAX(version) v FROM articles_history WHERE title=?", (args.title,)).fetchone()
        ver = r["v"]
    else:
        ver = args.version
    if ver is None:
        print(f"[ERROR] 无历史记录：{args.title!r}", file=sys.stderr)
        return 1
    h = conn.execute("SELECT snapshot FROM articles_history WHERE title=? AND version=?",
                     (args.title, ver)).fetchone()
    if h is None:
        print(f"[ERROR] {args.title!r} 无 version {ver}", file=sys.stderr)
        return 1
    s = json.loads(h["snapshot"])
    # 快照里的 title 可能与查询参数不同（改名发生在其后）；主键用快照值
    target = s["title"]
    cols = ["bundle", "date", "zh_url", "zh_html", "tags", "slug", "locked", "offline", "draft", "en_title",
            "en_slug", "en_tags", "en_url", "en_html", "en_needs_translate", "zh_desc", "en_desc",
               "aliases"]
    # 迁移前旧快照可能缺列（offline 等）→ 给 NOT NULL 列兜底默认值
    defaults = {"locked": 0, "offline": 0, "draft": 0, "en_needs_translate": 1}
    vals = [s.get(c) if s.get(c) is not None else defaults.get(c) for c in cols]
    exists = conn.execute("SELECT 1 FROM articles WHERE title=?", (target,)).fetchone()
    if exists:
        conn.execute(f"UPDATE articles SET {','.join(c+'=?' for c in cols)}, updated_at=? WHERE title=?",
                     vals + [now_iso(), target])
    else:
        # 被 DELETE 掉后复活；bundle 若已被别的记录占用则让位报错
        clash = conn.execute("SELECT title FROM articles WHERE bundle=?", (s["bundle"],)).fetchone()
        if clash:
            print(f"[ERROR] bundle {s['bundle']!r} 已被 {clash[0]!r} 占用，无法复活 {target!r}", file=sys.stderr)
            return 1
        conn.execute("INSERT INTO articles (title," + ",".join(cols) + ",updated_at) VALUES (?,?,?," +
                     "?," * (len(cols) - 1) + "?)", [target] + vals + [now_iso()])
    conn.commit()
    print(f"已回滚：{target!r} → version {ver}")
    return 0


def cmd_stats(conn, args):
    total = conn.execute("SELECT COUNT(*) c FROM articles").fetchone()["c"]
    locked = conn.execute("SELECT COUNT(*) c FROM articles WHERE locked=1").fetchone()["c"]
    translated = conn.execute("SELECT COUNT(*) c FROM articles WHERE en_url IS NOT NULL").fetchone()["c"]
    need = conn.execute("SELECT COUNT(*) c FROM articles WHERE en_needs_translate=1 AND offline=0 AND draft=0").fetchone()["c"]
    off = conn.execute("SELECT COUNT(*) c FROM articles WHERE offline=1").fetchone()["c"]
    print(json.dumps({"total": total, "locked": locked, "offline": off, "translated": translated,
                      "needs_translate": need}, ensure_ascii=False))
    return 0


def main() -> int:
    global DB_PATH
    ap = argparse.ArgumentParser(description="文章元数据数据库")
    ap.add_argument("--db", default=str(DB_PATH), help="数据库路径（默认 data/articles.db）")
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("init")
    sub.add_parser("sync")
    p = sub.add_parser("set-desc"); p.add_argument("title"); p.add_argument("--lang", choices=["zh","en"], default="zh"); p.add_argument("--text", required=True)
    p = sub.add_parser("lock"); p.add_argument("titles", nargs="+")
    p = sub.add_parser("unlock"); p.add_argument("titles", nargs="+")
    p = sub.add_parser("needs-translate"); p.add_argument("--out")
    p = sub.add_parser("set-page"); p.add_argument("title"); p.add_argument("--slug", required=True); p.add_argument("--en-title", dest="en_title", required=True); p.add_argument("--body-file", dest="body_file", required=True); p.add_argument("--date"); p.add_argument("--en-tags", dest="en_tags", help='英文标签 JSON 数组，如 ["SQLite","Database"]')
    p = sub.add_parser("offline"); p.add_argument("titles", nargs="+")
    p = sub.add_parser("online"); p.add_argument("titles", nargs="+")
    p = sub.add_parser("skip-en"); p.add_argument("title")
    p = sub.add_parser("list"); p.add_argument("--all", action="store_true")
    p = sub.add_parser("show"); p.add_argument("title")
    p = sub.add_parser("history"); p.add_argument("title")
    p = sub.add_parser("rollback"); p.add_argument("title"); p.add_argument("--version", type=int)
    sub.add_parser("stats")
    args = ap.parse_args()
    DB_PATH = Path(args.db)
    conn = connect()
    try:
        fn = globals()[f"cmd_{args.cmd.replace('-', '_')}"]
        return fn(conn, args)
    finally:
        conn.close()


if __name__ == "__main__":
    sys.exit(main())
