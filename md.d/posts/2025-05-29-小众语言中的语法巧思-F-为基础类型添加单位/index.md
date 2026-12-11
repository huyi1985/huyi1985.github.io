---
title: 小众语言中的语法巧思：F#为基础类型添加单位
date: '2025-05-29'
tags:
- programming-language
- code
- compiler
- syntax
- type
- integer
- compilation
- development
slug: grammar-in-minority-languages-adding-units-to-f-basic-types
---

# 小众语言中的语法巧思：F#为基础类型添加单位

在 F# 中，单位类型（Units of Measure）是一种用于在类型层面标注物理单位的语言特性，能够显著提升代码的安全性和可读性。

这项特性旨在解决现实中常见的单位混淆问题。

在多数编程语言中，物理单位往往只能通过变量命名、注释或开发规范来维持一致性，编译器无法自动检查单位是否匹配。而一些语言虽然也能通过复杂的模式来模拟单位系统，但这些方法都不够简洁直观。

F# 的单位类型天生就能处理这类问题：只要在整数、浮点数等基础类型上标注了单位，编译器就会在执行不合理的计算（比如“1 米 + 1 英尺”）时主动报错，将 bug 扼杀在编译期。

下面我们将以一个“华氏温度转换为摄氏温度”的简单示例，来领略一下 F# 中单位类型的魅力。