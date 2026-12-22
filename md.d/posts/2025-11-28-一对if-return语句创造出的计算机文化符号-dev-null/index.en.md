# How Two if-return Statements Created a Computing Icon: dev/null

In the Unix world, there’s a special file (a device) that acts like a black hole: `/dev/null`. When you want to tell a program that won’t stop spewing errors to “shut up,” just redirect its error output to this file: `command 2>/dev/null`.

Over the decades, `/dev/null` has become an icon of computing culture—a source of jokes, metaphors, irony, and a touch of self-deprecation.

When someone says “**Send complaints to /dev/null**,” what they really mean is “Complain all you want. I don’t care.” “**My mail got archived in /dev/null**” means “It all got deleted.” And “**Redirect to /dev/null**” is even more direct: “Get out of my sight and leave me alone.”

In 2002, Apple advertised the PowerBook G4 with the line “**Sends other UNIX boxes to /dev/null**.” The joke played on `/dev/null`’s ability to swallow anything, suggesting the laptop could run circles around other Unix machines. The iPhone Dev Team once joked, “**Send donations to /dev/null**,” a cheeky way of saying, “We don’t accept donations.”

![Apple’s PowerBook G4 ad](img1.webp)

Geek culture gave `/dev/null` a life well beyond Unix. It even became the fictional coworker everyone in the office knows: **Dave Null** or **Devin Null**, forever on the receiving end of every complaint and every bit of spam. You can even find plenty of talented job seekers named **Dave Null** on LinkedIn.

![The Dave Nulls of LinkedIn](img2.webp)

In the 2000 role-playing game _Vampire: The Masquerade – Redemption_, based on the tabletop game of the same name, there’s a vampire hacker named **Dev/Null**.

![Dev/Null, the game’s vampire hacker](img3.webp)

And electronic musician Pete Cassin went straight for **Dev/Null** as his stage name, making a bit of geek culture part of his artistic identity.

![Electronic musician Dev/Null](img4.webp)

But crack open the Unix V7 source code from the 1970s and you’ll find something surprising: behind this cultural icon are just two little `if-return` statements.

![The source code for /dev/null is just two if-return statements](img5.png)
```c
// usr/sys/dev/mem.c
/*
 * Memory special file
 * minor device 0 is physical memory
 * minor device 1 is kernel memory
 * minor device 2 is EOF/RATHOLE
 */

...
 
mmread(dev)
{
    ...
    if(minor(dev) == 2)
        return;
    ...
}

mmwrite(dev)
{
    ...
    if(minor(dev) == 2) {
        u.u_count = 0;
        return;
    }
    ...
}
```

`if(minor(dev) == 2) return;` — **Return immediately**, as if you’d already reached the end of the file.

`if(minor(dev) == 2) { u.u_count = 0; return; }` — Zero out the counter and **return immediately**, as if the write went through.

Fewer than 100 characters define the distinctive behavior of the `/dev/null` “black hole” device (minor device number 2) and give the Unix world a pattern it uses all the time. Amusingly, the comment at the top of the source file affectionately calls `/dev/null` a **“RATHOLE.”**

The whole point of `/dev/null` is to **do nothing**. In a complicated system, sometimes the most powerful thing a feature can do is nothing at all.

🔚