# What does this code print? Can an infinite loop be skipped?

As shown in Figure 1, `main()` contains nothing but an infinite loop that does absolutely nothing, and `unreachable()` is never called.

![main() contains nothing but an infinite loop that does nothing, and unreachable() is never called](img1.png)

And yet, under the right conditions (here, compiling with Clang 18 and `-O2` optimization), the program somehow prints “Hello World”.

That’s because the C++ standard (C++20 in this example) has a special rule for infinite loops: if a loop crunches away forever and nobody uses the result—in other words, it has no observable effect—the compiler can just throw it out.

![The assembly makes the effect of this rule easier to see](img2.webp)

The assembly in Figure 2 makes it easier to see what happens. There isn’t a single instruction under the `main` label. Take one more step and you land right in `unreachable`, next door.

Doesn’t this bit of compiler weirdness feel a little like an AI hallucination?

🔚