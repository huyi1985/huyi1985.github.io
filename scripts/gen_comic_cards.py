#!/usr/bin/env python3.11
# -*- coding: utf-8 -*-
"""
gen_comic_cards.py — 从漫画 1024x1024 cover.webp 生成 1200x630 JPEG 社交卡片图。

X/Twitter 卡片抓取对 WebP 支持不稳定，且 1200x630 更符合 summary_large_image 规范；
open-graph.html 会把漫画页的 og:image / twitter:image 指向 cover-card.jpg，
页面里的封面与分镜仍用 WebP 不变。

用法：
  python3.11 scripts/gen_comic_cards.py            # 生成/更新缺失或有变化的卡片图
  python3.11 scripts/gen_comic_cards.py --dry-run  # 预览
"""

import argparse
import io
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageOps

BASE = Path(__file__).resolve().parent.parent
COMICS_DIR = BASE / "static" / "comics"
CARD_W, CARD_H = 1200, 630
JPEG_QUALITY = 88


def encode_card(src: Path) -> bytes:
    """把方形封面居中放到 1200x630 白底上，加轻微阴影，输出 JPEG。"""
    im = Image.open(src).convert("RGB")
    canvas = Image.new("RGB", (CARD_W, CARD_H), "#ffffff")
    fit = ImageOps.contain(im, (610, 610), Image.Resampling.LANCZOS)
    x, y = (CARD_W - fit.width) // 2, (CARD_H - fit.height) // 2

    shadow = Image.new("RGBA", (CARD_W, CARD_H), (0, 0, 0, 0))
    ImageDraw.Draw(shadow).rectangle(
        [x + 6, y + 8, x + fit.width + 6, y + fit.height + 8], fill=(0, 0, 0, 40)
    )
    shadow = shadow.filter(ImageFilter.GaussianBlur(12))
    canvas = Image.alpha_composite(canvas.convert("RGBA"), shadow).convert("RGB")
    canvas.paste(fit, (x, y))

    buf = io.BytesIO()
    canvas.save(buf, "JPEG", quality=JPEG_QUALITY, optimize=True)
    return buf.getvalue()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--dry-run", action="store_true")
    args = ap.parse_args()

    covers = sorted(COMICS_DIR.glob("*/??/cover.webp"))
    changed = unchanged = 0
    for cover in covers:
        dest = cover.with_name("cover-card.jpg")
        data = encode_card(cover)
        old = dest.read_bytes() if dest.is_file() else None
        if old == data:
            unchanged += 1
            continue
        label = str(dest.relative_to(BASE))
        if args.dry_run:
            print(f"  [dry-run] {'改写' if old is not None else '新增'} {label} ({len(data)} bytes)")
        else:
            dest.write_bytes(data)
            print(f"  {'改写' if old is not None else '新增'} {label} ({len(data)} bytes)")
        changed += 1

    print(f"完成：{len(covers)} 张封面，变更 {changed} 张，未变 {unchanged} 张")


if __name__ == "__main__":
    main()
