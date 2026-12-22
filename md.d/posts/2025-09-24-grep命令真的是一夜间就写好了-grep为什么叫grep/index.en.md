# Was `grep` Really Written Overnight? And Why Is It Called `grep`?

Hey everyone! Today we’re talking about a command no programmer can avoid forever: **`grep`**.

> Windows folks who’ve only used `findstr` or `Select-String`, this is your stop. Byeee!

Mention `grep` and most programmers will picture a line in the terminal: run it on its own, plug it into a pipeline (`|`), or chain it to itself a few times (`... | grep ... | grep ...`), and—whoosh!—out come the results. Whether you’re digging through logs or searching source code, `grep` has become one of the most iconic tools in the Unix world.


![Unix pipes](img1.webp)

But did you know there’s a legend that `grep` was **written overnight**?

The story goes back to the **early 1970s**, when Unix was still in its infancy.

Back then, the standard Unix text editor was **ed**, written by **Ken Thompson**, one of the creators of Unix. Although `ed` was one of the first **line editors** to support regular expressions, it had one fatal flaw: **it had to load the entire file into memory before it could do anything with it**. With the tiny amounts of memory available back then, even a few dozen kilobytes of text could be too much for `ed`, let alone hundreds or thousands of pages.

Before **screen-based editors** like vi and nano came along, users had to make do with **line editors**. In the 1960s and ’70s, people interacted with computers using **teletypes**—slow printers with keyboards. There was no screen, and you couldn’t move a cursor freely through the text. So line editors worked **one line at a time**: each command acted on one or more lines of text.

![A teletype](img2.webp)

Ken’s colleague **Lee McMahon** was a linguist working on a big question: could textual analysis pin down who wrote which of America’s _Federalist Papers_? The collection consisted of 85 essays published under the name “_Publius_,” and scholars had long debated who wrote which ones.

McMahon wanted to use a computer to look for patterns in the documents and see whether any linguistic clues emerged. The trouble was that the 85 essays added up to **more than 1 MB**—practically nothing by today’s standards, but far too much to fit in a computer’s memory back then.

So he went to Ken Thompson with a request:  

“Hey, I just want to find the lines in these essays that contain a particular word. Nothing else. Could you whip up a tool for that?”

Ken nodded. “Sure, I’ll put something together.”

A night went by.

**And wouldn’t you know it? The very next day**, Ken handed McMahon a working program. The little tool could scan through one or more files in order and pull out the lines that matched a regular expression. Its name? **`grep`**.

And that’s how the legend that Ken wrote `grep` overnight got started.

In reality, Ken hadn’t pulled an all-nighter writing `grep` from scratch. He’d already written a little tool for his own use called **`s`**, which did much the same thing. When McMahon asked for help, Ken spent some time patching up the code to make it more reliable, then handed it over.

![He just snapped the same building blocks together to make another program](img3.webp)

So the story that `grep` was written overnight is, strictly speaking, a bit of an exaggeration. What really happened was that Ken already had the **building blocks** on hand. He just **quickly snapped them together into another program** and gave it a more interesting name.

So where did the name `grep` come from? Why not just call it `search` or `find`, something that tells you exactly what it does?

For the answer, we have to go back to `ed`. It had a command that looked like this:

`g/<re>/p`

It means: search **g**lobally for lines matching the regular expression (`<re>`) and **p**rint them all.

Ken compressed the command into a single word: **grep**. And that’s how `grep` became the Unix world’s shorthand for searching text for keywords.

---

With the tool in hand, McMahon was able to get on with his text analysis. As for `grep`, it was included in Version 4 Unix and gradually became a symbol of the Unix philosophy:  

**Write a small, focused tool that does one thing well**.

📖 Recommended reading



🔚 How about a little programmer skit? 👀

![](img4.png)

------

## REF

Outline

> How people think of grep today
> The ed editor back then
> A colleague’s research involved too much text for ed, so he asked Ken to build a tool
> Ken handed over a working program the very next day
> How Ken got it done so quickly

I thought today maybe we would talk about 'grep', a well-known command in the UNIX world. Something that's been around since the early 1970s.

What 'grep' lets you do is to search for patterns of text — arbitrary patterns of text — in one or more files. And there could be an unbounded number of files of input.

Or the input could be coming from some other program, for example as it is if you're using Unix pipelines. So you take some program and you pipe it into 'grep', and that way, no matter what the amount of input is, 'grep' can filter out, or show you, the things that you're interested in.

And that's stuff that you can't do with a text editor very conveniently — if at all.

One of the issues with 'grep' has always been: Where does that weird name come from?
And so I thought, perhaps, I could tell that story, if it would be of any interest. And we'll see where we go from there.

## Wikipedia

