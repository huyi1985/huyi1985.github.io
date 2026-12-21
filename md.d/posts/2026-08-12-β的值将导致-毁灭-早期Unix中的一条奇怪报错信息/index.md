---
title: β的值将导致“毁灭”：早期Unix中的一条奇怪报错信息
date: '2026-08-12'
tags:
- Unix
- Linux
- terminal
- command
- file
- output
- bell-labs
- Ken Thompson
- Dennis Ritchie
- PDP-7
- PDP-11
- source-code
- code
- character
- ASCII
- server
- machine
- performance
- HTTP
- HTTPS
- IP
- vi
- AI
- development
- programmer
slug: beta-value-leads-to-destruction-strange-error-message-in-ear
---

# β的值将导致“毁灭”：早期Unix中的一条奇怪报错信息

在早期的 Unix 里，有不少今天看来莫名其妙的注释和文字。Unix V5 的 `mv` 命令（用于文件移动或重命名）就隐藏着这样一条不明所以的报错信息：

```
values of β will give rise to dom!
```

英语里没有“dom”这个词，翻译过来大概是：“β的值将导致 dom！”

这句话什么意思呢？dom 是什么？为什么还会出现希腊字母β？

通过挖掘 Unix V5 上 `mv` 命令的源代码，可以看到这样一行代码：

```
write(1,"values of \016B\017 will give rise to dom!\n",37);
```

虽然没有出现希腊字母β，但请注意 `\016` 和 `\017` 这两个特殊字符，它们分别代表 ASCII 控制字符 **SO（Shift Out）** 和 **SI（Shift In）**，用于在不同字符集之间切换。SO 表示进入另一套字符集，SI 表示恢复原来的字符集。

在当时广泛使用的 Model 37 电传打字机上，这两个控制字符可以让打字机进入到一种可选的扩展字符集。于是，中间那个普通的 B，打印出来就成了希腊字母β。

要想触发这条报错信息还是挺简单的，比如试图通过 `mv . dir` 给当前目录重命名：

![为“.”代表的当前目录重命名，就会看到这条报错信息](https://p.ipic.vip/l06tmm.png)

这里使用的是终端模拟器，并不支持通过 SO、SI 切换字符集，因此中间的 `B` 不会显示成 `β`。还有一点值得注意，今天几乎每天都要使用的 `cd` 命令，当时叫作 `chdir`。

若在 Linux 上执行 `mv . dir` 这条命令，报错信息是：`mv: cannot move '.' to 'dir/.': Device or resource busy`。虽然“resource busy”也很让人费解，但好歹有个“cannot”告诉我们不能这么做，“values of β”算是哪门警告。

这就要回到 20 世纪 70 年代初的贝尔实验室了。

1969 年，Ken Thompson 等人在一台闲置的 PDP-7 上开发出了初代 Unix。到了 1970 年，他们希望把 Unix 移植到更强大的 PDP-11 上，但这需要说服管理层投入资金购买这台 65000 美元的机器。于是，他们提出了一个非常**实际的用途**（借口）：把 Unix 发展成一套**文本处理系统**，“赋能”贝尔实验室的专利申请。

![1970年代初，Ken Thompson（坐）和Dennis Ritchie（站）在贝尔实验室的PDP-11旁](https://p.ipic.vip/qckc6a.png)

所以，当时的 Unix，还不是高性能服务器的代表，而是帮助贝尔实验室**写专利的文本处理系统**。据 Dennis Ritchie 回忆，当时实验室六楼有几名打字员通过终端在 Unix 上工作。有一天，有人无意看见作为屏幕的打印纸上孤零零地出现了一句话：

> values of β will give rise to dom!

看起来就像某种神秘的警告。

但大家很快意识到，事情其实没那么玄乎：打字员应该是在打印过程中中断了输出，完整的内容很可能是某个物理学专利中的句子：

> varying values of β will give rise to dom**ain wall movement**

也就是“β的不同取值会导致畴壁运动”之类的描述。而结尾处的 `!`，只是当时使用的 `ed` 编辑器的状态标记，没有警告的意味。

加之当时贝尔实验室正在尝试文本转语音系统，语音系统把“dom!”的读得很特别，听起来像 doom（毁灭）一词。后来，这件事自然成了贝尔实验室程序员们共同珍藏的小趣闻。

于是，原本来自物理学专利申请的只言片语，变成了 `mv` 命令中一句莫名其妙的报错信息，也为 Unix 添加了一枚小彩蛋。

🔚

相关文章