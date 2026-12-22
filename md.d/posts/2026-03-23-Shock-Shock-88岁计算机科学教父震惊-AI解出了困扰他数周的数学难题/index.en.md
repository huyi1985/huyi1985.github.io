# Shock! Shock! The 88-Year-Old Godfather of Computer Science Is Stunned: AI Solved the Math Problem That Had Stumped Him for Weeks

On February 28, 2026, 88-year-old Donald Knuth—the legendary figure hailed as the “godfather of computer science”—published a paper titled “Claude's Cycles.” Its very first sentence was:

> Shock! Shock! I learned yesterday that an open problem I’d been working on for several weeks had just been solved by Claude Opus 4.6 ...

(“Holy crap! I found out yesterday that Claude Opus 4.6 had solved an open problem I’d been working on for weeks…”)
![Opening of Don Knuth’s “Claude’s Cycles,” beginning “Shock! Shock!](img1.webp)

In computer science, Donald Knuth is in a league of his own.

* In 1962, he began writing **_The Art of Computer Programming_, hailed as the “bible” of computer science**. He’s still updating the monumental series today, and if you find an error, you can earn a reward check for $2.56
- He invented the **TeX typesetting system**—nearly every academic paper owes its formatting to his creation
- He won the Turing Award in 1974
- …

A quick aside about _The Art of Computer Programming_: Bill Gates once said, “If you can read the whole thing, send me your résumé.” Su Yunlin, meanwhile, faced no shortage of obstacles when translating the book. As he later recalled: “…They said we were back to fawning over all things foreign, that we were promoting Western civilization and the Western way of life. Somehow, word even got around that the book was promoting a bourgeois lifestyle…”

![Donald Knuth, in a yellow shirt, reads The Art of Computer Programming beside bookshelves](img2.webp)

For a scholar known for his rigor and his longstanding caution about AI, this kind of reaction was highly unusual. **What exactly did the AI say that got Knuth so excited**?

Let’s start with the math problem Knuth posed.

Imagine a three-dimensional grid of cubes, like a Rubik’s Cube. The grid is `m` small cubes long, wide, and high:
- Each small cube has **three one-way paths** leading to “neighboring” cubes
- Find a way to **split all these paths into three non-overlapping loops**
- Each loop must visit every cube exactly once

This is a problem in Hamiltonian decomposition of graphs, a classic challenge in combinatorics. Knuth planned to include it in his next book, but **after weeks of work, he still hadn’t found a general solution**.

When Knuth’s friend Filip Stappers heard about the problem, he decided to try a bold experiment: **hand it over to AI**. He used Claude Opus 4.6, a large language model developed by Anthropic.

Over about an hour and a half, the AI followed a path much like a human researcher might. It first wrote programs to brute-force a solution, which worked for small cases but didn’t generalize. Then it started looking for patterns, trying structured ideas like “serpentine paths,” but still couldn’t fully solve the problem.

After hitting several dead ends, the AI changed tack on its own. It abstracted the problem and recast it in terms of Cayley graphs from group theory, drawing on ideas from another branch of mathematics. Eventually, it found a formula-based construction that works for every odd value of `m`. The construction passed every test for odd values up to and including 101.

Knuth’s first reaction was astonishment. He opened the paper with two “Shock!”s in a row and wrote, *It seems that I’ll have to revise my opinions about “generative AI” one of these days.* (In other words, he’d have to rethink his views on generative AI.) That’s a big shift for a scholar who has been wary of new technology and hasn’t used email since the mid-1990s.

Although the AI found a solution, it **couldn’t provide a rigorous mathematical proof**. Knuth himself ultimately supplied the proof.

The episode shows what a good collaboration can look like: AI quickly explores a wide range of possibilities and spots patterns and constructions; a human then works out why the construction works, verifies it, and proves it rigorously.

AI isn’t here to “replace” computer scientists. It can be their “research assistant.”