# The “Hidden” Command in Early Unix: glob

On Unix-like systems, most commands (executables) live in directories such as `/bin`, `/sbin`, `/usr/bin`, and `/usr/sbin`. The `/etc` directory, on the other hand, is mainly for system and application configuration files.

But would you believe that early Unix actually kept a command in `/etc`?

Suppose your current directory contains `x.c`, `y.c`, `z.c`, and `Makefile`. If you wanted to count the lines in all the C source files, you’d probably type `wc -l *.c` without a second thought, right?

The `*` wildcard is so handy that we rarely stop to ask a deeper question:

When you type `*.c`, **who** expands it to `x.c y.c z.c`?

Or put another way, does every command (`ls`, `wc`, `cp`, `rm`, and so on) really need its own code to handle `*.c`—scanning the directory and matching filenames one by one?

Don’t reinvent the wheel! That’s a rule of thumb in software development. **Today**, it’s the **shell** that expands wildcards. That’s why you often see `bash -c "command"` in configuration files for various tools: it lets the shell handle the wildcards.

But in the **early days of Unix**, things were quite different. Computers were limited: the PDP-7 and PDP-11 had very little main memory, and user programs had a measly few kilobytes to work with. The “heavy lifting” of wildcard expansion wouldn’t fit in the shell, so it was handed off to a small standalone program called **`glob`**.

That command we mentioned at the start—the one that didn’t live in a `bin` directory—was `/etc/glob`. The name “glob” is short for “global.”

![The glob entry in the Unix V6 Programmer’s Manual](img1.webp)

If you typed `wc -l *.c` into a Unix terminal in the 1970s, what the system actually ran was equivalent to:

```bash
glob wc -l *.c
```

`glob` would first scan the current directory for files matching the pattern `*.c`—`x.c`, `y.c`, and `z.c`—then pass those filenames to `wc` as arguments. In other words, it checked each filename against the wildcard pattern and handed the matches to the command it was about to run:

```bash
glob wc -l *.c 
# → wc -l x.c y.c z.c
```

Here’s a snippet of the source code for `glob` in Unix V6.

![A snippet of the glob source code in Unix V6](img2.webp)

Two functions do most of the work: `expand()` (line 45) and `execute()` (lines 50–53). `expand()` scans the current directory, collects the filenames that match the wildcard, and stores them in `ava` starting at index 2. Meanwhile, `ava[1]` holds the command itself, such as `wc` or `rm`. Then `execute()` runs the command via the `execv()` system call.

You can think of `glob` as **a helper that expands wildcards for the shell**. In those early days of tight memory budgets, it was effectively another kind of **preprocessor** on Unix.

Unix had quite a few preprocessors at the time. One example was `cfront`, from the earliest version of C++, which you can think of as an object-oriented preprocessor for C. Another was the `bc` calculator, which can be seen as a preprocessor for `dc`, whose postfix notation isn’t exactly intuitive for newcomers.

As machines get more powerful and preprocessors mature into reliable tools, their features tend to get folded into the main program, and the preprocessors themselves disappear. That’s what happened to `glob`: the shell eventually absorbed it, and wildcard expansion became a built-in feature.

Today, languages such as Python, Go, and Ruby still offer a function called `glob()`. Turning a pattern into a list of matching filenames is called **“globbing”**, another term derived from “glob.”

----

When I was a kid just learning DOS, I figured the more stuff a command printed on the screen, the more of a computer whiz I looked like. Ideally, I’d hit Enter and letters and symbols would come pouring down like a waterfall, filling the screen.

My favorite command for showing off was `dir *.*`. Even when I knew all I had to do to start a game was type `play` or `run`, I’d still run `dir *.*` first, just for effect.

🔚 And now, a little game to unwind!