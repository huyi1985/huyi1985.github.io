# Two Little Secrets You Might Not Know About `cd`


In the Unix V0 source code, there’s a label called `chcom`. It’s roughly equivalent to a constant in a modern programming language, and its value is `<ch>`—think of it as `"ch"` in modern notation.

```asm
// https://github.com/DoctorWkt/pdp7-unix/blob/master/src/cmd/sh.s#L411  
  
chcom: <ch>
```

`chcom` is probably short for “**CH**ange directory **COM**mand.”



Opening: When I was just starting out, I said I knew Linux. The interviewer asked which commands I was familiar with. I said, “ls, cd,” and that was the end of that.

Secret 1: cd went by two other names. It wasn’t always called cd.

* PDP-7 Unix V0: ch
* DMR wrote cd as ch. Even DMR couldn’t remember why it was later expanded to chdir, though judging by the code, you’d expect chd.
* The comment at the top of BSD’s s1/sh.c tells all:

%%   /*
   * UC berkeley shell
   *
   * Modified by Bill Joy Oct 14, 1976
   *
   *  library "lib"
   *  cd for "chdir"        ← Explicitly listed as a BSD change
   *  interruptible waits
   *  ... %%
* Unix V7

Secret 2: There’s no executable called cd
* Run `type cd` on Linux today
* Why can’t it be an executable?

----

The Life and Times of cd: Forty Years of Name Drift
  
  Type type cd on Linux and you’ll see: cd is a shell builtin. A command everyone knows, with no executable to show for it? Behind that little surprise is a naming story that spans four decades.

  Chapter 1: It Was Originally Called ch
  
  In 1969, the world’s first Unix ran on a PDP-7. The machine had just 8K words of memory, and the shell Ken Thompson wrote
  was about as bare-bones as you could get: the entire interpreter was only a few hundred lines of assembly. You can still read the original source in the pdp7-unix project.

  To recognize a built-in command, the shell compared the first two characters the user typed. The command for changing directories was stored under a label called chcom:

```
  " src/cmd/sh.s, line 411
  chcom: <ch>
```
  
  `<ch>` is PDP-7 assembly syntax for packing the letters c and h into a single 18-bit word. The matching logic was just four lines:

```
  lac args       " 取命令名的前两个字符
  sad chcom      " 是 'ch' 吗？
  lac args+1
  sad spsp       " 后面是空格？（命令只有两个字符）
  jmp doch       " 是的，执行 chdir
```

So when Unix was born, the command to change directories was ch, not cd or chdir.

By Unix V1, you can find an implementation of chdir in sh.

Dennis Ritchie (DMR) was later asked about this bit of history. He said he couldn’t remember why ch had been expanded to chdir. The code was so old that the details had grown fuzzy.

Then came BSD and Bill Joy.
  
The kernel system call, meanwhile, had been called chdir from the start. It was number 17, and its name never changed. The kernel code (s2.s) in the pdp7-unix and unix-history-repo projects
  is practically identical:

```
  " src/sys/s2.s, line 197
  .chdir:
     jms argname    " 解析路径名
     jms iget       " 读取 inode
     lac i.flags
     and o20        " 检查目录标志位
     sna
     jms error      " 不是目录：报错
     lac ii
     dac u.cdir     " 把 i-number 写入进程的"当前目录"字段
     jmp okexit
```

  That’s it: nine lines. The chdir system call does just two things: it checks that the target is a directory, then updates the process’s u.cdir field.

  This made for a curious split: the kernel called it chdir, while the shell called it ch. The user typed a shell command, and the shell
  called the system call behind the scenes. There was no reason the two names had to match.

  ---
  Chapter 3: The Brief Reign of chdir
  
  A little later, someone wrote another shell (pbsh.s) in the style of the Unix V1 shell. This time, the built-in took its name from the kernel: chdir.

```
  " src/other/pbsh.s, line 474
  chdirstr:
     <ch>;<di>;<r 040     " 'c','h','d','i','r',' ' — 即字符串 "chdir"
```

  To recognize it, the shell compared all three words:

```
  lac argv0
  sad chdirstr      " 前两字符 'ch'？
  lac argv0+1
  sad chdirstr+1    " 再比 'di'？
  lac argv0+2
  sad chdirstr+2    " 再比 'r '？
  jmp changedir     " 全部匹配，执行
```
  So in the PDP-7 era, both ch and chdir were valid commands for changing directories. It just depended on which shell you were using.

  ---
  Chapter 4: Bill Joy Changed It to cd
  
  Fast-forward to 1976. While modifying the Unix shell at the University of California, Berkeley, Bill Joy left a comment that later appeared at the top of BSD’s sh.c:

```
  /*
   * UC berkeley shell
   *
   * Modified by Bill Joy Oct 14, 1976
   *
   *  cd for "chdir"          ← 在这里
   *  interruptible waits
   *  ...
   */
