# The 1971 *UNIX Programmer’s Manual* Is Gone! But It’s Not a 404

During the past couple of days of computer “archaeology,” I dug up a URL on the Wikipedia page for the `mail` command. It pointed to a PDF of the _UNIX Programmer’s Manual_, coauthored in November 1971 by Unix creators Ken Thompson and Dennis Ritchie.

As an aside, I ended up on the Wikipedia page for `mail` because a programmer named Kurt Shoens wrote an improved version of the command, and the guy used the word “b_tch” several times in the source code comments.

When I tried to download “UNIX Programmer’s Manual.pdf,” I got a blank page. “Page can’t be found” again. I figured it was just another 404, but out of habit I glanced at the status code and spotted one **I’d never seen before: “410 Gone”**.

![The *UNIX Programmer’s Manual* has gone 410 Gone](img1.webp)

A quick lookup cleared things up: 404 isn’t the only way for a page to go missing. There’s also **410 Gone**—the content used to exist but has been permanently removed—and **451 Unavailable For Legal Reasons**—the content isn’t available for legal reasons.

Compared with a 404, a 410 tells browsers and search engines more explicitly that the page used to exist, has been permanently removed, and isn’t coming back. No need to swing by every so often to see if it’s back up. Returning a 410 also lets search engines promptly drop the deleted page from their indexes and save their crawlers some work.

A 451, meanwhile, means access to the page is blocked by a legal requirement, court order, or government regulation. The page might have been taken down over a copyright issue, for instance, or a court might have ordered its removal. The code is said to take its name from *Fahrenheit 451*, the dystopian novel in which people are forbidden to read or own books.

Luckily, there’s still the Web Archive, the internet’s “time machine.” Hop back to 2015 and you can download the PDF with a “200 OK.” The 1971 *UNIX Programmer’s Manual* is little more than a bunch of individual pages of `man` output bound together, but it seems to be the source of a joke about Ken.

![Taking the Web Archive back to 2015](img2.webp)

> Ken is said to have had a car he designed himself. Unlike most cars, it had no speedometer, no fuel gauge, and none of the usual indicator lights. If something went wrong, a **giant “?”** would light up in the middle of the dashboard. Ken’s reasoning: “An experienced driver will usually know what’s wrong.”

In the manual, a lone `"?"` appears more than once in the “DIAGNOSTICS” sections for various commands.

![UNIX manual entries for dsw, ln, and mkdir, each with a red-boxed diagnostic question mark](img3.png)

An experienced developer can still tell what went wrong from that `?`, right? And even when something vanishes behind a “404 Not Found” or a “410 Gone,” you can still dig something up if you keep an eye out for the clues it left behind.

🔚