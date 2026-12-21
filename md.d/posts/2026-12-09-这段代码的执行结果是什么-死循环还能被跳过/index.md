---
title: 这段代码的执行结果是什么？死循环还能被跳过？
date: '2026-12-09'
tags:
- 指令
- 输出
- C++
- 代码
- 编译器
- 函数
- include
- main
- 循环
- 优化
- IP
- nc
- AI
- 编译
---

# 这段代码的执行结果是什么？死循环还能被跳过？


```cpp
#include <cstdio>

int main() {
    while (true);
}

void unreachable() {
    std::puts("Hello World");
}
```

如图 1 所示，`main()` 函数里只有一个什么都不做的死循环，而 `unreachable()` 没有任何地方调用。

可在特定环境下（本例使用 Clang 18 编译，并启用 `-O2` 优化选项），程序的执行结果竟然是输出“Hello World”。

这是因为 C++标准（本例是 C++20）对死循环有一条特殊规则：如果一个循环算了半天还永远不会结束，计算结果又没人用，即没有任何作用，那就直接删除。

图 2 的汇编代码更直观地展示了这条规则带来的后果。`main` 这个标签底下，一条指令都没有，顺着往下再走一步，正好踩进隔壁的 `unreachable` 里。

```asm
main:
unreachable():
        lea     rdi, [rip + .L.str]
        jmp     puts@PLT
```


编译器的诡异行为是不是有点像 AI 的幻觉？
