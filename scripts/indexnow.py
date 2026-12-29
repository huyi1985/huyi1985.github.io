#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
indexnow.py — 向 IndexNow (api.indexnow.org) 推送站点 URL，加速 Bing/Cocoro/Yandex 等收录。

前提：
  1. 密钥文件 static/<key>.txt 已随 hugo 部署到站点根：
     https://qiwen.dev/409242f4d2b24f98a1fab5a9ffb7d8ca.txt 内容为密钥本身。
  2. 只推送"已上线"的 URL —— 必须在 git push 且 Pages 部署完成之后运行，
     否则 IndexNow 验证失败。脚本默认会先校验线上密钥文件，不通即中止。

URL 来源（默认）：data/articles.db 的 zh_url + 已生成的 en_url/ja_url（仅已发布非草稿），
再从线上 sitemap.txt 补充非文章 URL（首页/标签页等），去重后一并提交。

用法：
  python3.11 scripts/indexnow.py               # db + sitemap 全量提交
  python3.11 scripts/indexnow.py --dry-run     # 只统计不提交
  python3.11 scripts/indexnow.py --urls a.txt  # 提交指定 URL 列表（每行一个）
  python3.11 scripts/indexnow.py --no-sitemap  # 只用 db，不拉 sitemap
"""

import argparse
import json
import re
import sqlite3
import sys
import urllib.error
import urllib.request
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
DB_PATH = BASE / "data" / "articles.db"

HOST = "qiwen.dev"
KEY = "409242f4d2b24f98a1fab5a9ffb7d8ca"
KEY_LOCATION = f"https://{HOST}/{KEY}.txt"
SITEMAPS = [
    f"https://{HOST}/zh/sitemap.txt",   # 中文（默认语言，/zh/ 子目录）
    f"https://{HOST}/en/sitemap.txt",   # 英文
    f"https://{HOST}/ja/sitemap.txt",   # 日文
    f"https://{HOST}/zh/comic/sitemap.xml",  # 漫画频道（/zh/、/en/、/ja/）
    f"https://{HOST}/en/comic/sitemap.xml",
    f"https://{HOST}/ja/comic/sitemap.xml",
]  # 纯文本每行一个 URL + 漫画 XML（sitemap.xml 现为 sitemapindex）
ENDPOINT = "https://api.indexnow.org/indexnow"
BATCH = 10000  # IndexNow 单次提交上限
UA = {"User-Agent": "IndexNowSubmit/1.0"}


ORIGIN = f"https://{HOST}"


def db_urls():
    """DB 里 zh_url/en_url/ja_url 仅存路径（/…/），此处拼回绝对 URL。"""
    if not DB_PATH.exists():
        sys.exit(f"找不到数据库：{DB_PATH}（先跑 python3.11 scripts/articles_db.py sync）")
    con = sqlite3.connect(str(DB_PATH))
    rows = con.execute("SELECT zh_url, en_url, ja_url, offline FROM articles WHERE offline=0 AND draft=0").fetchall()
    con.close()
    urls = []
    for zh, en, ja, _off in rows:
        for u in (zh, en, ja):
            if u and u.strip():
                u = u.strip()
                urls.append(u if u.startswith("http") else ORIGIN + u)
    return urls


def sitemap_urls():
    urls = []
    for sm in SITEMAPS:
        req = urllib.request.Request(sm, headers=UA)
        with urllib.request.urlopen(req, timeout=30) as r:
            text = r.read().decode("utf-8", "replace")
        if sm.endswith(".xml"):
            urls += re.findall(r"<loc>\s*(https?://[^<\s]+)\s*</loc>", text)
        else:
            urls += [line.strip() for line in text.splitlines() if line.strip().startswith("http")]
    return urls


def key_live_ok():
    """确认密钥文件已在线上站点根可访问且内容匹配。"""
    req = urllib.request.Request(KEY_LOCATION, headers=UA)
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.status == 200 and r.read().decode("utf-8").strip() == KEY
    except (urllib.error.URLError, OSError):
        return False


def post(urls):
    body = json.dumps({
        "host": HOST,
        "key": KEY,
        "keyLocation": KEY_LOCATION,
        "urlList": urls,
    }).encode("utf-8")
    req = urllib.request.Request(
        ENDPOINT, data=body, method="POST",
        headers={"Content-Type": "application/json; charset=utf-8", **UA})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, ""
    except urllib.error.HTTPError as e:
        return e.code, e.read().decode("utf-8", "replace")[:300]


def collect(args):
    if args.urls:
        return [l.strip() for l in Path(args.urls).read_text().splitlines() if l.strip()]
    urls = db_urls()
    if not args.no_sitemap:
        try:
            sm = set(sitemap_urls())
            # 以线上 sitemap 为准过滤掉 DB 里 slug 已改但库未同步的旧 URL（避免推 404）
            stale = [u for u in urls if u not in sm]
            if stale:
                print(f"[INFO] 跳过 {len(stale)} 条不在线上 sitemap 中的 DB 旧 URL（示例：{stale[0]}）")
            urls = [u for u in urls if u in sm] + sorted(sm)
        except Exception as e:
            print(f"[WARN] 拉取线上 sitemap 失败，仅用 db URL：{e}")
    return list(dict.fromkeys(u for u in urls if u.startswith(f"https://{HOST}/")))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--urls", help="URL 列表文件（每行一个），覆盖默认来源")
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--no-sitemap", action="store_true", help="不拉线上 sitemap 补充")
    ap.add_argument("--force-key", action="store_true", help="跳过线上密钥文件校验")
    args = ap.parse_args()

    final = collect(args)
    if not final:
        sys.exit("没有可提交的 URL")

    print(f"待提交 URL：{len(final)} 条")
    if args.dry_run:
        for u in final[:10]:
            print(" ", u)
        print("…（dry-run，未提交）")
        return

    if not args.force_key and not key_live_ok():
        sys.exit(f"[中止] 密钥文件线上不可达或内容不符：{KEY_LOCATION}\n"
                 "        部署尚未生效，等 GitHub Pages 部署完成后再运行。")

    ok = fail = 0
    for i in range(0, len(final), BATCH):
        batch = final[i:i + BATCH]
        code, err = post(batch)
        if code in (200, 202):
            ok += len(batch)
            print(f"批次 {i // BATCH + 1}：{len(batch)} 条 → HTTP {code} ✅")
        else:
            fail += len(batch)
            print(f"批次 {i // BATCH + 1}：HTTP {code} ❌ {err}")
    print(f"完成：成功 {ok}，失败 {fail}")
    sys.exit(0 if fail == 0 else 1)


if __name__ == "__main__":
    main()
