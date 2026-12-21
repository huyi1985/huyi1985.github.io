# Why are there six characters between A–Z and a–z in ASCII?

Have you ever wondered why the uppercase and lowercase letter ranges in ASCII **aren’t right next to each other**?

In other words, `A–Z` isn’t immediately followed by `a–z`. There are **six symbols** in between: `` [ \ ] ^ _ ` ``.

![Why aren’t the uppercase and lowercase letter ranges right next to each other?](img1.png)

Why did the designers lay it out this way?

Let’s start by comparing the ASCII codes for two pairs of uppercase and lowercase letters:

```
A = 65 = 0100 0001  
a = 97 = 0110 0001
           ^

B = 66 = 0100 0010  
b = 98 = 0110 0010
           ^
```

Spot the pattern?

In binary, an uppercase letter and its lowercase counterpart **differ by just one bit**. And it’s always the same bit.

Now look at the difference:

```
97(a) - 65(A) = 32
98(b) - 66(B) = 32
```

**The difference is always** `32`, which is `0010 0000` in binary. Notice that the lone `1` is right where the uppercase and lowercase codes differ.

Here comes the answer!

How many letters are in the English alphabet? `26`.

`32 - 26 = 6`. And isn’t six exactly how many symbols fill the gap between the two ranges?

You can switch case by adding or subtracting `32`, of course. But **the clever part** about leaving room for those six characters is that you can use more efficient **bitwise operations** instead:

- Convert to lowercase with `| 32`, for example: `65 ('A') | 32 = 97 ('a')`
- Convert to uppercase with `c & ~32`, for example: `97 ('a') & ~32 = 65 ('A')`
- Toggle case with `c ^ 32`, for example: `97 ('a') ^ 32 = 65 ('A')` or `65 ('A') ^ 32 = 97 ('a')`

![Using more efficient bitwise operations to switch between A and a](img2.webp)

In the C standard library, `libc`, though, case conversion doesn’t rely on bitwise tricks like `| 32` or `& ~32`. It takes a more direct approach: a table lookup.

![The implementation of toupper() in libc](img3.png)

Take `toupper()`, for example. The idea is straightforward: use the input character `c` as an array index and look up its uppercase equivalent in a prebuilt mapping table. Here’s an excerpt from that table, the `_nl_C_LC_CTYPE_toupper[384]` array:

```c
const uint32_t _nl_C_LC_CTYPE_toupper[384] attribute_hidden =
{
  /* 0x80 */ 0x80, 0x81, 0x82, 0x83, 0x84, 0x85, 0x86, 0x87,
  ... ...
  /* 0x60 */ 0x60, 0x41, 0x42, 0x43, 0x44, 0x45, 0x46, 0x47,
  /* 0x68 */ 0x48, 0x49, 0x4a, 0x4b, 0x4c, 0x4d, 0x4e, 0x4f,
  /* 0x70 */ 0x50, 0x51, 0x52, 0x53, 0x54, 0x55, 0x56, 0x57,
  /* 0x78 */ 0x58, 0x59, 0x5a, 0x7b, 0x7c, 0x7d, 0x7e, 0x7f,
  /* 0x80 */ 0x80, 0x81, 0x82, 0x83, 0x84, 0x85, 0x86, 0x87,
  /* 0x88 */ 0x88, 0x89, 0x8a, 0x8b, 0x8c, 0x8d, 0x8e, 0x8f,
  ... ...
};
```