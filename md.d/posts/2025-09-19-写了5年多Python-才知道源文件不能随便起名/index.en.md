# It Took Me 5+ Years of Writing Python to Learn That Filenames Matter

It was time to decide what to have for lunch again. I was already sick of every restaurant near work, but skipping lunch wasn’t an option. So I decided to write a little program and let Python pick my lunch at random.

I created a source file called `random.py` (**remember that filename!**) and typed `import random` without a second thought. I remembered that the `random` package had a function that returns a random integer in `[a, b]`. It was called `randint()`, right?

On the next line, I typed `print(`, and my AI assistant promptly suggested `random.randint(0, 100))`. I hit Tab to accept the autocomplete, opened a terminal, typed `python3.11 random.py`, and hit Enter…

And got an error!

![python3.11 random.py threw an error](img1.png)

The error said “**no attribute 'randint**',” but I checked the docs, and that really was the function’s name. It also said “(**most likely due to a circular import**).” How could there be a **circular import** when there was only one file? Weird…

Could it be a Python version issue? I usually use Python 3.11, so I gave the 3.13 that came with macOS a try.

![Python 3.13 gave me a much more helpful error message](img2.png)

It still threw an error, but this time the message had a useful clue:

> ... consider renaming '/Users/user/Projects/tmp/random.py' since it has the same name as the standard library module named 'random' and prevents importing that standard library module

Turns out my `random.py` had the same name as the standard library’s `random` module, which kept Python from importing it. I needed to rename my file.

I added the prefix `my_` to `random.py`, ran `python3 my_random.py`, and sure enough, it worked. (Try it yourself: if all you add is a leading `_`, you still get an error… (´・Å・`).)

I’m probably far from the only programmer to hit this snag. Take this popular Stack Overflow post, for example:

![A Stack Overflow post about a similar problem](img3.webp)

The person who posted it was trying to import the `request` package from a file named `request.py`.

**So why does this happen?** It comes down to how Python manages its search path for modules and packages—in other words, how it knows where to look for whatever you’re trying to import.

When you run `python3 xxx.py`, the directory containing `xxx.py`—in this case, the current directory—goes at the front of `sys.path`. That means Python looks for the corresponding `xxx.py` file in the current directory first. If it doesn’t find it there, it moves on to the other locations in `sys.path`.

Back to my original `random.py`. I’d given my file **the exact same name as the `random` module in Python’s standard library**. When I ran the script, Python looked in the current directory first and imported my own `random.py` instead of the standard library’s `random`. And just as the error message said, my file didn’t have a `randint()` function.

Put simply, an `xxx.py` file in the current directory can hide a standard library or third-party module of the same name. That’s called “module shadowing.”

We can confirm this with a little code:

![The current directory goes at the front of sys.path](img4.png)

Sigh. Half a day lost to a filename.

Still, this **troublemaking** behavior might come in handy now and then, say, in a unit test. Replace `randint()` with your own version and you can make randomness deterministic—**create a God who really doesn’t play dice in the world of code**.

![Create a God who really doesn’t play dice in the world of code](img5.png)

----

Bottom line: when naming Python source files, try not to reuse the names of standard library modules or popular packages (`random.py`, `json.py`, `requests.py`, and so on). Otherwise, Python may find your own file first, shadow the module you meant to import, and leave you scratching your head over all sorts of errors.

🔚 Time for a coffee ☕️