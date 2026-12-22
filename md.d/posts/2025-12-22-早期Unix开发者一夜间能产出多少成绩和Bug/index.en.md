# How Much Could an Early Unix Developer Get Done in One Night—and How Many Bugs Could He Write?

**Stephen Johnson** was one of the core developers on the early UNIX team at Bell Labs, where his colleagues included Ken Thompson, Dennis Ritchie, Brian Kernighan, and Doug McIlroy.

He wasn’t as famous as those names—and really, aside from Ken and Dennis, none of them quite counted as the public face of Unix—but he did a great deal of important work behind the scenes. His contributions included **Yacc** (a parser generator), **Lint** (a static checker for C), the **Portable C Compiler** (a cross-platform C compiler), and **spell** (a spell checker), all of which helped popularize Unix and C.

![Stephen Johnson (1944–)](img1.webp)

As the title suggests, we can’t help wondering: how much could a Unix developer like this get done in a single night, and how many bugs would come along for the ride? Here’s the story.

Early computer systems were shared by multiple users. To keep long-running jobs from getting in everyone else’s way, people had to schedule those heavy jobs to run outside working hours. And to run a job later, you had to edit a “timetable” with a cryptic format (presumably `/etc/crontab`).

One day, as Stephen was once again wrestling with that headache of a timetable, he had a flash of inspiration: why not turn “run this job at this time” into a simple command? Say you wanted a job to run **at** 2 in the morning. You’d type:

`at 2AM run_this_command`

Want it to run next Monday? Just type:

`at monday run_this_command`

So he stayed up for just a few hours, and first thing the next morning he showed his colleagues what he’d made: an **at** command that **understood English time expressions**.

If you look through the Research Unix V7 source tree, the **at** command you’ll find there probably isn’t the exact version Stephen wrote that night. But I’d guess it hadn’t changed much: there are still two bugs in the code.

## What He Got Done

Let’s give him credit first.

The **at** command consists of two source files, `at.c` and `atrun.c`. The former parses the English time expressions users enter and writes the commands to be run into queue files. The latter scans the job queue and runs jobs when they’re due.

Together, the two files add up to **a little over 400 lines of C**, much of it devoted to parsing all sorts of date and time formats. Just think how much work it takes to make all these variations valid arguments:

* `3, 330, 3:30`: all can mean 3:30
* `3am, 3pm`: times can take an AM or PM suffix
* `noon, midnight`: noon or midnight (case-insensitive)
* `feb 14, FEB 14, february 14`: all mean February 14
* `tuesday, Tuesday, TUESDAY`: all mean Tuesday, and the command figures out from the current date whether that means this Tuesday or next Tuesday
* …

## Two Bugs

Read through the source and two bugs are easy to spot. The first is in the leap-year check:

![One line of C code sets 366 days if the year is divisible by 4](img2.png)

The full rule for leap years is that a year divisible by 4 is a leap year, except if it’s also divisible by 100—unless it’s divisible by 400.

With the code’s “simplified algorithm,” though, the first year it gets wrong is **2100**—**more than 120 years** after Research Unix V7 was released. Maybe Stephen had already done the math: would anyone still be using **at** in 2100? Of course not! So he took the shortcut without a second thought.

The other bug is in the code that generates a “random” numeric suffix for the job file:

![C filename function loops through numeric suffixes until it finds an unused name](img3.png)

The code uses the simplest possible trial-and-error approach. If the file already exists, meaning the suffix `(getpid()+i)%100` is taken, it tries another “random” number, and keeps going until it finds the first one that isn’t taken.

But the loop has no other exit condition. If 100 jobs are created for the same time and all the suffixes are taken, it’ll **loop forever because it can’t find a free suffix**.

Then again, maybe Stephen had thought this one through, too: with machines as slow as they were back then, nobody was going to submit 100 jobs in the same minute. So once again, he took the shortcut without a second thought.