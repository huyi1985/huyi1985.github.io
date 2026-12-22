# Remember That PHP Bug From Over a Decade Ago Where 0x00+2=4?

Over a decade ago, back when “PHP is the best language” could still start an argument and PHPCon was still held in Shanghai, I remember coming across a hexadecimal addition bug where `0x00+2=4` (https://bugs.php.net/bug.php?id=61095).

![](img1.png)

Back then, CRUD seemed to be all there was to programming, and rolling your own PHP MVC framework—not even writing a PHP extension in C—felt like the pinnacle of PHP engineering. As Redis creator antirez griped in a blog post titled “What we lost (now that web programming is mainstream)”:

> It was mostly a boring task about constructing web interfaces with a DB as back end, and the actual data processing (that's the computer science part of algorithms and great code) was minimal. ... The most interesting thing remains to write a framework :) (this is why there are so many frameworks around, people like to write them more than actual applications)……
>
> —— http://oldblog.antirez.com/post/what-we-lost.html 2008-04-20
>
> (In web development,) most of the work was building web interfaces backed by a database, which was pretty boring. There was hardly any actual data processing (the part with algorithms and good code, the part that actually counts as computer science). The most interesting thing was writing a framework :) (which is why there are so many frameworks: people would rather write them than write actual applications)…

With that warped perspective, I had little motivation to dig into the cause of the bug. Coming back to it today, I found it was actually pretty interesting.

## TL;DR

Here’s what happens. In the expression `0x00+y`, when there are no spaces on either side of `+`, the whole expression is first misread as a hexadecimal number `y`. Then the `y` after the `+` is read again, correctly, as a decimal number. The result is `y (hexadecimal) + y (decimal)`. That’s how you end up with `0x00+2 -> 2 (hexadecimal) + 2 (decimal) = 4`. The screenshot below shows more examples.

![](img2.png)

## A Closer Look

First, let’s find out which versions were affected. On https://onlinephp.io/, select these five versions:

* 5.1.6
* 5.2.17
* 5.3.0
* 5.3.10
* 5.3.11

Then run `echo 0x00+2, PHP_EOL;`.

![](img3.png)

As you can see, the bug affected versions 5.3.0 through 5.3.10. It stuck around for almost three years, from 2009-06-30 to 2012-04-25, before being fixed in 5.3.11. The older 5.1.x and 5.2.x releases didn’t have it, though. So what changed in 5.3.0?

> I couldn’t get hold of the PHP 5.3.0 tarball, so I’ll look at 5.3.4 instead.

My first guess was that the lexer’s rule for recognizing hexadecimal numbers had changed. So I compared the relevant lexer code in 5.2.17 and 5.3.4:

![](img4.png)

Apart from the line numbers, the code was exactly the same!

In 5.3.4, though, there were two extra lines where `HNUM` was defined:

```c
/*!re2c
re2c:yyfill:check = 0;
```

This tells us that 5.3.4 used re2c as its lexer generator. And judging by the `.l` extension on `zend_language_scanner.l`, the file containing this code, earlier versions of PHP probably used lex or flex.

Sure enough, the 5.3.0 ChangeLog says that this was the release in which PHP switched from flex to re2c.

> Replaced all flex based scanners with re2c based scanners. (Marcus, Nuno, Scott)
> —— https://www.php.net/ChangeLog-5.php#5.3.0

That’s probably where things went wrong. Let’s fire up gdb and step through the code that parses hexadecimal numbers.

In 5.2.17, the hex string `hex` starts out as `"00"`, and its length `len` is `2`. That’s right: strip the leading `"0x"` from `"0x00"` and you’re left with `"00"`, a string of length `2`.

![](img5.png)

The `while` loop then strips all the leading zeroes, leaving `hex` as an empty string and `len` at 0. Converting it to an integer with `strtol()` gives 0, as you’d expect. Everything looks fine.

In 5.3.4, however, the same code produces a different result.

![](img6.png)

Notice that after the switch to re2c, `hex` no longer starts out as just `"00"`. It points to `"00"` followed by everything through the end of the line: `+2, PHP_EOL;\n`. The initial value of `len` is still correct: `2`. The problem is the initial value of `hex`. Once the `while` loop strips the leading zeroes, `hex` is no longer an empty string. It’s `"+2, PHP_EOL;\n"`.

Although `"+2, PHP_EOL;\n"` isn’t made up entirely of digits, `strtol()` converts as much of the start of the string as it can, accepting an optional sign and stopping at the first character that isn’t a valid digit. In other words, `strtol("+2, PHP_EOL;\n") = 2`. That’s why `0x00 + 2 = 4` overshoots the correct answer by 2.

Once the problem was clear, the fix was easy. In 5.3.11, an `if (len == 0)` check was added before the call to `strtol()`.

![](img7.png)

One question remains: how can the same assignment, `char *hex = yytext + 2;`, give `hex` a different initial value? It turns out `yytext` is a macro that resolves to the `yy_text` field of `struct _zend_php_scanner_globals`.

In the re2c-based 5.3.x releases, the `yy_text` field is set to `YYCURSOR`, which points to the first character of the matched token in the input string. In the earlier flex-based releases, flex maintains the value of `yy_text`: it’s a string containing all the characters in the token, terminated by a null character `\0`.

So the switch from flex to re2c introduced the bug. The underlying difference was how the two tools returned a matched token: did you get a pointer to the first character, or a whole null-terminated string? The `struct _zend_php_scanner_globals` struct and the macros looked like an abstraction layer that would hide the difference, but they didn’t. The developers still had to use `yyleng` to check for the edge case.

---

Not long after the `0x00+2=4` bug was fixed (2012-02-24), PHP 5.4.0 was about to come out. Version 5.4.0 added support for binary literals such as `0b001010`, so the bug made an encore in a new guise (https://bugs.php.net/bug.php?id=61225): this time, 0b0+1=2.


![](img8.bmp)

---

## References

https://bugs.php.net/bug.php?id=61225

http://www.linuxeden.com/html/news/20120223/120628.html Bug #61095 - PHP caught bungling basic addition!

## zend_language_scanner

### 5.2.17

```c
./Zend/zend_language_scanner.c:16:#define yytext zendtext
./Zend/zend_language_scanner.c:311:#define yytext SCNG(yy_text)

```

### 5.3.x

```
./Zend/zend_ini_scanner.l:311:	SCNG(yy_text) = YYCURSOR;
```


## lex vs re2c: Parsing Hexadecimal Numbers in the Input

lex

```l
%{
// 使用 flex 识别标准输入中的十六进制数
// $ sudo apt install flex
// $ flex lex_hex.l && gcc -ll -o lex_hex lex.yy.c
// $ echo "<?php echo 0x00+2, 0x00+0x02" | ./lex_hex

#include <stdio.h>      /* printf */
#include <stdlib.h>     /* strtol */
%}

%option noyywrap

HNUM	"0x"[0-9a-fA-F]+

%%
.      { /* ignore all other characters */ }

{HNUM} {
printf("Found hex: 0x%lx(%ld)\n", strtol(yytext, NULL, 16), strtol(yytext, NULL, 16));
}

%%

```

re2c

```

```