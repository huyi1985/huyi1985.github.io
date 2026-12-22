# Attention, Unix V6 users: Be sure to destroy the printout after changing your password

It suddenly dawned on Zhang San that **his Unix password might already have leaked**. For all he knew, someone had been impersonating him for ages and doing things best kept in the dark. So he locked the door, drew the curtains, typed a `passwd` command on his teletype, entered a suitably complicated new password, and logged out. Then, with a rip, he tore the printout off the teletype, clutched it tight, hurried into the restroom, locked himself in a stall, and pulled out a lighter…

Of course, I didn’t see or hear any of this myself. I “deduced” it from the source code for `passwd`, the Unix V6 password-changing command. Once you’ve seen the snippet below, you’ll quickly understand why users back then **had to destroy the printout right away** after changing their passwords:

![The new password has to be passed directly as an argument to passwd](img1.png)

As you can see, to change your password in Unix V6, released in 1975, you had to **put the new password right on the command line**:

```bash
$ passwd <name> <password>
```

And back then, the typical terminal wasn’t a screen. It was a teletype like the **ASR-33**. Every character you typed was printed on paper exactly as you typed it, unless the program explicitly **turned off terminal echo**. It’s the same idea as when you use `su` or `mysql -p` today: all you see on the screen is a `password:` prompt. Nothing you type before pressing Enter is echoed back. (As for whether the teletype itself had a hardware switch to turn off echo, I couldn’t find anything conclusive.)

So after you changed your password with `passwd`, there it was on the teletype printout: your brand-new password, down to the last character.

![The password you just typed is right there on the printout](img2.webp)

The system administrator’s manual of the day **didn’t specifically warn you** that `passwd` would leave your new password right there on the printout. But it hardly seems fair to conclude that programmers back then didn’t care about security. In that very same Unix V6 source code, `su` and `login` correctly used `& ~010` and `| 010` to turn terminal echo off and back on at the appropriate times.

![Turning terminal echo off and back on](img3.png)

In other words, the folks at Bell Labs **knew** passwords shouldn’t be echoed, and they’d already **implemented** a way to control echo. It was just that, when it came to `passwd`, they chose to trust their users to take care of their own security.

🔚