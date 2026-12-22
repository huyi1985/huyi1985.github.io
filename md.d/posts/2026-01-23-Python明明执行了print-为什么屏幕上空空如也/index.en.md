# Python Ran `print`, So Why Is the Screen Blank?

Take a look at this bit of Python and guess what happens when you run it.

```python
# python3 hello.py
import time

print("Hello World")
time.sleep(10)
```

This code is about as simple as it gets, so you can probably guess what happens. But what if you run it like this?

```bash
$ python3 hello.py | tee
```

The `tee` command **writes the previous command’s output to both a file and standard output**, so you can watch the results in your terminal while saving them. If you don’t give `tee` a filename, it passes its input through unchanged, like a “transparent pipe.”

So what happens? Let’s take a poll.

> [Poll]
> What happens when you run this command?
> "Hello World" never appears on the screen.
> "Hello World" appears on the screen immediately.
> "Hello World" appears on the screen after 10 seconds.

What if I add `end=""` to `print("Hello World")`, making it `print("Hello World", end="")`? What happens then?

The culprit is **output buffering**.

In a nutshell, **standard output (stdout) has two buffering modes**:

- **Line buffering (line-buffered)**: Output only gets flushed to the terminal when it contains a newline (`\n`) or the buffer fills up. When stdout is connected to a terminal, it’s usually line-buffered by default, so `"Hello World\n"` shows up immediately. With `end=""`, though, you won’t see the output from `print()` until 10 seconds later.
- **Block buffering (fully buffered)**: Output accumulates in a buffer and gets written out all at once when the buffer fills up or the program exits. If `stdout` is redirected to a pipe or file (with `| tee` or `| grep`, for example), Python **automatically switches to block buffering**. So even after `print("Hello World")` has finished running, you won’t see the output until the buffer fills up, the program exits, or you call `flush()` yourself.

You can check the buffering mode with the following code:

![Python code compares immediate Hello World output with a ten-second delay when piped to tee](img1.png)

```python
import sys
import time

print("Hello World")
time.sleep(10)

# 是否是终端
print("isatty:", sys.stdout.isatty())
# 是否行缓冲模式？
print("line_buffering:", getattr(sys.stdout, 'line_buffering', None))

╔════════════════════════╦════════════════════════════╗
║ # 单独执行              ║ # 使用管道执行               ║
║ # $ python3 hello.py   ║ # $ python3 hello.py | tee ║
║ # Hello World          ║ # (...⏰ 10秒后)            ║
║ # (...⏰ 10秒后)        ║ # Hello World              ║
║ # isatty: True         ║ # isatty: False            ║
║ # line_buffering: True ║ # line_buffering: False    ║
╚════════════════════════╩════════════════════════════╝
```

Block buffering is there for efficiency, but sometimes it’ll drive you up the wall. Run `python xxx.py` on its own and you see exactly what you expect. But as soon as you pipe the output through `grep` to filter it, or use `| tee result.log` to watch the results live while saving them to `result.log`, block buffering kicks in and the screen can stay blank for ages. Your first thought is usually, “There’s a bug in the script, right?!” So you start poring over the code, heading farther and farther down the wrong path.

The fix is simple: add `flush=True` to `print()`, or run Python with the `-u` flag to put it in `unbuffered` mode:

```bash
$ python3 -u xxx.py | tee result.log
```

----

It just occurred to me that PHP programmers apparently don’t have to worry about this whole “block buffering” business: `echo` prints right away.

Try writing a “Hello World” program in a language you know and piping its output through `tee`. Does your screen stay blank for a while too?

----

```
fileno(0x7fee31adb780)                                                                                             = 1
fileno(0x562873c194e0)                                                                                             = 3

write(1, "Hello World", 11Hello World)                                                                                        = 11
fflush(0x7fee31adb780)                                                                                             = 0
write(1, "\n", 1
)                                                                                                  = 1
fflush(0x7fee31adb780)                                                                                             = 0
sleep(10)                                                                                                          = 0
fclose(0x562873c194e0)
```