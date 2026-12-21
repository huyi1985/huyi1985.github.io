---
title: The Father of SQLite Built a World of Truly Free Software
date: '2024-07-30'
tags:
- database
- SQL
- open-source
slug: sqlite-father-creates-absolute-free-software-world
---

Episode 26 of the Japanese anime series *Neon Genesis Evangelion* has this to say about **freedom**:

> A world where nothing exists, where there are no constraints, is a world of absolute freedom. But wouldn’t absolute freedom leave you feeling uneasy and lost? Is giving up some of that freedom the only way to find peace of mind?

D. Richard Hipp, the American computer scientist and software developer who created SQLite, isn’t buying it. He firmly believes that if you want freedom, you have to do things yourself. If someone says, “Let us solve that problem for you,” be on your guard. What they really mean is, “We’re going to take away some of your freedom.”

![](img1.webp)

Richard is something of a self-sufficient “doomsday prepper.” From his text editor to his parser generator (Lemon), from the famous SQLite database to the little-known Fossil version control system, he does it all himself, keeping his fate in the software world firmly in his own hands.

Richard once said in an interview that freedom means taking care of yourself. The same goes for software development: the more components you write yourself, the more freedom you have. That’s how you stop being tied down by other people.

Richard said, “Suppose SQLite version 2 had used Berkeley DB as its storage engine. Berkeley DB was open source at the time, but it was later sold to Oracle. Then you couldn’t get the source code for later versions without paying for a license, and all of a sudden that dependency became a **shackle**.”

“SQLite uses a parser generator called Lemon. People might wonder, ‘Why not just use an off-the-shelf tool?’ But as it turns out, whenever I need a feature that Yacc or Bison doesn’t support yet, I can tweak or upgrade my own parser generator whenever I like.”

“It was the same story with version control. SQLite started out using CVS, because back in 2000, CVS was the dominant version control system. But by the mid-2000s, we needed something better, so I built Fossil, a distributed version control system. I tried Git and I tried Mercurial, but once again I felt that the only way to get what I needed was to write my own.”

**Only by being self-sufficient can you control your own destiny. The less you rely on others, the freer you are**.