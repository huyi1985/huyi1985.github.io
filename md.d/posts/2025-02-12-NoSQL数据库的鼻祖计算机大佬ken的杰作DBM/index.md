---
title: NoSQL数据库的鼻祖计算机大佬ken的杰作DBM
date: '2025-02-12'
tags:
- Unix
- operating-system
- man
- Ken Thompson
- c-language
- Go
- storage
- computer
- internet
- database
- SQL
- MySQL
- Redis
- data
- development
slug: nosql-database-ancestor-ken-dbms
---

# NoSQL数据库的鼻祖计算机大佬ken的杰作DBM

Ken Thompson （肯·汤普逊）可是计算机科学领域的一位传奇人物，黑客文化圈通常称他为 ken。

他不但是 Unix 操作系统的共同创始人之一，也是C语言的前身——B语言与C语言的现代化演进——Go 语言的开发者。此外，他还参与过正则表达式和 UTF-8 编码的设计。没想到的是，大佬在数据库系统方面还有作品啊。

DBM（DataBase Manager的缩写）是来自 Unix 世界的键值数据库。1970 年代，随着 Unix 操作系统的发展，越来越多的应用程序需要高效地存储和检索数据。为了解决这个问题，Ken Thompson 亲自编写了一个以键值对方式存储数据的小型数据库系统 DBM。DBM 的目标是实现一个轻量级、快速的数据存储系统，以适用于 Unix 环境中常见的数据管理任务，如用户信息、系统配置等。

进入互联网和大数据时代后，数据的快速增长和多样化使得传统关系型数据库（MySQL、SQL Server 等）面临诸多挑战。在这一背景下，诞生了 Redis、MemCache 等键值存储型 NoSQL 数据库。

从以键值对的形式存储数据的角度来看，DBM 真可谓是 NoSQL 数据库的鼻祖。