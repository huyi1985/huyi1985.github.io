# What does this code output? Can an infinite loop just be skipped?


```cpp
#include <cstdio>

int main() {
    while (true);
}

void unreachable() {
    std::puts("Hello World");
}
```

As Figure 1 shows, `main()` contains nothing but an infinite loop that does absolutely nothing, and `unreachable()` is never called.

And yet, under the right conditions (Clang 18 with `-O2` in this example), the program actually prints “Hello World.”

That’s because the C++ standard (C++20 in this example) has a special rule for infinite loops: if a loop keeps crunching away forever and nobody uses the results—in other words, it has no effect—the compiler can just throw it out.

The assembly in Figure 2 makes the consequences of that rule easier to see. There isn’t a single instruction under the `main` label. Take one more step and you land right next door in `unreachable`.

```asm
main:
unreachable():
        lea     rdi, [rip + .L.str]
        jmp     puts@PLT
```


Doesn’t this bizarre compiler behavior feel a bit like an AI hallucination?