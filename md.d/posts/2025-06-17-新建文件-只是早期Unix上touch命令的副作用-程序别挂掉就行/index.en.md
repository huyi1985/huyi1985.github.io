# Was “Creating a File” Just a Side Effect of `touch` on Early Unix? As Long as It Doesn’t Crash

On the ceiling of the Sistine Chapel, Michelangelo left us one of the most dramatic masterpieces in the history of art: *The Creation of Adam*. Surrounded by angels, God leans down, his finger about to **touch** Adam on the ground below. That moment when their fingertips nearly meet captures the idea of God **creating** humanity with his own hand and symbolizes the **birth** of life, free will, and even the soul.

![](img1.webp)

When I saw that painting, a thought popped into my head: Could it have inspired the `touch` command on \*nix systems? In the world of operating systems, the user is a digital creator. A tap of the finger, a little “touch,” and a file springs into being out of nothing. There’s something almost divine about it.

Then one day, I looked through the source code for `touch` on early Unix and discovered that its original purpose was simply to change a file’s last modification time. As for “creating a file,” that was just a side effect—one you could even call a necessary workaround.

Today, let’s look at how `touch` worked on early Unix and how this humble command came to be mistaken for “the touch of God.”

## touch.c in Unix V7

The first version of `touch` dates back to Version 7 Unix, released in 1979. Back then, it was a little program of fewer than 100 lines. Its man page described it succinctly: “update date last modified of a file”—in other words, **change the file’s last modification time**.

![](img2.png)

The interesting part is that `touch.c` used a rather sneaky trick: **pretend to change the file’s contents** and fool the system into updating its timestamp. Here’s how it did it:

```c
char junk[1];
int fd;

...

if( read(fd, junk, 1) < 1)
	{
	close(fd);
	goto bad;
	}
lseek(fd, 0L, 0);
if( write(fd, junk, 1) < 1 )
	{
	close(fd);
	goto bad;
	}
close(fd);

bad:
	fprintf(stderr, "Cannot touch %s\n", name);
	return;
```

It reads one byte, then immediately writes that same byte back where it found it. Think of it as selecting something, hitting Ctrl+C, then hitting Ctrl+V without changing the selection. The contents stay the same, but **the file’s last modification time gets updated anyway**.

At first glance, this fake edit is pretty clever. But there’s an obvious catch: to read a byte and write it back, **the file has to exist, and it has to contain at least one byte**. In other words, **empty files** and **files that don’t exist at all** are like `null` in modern programming languages: they need special handling, and if you get it wrong, the program can throw an error or even crash.

The authors of `touch` clearly spotted this awkward little “null” case. So they added a quick-and-dirty fix: **File doesn’t exist? Just create it. File’s empty? Just create it again.** Problem solved!

And that’s how a command that only wanted to “update the time” picked up the ability to **create files** along the way. It was a pragmatic engineering fix, not divine inspiration or a nod to Michelangelo. The act of **creation** was just there to keep the program from crashing.

As for how it creates a file, that’s tucked away in the last few lines of `touch.c`. And those lines have a little story of their own.

## The Misspelled creat

Here’s the code that creates a file:

```c
create:
	if( (fd = creat(name, 0666)) < 0)
		goto bad;
	close(fd);
```

These lines show that `touch` creates a file by calling a function (a system call) named `creat`. What jumps out is that `creat` is missing its final “e,” even though the `create:` label right above it is spelled correctly.

Were the Bell Labs engineers so bad at English that they couldn’t spell the word? Was it programmer minimalism—why not shorten it and save a keystroke? Or were computing resources so scarce back then that every character counted?

Whatever the reason, programmers have had fun with “Why ‘creat’ instead of ‘create’?” for years. The theories and jokes kept coming until, in one interview, Unix co-creator Ken Thompson was asked, “If you could redesign UNIX, what would you change?”

![](img3.webp)

Ken quipped, “I’d spell creat with an e.”

----

Come to think of it, `touch` is a pretty fitting name for a command that changes a file’s timestamp. If you haven’t “touched” a file, nothing’s changed, so why should its timestamp? But once you touch it, it’s like leaving a fresh fingerprint: the timestamp changes too.

Incidentally, “touch” suggests both a light action and a consequence: the file’s state changes. But if you think of creating a file or updating its timestamp as “copping a feel,” things get a little dodgy… because “Groping is a crime!”

🔚

![](img4.png)