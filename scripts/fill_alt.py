#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
fill_alt.py — 为正文里 alt 为空的图片（`![](imgN.ext)`）补写 alt 文本。

做法：把图片（压缩后）连同文章标题 + 图片上下文发给视觉模型，
一次返回中/英两条 alt（{"zh": ..., "en": ...}），写入：
  - md.d/posts/<bundle>/index.md      → zh alt
  - md.d/posts/<bundle>/index.en.md   → en alt（若有）
  - raw_md.d/<bundle>.md              → zh alt（按 build_md_d 的 /assets→imgN 顺序映射，防全量重建丢失）

跳过：_bak、草稿（DB draft=1）、已有 alt 的图片。
断点续传：结果缓存 /tmp/fill_alt_cache.json（按图片内容 sha1 去重）。

用法：
  python3.11 scripts/fill_alt.py --dry-run        # 只统计
  python3.11 scripts/fill_alt.py --workers 5      # 全量补 alt
"""

import argparse
import base64
import hashlib
import io
import json
import os
import re
import sqlite3
import sys
import threading
import time
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

BASE = Path(__file__).resolve().parent.parent
CONFIG_FILE = BASE / "config.d" / "openai.yaml"
POSTS_DIR = BASE / "md.d" / "posts"
RAW_DIR = BASE / "raw_md.d"
DB_PATH = BASE / "data" / "articles.db"
CACHE_FILE = Path("/tmp/fill_alt_cache.json")

EMPTY_ALT = re.compile(r"!\[[ \t]*\]\(([^)\s]+)([^)]*)\)")
POOL_REF = re.compile(r"!\[([^\]]*)\]\(/assets/([^)\s]+)\)")

SYS = (
    "You write concise alt text for images on a computer-history blog. "
    "Given the image and surrounding article context, output ONLY a JSON object: "
    '{"zh": "...", "en": "..."}. '
    "zh = Simplified Chinese, at most 30 Chinese characters; "
    "en = English, at most 15 words. "
    "Describe what the image actually shows (objects, screenshots, visible text if it matters). "
    "No 'image of'/'图片' prefix, no trailing punctuation, single line."
)


def load_cfg() -> dict:
    import yaml
    cfg = yaml.safe_load(CONFIG_FILE.read_text(encoding="utf-8")) or {}
    return {
        "key": (os.environ.get("OPENAI_API_KEY") or cfg.get("api_key") or "").strip(),
        "model": os.environ.get("OPENAI_MODEL") or cfg.get("model") or "gpt-4o-mini",
        "base_url": (cfg.get("base_url") or "https://api.openai.com/v1").rstrip("/"),
    }


def img_data_uri(path: Path) -> str | None:
    """读本地图片 → 压成 ≤1024px JPEG data URI。"""
    try:
        from PIL import Image
        with Image.open(path) as im:
            if im.mode in ("RGBA", "LA", "P"):
                im = im.convert("RGBA")
                bg = Image.new("RGB", im.size, (255, 255, 255))
                bg.paste(im, mask=im.split()[-1])
                im = bg
            else:
                im = im.convert("RGB")
            im.thumbnail((1024, 1024))
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=82)
            data = buf.getvalue()
    except Exception as e:
        print(f"[WARN] 图片读取失败 {path}: {e}", file=sys.stderr)
        return None
    return "data:image/jpeg;base64," + base64.b64encode(data).decode()


def fetch_remote(url: str) -> bytes | None:
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 fill-alt"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read()
    except Exception as e:
        print(f"[WARN] 远程图片下载失败 {url}: {e}", file=sys.stderr)
        return None


def to_data_uri(raw: bytes) -> str | None:
    try:
        from PIL import Image
        with Image.open(io.BytesIO(raw)) as im:
            im = im.convert("RGB")
            im.thumbnail((1024, 1024))
            buf = io.BytesIO()
            im.save(buf, format="JPEG", quality=82)
            return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
    except Exception as e:
        print(f"[WARN] 远程图片解析失败: {e}", file=sys.stderr)
        return None


def ask(cfg: dict, data_uri: str, context: str, retries: int = 3) -> dict | None:
    body = {
        "model": cfg["model"],
        "messages": [
            {"role": "system", "content": SYS},
            {"role": "user", "content": [
                {"type": "text", "text": "Article context:\n" + context},
                {"type": "image_url", "image_url": {"url": data_uri}},
            ]},
        ],
    }
    payload = json.dumps(body).encode()
    req = urllib.request.Request(
        cfg["base_url"] + "/chat/completions", data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {cfg['key']}"},
    )
    for i in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=180) as r:
                data = json.load(r)
            txt = data["choices"][0]["message"]["content"].strip()
            m = re.search(r"\{.*\}", txt, re.S)
            if not m:
                raise RuntimeError(f"无 JSON: {txt[:120]}")
            out = json.loads(m.group(0))
            zh, en = clean_alt(out.get("zh", "")), clean_alt(out.get("en", ""))
            if not zh or not en:
                raise RuntimeError(f"字段缺失: {out}")
            return {"zh": zh, "en": en}
        except Exception as e:
            if i == retries - 1:
                print(f"[WARN] 调用失败: {e}", file=sys.stderr)
            time.sleep(2 * (i + 1))
    return None


def ask_text(cfg: dict, context: str, retries: int = 3) -> dict | None:
    """图片不可用（损坏/下载失败）时，仅凭上下文生成 alt。"""
    body = {
        "model": cfg["model"],
        "messages": [
            {"role": "system", "content": SYS + " The image itself is unavailable; infer from context."},
            {"role": "user", "content": "Article context:\n" + context},
        ],
    }
    payload = json.dumps(body).encode()
    req = urllib.request.Request(
        cfg["base_url"] + "/chat/completions", data=payload,
        headers={"Content-Type": "application/json", "Authorization": f"Bearer {cfg['key']}"},
    )
    for i in range(retries):
        try:
            with urllib.request.urlopen(req, timeout=120) as r:
                data = json.load(r)
            txt = data["choices"][0]["message"]["content"].strip()
            m = re.search(r"\{.*\}", txt, re.S)
            if not m:
                raise RuntimeError(f"无 JSON: {txt[:120]}")
            out = json.loads(m.group(0))
            zh, en = clean_alt(out.get("zh", "")), clean_alt(out.get("en", ""))
            if not zh or not en:
                raise RuntimeError(f"字段缺失: {out}")
            return {"zh": zh, "en": en}
        except Exception as e:
            if i == retries - 1:
                print(f"[WARN] 文本回退失败: {e}", file=sys.stderr)
            time.sleep(2 * (i + 1))
    return None


def clean_alt(s: str) -> str:
    s = re.sub(r"\s+", " ", str(s or "")).strip()
    s = s.replace("[", "").replace("]", "").replace("(", "").replace(")", "")
    s = s.strip("\"'“”‘’ .。")
    return s


def context_for(text: str, start: int, end: int, title: str) -> str:
    before = text[max(0, start - 260):start].strip().replace("\n", " ")
    after = text[end:end + 260].strip().replace("\n", " ")
    return f"Title: {title}\nBefore: {before}\nAfter: {after}"


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--workers", type=int, default=5)
    ap.add_argument("--dry-run", action="store_true")
    ap.add_argument("--limit", type=int, default=0)
    args = ap.parse_args()

    cfg = load_cfg()
    if not cfg["key"]:
        sys.exit("[ERROR] 缺 OpenAI key")

    con = sqlite3.connect(str(DB_PATH))
    con.row_factory = sqlite3.Row
    rows = {r["bundle"]: r for r in con.execute("SELECT * FROM articles")}
    con.close()

    # 收集任务：唯一 (bundle, target)
    tasks: dict[tuple[str, str], dict] = {}
    for d in sorted(POSTS_DIR.iterdir()):
        if not d.is_dir() or d.name == "_bak":
            continue
        r = rows.get(d.name)
        if r is not None and r["draft"]:
            continue
        zh_title = r["title"] if r is not None else d.name
        en_title = (r["en_title"] if r is not None else None) or zh_title
        for f in sorted(d.glob("index*.md")):
            if f.name not in ("index.md", "index.en.md"):
                continue  # 日文侧车 alt 来自翻译正文，本脚本只管 zh/en
            sidecar = f.name != "index.md"
            text = f.read_text(encoding="utf-8")
            title = en_title if sidecar else zh_title
            for m in EMPTY_ALT.finditer(text):
                target = m.group(1)
                key = (d.name, target)
                if key not in tasks:
                    tasks[key] = {
                        "bundle": d, "target": target, "title": title,
                        "context": context_for(text, m.start(), m.end(), title),
                        "has_zh": False, "has_en": False,
                    }
                tasks[key]["has_en" if sidecar else "has_zh"] = True

    task_list = list(tasks.values())
    if args.limit:
        task_list = task_list[: args.limit]
    print(f"待补 alt：{len(task_list)} 张图（唯一 bundle+target）")
    if args.dry_run:
        for t in task_list[:10]:
            print(f"  {t['bundle'].name} / {t['target']}")
        return 0

    cache = {}
    if CACHE_FILE.is_file():
        try:
            cache = json.loads(CACHE_FILE.read_text(encoding="utf-8"))
        except Exception:
            cache = {}
    lock = threading.Lock()

    def work(t: dict) -> tuple[tuple[str, str], dict | None]:
        key = (t["bundle"].name, t["target"])
        target = t["target"]
        data_uri = None
        h = None
        if target.startswith(("http://", "https://")):
            raw = fetch_remote(target)
            if raw is not None:
                data_uri = to_data_uri(raw)
                h = hashlib.sha1(raw).hexdigest()
        else:
            p = t["bundle"] / target
            if p.is_file():
                h = hashlib.sha1(p.read_bytes()).hexdigest()
                data_uri = img_data_uri(p)
            else:
                print(f"[WARN] 本地图不存在: {p}", file=sys.stderr)
        if not data_uri:
            # 图片损坏/缺失 → 仅凭上下文生成（缓存键按上下文）
            h = "ctx:" + hashlib.sha1((t["title"] + "|" + t["context"]).encode()).hexdigest()
            with lock:
                hit = cache.get(h)
            if hit:
                return key, hit
            res = ask_text(cfg, t["context"])
            if res:
                with lock:
                    cache[h] = res
                    CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
            return key, res
        with lock:
            hit = cache.get(h)
        if hit:
            return key, hit
        res = ask(cfg, data_uri, t["context"])
        if res:
            with lock:
                cache[h] = res
                CACHE_FILE.write_text(json.dumps(cache, ensure_ascii=False, indent=1), encoding="utf-8")
        return key, res

    results: dict[tuple[str, str], dict] = {}
    failed = 0
    done = 0
    with ThreadPoolExecutor(max_workers=args.workers) as ex:
        futs = {ex.submit(work, t): t for t in task_list}
        for fut in as_completed(futs):
            key, res = fut.result()
            done += 1
            if res:
                results[key] = res
            else:
                failed += 1
            if done % 10 == 0 or done == len(task_list):
                print(f"  进度 {done}/{len(task_list)}（成功 {len(results)}，失败 {failed}）", flush=True)

    # 应用：md.d 中/英 + raw_md.d 中文
    changed_files = 0
    replaced = 0
    for d in sorted(POSTS_DIR.iterdir()):
        if not d.is_dir() or d.name == "_bak":
            continue
        for f in sorted(d.glob("index*.md")):
            if f.name not in ("index.md", "index.en.md"):
                continue  # 日文侧车 alt 来自翻译正文，本脚本只管 zh/en
            sidecar = f.name != "index.md"
            lang = "en" if sidecar else "zh"
            text = f.read_text(encoding="utf-8")

            def _sub(m: re.Match) -> str:
                nonlocal replaced
                target = m.group(1)
                res = results.get((d.name, target))
                if not res:
                    return m.group(0)
                alt = res[lang]
                if not alt:
                    return m.group(0)
                replaced += 1
                return f"![{alt}]({target}{m.group(2)})"

            new = EMPTY_ALT.sub(_sub, text)
            if new != text:
                f.write_text(new, encoding="utf-8")
                changed_files += 1

    raw_changed = 0
    for raw_md in sorted(RAW_DIR.glob("*.md")):
        stem = raw_md.stem
        # 该 raw 对应的 bundle alt 表：先按 build_md_d 顺序把 /assets/<fname> → imgN.ext
        bundle_alts: dict[str, dict] = {}
        for (bname, target), res in results.items():
            if bname == stem:
                bundle_alts[target] = res
        if not bundle_alts:
            continue
        text = raw_md.read_text(encoding="utf-8")
        # 顺序映射（与 distribute_images 一致：第 N 个唯一 assets 名 → imgN<ext>）
        pool_map: dict[str, str] = {}
        for m in POOL_REF.finditer(text):
            fname = m.group(2)
            if fname not in pool_map:
                ext = Path(fname).suffix or ".webp"
                pool_map[fname] = f"img{len(pool_map) + 1}{ext}"

        def _sub_raw(m: re.Match) -> str:
            target = m.group(1)
            if target.startswith("/assets/"):
                mapped = pool_map.get(target[len("/assets/"):])
                res = bundle_alts.get(mapped) if mapped else None
            else:
                res = bundle_alts.get(target)
            if not res:
                return m.group(0)
            return f"![{res['zh']}]({target}{m.group(2)})"

        new = EMPTY_ALT.sub(_sub_raw, text)
        if new != text:
            raw_md.write_text(new, encoding="utf-8")
            raw_changed += 1

    print(f"完成：成功 {len(results)}/{len(task_list)}，失败 {failed}；"
          f"改写 md.d {changed_files} 个文件 / {replaced} 处，raw_md.d {raw_changed} 个文件")
    return 0 if failed == 0 else 2


if __name__ == "__main__":
    sys.exit(main())
