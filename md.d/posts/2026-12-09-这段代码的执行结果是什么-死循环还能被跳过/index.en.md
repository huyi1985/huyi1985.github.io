# What Does This Code Print? Can It Really Skip an Infinite Loop?


```cpp
#include <cstdio>

int main() {
    while (true);
}

void unreachable() {
    std::puts("Hello World");
}
```

As shown in Figure 1, `main()` contains nothing but an infinite loop that does nothing, and `unreachable()` is never called.

But under certain conditions (in this example, compiling with Clang 18 and `-O2` optimization), the program somehow prints “Hello World”.

That’s because the C++ standard (C++20 in this example) has a special rule for infinite loops: if a loop keeps churning forever and nobody uses the results—in other words, it has no observable effect—the compiler can just throw it away.

The assembly in Figure 2 makes the consequences of that rule easier to see. There isn’t a single instruction under the `main` label. Execution just falls straight through into its next-door neighbor, `unreachable`.

```asm
main:
unreachable():
        lea     rdi, [rip + .L.str]
        jmp     puts@PLT
```


Doesn’t this bizarre compiler behavior feel a bit like an AI hallucination?