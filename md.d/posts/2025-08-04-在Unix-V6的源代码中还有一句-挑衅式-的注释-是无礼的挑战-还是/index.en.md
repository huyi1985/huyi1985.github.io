# A “Provocative” Comment in the Unix V6 Source Code: A Rude Challenge, or…?

![](img1.webp)

“**You are not expected to understand this.**”

This rather “provocative” comment is tucked away in the source code for Unix Version 6, right at the bottom of the `swtch()` function in `/usr/sys/ken/slp.c`. That code sits at the heart of the process scheduler.

Back in the day, if you’d seen the comment for yourself, you either had a copy of Unix Version 6 (a 1975 release) or had read John Lions’s *A Commentary on the UNIX Operating System* (published in 1976). Most people had probably only heard the line secondhand.

![John Lions’s *A Commentary on the UNIX Operating System*](img2.webp)

Things are different now. Thanks to various open-source projects devoted to computer archaeology, anyone can see the comment for themselves with a few commands. For example:

![git clone "https://github.com/dspinellis/unix-history-repo.git"](img3.png)

The line often gets trotted out as an indictment of the quality of Unix’s comments. It’s easy to picture the Bell Labs big shots finishing the code, tossing off a “Get it or don’t. We wouldn’t expect you to anyway,” and sauntering out. Over time, some people even came to see it as a **rude challenge**.

Dennis Ritchie, one of the creators of Unix, recalled that someone had even mailed him clothing with the line printed on it. Perhaps it was their way of registering a protest against the perceived “you’re not worthy of understanding this” attitude.

![](img4.webp)

**But is that really what the line meant?**

Faced with a steady stream of complaints (and mysterious packages in the mail), Ritchie explained that what he meant was “**This won't be on the exam.**” In other words, it was meant to reassure readers: “You really don’t need to understand this.” It’s like a teacher spending ages deriving some complicated formula on the blackboard, then suddenly turning around and saying, “Don’t worry, this won’t be on the test.”

![“This won't be on the exam.”](img5.webp)

Ritchie once admitted, “Even we didn’t understand it.” When he and his colleagues were porting the kernel to a new machine, this bit held them up for nearly a week. Seen in that light, the comment wasn’t a condescending display of brilliance at all. If anything, it was a little self-deprecating.

---

These days, the code itself has long since taken its place in the museum of operating system history, but “**You are not expected to understand this.**” lives on as an emblem of geek culture. There are books named after it, T-shirts sporting it, pins stamped with it…

![](img6.png)

🔚

![](img7.png)

Recommended Reading