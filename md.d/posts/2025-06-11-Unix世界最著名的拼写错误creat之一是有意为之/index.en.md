# Was `creat`, one of Unix’s most famous typos, deliberate?

One of the best-known typos in the Unix world is probably `creat()`, the system call that’s missing an “e” at the end.

Today I came across a clue that suggests it wasn’t the programmers’ English that was lacking. It was bytes.

In the source code for an early version of the `touch` command (Unix V7, in this case), the label is spelled correctly: `create:`!

In the 1970s, Unix was still a scrappy little system that had just moved from the PDP-7 to the PDP-11. Memory was scarce, tape space was tight, and every line of kernel code had to earn its keep. Everything had to be short and sweet. And so `creat()` was born—a penny-pinching version of `create()` that saved itself an “e”.

Run `man 2 creat` on Linux or macOS today and you’ll still find it there, though it’s since been folded into `open()` and become a historical footnote.