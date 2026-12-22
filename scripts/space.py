import sys
import os
import re

# Usage: space.py </path/to/md-file>
# 也提供 normalize_text(text) 供 collect_posts.py 在写入 raw_md.d 前调用。


def normalize_text(text: str) -> str:
    """规范化中英文/数字/代码/粗体之间的空格（返回新文本，不改原文件）。

    跳过代码块（``` 之间）和 Markdown 一级标题（# 开头）行；
    行首尾空白去除；中英/数字相邻处使用 thin space（U+2009）。
    """
    content = []
    in_code_block = False
    space = '\u2009'  # thin space
    replace = r'\1{}\2'.format(chr(0x2009))

    for line in text.splitlines(keepends=True):
        # skip code block
        if line.startswith('```'):
            in_code_block = not in_code_block
        if in_code_block:
            content.append(line)
            continue

        # skip # h1 title
        if line.startswith('# '):
            content.append(line)
            continue

        # trim leading and trailing space
        line = line.strip(' ')

        # remove full-width space between chinese and english and number
        line = re.sub(r'([\u4e00-\u9fa5]) ([a-zA-Z0-9])', r'\1\2', line)
        # remove full-width space between english and number and chinese
        line = re.sub(r'([a-zA-Z0-9]) ([\u4e00-\u9fa5])', r'\1\2', line)

        # add space between chinese and english and number
        line = re.sub(r'([\u4e00-\u9fa5])([a-zA-Z0-9])', replace, line)
        # add space between english and chinese and number
        line = re.sub(r'([a-zA-Z0-9])([\u4e00-\u9fa5])', replace, line)

        # ============

        # remove full-width space between chinese and bold or italic english and number
        line = re.sub(r'([\u4e00-\u9fa5]) (\*{1,2}[a-zA-Z0-9])', r'\1\2', line)
        # remove full-width space between bold or italic english and number and chinese
        line = re.sub(r'(\*{1,2}[a-zA-Z0-9]) ([\u4e00-\u9fa5])', r'\1\2', line)

        # add space between chinese and bold or italic english and number
        line = re.sub(r'([\u4e00-\u9fa5])(\*{1,2}[a-zA-Z0-9])', replace, line)
        # add space between bold or italic english and chinese and number
        line = re.sub(r'([a-zA-Z0-9]\*{1,2})([\u4e00-\u9fa5])', replace, line)

        # ============

        # remove full-width space between chinese and `code`
        line = re.sub(r'([\u4e00-\u9fa5]) (`)', r'\1\2', line)
        # remove full-width space between `code` and chinese
        line = re.sub(r'(`) ([\u4e00-\u9fa5])', r'\1\2', line)

        # add space between chenese and `code`
        line = re.sub(r'([\u4e00-\u9fa5])(`)', replace, line)
        # add space between `code` and chinese
        line = re.sub(r'(`)([\u4e00-\u9fa5])', replace, line)

        # trim space after "。"
        line = re.sub(r'。 ', '。', line)

        content.append(line)

    return ''.join(content)


def main() -> None:
    # Usage space.py </path/to/md-file>
    if len(sys.argv) < 2:
        print("Usage: space.py </path/to/md-file>")
        sys.exit(1)

    path = sys.argv[1]
    with open(path, 'r') as f:
        text = f.read()
    with open(path, 'w') as f:
        f.write(normalize_text(text))


if __name__ == '__main__':
    main()
