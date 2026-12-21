---
title: 然后，女人又输入了另一条命令“2 100\^p”
date: '2025-10-20'
tags:
- Unix
- terminal
- shell
- command
- file
- input
- output
- pipe
- bell-labs
- AT&T
- Ken Thompson
- Dennis Ritchie
- dennis-ritchie
- ritchie
- code
- stack
- storage
- compilation
slug: women-inputs-another-command-2-100p
---

# 然后，女人又输入了另一条命令“2 100\^p”

女人在黑底绿字的终端里敲下一条命令：`talkcalc`。

光标静静地闪烁着。

然后，女人又输入了另一条命令：`2 100^p`。

几乎在按下回车键的同时，墙角那台老旧的扬声器传出了一个机械化的男声。“他”似乎在费力地念出一串数字，中间夹杂着一些生僻的音节。

女人端起咖啡，抿了一口。又抿了一口。屋子里只剩下由金属喉咙——语音合成器挤出的声音，僵硬而模糊，却带着奇异的生命气息。

这一幕并非《**1984**》中无处不在的“电幕”的具象呈现，而是出自 AT&T 在 1980 年代初拍摄的一段介绍 Unix 的影片。镜头中的女人，是贝尔实验室的研究员**洛琳达·彻丽（Lorinda Cherry）**，她曾与 Unix 之父**肯·汤普逊**（Ken Thompson）和**丹尼斯·里奇**（Dennis Ritchie）共事，代表作包括 **bc** 计算器、**eqn** 数学公式排版工具等。

----

正如洛琳达在演示中讲解的那样，**talkcalc**“命令”不过是一个 Shell 文件，里面包含的是 `dc | number | speak`，这样 3 个用管道串联起来的命令。

**dc** 命令是一个任意精度的计算器程序，启动后就会等待用户输入算式。因为 dc 采用**后缀表达式**（一种将运算符放在操作数之后的算式表示法，也叫逆波兰式），所以 `1 + 2`、`8 − 3`、`2^100`（2 的 100 次方）要分别写作 `1 2+`、`8 3-`、`2 100^`，而最后的字母 `p` 表示打印计算结果（dc 命令使用栈来存储数字，严格来说，`p` 表示的是打印当前栈顶上的值）。

**number** 命令会将 dc 计算出的结果转换成英文单词并输出，例如，1 + 2 的结果 3 变成 `"three"`。最后的 **speak** 命令读⼊number 输出的英文单词，并驱动语⾳合成器说出计算结果：four——这是肯·汤普逊接受采访时为了自嘲自己数学不好时讲的一个笑话。

洛琳达在演示中输入的算式 `2 100^p` 表示输出 2 的 100 次方，即 `2^100 = 1267650600228229401496703205376`，**number** 命令会将这个巨大的数字转换为一大串英文单词：

> one **nonillion**, two hundred and sixty-seven **octillion**, six hundred and fifty **septillion**, six hundred **sextillion**, two hundred and twenty-eight **quintillion**, two hundred and twenty-nine **quadrillion**, four hundred and one **trillion**, four hundred and ninety-six **billion**, seven hundred and three **million**, two hundred and five **thousand**, three hundred and seventy-six”

而 **speak** 命令会“要求藏在喇叭里的男人读出这串单词”。

这段仅 1 分多钟的片段，展现出了 Unix 两个极其强大的基因：**管道**和 **Shell 脚本**。

管道可以把一个程序的输出直接送入下一个程序，就像用水管把水从一个容器导向另一个容器一样。我们只用一行命令就能完成原本需要临时文件和多步操作才能达成的任务。而把经常使用的、用管道串联起来的命令写成可执行的 Shell 脚本，无需编写代码并编译，就能拼凑出可直接运行的自定义程序。

管道让程序像积木一样灵活组合，虽然每个程序只能做一件事，但组合起来就能完成非常复杂的操作；同时，Shell 脚本还能把重复的工作自动化，省去一遍又一遍地反复输入，让繁琐的操作变得轻松自然。

🔚 玩个小游戏轻松下吧～