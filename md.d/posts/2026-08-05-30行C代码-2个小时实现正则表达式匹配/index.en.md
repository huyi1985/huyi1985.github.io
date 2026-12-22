# 30 Lines of C, Two Hours: A Regular Expression Matcher

In 1998, **Brian Kernighan** and **Rob Pike** of Bell Labs were coauthoring *The Practice of Programming*. They wanted a short, elegant piece of code to show readers the idea at the heart of grep: a regular expression matcher.

![Brian Kernighan (back) and Rob Pike (front)](https://p.ipic.vip/xhy6et.png)

“We need **a compact regular expression matcher**,” Kernighan told Pike. “Ideally, the whole thing should fit **on one page**.”

Pike went back to his office. Just an hour or two later, he walked out holding a sheet of paper. On it were 30 tidy lines of C. Thirty lines may not sound like much, but they covered the essentials of regular expression matching: `.` to match any character, `^` to anchor a match to the start of a line, `$` to anchor it to the end, and `*` to match zero or more occurrences. With **recursion** and a few simple state transitions, Pike expressed surprisingly intricate matching logic in remarkably little code.

![Syntax-highlighted C code for regular expression matching with match, matchhere, and matchstar functions](https://p.ipic.vip/fk78f8.png)

Pike was a major contributor to Unix and a co-designer of the Plan 9 operating system. He later helped design the Go programming language.

With a few tweaks, those 30 lines can make short work of LeetCode’s classic “Regular Expression Matching” problem.

![Runtime: 203 ms, beats 33.53% / Memory usage: 8.31 MB, beats 92.06%](https://p.ipic.vip/vrdgwv.png)

As Kernighan later wrote in an article, beautiful code tends to be clear and easy to understand. It’s compact, with just enough code to do the job without becoming cryptic. It’s often general, too, solving a range of problems in a consistent way. You might even call it elegant, because it shows good taste and care in its design.

🔚