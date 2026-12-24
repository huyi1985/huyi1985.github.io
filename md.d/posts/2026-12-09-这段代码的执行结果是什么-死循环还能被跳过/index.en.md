# What Does This Code Do? Can an Infinite Loop Really Be Skipped?


```cpp
#include <cstdio>

int main() {
    while (true);
}

void unreachable() {
    std::puts("Hello World");
}
```

As Figure 1 shows, `main()` contains nothing but an infinite loop that does nothing, and `unreachable()` isn’t called anywhere.

And yet, under the right conditions (in this case, Clang 18 with `-O2` optimization enabled), the program actually prints “Hello World”.

That’s because the C++ standard (C++20 in this example) has a special rule for infinite loops: if a loop can keep churning away forever without producing a result anyone uses—in other words, if it has no effect—the compiler can just delete it.

The assembly in Figure 2 makes the consequences of that rule easier to see. There isn’t a single instruction under the `main` label. Take one more step and you fall straight into `unreachable` next door.

```asm
main:
unreachable():
        lea     rdi, [rip + .L.str]
        jmp     puts@PLT
```


Doesn’t this bizarre compiler behavior look a little like an AI hallucination?