# Is Mashing the Elevator Button the Same as Hitting Ctrl+C Over and Over?

You’ve probably been there. You’re waiting for the elevator during the morning rush, and it just won’t come down. So you start pressing the “Down ⬇️” button **over and over**, hoping it’ll get there faster.

You finally squeeze in, and even though the elevator is packed, the doors take forever to close. So you start **mashing** the Close Door button—even though you know perfectly well that no matter how fast you press it, the doors won’t close any faster.

Psychologists have found that we keep pressing elevator buttons because we tend to overestimate how much control we have over what happens, even when what we do makes no difference at all.

**Doing something feels better than doing nothing.** Even when you know it won’t help, pressing the button again and again can trick your brain into thinking, “**At least I’m in control**,” and ease your anxiety. Psychologists even call the elevator’s Close Door button a **placebo button**. Pressing it may not make the doors close right away, but at least it makes you feel like you’re in control.

In Linux, there’s a command that lets you experience that same **illusion of control**: `yes`.

Run it and see for yourself.

![Blank dark terminal with a white block cursor in the upper left](img1.webp)

The `yes` command **prints the character** `y` **without ever stopping**. Why does it do something so boring? It was designed to automatically answer “yes” in scripts or installers so they could run without anyone having to intervene.

All right, now press `Ctrl+C` to exit.

But even after you press `Ctrl+C`, the screen is still spewing `y`s like mad.

Faced with that endless stream of `y`s, you instinctively start hammering `Ctrl+C`, thinking, “Stop! Stop already!” Just like with the elevator button, you figure the faster you press it, the sooner `yes` will quit. (Did you catch those last two `^C` markers in the video?) But pressing the keys faster won’t make it stop any sooner.

That’s because the code at the heart of `yes` is dead simple: it’s basically an infinite loop that keeps churning out text. When it receives the signal from `Ctrl+C`, the default behavior is indeed to stop running, but it’s so busy writing to the screen that it doesn’t get a chance to respond to the signal right away.

![https://github.com/coreutils/coreutils/blob/master/src/yes.c#L130](img2.png)

In fact, all you have to do is press `Ctrl+C` once and wait patiently. `yes` will stop on its own, just like the elevator will eventually come down during rush hour even if you press “Down ⬇️” only once.

----

You can also put any string after `yes`, and it’ll print that instead of `y`, over and over, without ever stopping.

If you run something like `yes fxxk`, though, watch out: if someone’s about to see your screen, no amount of frantic `Ctrl+C` mashing will make it stop on the spot.

🔚