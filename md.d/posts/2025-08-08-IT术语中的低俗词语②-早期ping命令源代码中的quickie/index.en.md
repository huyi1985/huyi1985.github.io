# Rude Words in IT Jargon, Part 2: “Quickie” in the Early ping Source Code

IT jargon has a history of its own. In early hacker culture, irreverence and rebellion were practically badges of honor. If you were too well-behaved, you didn’t belong. Cheeky, crude, and downright profane slang became part of the hacker community’s everyday vocabulary, and some of it even made its way into official documentation and source code.

Today’s bit of **rude IT jargon** is “**quickie**,” from **the early source code for the ping command**.

![](img1.webp)

## ping Was Born Overnight

In late 1983, **Mike Muuss**, a 25-year-old working at the U.S. Ballistic Research Laboratory, pulled an all-nighter and wrote about a thousand lines of code to tackle an annoying network problem at work. **The ping command was born overnight**.

![Michael John Muuss, October 16, 1958–November 20, 2000](img2.webp)

That night, Muuss not only wrote the roughly 500 lines of C that made up ping, but also patched the BSD Unix 4.2a kernel while he was at it. His code compiled just fine, but the program didn’t behave as expected. After some digging, he found the culprit: the kernel didn’t support **raw ICMP sockets**, which ping relied on.

Muuss gave ping a few modes. The default sent one `ICMP_ECHO` packet every second. Flood mode fired off packets like mad without stopping. Then there was a cross between the two: fire off a few packets right away and see what happens, then settle into the gentler default mode. That initial burst was called the **preload**.

Here’s the comment Muuss wrote for the code that sent the preload packets:

![](img3.png)

“**fire off them quickies**”! Something wrong with the network? Never mind why. Just fire off a few `ICMP_ECHO` packets and see what happens.

## An Overnight Sensation, ping Became Standard Equipment

The next day, Muuss came into the office raring to put the fruits of his all-nighter to work diagnosing that pesky network problem. But while he’d been up writing code, a colleague had already fixed it. Ping missed its big debut, but the BSD Unix maintainers at UC Berkeley saw its value and wasted no time getting hold of Muuss’s kernel changes and the ping source code.

Ping went on to become a standard part of BSD Unix. Before long, it was ported to other operating systems. Today, on Windows, Linux, macOS, or just about any mainstream operating system, you can use ping to see whether the network is reachable and how quickly it responds.

Once ping became standard equipment, it cleaned up its language, too. In the manual (`man ping`), the `-l` option for sending a preload is described like this:

> *-l preload*
> If preload is specified, ping sends that many packets **as fast as possible** before falling into its normal mode of behavior. Only the super-user may use this option.

“**Quickies**” had given way to the perfectly respectable “**as fast as possible**.”

---

A little aside: I used to work in an office building on a side street. Whenever I worked late into the night, most of the shops on both sides of the street had long since closed. The only places still open were a little shop on the corner with its pink lights still glowing and the convenience store next door, called “**Kuaike**” (“Quick Customer”).

🔚

![](img4.png)

📖 Recommended Reading

![](img5.png)