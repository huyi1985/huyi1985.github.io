#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
gen_legacy_redirects.py — /zh/ 迁移后，为旧的无前缀中文 URL 生成静态跳转兜底页。

背景：
  中文（默认语言）已从站点根迁到 /zh/ 子目录（defaultContentLanguageInSubdir = true），
  与 /en/ 对称。GitHub Pages 只能托管静态文件、不能配 301/302；Hugo 的 aliases 也只会在
  语言子目录内生成（public/zh/...），无法落到站点根。因此构建后在 public/ 根生成镜像页：
  meta refresh + canonical + JS location.replace 跳到 https://qiwen.dev/zh/<同路径>/。
  注意：Bing 官方要求 URL 永久迁移用 301/302，且 302 只用于 <2 天；静态跳转页只是
  站点没接 Cloudflare Redirect Rules 前的兜底，canonical 指向 /zh/ 目标页避免重复收录。

规则：
  - 遍历 public/zh/**/index.html（跳过 /zh/ 根自身）；
  - 在 public/<相对路径>/index.html 写跳转页；目标已存在则跳过（不覆盖 Hugo 产物）；
  - 同目录下的非 HTML 资源（文章配图等）复制到根镜像目录，让旧的 /<slug>/imgN.ext
    图片地址仍可访问（目标已存在则跳过）；
  - public/zh/index.xml → public/index.xml、public/zh/sitemap.txt → public/sitemap.txt、
    public/favicon.png → public/static/favicon.png 各复制一份，保住旧 RSS 订阅、
    旧 sitemap.txt 抓取与旧 favicon 地址（目标已存在则跳过）。

用法：
  python3.11 scripts/gen_legacy_redirects.py
  python3.11 scripts/gen_legacy_redirects.py --public public --base-url https://qiwen.dev
"""

import argparse
import html
import re
import shutil
import sys
from pathlib import Path
from urllib.parse import quote

BASE = Path(__file__).resolve().parent.parent

TEMPLATE = """<!doctype html>
<html lang="zh">
<head>
<meta charset="utf-8">
<title>{title}</title>
<link rel="canonical" href="{abs_url}">
<meta http-equiv="refresh" content="0; url={rel_url}">
<script>location.replace({js_url});</script>
</head>
<body>
<p>页面已迁移至 <a href="{rel_url}">{abs_url}</a></p>
</body>
</html>
"""


def config_base_url() -> str:
    cfg = BASE / "config.toml"
    try:
        m = re.search(r'^\s*baseURL\s*=\s*["\']([^"\']+)["\']', cfg.read_text(encoding="utf-8"), re.M)
        if m:
            return m.group(1).rstrip("/")
    except OSError:
        pass
    return "https://qiwen.dev"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", default=str(BASE / "public"), help="Hugo 输出目录（默认 public/）")
    ap.add_argument("--base-url", default="", help="站点域名（默认读 config.toml 的 baseURL）")
    args = ap.parse_args()

    pub = Path(args.public).resolve()
    zh = pub / "zh"
    if not zh.is_dir():
        sys.exit(f"[ERROR] 找不到中文输出目录：{zh}（先跑 hugo）")
    base = (args.base_url or config_base_url()).rstrip("/")

    pages = skipped = assets = 0
    for idx in sorted(zh.rglob("index.html")):
        rel_dir = idx.parent.relative_to(zh)
        if rel_dir == Path("."):
            continue  # /zh/ 根由 Hugo 生成；站点根 index.html 也是 Hugo 生成的 → 语言选择页
        dst_dir = pub / rel_dir
        dst_idx = dst_dir / "index.html"
        if dst_idx.exists():
            skipped += 1
            continue
        enc = "/zh" + quote("/" + rel_dir.as_posix().strip("/") + "/", safe="/")
        abs_url = html.escape(base + enc, quote=True)
        js_url = html.escape(enc, quote=False).replace("\\", "\\\\").replace("'", "\\'")
        m_title = re.search(r"<title>(.*?)</title>", idx.read_text(encoding="utf-8", errors="replace"), re.S)
        title = m_title.group(1).strip() if m_title else "Redirecting…"
        dst_dir.mkdir(parents=True, exist_ok=True)
        dst_idx.write_text(
            TEMPLATE.format(title=title, abs_url=abs_url, rel_url=html.escape(enc, quote=True), js_url="'" + js_url + "'"),
            encoding="utf-8",
        )
        pages += 1
        # 同目录非 HTML 资源（配图等）复制到根镜像目录，保住旧资源 URL
        for f in idx.parent.iterdir():
            if not f.is_file() or f.name == "index.html":
                continue
            target = dst_dir / f.name
            if target.exists():
                continue
            shutil.copy2(f, target)
            assets += 1

    # 显式旧路径跳转：about 页统一到 /{lang}/about/ 后，旧的 /about/{lang}/ 仍需可达
    for old_path, new_path in (("about/zh", "zh/about"), ("about/en", "en/about"), ("about/ja", "ja/about")):
        dst_idx = pub / old_path / "index.html"
        if dst_idx.exists():
            continue
        enc = "/" + new_path + "/"
        abs_url = html.escape(base + enc, quote=True)
        js_url = html.escape(enc, quote=False).replace("\\", "\\\\").replace("'", "\\'")
        dst_idx.parent.mkdir(parents=True, exist_ok=True)
        dst_idx.write_text(
            TEMPLATE.format(title="Redirecting…", abs_url=abs_url, rel_url=html.escape(enc, quote=True), js_url="'" + js_url + "'"),
            encoding="utf-8",
        )
        print(f"  redirect /{old_path}/ → {enc}")

    # 旧根级文件兜底：RSS、sitemap.txt、favicon（目标已存在则不动，如根 sitemap.xml 是 sitemapindex）
    for src_name, dst_name in (("index.xml", "index.xml"), ("sitemap.txt", "sitemap.txt"),
                               ("favicon.png", "static/favicon.png")):
        src, dst = zh / src_name, pub / dst_name
        if not src.is_file():
            src = pub / src_name
        if src.is_file() and not dst.exists():
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dst)
            print(f"  copy {src.relative_to(pub)} → {dst.relative_to(pub)}")

    print(f"[legacy-redirects] 生成跳转页 {pages} 个，复制旧资源 {assets} 个，已存在跳过 {skipped} 个")
    return 0


if __name__ == "__main__":
    sys.exit(main())
