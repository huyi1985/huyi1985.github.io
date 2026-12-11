---
title: 浅谈Go语言的time.Duration：优雅还是鸡肋？
date: '2025-05-07'
tags:
- Go
- code
- integer
slug: discussion-on-go-languages-timeduration-elegant-or-useless
---

# 浅谈Go语言的time.Duration：优雅还是鸡肋？

在日常的代码中，我们经常要和**时间间隔**（duration）打交道。比如设置超时时间或过期时间、接口调用失败后等几秒再重试、测量某段代码跑了多久，等等。总之——不是在设置等待多久，就是在计算花费了多长时间。

**直接使用整数来表示时间间隔**也挺好的吧？为什么 Go 非得搞个 `time.Duration` 出来，是不是有点多此一举？别急，咱们慢慢聊。
