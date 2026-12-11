#!/usr/bin/env python3.11
"""
为文章生成英文 slug 并写入 frontmatter
支持 OpenAI 和 Anthropic API
"""

import os
import sys
import re
import yaml
from pathlib import Path
from typing import Optional

# 尝试导入 API 客户端
try:
    import anthropic
    HAS_ANTHROPIC = True
except ImportError:
    HAS_ANTHROPIC = False

try:
    import openai
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False


def extract_title_from_frontmatter(content: str) -> Optional[str]:
    """从 frontmatter 提取 title"""
    match = re.match(r'^---\s*\n(.*?)\n---', content, re.DOTALL)
    if not match:
        return None

    frontmatter_text = match.group(1)
    try:
        fm = yaml.safe_load(frontmatter_text)
        return fm.get('title')
    except:
        return None


def translate_title_to_slug_anthropic(title: str, client) -> str:
    """用 Anthropic Claude 翻译标题为英文 slug"""
    message = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=100,
        messages=[{
            "role": "user",
            "content": f"Translate this Chinese article title to a short English URL slug (lowercase, hyphens, no spaces). Only return the slug, nothing else.\n\nTitle: {title}"
        }]
    )
    slug = message.content[0].text.strip()
    # 清理 slug
    slug = re.sub(r'[^a-z0-9\-]', '', slug.lower())
    slug = re.sub(r'-+', '-', slug)
    slug = slug.strip('-')
    return slug[:60]  # 限制长度


def translate_title_to_slug_openai(title: str, client) -> str:
    """用 OpenAI GPT 翻译标题为英文 slug"""
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{
            "role": "system",
            "content": "You translate Chinese article titles to short English URL slugs. Return only the slug (lowercase, hyphens, no spaces, no punctuation)."
        }, {
            "role": "user",
            "content": title
        }],
        max_tokens=50,
        temperature=0.3
    )
    slug = response.choices[0].message.content.strip()
    # 清理 slug
    slug = re.sub(r'[^a-z0-9\-]', '', slug.lower())
    slug = re.sub(r'-+', '-', slug)
    slug = slug.strip('-')
    return slug[:60]


def add_slug_to_frontmatter(file_path: Path, slug: str):
    """在 frontmatter 中添加 slug 字段"""
    content = file_path.read_text(encoding='utf-8')

    # 提取 frontmatter
    match = re.match(r'^(---\s*\n)(.*?)(\n---)', content, re.DOTALL)
    if not match:
        print(f"  ⚠️  No frontmatter found")
        return False

    before = match.group(1)
    frontmatter_text = match.group(2)
    after = match.group(3)
    rest = content[match.end():]

    # 检查是否已有 slug
    if re.search(r'^slug:', frontmatter_text, re.MULTILINE):
        print(f"  ⏭️  Slug already exists")
        return False

    # 在 frontmatter 末尾添加 slug
    new_frontmatter = frontmatter_text + f"\nslug: {slug}"
    new_content = before + new_frontmatter + after + rest

    file_path.write_text(new_content, encoding='utf-8')
    return True


def main():
    # 选择 API
    api_choice = os.environ.get('SLUG_API', 'anthropic').lower()

    if api_choice == 'anthropic':
        if not HAS_ANTHROPIC:
            print("❌ anthropic SDK not installed")
            sys.exit(1)
        if not os.environ.get('ANTHROPIC_API_KEY'):
            print("❌ ANTHROPIC_API_KEY not set")
            sys.exit(1)
        client = anthropic.Anthropic()
        translate_fn = translate_title_to_slug_anthropic
        print("🤖 Using Anthropic Claude API")
    elif api_choice == 'openai':
        if not HAS_OPENAI:
            print("❌ openai SDK not installed")
            sys.exit(1)
        if not os.environ.get('OPENAI_API_KEY'):
            print("❌ OPENAI_API_KEY not set")
            sys.exit(1)
        client = openai.OpenAI()
        translate_fn = translate_title_to_slug_openai
        print("🤖 Using OpenAI API")
    else:
        print(f"❌ Unknown API: {api_choice}")
        sys.exit(1)

    # 扫描文章
    posts_dir = Path('md.d/posts')
    if not posts_dir.exists():
        print(f"❌ Posts directory not found: {posts_dir}")
        sys.exit(1)

    articles = []
    for post_dir in posts_dir.iterdir():
        if not post_dir.is_dir():
            continue
        index_file = post_dir / 'index.md'
        if not index_file.exists():
            continue

        content = index_file.read_text(encoding='utf-8')
        title = extract_title_from_frontmatter(content)

        if not title:
            print(f"⚠️  No title in {post_dir.name}")
            continue

        # 检查是否已有 slug
        if re.search(r'^slug:', content, re.MULTILINE):
            print(f"⏭️  {post_dir.name} already has slug")
            continue

        articles.append({
            'dir': post_dir,
            'file': index_file,
            'title': title
        })

    print(f"\n📊 Found {len(articles)} articles without slug\n")

    if not articles:
        print("✅ All articles already have slugs")
        return

    # 逐个生成 slug
    success = 0
    failed = 0

    for i, article in enumerate(articles, 1):
        print(f"[{i}/{len(articles)}] {article['dir'].name}")
        print(f"  Title: {article['title']}")

        try:
            slug = translate_fn(article['title'], client)
            print(f"  Slug: {slug}")

            if add_slug_to_frontmatter(article['file'], slug):
                print(f"  ✅ Added slug")
                success += 1
            else:
                failed += 1

            # 避免 API 限流
            if i < len(articles):
                import time
                time.sleep(0.5)

        except Exception as e:
            print(f"  ❌ Error: {e}")
            failed += 1

    print(f"\n{'='*60}")
    print(f"✅ Success: {success}")
    print(f"❌ Failed: {failed}")
    print(f"📝 Total: {len(articles)}")


if __name__ == '__main__':
    main()
