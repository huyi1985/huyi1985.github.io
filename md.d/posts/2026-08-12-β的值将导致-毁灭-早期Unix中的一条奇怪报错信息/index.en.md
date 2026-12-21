# The Values of β Will Lead to “Doom”: A Strange Error Message from Early Unix

Early Unix was full of comments and messages that don’t make much sense today. The Unix V5 `mv` command (used to move or rename files) hid one particularly cryptic error message:

```
values of β will give rise to dom!
```

“Dom” isn’t an English word, so all the message seems to say is that the values of β will bring about… whatever “dom” is.

What does that mean? What’s “dom”? And what’s a Greek letter doing there in the first place?

Dig into the source code for `mv` in Unix V5 and you’ll find this line:

```
write(1,"values of \016B\017 will give rise to dom!\n",37);
```

There’s no Greek β in sight, but notice the two special characters `\016` and `\017`. They’re the ASCII control characters **SO (Shift Out)** and **SI (Shift In)**, used to switch between character sets. SO switches to an alternate character set, and SI switches back to the original one.

On the Model 37 Teletype, which was widely used at the time, these control characters let you switch to an optional extended character set and back again. So that ordinary B in the middle came out on paper as a Greek β.

The error is easy enough to trigger. Just try renaming the current directory with `mv . dir`, for instance:

![Try renaming the current directory, represented by “.”, and you’ll see this error message](https://p.ipic.vip/l06tmm.png)

The terminal emulator used here doesn’t support switching character sets with SO and SI, so the `B` doesn’t turn into `β`. One other detail worth noticing: the `cd` command we use practically every day was called `chdir` back then.

Run `mv . dir` on Linux and the error is: `mv: cannot move '.' to 'dir/.': Device or resource busy`. “Resource busy” may not tell you much either, but at least there’s a “cannot” to let you know you can’t do that. What kind of warning starts with “values of β”?

For that, we have to go back to Bell Labs in the early 1970s.

In 1969, Ken Thompson and his colleagues built the first Unix on a spare PDP-7. By 1970, they wanted to move Unix to the more powerful PDP-11, but first they had to persuade management to spend $65,000 on the machine. So they pitched a very **practical use** (read: excuse): turn Unix into a **text-processing system** to “empower” Bell Labs’ patent-filing efforts.

![Ken Thompson (seated) and Dennis Ritchie (standing) beside the PDP-11 at Bell Labs in the early 1970s](https://p.ipic.vip/qckc6a.png)

Back then, Unix wasn’t yet synonymous with high-performance servers. It was a **text-processing system for writing patents** at Bell Labs. As Dennis Ritchie recalled, several typists on the sixth floor worked on Unix terminals. One day, someone happened to spot a lone line on the printout that served as the terminal’s screen:

> values of β will give rise to dom!

It looked like some sort of ominous warning.

But it didn’t take long to figure out that the explanation was less mysterious: a typist had probably interrupted the output mid-print, and the full text was likely a sentence from a physics patent application:

> varying values of β will give rise to dom**ain wall movement**

In other words, changing β makes the domain walls move. The `!` at the end was just a status indicator from the `ed` editor they were using, not a warning.

Bell Labs was also experimenting with text-to-speech at the time, and the way the speech system pronounced “dom!” made it sound like “doom.” Naturally, the story became a favorite among the Bell Labs programmers.

And that’s how a scrap of text from a physics patent application became a baffling `mv` error message—and a little Unix Easter egg.

🔚

Related Articles