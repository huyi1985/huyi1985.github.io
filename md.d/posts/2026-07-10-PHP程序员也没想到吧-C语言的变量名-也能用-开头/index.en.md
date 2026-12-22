# Bet You Didn’t See This Coming, PHP Programmers: C Variable Names Can Start with $ Too

To PHP programmers, `$` might seem like a trademark of their language: after all, every variable name has to start with one.

Meanwhile, college freshmen cracking open Tan Haoqiang’s textbook to learn C as their first programming language will probably hear this in lesson one: variable names (identifiers) can contain only letters, digits, and underscores.

And yet the following C code will **most likely** compile just fine:

![C code sets integer $foo to 10 and prints it with printf](img1.png)

```c
#include <stdio.h>

int main(void) {
    int $foo = 10;
    printf("foo = %d\n", $foo);
}
```

Compile it with `gcc dollar.c` and it goes through without a single warning. The program prints `foo = 10` as expected. So `$foo` is a perfectly valid identifier here, and putting `$` right at the front is no problem.

Why “most likely”? Because we’re using GCC (the **G**NU **C**ompiler **C**ollection, the default compiler in the Linux world), which has an option called `-fdollars-in-identifiers` that controls **whether `$` can appear in identifiers**. It’s enabled by default, so `$` can go not only at the beginning, as in `$foo = 10;`, but anywhere in the identifier.

Add `-fno-dollars-in-identifiers` when compiling, though, and you’re right back in textbook C. The compiler takes one look at `$foo` and hits you with `error: stray ‘$’ in program`.

The C standards committee originally limited identifiers to letters, digits, and underscores. But GCC was never meant to be **just “an ISO-standard C compiler”**. It was built to serve the entire Unix / GNU toolchain.

In the world of assemblers and linkers, symbols like `foo$bar` aren’t unusual, and internal symbols generated during linking often contain `$` too. If C code needs to refer directly to one of those low-level symbols (say, `extern int foo$bar;`), **the lexer has to recognize** `$` in the first place. So GCC did away with that restriction and let everyone use `$`.

In the GCC source code, you can see the lexer stepping through the input one character at a time. When it hits a `$`, it checks the `dollars_in_ident` flag. If the flag is true, the lexer adds `$` to the identifier it’s building. If it’s false, the lexer treats `$` as an unrecognized character and immediately hits `return false`, which leads to an error.

![GCC’s lex.cc with the dollars_in_ident check highlighted](img2.webp)

Incidentally, the `$` at the start of a PHP variable name (though some would argue it isn’t part of the name itself) has a special name in programming languages: a **sigil**. The word originally meant a symbol imbued with magical power.

Larry Wall, the creator of Perl, borrowed the term for symbols that go in front of variable names to indicate their type or scope. In Perl, `$scalar`, `@array`, and `%hash` use different sigils to distinguish different data structures. PHP inherited the convention but went with `$` for every variable.

🔚