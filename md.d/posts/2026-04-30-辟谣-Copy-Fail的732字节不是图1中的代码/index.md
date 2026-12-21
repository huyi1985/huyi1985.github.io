---
title: 辟谣：Copy Fail的732字节不是图1中的代码
date: '2026-04-30'
tags:
- Linux
- kernel
- Python
- code
- byte
- AI
slug: biyyao-copy-fail-732-byte-not-code-in-figure-1
---

# 辟谣：Copy Fail的732字节不是图1中的代码

Copy Fail（CVE-2026-31431）描述的是一个 Linux 内核高危漏洞，攻击者仅需 732 字节的 Python 脚本即可提权至 root 账号，影响 2017 年以来几乎所有主流 Linux 发行版。

但需要说明的是，完整的漏洞利用代码（732 字节）如图 2 所示，而不是图 1 中不足 300 字节的代码。

图 3 展示了该漏洞利用代码的实际执行结果（root 提权效果），图 4 则为首个公开该代码的 SHA256 摘要的推文。

图 5 是图 1 中伪代码的执行结果。

```python
#!/usr/bin/env python3
import os
```