> Before it was named, grep was a private utility written by [Ken Thompson](https://en.wikipedia.org/wiki/Ken_Thompson "Ken Thompson") to search files for certain patterns. [Doug McIlroy](https://en.wikipedia.org/wiki/Doug_McIlroy "Doug McIlroy"), unaware of its existence, asked Thompson to write such a program. Responding that he would think about such a utility overnight, Thompson actually corrected bugs and made improvements for about an hour on his own program called `s` (short for "search"). The next day he presented the program to McIlroy, who said it was exactly what he wanted. Thompson's account may explain the belief that grep was written overnight.[[6]](https://en.wikipedia.org/wiki/Grep#cite_note-6)

> Thompson wrote the first version in [PDP-11](https://en.wikipedia.org/wiki/PDP-11 "PDP-11") [assembly language](https://en.wikipedia.org/wiki/Assembly_language "Assembly language") to help [Lee E. McMahon](https://en.wikipedia.org/wiki/Lee_E._McMahon "Lee E. McMahon") analyze the text of _[The Federalist Papers](https://en.wikipedia.org/wiki/The_Federalist_Papers "The Federalist Papers")_ to determine authorship of the individual papers.[[7]](https://en.wikipedia.org/wiki/Grep#cite_note-7) The [ed text editor](https://en.wikipedia.org/wiki/Ed_\(text_editor\) "Ed (text editor)") (also authored by Thompson) had [regular expression](https://en.wikipedia.org/wiki/Regular_expression "Regular expression") support but could not be used to search through such a large amount of text, as it loaded the entire file into memory to enable [random access](https://en.wikipedia.org/wiki/Random_access "Random access") editing, so Thompson excerpted that regexp code into a standalone tool which would instead process arbitrarily long files sequentially without buffering too much into memory.[[1]](https://en.wikipedia.org/wiki/Grep#cite_note-history102-1) He chose the name because in ed, the command `g/_re_/p`, where the _`re`_ is the **r**egular **e**xpression to match, would print all lines featuring a specified pattern match.[[8]](https://en.wikipedia.org/wiki/Grep#cite_note-8)[[9]](https://en.wikipedia.org/wiki/Grep#cite_note-9) grep was first included in [Version 4 Unix](https://en.wikipedia.org/wiki/Version_4_Unix "Version 4 Unix"). Stating that it is "generally cited as _the_ prototypical software tool", McIlroy credited grep with "irrevocably ingraining" Thompson's [tools philosophy](https://en.wikipedia.org/wiki/Tools_philosophy "Tools philosophy") in Unix.[[10]](https://en.wikipedia.org/wiki/Grep#cite_note-reader-10)

## Oral History of `grep`

We are a long way away from 'grep' at this point. So what's 'grep' all about?

Well, it turns out that at the time that this was going on, **'ed'** was the standard text editor.  
But, as I said, the machines you're working on are very very wimpy. Not much computing capacity in a lot of ways.

And in fact, one of the limitations was that you couldn't edit a very big file, because there wasn't enough memory and the **'ed'** worked entirely within memory and so you were stuck.

One of my colleagues at the time, **Lee McMahon**, was very interested in doing text analysis — the sort of thing that we would call today, perhaps, Natural Language Processing.

And so what Lee wanted to do ... he had been studying something that, at the time, was the very interesting question of who were the authors of some fundamental American documents called the _Federalist Papers_.

The _Federalist Papers_ were written by, variously, **James Madison** and **Alexander Hamilton** and **John Jay** in 1787 and 88, if I recall correctly.  

There were 85 of these documents, but they were published anonymously under the name _Publius_.  And so we had no idea, in theory, who wrote them.

And so there's been a lot of scholarship trying to figure out for sure.  It's well known who wrote some of them and others are still, I think, a little uncertain.  

And so Lee was interested in seeing whether you could actually, by textual analysis of his own devising, figure out who wrote these things.

So that's fine. But it turns out that these 85 documents was in total just over a megabyte — I mean down in the noise by today's standards — wouldn't fit.  

He couldn't edit them all in **'ed'**.

And so what do you do?  

So one day he said: _"I just want to go through and find all the occurrences of 'something' in the Federalist Papers so I can look at 'em!"_  

And he said this to **Ken Thompson** and then went home for dinner or something like that.

And he came back the next day and Ken had written the program — and the program was called **'grep'**.  

And what **'grep'** did was to go through a bunch of documents — one or more files — and simply find all of the places where a particular regular expression appeared in those things.

---

And so the way ... it turns out that one more of the commands in **'ed'** is a command called **'g'**.  

And this stood for _global_.  
And what it said was, on every line that matches a particular regular expression — so, for example, _'print'_ — I can then do an **'ed'** command.

So, I could say: _"On every line that contains the word 'print' I'll just print it"_.  
So I can see what my various print statements would look like.

Or I could, in some other way, say **'g'** — and some other regular expression in there — and delete them.  
So I could delete all of the comments in a program, or something like that.

So the general structure of that is:

`g/re/p`

And that's the genesis of where it came from.