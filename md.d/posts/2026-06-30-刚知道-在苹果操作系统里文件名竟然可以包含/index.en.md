# I just learned that filenames on Apple’s operating system can contain /

Years of using Windows taught me one thing: **filenames can’t contain** `/`. I carried that assumption with me to Linux and then to Apple’s operating system.

![In Windows, filenames can’t contain /](img1.webp)

Recently, on a whim, I decided to see whether macOS would actually let me put a `/` in a filename in Finder. First I renamed an image file to `a/b.png`, then I created a folder called `c/d`. To my surprise, both worked.

But when I opened Terminal and ran `ls`, things got weird:

```bash
$ ls
a:b.png  c:d
```

Why had all the slashes `/` turned into colons `:`?

I then tried creating a file called `e/f.txt` in Terminal:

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

![Finder shows three names with slashes; Terminal lists the same names with colons](img2.webp)

## “User-visible schizophrenia”

This isn’t a Finder bug, and Terminal isn’t having a moment. It’s a “translation layer,” a patch born of necessity that even Apple’s own engineers couldn’t resist calling “**user-visible schizophrenia**.”

Let’s hop in a time machine and go back to **1985**.

That year, Apple introduced **HFS**, the Hierarchical File System, to replace its previous file system, which supported only a flat directory structure. When designing HFS, the engineers had to pick a path separator (also known as a directory separator). They settled on the colon `:`.

The reasoning was simple: `:` was less likely to appear in a filename than `/`. A slash can mean “or,” and users might want to name a file something like `To_Be/Not_To_Be`. In other words, in the world of HFS, `:` was a “special character,” while `/` was an ordinary character you could put in a filename.

Meanwhile, more than 4,000 kilometers away at Bell Labs, **Unix** had been using `/` as its path separator since the 1970s. On Unix, `:` was just another character.

That same year, Steve Jobs left Apple after a falling-out with the board and founded **NeXT**. A few years later, NeXT released **NeXTSTEP**, an operating system based on **BSD Unix**. Its file system followed the Unix convention and used `/` as its path separator.

Few people could have guessed that this Unix-like system, originally built for NeXT computers, would change Apple’s fortunes a decade later when Jobs returned.

![Magazine spread titled “Steve Jobs Comes Back,” with Jobs in front of the NeXT logo](img3.webp)

The turning point came in 1996. Apple was struggling with both its product lineup and the direction of its operating system, and talks to acquire Be Inc. fell apart at the last minute over the price. That December, Apple announced it would buy NeXT for about $400 million. **The king was back.**

Once the deal closed, **two diametrically opposed path conventions** had to coexist. In the Unix-based guts of the operating system, `/` was the path separator and `:` could appear freely in filenames. But at the layer most users interacted with, it was the other way around: `/` was an ordinary filename character.

The engineers’ solution was to **add a translation layer between the two**, swapping `/` and `:` whenever a filename crossed from one layer to the other. Simple enough, but it came at a cost: files were stuck with a permanent “double identity.” The very same file was called `a/b` in Finder and `a:b` in Terminal.

![Apple’s Unix–Mac OS integration paper with “user-visible schizophrenia” highlighted](img4.webp)

At the **2000 USENIX Annual Technical Conference**, Apple engineers called this “**user-visible schizophrenia**” in their paper “The Challenges of Integrating the Unix and Mac OS Environments.” When your own engineers roast a design in a formal academic paper, you know it’s awkward.