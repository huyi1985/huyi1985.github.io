# A Core Python Developer Got Suspended for 3 Months—and One of the “Charges” Was Being “Too Vulgar”

In August 2024, something big went down at the Python Software Foundation. Tim Peters, a core developer who had lent his talents to Python for more than 20 years, was handed a three-month suspension.

![](img1.png)

Peters received the Python Software Foundation’s Distinguished Service Award in 2017. He started working on Python back in the early 1990s, when version 0.9.1 was still a prerelease. As of 2024, he still ranked 11th by contributions.

He invented the Timsort sorting algorithm, which was used in every version of Python from 2.3 through 3.10 and also made its way into the V8 JavaScript engine. He contributed two modules to the Python standard library as well: doctest and timeit.

Peters also wrote *The Zen of Python*, which lays out Python’s design philosophy. Just type one line of code, `import this`, and you’re ready for a little Zen contemplation:

![](img2.png)

From 2001 to 2014, Peters was an active participant on Python’s mailing lists. He was also one of the very top contributors on Stack Overflow.

In short, Tim Peters has done a great deal for Python.

Which makes it hard to imagine why the Python Software Foundation would suspend him.

The Python Software Foundation listed ten “charges” against Peters.
![](img3.png)

One of the “charges” was:

> Using potentially offensive language or slurs, in one case even calling an SNL skit from the 1970s using the same slur “genuinely funny”, which shows a lack of empathy towards other community members.
> 
> He used offensive or derogatory language and even said a 1970s *Saturday Night Live* sketch was “genuinely funny,” which shows a lack of empathy toward other members of the community.

Finding a *Saturday Night Live* sketch funny is enough to show a lack of empathy? Which sketch was it, anyway?

> ***Saturday Night Live*** (SNL for short) is an American sketch comedy and variety show broadcast live late on Saturday nights.

It was “Point, Counter-Point,” a 1979 sketch starring Dan Aykroyd and Jane Curtin. It includes this line:

![](img4.png)

“Slut” is certainly a derogatory word, but why would Peters bring up the sketch when he knew better? Apparently, there was a Python package called “slut” (the name has since been censored), and Peters didn’t want to say the package name outright, so he alluded to it by quoting the sketch.

Leaving the other “charges” aside, this one on its own seems downright absurd, ridiculous, and preposterous.

Search Python’s official package repository with `"nsfw" site:pypi.org`, and you’ll find it isn’t quite so squeaky-clean itself. Take https://pypi.org/project/pythonmommy/, for instance. Isn’t that package full of vulgar language too?

> NSFW stands for “Not Safe For Work” and generally refers to content you wouldn’t want to pull up in public.

![](img5.png)

There seem to be at least a few dozen, maybe a hundred or more, packages on https://pypi.org/ that wrap all sorts of raunchy RESTful APIs. Some even use asyncio, so at least somebody cares about technical excellence. RESTful APIs were meant to serve the Programmatic Web—letting software interact with web resources automatically—but looking at it this way, it’s still people who ultimately “benefit.” I can `nsfw.download()` all I like, but don’t you dare be vulgar.

![](img6.png)