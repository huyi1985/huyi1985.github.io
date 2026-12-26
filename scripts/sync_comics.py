#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
sync_comics.py — 把 _comic.d/output/_done 里的漫画同步进本站（只读源目录）。

产出（都可提交进 git，CI 不需要访问 _comic.d）：
  static/comics/<lang>/<slug>/cover.webp        封面（详情页顶部，1024 宽；<lang> 为 zh/en/ja）
  static/comics/<lang>/<slug>/cover-thumb.webp  封面缩略图（列表页/首页，480 宽）
  static/comics/<lang>/<slug>/cover-card.jpg    1200x630 社交卡片图（X/Twitter/微信）
  static/comics/<lang>/<slug>/p<N>.webp         第 N 格正文
  md.d/comic/<slug>/index.md                    中文页（front matter + 图片清单）
  md.d/comic/<slug>/index.en.md                 英文页（仅当该篇英文成图齐全）
  md.d/comic/<slug>/index.ja.md                 日文页（仅当该篇日文成图齐全）

规则（详见 claudedocs/comic-channel-requirements.md）：
  - slug = 源目录名去掉 YYYYMMDD_ 前缀（如 altair_magazine），不用 meta.slug。
  - meta.title 为空 → 回退分镜 title.zh；仍为空则报错跳过该篇。
  - meta.timestamp 为空 → 回退目录日期（YYYYMMDD → YYYY-MM-DD）。
  - 英文/日文标题取分镜 title.en / title.jp；对应语言成图缺格/缺封面 → 该篇不进对应语言频道。
  - 只处理 <lang>/fin_p<数字>.png，忽略其它文件；源删除漫画时只提示不删站点文件（本期策略）。
  - 关联文字文章：data/comic_related.yaml 手工覆盖 > 自动匹配（idf 加权，拿不准不关联）。
  - 幂等：图片与 md 内容未变则不写；--dry-run 只预览。

用法：
  python3.11 scripts/sync_comics.py            # 同步
  python3.11 scripts/sync_comics.py --dry-run  # 预览
