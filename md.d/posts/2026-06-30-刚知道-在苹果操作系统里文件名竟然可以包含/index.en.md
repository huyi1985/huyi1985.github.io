# I just found out that filenames on Apple’s operating system can contain /

Years of using Windows taught me one thing: **filenames can’t contain** `/`. I carried that assumption over to Linux, and then to Apple’s operating system.

![On Windows, filenames can’t contain `/`](img1.webp)

Then, not long ago, I decided to try it in macOS Finder. I renamed an image to `a/b.png`, then created a folder called `c/d`. To my surprise, both worked.

But when I opened Terminal and ran `ls`, things got weird:

```bash
$ ls
a:b.png  c:d
```

Why had all the slashes `/` turned into colons `:`?

I tried creating a file called `e/f.txt` in Terminal:

```bash
$ touch e/f.txt
touch: e/f.txt: No such file or directory
```

No luck. But all I had to do was change the name to `e:f.txt`:

```bash
$ touch e:f.txt
```

And it worked.

Back in Finder, `e:f.txt` showed up as a file named `e/f.txt`. The colon `:` had turned back into a slash `/`.

![Back in Finder, the colon `:` turns back into a slash `/`](img2.webp)

## “User-visible schizophrenia”

This isn’t a Finder bug, and Terminal isn’t acting up. It’s a “translation layer,” a compromise Apple had to make and one that even its own engineers couldn’t resist calling “**user-visible schizophrenia**.”

Let’s hop in the time machine and go back to **1985**.

That year, Apple introduced **HFS**, the Hierarchical File System, to replace its first-generation file system, which only supported a flat directory structure. When designing HFS, **the engineers needed to pick a path separator (also called a directory separator), and they settled on the colon** `:`.

The reasoning was simple: `:` was less common in filenames than `/`. A slash can mean “or,” and users might want to name a file something like `To_Be/Not_To_Be`. In other words, in the world of HFS, `:` was a “special character,” while `/` was an ordinary character that could appear freely in filenames.

Meanwhile, more than 4,000 kilometers away at Bell Labs, **Unix** had been using `/` as its path separator since the 1970s. On Unix, `:` was just another character.

That same year, Steve Jobs left Apple after a falling-out with the board and founded **NeXT**. A few years later, NeXT released **NeXTSTEP**, an operating system based on **BSD Unix**. Its file system followed the Unix convention and used `/` as its path separator.

Few people at the time would have guessed that this Unix-like system, built for NeXT computers, would come back with Jobs a decade later and change Apple’s fortunes for good.

![This Unix-like system, originally built for NeXT computers, would come back with Jobs a decade later and change Apple’s fortunes for good](img3.webp)

The turning point came soon enough. In 1996, Apple was struggling with both its product lineup and the future of its operating system. Talks to acquire Be Inc. fell apart at the last minute over the price. That December, Apple announced it was buying NeXT for about $400 million. **The king was back.**

Once the deal closed, **two completely opposite path conventions** had to learn to coexist. Deep down in the Unix-based operating system, `/` was the path separator and `:` could appear freely in filenames. Up at the level most users saw, it was the other way around: `/` was just another character in a filename.

The engineers’ solution was to **put a translation layer between the two levels**, swapping `/` and `:` as files crossed from one to the other. It looked simple enough, but it came at a steep price: a permanent double identity. **The very same file is called `a/b` in Finder and `a:b` in Terminal.**

![In their paper, Apple’s engineers called this state of affairs “user-visible schizophrenia”](img4.webp)

At the **2000 USENIX Annual Technical Conference**, Apple’s engineers called this state of affairs “**user-visible schizophrenia**” in their paper “The Challenges of Integrating the Unix and Mac OS Environments.” When your own engineers roast a design in a formal academic paper, you know it’s awkward.

---

In 2017, Apple switched its underlying file system to APFS (Apple File System). Snapshots, transparent encryption, space sharing, nanosecond timestamps—the upgrade brought just about every modern file system feature you could ask for. But **the translation layer stayed exactly as it was**.

That “schizophrenic” logic is still tucked away inside every Mac today.

🔚