```

  cd for "chdir"—there it is. Joy shortened chdir to cd. Nobody knows why; maybe it just felt natural. And just like that, cd became the standard. It’s still with us today.


## Secret 2: Why cd Isn’t an Executable

  Run this on any Linux system today:

  $ type cd
  cd is a shell builtin

  You won’t find cd in /bin/ or /usr/bin/. That’s not an oversight: a standalone executable can’t do the job.

Think of it like a function parameter: assigning to it doesn’t change the original argument.

  The reason comes down to what the chdir() system call does: it changes only the calling process’s own working directory.

  If cd were a standalone executable, the shell would fork() a child process to run it. The child would call chdir(), successfully switch directories, and then exit().
  But the parent process—the shell itself—would stay exactly where it was.

  That’s a basic rule of process isolation: a child process’s state changes don’t carry back to its parent.

  So cd has to be a shell built-in. The shell process itself must call chdir() to actually change where you are. That was true in 1969,
  and it’s still true in 2026.


  Over forty-odd years, one command went by three names: ch → chdir → cd. In the kernel, system call number 17 was always called
  chdir, and even its implementation barely changed. The name users typed, on the other hand, kept drifting until one little tweak by Bill Joy made it stick.

  That makes cd a rather unusual case in Unix history: its kernel implementation is just nine lines of assembly, it’ll never have a standalone executable that does the same job, and three different people had a hand in naming it at different times. The name we ended up with probably wasn’t the result of anyone giving it a whole lot of thought.

  ---
  Source code: pdp7-unix (the PDP-7 Unix V0 restoration project)


```
How cd and chdir evolved across BSD releases
  
  BSD-1 (1977)—the turning point, before V7

  The comment at the top of s1/sh.c tells all:

  /*
   * UC berkeley shell
   *
   * Modified by Bill Joy Oct 14, 1976
   *
   *  library "lib"
   *  cd for "chdir"        ← 明确列出这是 BSD 的修改
   *  interruptible waits
   *  ...

  The implementation (s1/sh.c:732):
  if (equal(cp1, "chdir") || equal(cp1, "cd")) {
  
  In other words, Bill Joy added cd as an alias for chdir in BSD-1’s /bin/sh on October 14, 1976, about three years before V7 (1979).

  Meanwhile, ashell, another experimental shell shipped with BSD-1, still only had chdir:
  "chdir",  &chngd,  0, 1, 0,   // ashell/sh_func.c — 无 cd

  ---
  BSD release summary
  
  ┌──────────────┬─────────────────────────────┬─────┬───────┬────────────────────────────────────┐
  │ Release      │ Shell                       │ cd  │ chdir │ File                               │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-1 (1977) │ /bin/sh (V6, mod. Bill Joy) │ ✅  │ ✅    │ s1/sh.c:732                        │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-1        │ ashell                      │ ❌  │ ✅    │ ashell/sh_func.c:17                │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-2 (1978) │ csh                         │ ✅  │ ✅    │ src/csh/sh.init.c:62-63             │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-3 (1979) │ csh                         │ ✅  │ ✅    │ usr/src/cmd/csh/sh.init.c:67-68     │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4 (1980) │ sh (inherited from V7)      │ ✅  │ ✅    │ usr/src/cmd/sh/msg.c:112,127        │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4        │ csh                         │ ✅  │ ✅    │ usr/src/cmd/oldcsh/sh.init.c:67-68  │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4.2+     │ csh                         │ ✅  │ ✅    │ csh.1 man page lists both together │
  └──────────────┴─────────────────────────────┴─────┴───────┴────────────────────────────────────┘

  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4 (1980) │ sh (inherited from V7)      │ ✅  │ ✅    │ usr/src/cmd/sh/msg.c:112,127        │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4        │ csh                         │ ✅  │ ✅    │ usr/src/cmd/oldcsh/sh.init.c:67-68  │
  ├──────────────┼─────────────────────────────┼─────┼───────┼────────────────────────────────────┤
  │ BSD-4.2+     │ csh                         │ ✅  │ ✅    │ csh.1 man page lists both together │
  └──────────────┴─────────────────────────────┴─────┴───────┴────────────────────────────────────┘

  ---
  Conclusion

  - BSD didn’t wait around for V7 to bring it cd. Bill Joy independently added cd to BSD’s
  /bin/sh in October 1976 and explicitly wrote "cd for chdir" in the change log.
  - Starting with BSD-2, csh (the C shell) supported both cd and chdir as built-ins.
  - BSD-4 inherited the Bourne shell from V7. The two lines took different routes to the same result: cd as the primary command, with chdir kept as a compatibility alias.
```