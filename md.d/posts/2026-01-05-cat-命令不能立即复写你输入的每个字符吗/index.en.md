# Why doesn’t `cat -` immediately echo every character you type?

Suppose you enter

```bash
cat -
```

or just run it without any arguments:

```bash
cat
```

Then you press a few letter keys, say `abcde`. What will show up on the screen?

`cat -` and `cat` both read from standard input (the keyboard) and write what they read to the screen unchanged. In other words, they echo your input.

So will you see `aabbccddee`?

![White cat silhouette and terminal prompt on black above red text reading “The cat command](img1.png)

Let’s find out.

It turns out that **each character you type appears on the screen only once**. `cat` doesn’t immediately print a second copy of each character, as if your finger had lingered on the key long enough to type it twice.

Once you press Enter ⏎, though, the whole line you just typed appears again on the next line.

So what’s going on?

## The reason: Canonical Mode

Linux terminals have two input modes.

The first is **canonical mode**, also known as **line-buffered mode**. In this mode, the kernel buffers your input, and the program (or process) doesn’t receive the whole line until you press Enter ⏎. This is the default for most terminals. It lets you use Backspace ⌫ to fix typos before sending the line to the program all at once.

The second is **non-canonical mode**, which does away with line buffering. Each character can be passed to the program as soon as you type it, so the program can respond in real time. That’s handy in games, for example, where a keypress might move your character.

When you run `cat -`, the terminal is **in canonical mode by default**. It buffers each character and only hands the complete line to `cat` when you press Enter ⏎. That’s why `cat` doesn’t immediately print a second copy of each letter you type.

## How can you make `cat -` echo each character as you type?

Switch the terminal to **non-canonical mode** with the following command, then run `cat -` again:

```bash
$ stty -icanon
$ cat -
aabbccddeeffgg^C
```

Now the characters appear in pairs: the first character in each pair is the one you typed, and the second is the copy printed by `cat`.

Don’t forget to restore the terminal’s default setting:

```bash
$ stty icanon
```