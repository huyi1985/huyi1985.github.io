#!/usr/bin/env python3.11
"""
把中文 tag 翻译成英文
"""

import os
import re
from pathlib import Path

# 中文 tag 到英文的映射
TAG_TRANSLATIONS = {
    # 人物
    "丹尼斯·里奇": "dennis-ritchie",
    "汤普森": "thompson",
    "肯·汤普森": "ken-thompson",
    "里奇": "ritchie",
    # 技术概念
    "二进制": "binary",
    "互联网": "internet",
    "人工智能": "artificial-intelligence",
    "代码": "code",
    "优化": "optimization",
    "信号": "signal",
    "内存": "memory",
    "内核": "kernel",
    "函数": "function",
    "分时系统": "time-sharing",
    "参数": "parameter",
    "命令": "command",
    "命令行": "command-line",
    "堆": "heap",
    "处理器": "processor",
    "大模型": "large-model",
    "字符": "character",
    "字符串": "string",
    "字节": "byte",
    "存储": "storage",
    "工程师": "engineer",
    "开发": "development",
    "开源": "open-source",
    "循环": "loop",
    "微软": "microsoft",
    "性能": "performance",
    "指令": "instruction",
    "指令集": "instruction-set",
    "指针": "pointer",
    "操作系统": "operating-system",
    "数据": "data",
    "数据库": "database",
    "整数": "integer",
    "文件": "file",
    "文件系统": "filesystem",
    "服务器": "server",
    "机器": "machine",
    "机器学习": "machine-learning",
    "构建": "build",
    "标准输入": "stdin",
    "标准输出": "stdout",
    "栈": "stack",
    "模型": "model",
    "汇编语言": "assembly",
    "浏览器": "browser",
    "深度学习": "deep-learning",
    "源代码": "source-code",
    "版本控制": "version-control",
    "社区": "community",
    "神经网络": "neural-network",
    "程序员": "programmer",
    "算法": "algorithm",
    "管道": "pipe",
    "类型": "type",
    "系统调用": "syscall",
    "索引": "index",
    "终端": "terminal",
    "编程语言": "programming-language",
    "编译": "compilation",
    "编译器": "compiler",
    "网站": "website",
    "网络": "network",
    "苹果": "apple",
    "解释器": "interpreter",
    "计算机": "computer",
    "设备": "device",
    "语法": "syntax",
    "调试": "debug",
    "贝尔实验室": "bell-labs",
    "路径": "path",
    "软件": "software",
    "输入": "input",
    "输出": "output",
    "达特茅斯": "dartmouth",
    "达特茅斯学院": "dartmouth-college",
    "进程": "process",
    "递归": "recursion",
    "页面": "page",
    "C语言": "c-language",
}


def translate_tag(tag: str) -> str:
    """翻译 tag，如果不在映射表中则返回原值"""
    return TAG_TRANSLATIONS.get(tag, tag)


def process_file(file_path: Path) -> bool:
    """处理单个文件的 frontmatter"""
    content = file_path.read_text(encoding='utf-8')

    # 提取 frontmatter
    match = re.match(r'^(---\s*\n)(.*?)(\n---)', content, re.DOTALL)
    if not match:
        return False

    before = match.group(1)
    frontmatter_text = match.group(2)
    after = match.group(3)
    rest = content[match.end():]

    # 查找 tags 部分
    lines = frontmatter_text.split('\n')
    new_lines = []
    in_tags = False
    tags_modified = False

    for line in lines:
        if line.startswith('tags:'):
            in_tags = True
            new_lines.append(line)
        elif in_tags and line.startswith('- '):
            # 这是一个 tag
            tag = line[2:].strip()
            new_tag = translate_tag(tag)
            if new_tag != tag:
                new_lines.append(f'- {new_tag}')
                tags_modified = True
            else:
                new_lines.append(line)
        elif in_tags and not line.startswith('- '):
            # 离开 tags 部分
            in_tags = False
            new_lines.append(line)
        else:
            new_lines.append(line)

    if not tags_modified:
        return False

    new_frontmatter = '\n'.join(new_lines)
    new_content = before + new_frontmatter + after + rest
    file_path.write_text(new_content, encoding='utf-8')
    return True


def main():
    posts_dir = Path('md.d/posts')
    if not posts_dir.exists():
        print(f"❌ Posts directory not found: {posts_dir}")
        return

    modified = 0
    total = 0

    for post_dir in posts_dir.iterdir():
        if not post_dir.is_dir():
            continue
        index_file = post_dir / 'index.md'
        if not index_file.exists():
            continue

        total += 1
        if process_file(index_file):
            modified += 1
            print(f"✅ {post_dir.name}")

    print(f"\n{'='*60}")
    print(f"✅ Modified: {modified}")
    print(f"📝 Total: {total}")


if __name__ == '__main__':
    main()
