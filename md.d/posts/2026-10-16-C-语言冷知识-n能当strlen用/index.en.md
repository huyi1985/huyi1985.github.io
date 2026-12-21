# C Trivia: Can `%n` Double as `strlen`?

When it comes to finding the length of a string in C, most people think of `strlen()` first. But tucked away in `printf()` is a rather unassuming format specifier: `%n`. It doesn’t print anything. Instead, it stores the number of characters printed so far in a variable.

As the code in Figure 1 shows, `printf()` first prints the 12 characters in “Hello World!” When it reaches `%n`, it stores the running character count of 12 in the variable `n`.

`%n` dates back at least to 1988, when the second edition of K&R’s *The C Programming Language* documented it in Appendix B. It was probably meant for aligning text. When printing a table, for instance, the first few columns might vary in width. Knowing how many characters have already been printed on a line lets you work out how many spaces to add so the remaining columns line up.

The catch is that C doesn’t specify the order in which function arguments are evaluated, so the code in Figure 2 can’t reliably get the length.