"""

import argparse
import io
import json
import math
import re
import sqlite3
from pathlib import Path

import yaml
from PIL import Image

BASE = Path(__file__).resolve().parent.parent


def _default_comic_repo() -> Path:
    """兼容 _comic.d 从 ~/Projects 迁到 OneDrive Projects 后的路径。"""
    for cand in (Path("/Users/huyi/Projects/_comic.d"), BASE.parent / "_comic.d"):
        if (cand / "output").is_dir():
            return cand
    return Path("/Users/huyi/Projects/_comic.d")


COMIC_REPO = _default_comic_repo()
SRC_DEFAULT = COMIC_REPO / "output" / "_done"
STORYBOARD_DIRS = [
    COMIC_REPO / "storyboards",
    COMIC_REPO / "storyboards" / "_done",
]
DB_PATH = BASE / "data" / "articles.db"
RELATED_OVERRIDE = BASE / "data" / "comic_related.yaml"
CONTENT_DIR = BASE / "md.d" / "comic"
STATIC_DIR = BASE / "static" / "comics"
POSTS_DIR = BASE / "md.d" / "posts"

WEBP_QUALITY = 80
THUMB_WIDTH = 480

# 自动关联阈值：总分 >= MATCH_MIN，且第一名 >= MATCH_MARGIN * 第二名
MATCH_MIN = 12.0
MATCH_MARGIN = 1.6

STOP_TOKENS = {
    "the", "and", "for", "was", "how", "its", "with", "from", "that", "this", "into",
    "but", "his", "her", "she", "they", "their", "have", "has", "not", "you", "your",
    "are", "were", "been", "will", "would", "could", "about", "after", "before", "than",
    "then", "when", "what", "which", "who", "why", "did", "does", "one", "two", "all",
    "can", "out", "new", "first", "more", "born", "project", "program", "computer",
    "also", "only", "just", "very", "much", "many", "some", "any", "other", "these",
    "those", "there", "here", "where", "while", "because", "being", "each", "both",
    "such", "own", "same", "too", "most", "over", "under", "again", "further", "once",
    "had", "him", "them", "our", "ours",
}
CJK_STOP = set("的了是在和与就也都把被有不我你他她它们这那一个些吗呢啊么之而或及等")


# ── YAML 标量引号（与 inject_front.py 同规则，避免 YAML 1.1 误解析）──────────────

_AMBIG = {"y", "yes", "n", "no", "t", "true", "f", "false", "on", "off", "null", "~", "empty", ""}
_PLAIN_UNSAFE_FIRST = set("-?:,[]{}#&*!|>'\"%@`")
_NUM_RE = re.compile(r"\A[-+]?(\.[0-9]+|[0-9]+(\.[0-9]*)?)([eE][-+]?[0-9]+)?\Z")
_DATE_RE = re.compile(r"\A[0-9]{4}-[0-9]{1,2}-[0-9]{1,2}([ T].*)?\Z")


def yq(s) -> str:
    s = "" if s is None else str(s)
    if s == "" or s.strip() != s or s[0] in _PLAIN_UNSAFE_FIRST or ": " in s or " #" in s \
            or s.endswith(":") or "\n" in s or s.lower() in _AMBIG or _NUM_RE.match(s) \
            or _DATE_RE.match(s) or "'" in s:
        return "'" + s.replace("'", "''") + "'"
    return s


def norm_title(s) -> str:
    if not s:
        return ""
    s = str(s).replace("\u2009", " ").replace("\u00a0", " ")
    return re.sub(r"\s+", " ", s).strip()


def has_cjk(s) -> bool:
    return bool(re.search(r"[\u4e00-\u9fff]", s or ""))


# ── 源数据读取 ────────────────────────────────────────────────────────────────

def load_storyboard(dirname: str, slug: str):
    """按 目录名 / slug 找分镜 JSON；找不到返回 None。"""
    cands = [d / f"{dirname}.json" for d in STORYBOARD_DIRS] + [d / f"{slug}.json" for d in STORYBOARD_DIRS]
    for c in cands:
        if c.is_file():
            return json.loads(c.read_text(encoding="utf-8"))
    for d in STORYBOARD_DIRS:
        if not d.is_dir():
            continue
        for f in sorted(d.glob("*.json")):
            stem = f.stem
            if stem.endswith("_" + slug):
                return json.loads(f.read_text(encoding="utf-8"))
    return None


def sb_title(sb, lang: str) -> str:
    if not isinstance(sb, dict):
        return ""
    t = sb.get("title")
    if isinstance(t, dict):
        return norm_title(t.get(lang))
    if isinstance(t, str) and lang == "zh":
        return norm_title(t)
    return ""


def fin_images(lang_dir: Path):
    """{页码: Path}，只认 fin_p<数字>.png。"""
    out = {}
    if not lang_dir.is_dir():
        return out
    for f in lang_dir.iterdir():
        m = re.fullmatch(r"fin_p(\d+)\.png", f.name)
        if m and f.is_file():
            out[int(m.group(1))] = f
    return out


# ── 关联文章自动匹配 ──────────────────────────────────────────────────────────

def _stem(t: str) -> str:
    if len(t) > 4 and t.endswith("s") and not t.endswith("ss"):
        t = t[:-1]
    if len(t) > 5 and t.endswith("ing"):
        t = t[:-3]
    return t


def _ascii_tokens(s: str):
    return {_stem(t) for t in re.findall(r"[a-z0-9]+", (s or "").lower())
            if len(t) >= 3 and t not in STOP_TOKENS}


def _cjk(s: str) -> str:
    return "".join(re.findall(r"[\u4e00-\u9fff]+", s or ""))


def _bigrams(s: str):
    c = _cjk(s)
    return {c[i:i + 2] for i in range(len(c) - 1)
            if c[i] not in CJK_STOP and c[i + 1] not in CJK_STOP}


class ArticleIndex:
    def __init__(self):
        self.docs = []
        self._by_slug = {}
        if not DB_PATH.is_file():
            return
        db = sqlite3.connect(DB_PATH)
        db.row_factory = sqlite3.Row
        rows = db.execute(
            "select bundle, slug, zh_url, title, tags, zh_desc, en_slug, en_url, en_title, en_desc, "
            "ja_url, ja_title "
            "from articles where draft=0 and offline=0").fetchall()
        for r in rows:
            if not (POSTS_DIR / r["bundle"] / "index.md").is_file():
                continue
            tags = {_stem(re.sub(r"[^a-z0-9]", "", t.lower())) for t in json.loads(r["tags"] or "[]")}
            toks = _ascii_tokens(r["title"] + " " + (r["en_title"] or ""))
            bg = _bigrams(r["title"])
            has_en = bool(r["en_slug"] and r["en_url"]) and (POSTS_DIR / r["bundle"] / "index.en.md").is_file()
            has_ja = bool(r["ja_url"]) and (POSTS_DIR / r["bundle"] / "index.ja.md").is_file()
            doc = {
                "zh_url": r["zh_url"], "zh_title": r["title"], "slug": r["slug"] or r["en_slug"],
                "en_url": r["en_url"] if has_en else "", "en_title": (r["en_title"] or "") if has_en else "",
                "ja_url": r["ja_url"] if has_ja else "", "ja_title": (r["ja_title"] or "") if has_ja else "",
                "tags": tags, "toks": toks, "bg": bg,
            }
            self.docs.append(doc)
            for k in (r["slug"], r["en_slug"]):
                if k:
                    self._by_slug[k] = doc
        self.n = len(self.docs)
        self.df_t, self.df_b = {}, {}
        for d in self.docs:
            for t in d["toks"] | d["tags"]:
                self.df_t[t] = self.df_t.get(t, 0) + 1
            for b in d["bg"]:
                self.df_b[b] = self.df_b.get(b, 0) + 1

    def _idf(self, df):
        return math.log(1 + self.n / max(df, 1))

    def auto_match(self, slug: str, zh_title: str, en_title: str):
        if not self.docs:
            return None
        ctoks = _ascii_tokens(slug + " " + zh_title + " " + en_title)
        cbg = _bigrams(zh_title)
        scored = []
        for d in self.docs:
            s = 0.0
            for t in ctoks & (d["toks"] | d["tags"]):
                w = self._idf(self.df_t.get(t, 1))
                if t in d["tags"]:
                    w *= 1.5
                s += w
            for b in cbg & d["bg"]:
                s += self._idf(self.df_b.get(b, 1))
            if s > 0:
                scored.append((s, d))
        scored.sort(key=lambda x: x[0], reverse=True)
        if not scored:
            return None
        top_s, top = scored[0]
        sec_s = scored[1][0] if len(scored) > 1 else 0.0
        if top_s < MATCH_MIN or (sec_s > 0 and top_s < MATCH_MARGIN * sec_s):
            return None
        return top

    def find(self, key: str):
        return self._by_slug.get(key)


def load_overrides():
    if not RELATED_OVERRIDE.is_file():
        return {}
    data = yaml.safe_load(RELATED_OVERRIDE.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise SystemExit(f"{RELATED_OVERRIDE} 必须是 漫画slug: 文章slug|URL|null 的映射")
    return data


def resolve_related(slug, zh_title, en_title, index: ArticleIndex, overrides, log):
    """返回 (zh_url, zh_title, en_url, en_title, ja_url, ja_title) 或 None。"""
    def from_doc(d):
        return (d["zh_url"], d["zh_title"], d["en_url"], d["en_title"], d["ja_url"], d["ja_title"])

    if slug in overrides:
        v = overrides[slug]
        if v is None or v == "":
            log(f"  related[{slug}]: 手工置空（不关联）")
            return None
        v = str(v).strip()
        d = index.find(v)
        if d:
            log(f"  related[{slug}]: 手工 → {d['slug']}")
            return from_doc(d)
        if v.startswith("/"):
            log(f"  related[{slug}]: 手工 URL → {v}")
            return (v, v, "", "", "", "")
        log(f"  WARN related[{slug}]: 手工映射 '{v}' 在文章库里找不到，忽略")
        return None
    d = index.auto_match(slug, zh_title, en_title)
    if d:
        log(f"  related[{slug}]: 自动 → {d['slug']}")
        return from_doc(d)
    return None


# ── 图片转换 ──────────────────────────────────────────────────────────────────

def _open_rgb(p: Path) -> Image.Image:
    im = Image.open(p)
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.split()[-1])
        return bg
    return im.convert("RGB")


def encode_webp(src: Path, width=None) -> tuple[bytes, int, int]:
    im = _open_rgb(src)
    if width and im.width > width:
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
    buf = io.BytesIO()
    im.save(buf, "WEBP", quality=WEBP_QUALITY, method=4)
    return buf.getvalue(), im.width, im.height


def encode_card(im: Image.Image) -> bytes:
    """把方形封面居中放到 1200x630 白底上（带轻微阴影），输出 JPEG 供社交卡片使用。"""
    from PIL import ImageDraw, ImageFilter, ImageOps

    canvas = Image.new("RGB", (1200, 630), "#ffffff")
    fit = ImageOps.contain(im, (610, 610), Image.Resampling.LANCZOS)
    x, y = (1200 - fit.width) // 2, (630 - fit.height) // 2
    shadow = Image.new("RGBA", (1200, 630), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle(
        [x + 6, y + 8, x + fit.width + 6, y + fit.height + 8], fill=(0, 0, 0, 40)
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), shadow).convert("RGB")
    canvas.paste(fit, (x, y))
    buf = io.BytesIO()
    canvas.save(buf, "JPEG", quality=88, optimize=True)
    return buf.getvalue()


class Syncer:
    def __init__(self, dry_run=False):
        self.dry_run = dry_run
        self.changed = 0
        self.unchanged = 0
        self.new_bytes = 0
        self.written = []

    def log(self, msg):
        print(msg)

    def write_bytes(self, path: Path, data: bytes, label: str):
        old = path.read_bytes() if path.is_file() else None
        if old == data:
            self.unchanged += 1
            return False
        if self.dry_run:
            self.log(f"  [dry-run] {'改写' if old is not None else '新增'} {label} ({len(data)} bytes)")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)
            self.log(f"  {'改写' if old is not None else '新增'} {label} ({len(data)} bytes)")
        self.changed += 1
        self.new_bytes += len(data)
        self.written.append(str(path.relative_to(BASE)))
        return True

    def write_text(self, path: Path, text: str, label: str):
        self.write_bytes(path, text.encode("utf-8"), label)


def build_lang(syncer: Syncer, slug: str, lang: str, imgs: dict, title: str, date: str,
               scenes: dict, related):
    """生成某语言（zh/en/ja）的 webp 图片 + 返回 front matter 需要的数据。"""
    out_dir = STATIC_DIR / lang / slug
    cover_png = imgs[0]
    cover_bytes, cw, ch = encode_webp(cover_png)
    syncer.write_bytes(out_dir / "cover.webp", cover_bytes, f"static/comics/{lang}/{slug}/cover.webp")
    thumb_bytes, tw, th = encode_webp(cover_png, THUMB_WIDTH)
    syncer.write_bytes(out_dir / "cover-thumb.webp", thumb_bytes, f"static/comics/{lang}/{slug}/cover-thumb.webp")
    syncer.write_bytes(out_dir / "cover-card.jpg", encode_card(_open_rgb(cover_png)),
                       f"static/comics/{lang}/{slug}/cover-card.jpg")
    web = f"/comics/{lang}/{slug}"
    cover = {"src": f"{web}/cover.webp", "thumb": f"{web}/cover-thumb.webp",
             "w": cw, "h": ch, "thumb_w": tw, "thumb_h": th}

    panels = []
    for n in sorted(k for k in imgs if k >= 1):
        b, w, h = encode_webp(imgs[n])
        syncer.write_bytes(out_dir / f"p{n}.webp", b, f"static/comics/{lang}/{slug}/p{n}.webp")
        scene = (scenes.get(n) or "").strip()
        if lang == "zh":
            alt = f"《{title}》第 {n} 格" + (f"：{scene[:80]}" if scene else "")
        elif lang == "ja":
            alt = f"{title} 第 {n} コマ" + (f"：{scene[:80]}" if scene and not has_cjk(scene) else "")
        else:
            alt = f"{title} — panel {n}" + (f": {scene[:80]}" if scene and not has_cjk(scene) else "")
        panels.append({"n": n, "src": f"{web}/p{n}.webp", "w": w, "h": h, "alt": alt})

    # 站点目录里多余的旧图只提示（本期清理策略：忽略）
    if out_dir.is_dir():
        expected = {"cover.webp", "cover-thumb.webp", "cover-card.jpg"} | {f"p{n}.webp" for n in imgs if n >= 1}
        stale = sorted(f.name for f in out_dir.iterdir() if f.is_file() and f.name not in expected)
        if stale:
            syncer.log(f"  NOTE {lang}/{slug} 有源目录已不存在的旧图（未删除）: {', '.join(stale)}")

    if lang == "zh":
        desc = f"《{title}》是一则 {len(panels)} 格计算机历史漫画（{date}）。"
        alt_cover = f"《{title}》封面"
    elif lang == "ja":
        desc = f"「{title}」——コンピュータ史のエピソードを{len(panels)}コマで描いた漫画（{date}）。"
        alt_cover = f"{title} 表紙"
    else:
        desc = f"“{title}” is a {len(panels)}-panel comic about computing history ({date})."
        alt_cover = f"{title} — cover"
    cover["alt"] = alt_cover

    fm = [
        "---",
        f"title: {yq(title)}",
        f"date: {date}",
        f"description: {yq(desc)}",
        "comic: true",
        "cover:",
        f"  src: {yq(cover['src'])}",
        f"  thumb: {yq(cover['thumb'])}",
        f"  w: {cw}",
        f"  h: {ch}",
        f"  thumb_w: {tw}",
        f"  thumb_h: {th}",
        f"  alt: {yq(cover['alt'])}",
        "panels:",
    ]
    for p in panels:
        fm += [
            f"  - n: {p['n']}",
            f"    src: {yq(p['src'])}",
            f"    w: {p['w']}",
            f"    h: {p['h']}",
            f"    alt: {yq(p['alt'])}",
        ]
    if related:
        zh_url, zh_title, en_url, en_title, ja_url, ja_title = related
        if lang == "zh":
            url, rtitle = zh_url, zh_title
        elif lang == "ja":
            url, rtitle = ja_url, ja_title
        else:
            url, rtitle = en_url, en_title
        if url:
            fm.append(f"related_url: {yq(url)}")
            fm.append(f"related_title: {yq(rtitle)}")
    fm.append("---")
    fm.append("")
    return "\n".join(fm), len(panels)


def main():
    ap = argparse.ArgumentParser(description="同步 _comic.d 漫画到本站")
    ap.add_argument("--src", default=str(SRC_DEFAULT), help="漫画源目录（默认 _comic.d/output/_done）")
    ap.add_argument("--dry-run", action="store_true", help="只预览，不写文件")
    args = ap.parse_args()
    src = Path(args.src)
    if not src.is_dir():
        raise SystemExit(f"源目录不存在: {src}")

    syncer = Syncer(dry_run=args.dry_run)
    index = ArticleIndex()
    overrides = load_overrides()
    seen_slugs = set()
    en_count = 0
    ja_count = 0
    ok_count = 0

    for d in sorted(p for p in src.iterdir() if p.is_dir()):
        dirname = d.name
        m = re.match(r"^(\d{8})_(.+)$", dirname)
        if not m:
            syncer.log(f"SKIP {dirname}: 目录名不是 YYYYMMDD_<slug>")
            continue
        dir_date = f"{m.group(1)[:4]}-{m.group(1)[4:6]}-{m.group(1)[6:8]}"
        slug = m.group(2)
        if not re.fullmatch(r"[a-z0-9][a-z0-9_]*", slug):
            syncer.log(f"SKIP {dirname}: slug '{slug}' 不是 ASCII 小写/数字/下划线")
            continue
        if slug in seen_slugs:
            syncer.log(f"SKIP {dirname}: slug 重复 {slug}")
            continue
        meta_path = d / "meta.json"
        if not meta_path.is_file():
            syncer.log(f"SKIP {dirname}: 缺 meta.json")
            continue
        try:
            meta = json.loads(meta_path.read_text(encoding="utf-8"))
        except Exception as e:
            syncer.log(f"SKIP {dirname}: meta.json 解析失败: {e}")
            continue
        sb = load_storyboard(dirname, slug)
        zh_title = norm_title(meta.get("title")) or sb_title(sb, "zh")
        if not zh_title:
            syncer.log(f"SKIP {dirname}: meta.title 为空且分镜 title.zh 缺失")
            continue
        en_title = sb_title(sb, "en")
        ts = str(meta.get("timestamp") or "").strip()
        date = ts[:10] if re.match(r"^\d{4}-\d{2}-\d{2}", ts) else dir_date
        if not re.match(r"^\d{4}-\d{2}-\d{2}", ts):
            syncer.log(f"NOTE {dirname}: meta.timestamp 为空/无效，回退目录日期 {date}")
        if meta.get("slug") and meta["slug"] not in (slug, dirname):
            syncer.log(f"NOTE {dirname}: meta.slug='{meta['slug']}' 与目录名不一致，站点 slug 用 '{slug}'")
        scenes = {}
        for p in meta.get("panels") or []:
            if isinstance(p, dict) and isinstance(p.get("n"), int):
                scenes[p["n"]] = str(p.get("scene") or "")

        zh_imgs = fin_images(d / "zh")
        if 0 not in zh_imgs:
            syncer.log(f"SKIP {dirname}: 缺中文封面 zh/fin_p0.png")
            continue
        nums = sorted(zh_imgs)
        if nums != list(range(0, nums[-1] + 1)):
            syncer.log(f"WARN {dirname}: 中文成图页码不连续 {nums}，按实际存在的页生成")
        en_imgs = fin_images(d / "en")
        has_en = bool(en_imgs) and 0 in en_imgs and set(en_imgs) == set(zh_imgs) and bool(en_title)
        if en_imgs and not has_en:
            syncer.log(f"WARN {dirname}: 英文成图/标题不完整（en={sorted(en_imgs)} zh={nums} title={'有' if en_title else '无'}），不进英文频道")
        if not en_imgs:
            syncer.log(f"WARN {dirname}: 无英文成图，不进英文频道")
        jp_title = sb_title(sb, "jp")
        jp_imgs = fin_images(d / "jp")
        has_jp = bool(jp_imgs) and 0 in jp_imgs and set(jp_imgs) == set(zh_imgs) and bool(jp_title)
        if jp_imgs and not has_jp:
            syncer.log(f"WARN {dirname}: 日文成图/标题不完整（jp={sorted(jp_imgs)} zh={nums} title={'有' if jp_title else '无'}），不进日文频道")
        if not jp_imgs:
            syncer.log(f"WARN {dirname}: 无日文成图，不进日文频道")

        related = resolve_related(slug, zh_title, en_title, index, overrides, syncer.log)
        seen_slugs.add(slug)
        ok_count += 1

        syncer.log(f"SYNC {slug}  ({date}, zh {len(nums) - 1} 格{', en ' + str(len(en_imgs) - 1) + ' 格' if has_en else ''}{', jp ' + str(len(jp_imgs) - 1) + ' 格' if has_jp else ''})")
        fm_zh, _ = build_lang(syncer, slug, "zh", zh_imgs, zh_title, date, scenes, related)
        syncer.write_text(CONTENT_DIR / slug / "index.md", fm_zh, f"md.d/comic/{slug}/index.md")
        if has_en:
            en_count += 1
            fm_en, _ = build_lang(syncer, slug, "en", en_imgs, en_title, date, scenes, related)
            syncer.write_text(CONTENT_DIR / slug / "index.en.md", fm_en, f"md.d/comic/{slug}/index.en.md")
        if has_jp:
            ja_count += 1
            # 源图在 _comic.d 的 jp/ 目录，本站目录与内容后缀统一用 languages 键名 ja
            fm_ja, _ = build_lang(syncer, slug, "ja", jp_imgs, jp_title, date, scenes, related)
            syncer.write_text(CONTENT_DIR / slug / "index.ja.md", fm_ja, f"md.d/comic/{slug}/index.ja.md")

    # 源目录已删除的漫画：本期策略只提示，不删站点文件
    stale_dirs = [(CONTENT_DIR, "md.d/comic")]
    for lg in ("zh", "en", "ja"):
        stale_dirs.append((STATIC_DIR / lg, f"static/comics/{lg}"))
    for base, label in stale_dirs:
        if not base.is_dir():
            continue
        for child in sorted(p for p in base.iterdir() if p.is_dir()):
            if child.name.startswith("_"):
                continue
            if child.name not in seen_slugs:
                syncer.log(f"NOTE {label}/{child.name}: 源目录已不存在（本期不自动清理）")

    # 体积统计（静态图片总大小）
    total = 0
    if STATIC_DIR.is_dir():
        total = sum(f.stat().st_size for f in STATIC_DIR.rglob("*.webp"))
    syncer.log(f"\n完成：{ok_count} 篇中文, {en_count} 篇英文, {ja_count} 篇日文；变更 {syncer.changed} 个文件（{syncer.new_bytes} bytes），未变 {syncer.unchanged} 个")
    syncer.log(f"static/comics 当前 WebP 总体积: {total / 1024 / 1024:.2f} MB")
    if args.dry_run:
        syncer.log("（dry-run：未写入任何文件）")


if __name__ == "__main__":
    main()
