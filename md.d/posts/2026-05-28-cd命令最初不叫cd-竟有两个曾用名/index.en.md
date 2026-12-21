# `cd` wasn't always called `cd`—it had two previous names

When I was fresh out of school and looking for a job, an interviewer asked me, “Are you familiar with Linux? Which commands do you use most often?”

I thought for a moment: `ls`, `cd`…

And… that was all I had.

To the interviewer, `cd` was probably one of the commands in the Unix world least worth mentioning. It doesn't do calculations, process text, or tell you anything about how the system is running. Its job is simple enough to sum up in two words: **change directories**.

It wasn't until more than a decade later, when I started digging through early Unix source code, that I stumbled on the **years-long story of how this command got its name**. I'd been typing it dozens, if not hundreds, of times a day, and it turned out `cd` hadn't started out as `cd` at all. It had gone by two other names.

## The first name: `ch`

Let's go back to 1968. That was the year the Multics project, on which Bell Labs had pinned high hopes, was declared a failure.

With time on their hands, a group of young engineers including Ken Thompson and Dennis Ritchie started tinkering with an idle PDP-7 minicomputer. All they wanted at first was to get a game called *Space Travel* running on it. But things soon went well beyond playing a game. To get the program working, they had to build a toolchain and a system environment from scratch. The infrastructure they cobbled together to run the game gradually grew into the beginnings of a full-fledged operating system: the original Unix.

That first version of Unix already had the hierarchical directory structure we know today. To enter a directory—or, more precisely, to change the current working directory—Ken Thompson came up with an exceedingly simple command: `ch` (with an h, not a d).

`ch` presumably took its name from “**CH**ange directory.” Here's what the `ch` command looked like in action on Unix V0:

🎬

In other words, the `cd` command we know today was originally called `ch`.

## The second name: `chdir`

For all its simplicity, `ch` relied on a system call named `chdir`. A system call is how a user program talks to the operating system kernel. Even something as basic as changing the current directory requires the kernel to do the work, and `chdir` is the system call that makes it happen.

Perhaps it was just a matter of making the names match, but during the development of Unix V1 (around 1971), `ch` was renamed `chdir`. As for why exactly, the details have faded with time.

Even Dennis Ritchie, one of the creators of Unix, later admitted he couldn't remember why the name had changed. All he left us was this offhand aside:

> Incidentally, _chdir_ was spelled _ch_; why this was expanded when we went to the PDP-11 I don't remember.

“By the way, `chdir` was originally written as `ch`. I don't remember why we spelled it out when we moved to the PDP-11.”

![Dennis Ritchie (standing) and Ken Thompson (seated) in front of a DEC PDP-11 computer at Bell Labs](img1.webp)

Whatever the reason, the change gave `cd` its **second previous name**: `chdir`.

## // cd for "chdir"

Fast-forward to **1976**.

As Unix went from a research project to commercial software, its copyright and licensing restrictions grew more complicated. Against that backdrop, the University of California, Berkeley began developing its own Unix variant, which would become the well-known BSD branch.

A young Bill Joy was leading the early development of **BSD Unix**. One of the most active system developers, he kept modifying and rewriting the shell, steadily changing how users interacted with Unix. Along the way, he left **a single line of commentary** that gave us the first explicit record of `cd` as shorthand for `chdir`:

```c
/*
 * UC berkeley shell
 *
 * Modified by Bill Joy Oct 14, 1976
 *
 *  library "lib"
 *  cd for "chdir"
```

There it is, plain as day:

```
cd for "chdir"
```

So it was in the days of the BSD shell that Bill Joy “invented” the name `cd`. Maybe it was just a practical engineering decision: shorter, easier to type, and a few fewer keystrokes.

From there, `cd` gradually spread beyond the BSD world and became the de facto standard name.

Meanwhile, the “official” Unix at Bell Labs kept evolving. Unix V6 appeared around **1975**, followed by the more influential Unix V7 in **1979**. Bell Labs Unix and BSD were beginning to borrow ideas from each other, and Unix V7 officially introduced `cd` as an alias for `chdir`.