# This Might Be the Only Unix Command Named After a French Word

In the Unix world, we’re used to terse, sometimes downright cryptic commands whose names are abbreviated English words: `ls`, `cp`, `mv`, `rm`. Yet in this English-speaking technical kingdom, one elegant French visitor has quietly made itself at home: `apropos`.

In 1979, at the University of California, Berkeley, Bill Joy (who would go on to co-found Sun Microsystems) created the command for BSD 3. Unlike most Unix commands, `apropos` keeps the French expression intact. It comes from “à propos,” meaning “about,” “with regard to,” or “apt.”

The name describes what the command does almost exactly: it searches the man pages for entries that are *relevant* to a keyword.

For example, to find **network-related** commands, you can type:

![Terminal showing three results for apropos network: s3cmd, byteorder, and ctstat](img1.png)

```bash
$ apropos network
s3cmd (1)            - tool for managing Amazon S3 storage space and Amazon CloudFront content delivery network
byteorder (3)        - convert values between host and network byte order
ctstat (8)           - unified linux network statistics
……
```

The choice of name feels like a product of its time and place. Berkeley in the 1970s had a more international atmosphere than Bell Labs in New Jersey, and Joy himself had wide-ranging literary interests. In a world that favored minimalist names like `grep` and `awk`, choosing a seven-letter French word showed an unusual ear for language and a bit of literary flair.

`apropos` is almost alone among Unix command names. Names like `vis` (short for “visible”), `locale`, and `route` also have French roots, but they’ve long since become part of everyday English. Only `apropos` still wears its French identity on its sleeve.

> `vis` converts **nonprinting characters** (such as newlines, tabs, and control characters) into **visible escape sequences**; `locale` displays or changes **language and regional settings**; `route` manipulates the **kernel routing table**.

Amusingly, there was a typo in the command’s early source code.

![Early apropos C code highlights the misspelling “apropriate” in a printf message](img2.png)

Modern versions have fixed it:

```bash
$ apropos food
food: nothing appropriate.
```

---

Incidentally, besides co-founding Sun Microsystems, Bill Joy wrote the **vi editor** and was one of the designers of **BSD UNIX**. *Fortune* magazine dubbed him **the Edison of the Internet**.

![Bill Joy, the Edison of the Internet](img3.webp)

He also independently invented the TCP keepalive mechanism for BSD Unix’s TCP implementation: “Hey, TCP connection, are you dead?”

🔚

----


One more bit of historical trivia: the command carried a typo in the early BSD-3 source code for quite some time: “nothing apropriate.” It’s hard not to smile at a tool built to find what’s *appropriate* misspelling the very word.

Forty-seven years later, Research Unix’s naming tradition has stuck with English, and most Unix commands are still short abbreviations. Yet `apropos` lives on in every modern Unix system. It’s part of the POSIX standard, and tools like GDB and LLDB have borrowed the name as shorthand for “search by keyword.”

This little French command is a quiet reminder that the world of technology doesn’t have to speak with one voice. A name doesn’t just tell you what something does; it can also express an idea. In the efficiency-first world of Unix, `apropos` shows that a name can be elegant, precise, and, well, perfectly apropos.