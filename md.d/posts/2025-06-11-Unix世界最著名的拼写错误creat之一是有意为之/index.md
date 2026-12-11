---
title: Unix世界最著名的拼写错误creat之一是有意为之？
date: '2025-06-11'
tags:
- Unix
- Linux
- kernel
- command
- man
- syscall
- PDP-7
- PDP-11
- V7
- source-code
- code
- byte
- memory
- Mac
- macOS
- programmer
slug: unix-famous-spelling-error-creat-intentional
---

# Unix世界最著名的拼写错误creat之一是有意为之？

在 Unix 世界中，著名的拼写错误之一，大概就是那个结尾少一个字母 “e” 的系统调用 —— `creat()`。

今天找到了一个佐证，能够说明：这并不是程序员的英语不好，而是那时的字节太宝贵。

在早期 touch 命令的源代码（这里引用的是 Unix V7 版本的）中，标签是拼写正确的 `create:`！

20 世纪 70 年代，Unix 还是个刚从 PDP-7 挪到 PDP-11 的“毛头小系统”，内存拮据，磁带吃紧，内核代码行数得精打细算。在这样的背景下，一切都要“短小精悍”。于是 `creat()` 诞生了 —— 一个被删掉了 e 的“节俭”版本的 create()。

今天在 Linux/macOS 上运行 `man 2 creat` 还能看到它的身影，虽然它和 `open()` 已经合体，成为一段历史注脚。