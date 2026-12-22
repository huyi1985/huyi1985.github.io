# The Python 3.14 Easter Egg

**Create a virtual environment** with Python 3.14, and you’ll find the usual files, like `python3` and `python3.14`, in its `bin` directory. But there’s also a surprise: a file named `𝜋thon`.

![](img1.png)


```bash
/tmp/venv/bin$ ll
total 72
...
-rwxr-xr-x  1 user  user   290B Mar  5 10:57 pip3.14*
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python@ -> python.exe
lrwxr-xr-x  1 user  user    60B Mar  5 10:57 python.exe@ -> /Users/user/Documents/code/src/cpython/build/gil/python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python3@ -> python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python3.14@ -> python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 𝜋thon@ -> python.exe
```

It turns out `𝜋thon` is just a symlink to `python.exe`. It’s a Python 3.14 Easter egg, of course: **3.14 gives you the first three digits of 𝜋, and the `Py` in Python sounds just like “pi.”**

![](img2.png)

Python isn’t the only piece of software to tip its hat to the mathematical constant **π**. Another is **TeX**, the typesetting system created by computer science legend Donald Knuth, which ties its version numbers to 𝜋.

TeX 3.0 was released in 1990, and each update since then has brought its version number closer to π: 3.1, 3.14, 3.141, 3.1415… That means TeX will never reach 4.0. It’ll just keep getting closer to π—a neat way to express the idea of perfection as a limit.

Of course, this isn’t the first time the Python community has had a little fun. Try `import this` and `import antigravity` for a couple more Easter eggs.

![](img3.png)