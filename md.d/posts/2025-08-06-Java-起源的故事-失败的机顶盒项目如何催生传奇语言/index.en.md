# The Origins of Java: How a Failed Set-Top Box Project Spawned a Legendary Language

Today, **Java** is one of the mainstream programming languages, widely used across fields and industries. At more than 30 years old, Java might even be older than many of the people who write it.

Let’s go back to the 1990s and revisit the remarkable story of how James Gosling created Java.

![James Gosling, the father of Java](img1.webp)

James Gosling is widely recognized as the father of Java, but he hardly deserves all the credit for its success. Patrick Naughton, a lolicon; Scott McNealy, who led Sun to become Microsoft’s biggest rival; and John Gage, Sun’s chief scientist, all played indispensable roles. But people like their history with a hero, so for this story, James Gosling gets the spotlight.

## Sun’s New Opportunity: The Set-Top Box

As early as 1991, Sun had the foresight to propose building a TV set-top box. The idea was to let viewers choose the shows they wanted and watch them on demand, so the TV would no longer be just “a radio you could watch.”

Sun gave the set-top box team a small office on picturesque, tree-lined Sand Hill Road. One of the driving forces on that team was none other than the future father of Java: James Gosling.

![Sand Hill Road in Menlo Park, California](img2.webp)

A set-top box is really just a small computer. To make the box small enough to sit on top of a TV, the team had to contend with limited cooling and a cramped circuit board. That meant choosing a low-end CPU that ran cool and needed few external components. In other words, the set-top box would be built around a microcontroller.

But different microcontrollers have different architectures and instruction sets. Software written for one won’t run on another. Worse, microcontrollers were evolving rapidly, and in 1991 the field was booming. It was easy to imagine getting stuck in a nasty loop: pick a microcontroller, spend two or three years developing the product, and then, just as you’re about to go into mass production, the chip gets discontinued. What then? Pick another one, redesign the product around it, spend another two or three years on development, and watch that chip get discontinued too.

The first problem Gosling’s team had to solve was how to keep that from happening and make sure all that R&D didn’t go to waste.

## Gosling’s Flash of Inspiration

Faced with this thorny problem, Gosling hit on an idea: **use a new language with a virtual machine to smooth over the hardware differences between microcontrollers**.

The virtual machine would act as an interpreter for the new language. All the team had to do was build an interpreter for each microcontroller, and software written in the new language could run on any of them.

The virtual machine had another advantage: the team could start writing software without worrying too much about hardware specs early in the project. They could develop the set-top box software on their familiar Sun Solaris workstations, provided they first wrote an interpreter for Solaris. Once the software was debugged, they could write an interpreter for whichever microcontroller made it into the final design and move the software over seamlessly.

Gosling had put the team on the right track. **He named the new language that ran on the virtual machine Oak**. Why Oak? Because there was an oak tree right outside the office window. It really was that offhand.

## A Set-Top Box Ahead of Its Time

After three years of hard work, the Oak-powered set-top box was finally ready in early 1994. Unfortunately, the market wasn’t interested.

At the time, even executives at American cable companies couldn’t get behind the idea of video on demand, or VOD. They clung to the idea that television was broadcast: we decide what you hear, we decide what you see. What do you mean, viewers get to watch whatever they want?

Ironically, just one year later, in the first half of 1995, VOD was taking off.

Sun’s set-top box had arrived a year too early. The project failed.

## A Second Chance: Oak Meets the Web

The set-top box project hadn’t made Sun any money, but Gosling’s team quickly shook off the disappointment and spotted a new opportunity.

By 1994, the web was starting to catch on. Gosling realized that his **Oak language + virtual machine** had something in common with a **web browser**.

A web browser can download and parse an HTML file, then display the page to the user. Browsers were available for Windows, Unix, Mac OS, and other platforms, so the same HTML page would look (almost) the same no matter which platform you opened it on.

Wasn’t Oak much the same? The same Oak code could run on different CPUs and platforms and produce the same results. If HTML could already make a page look the same everywhere, why not put Oak programs into it? Then a web page wouldn’t have to be static—its contents could respond to what the user did, because it could run software right there on the page.

So Gosling’s team regrouped and came up with a two-step plan. First, write a web browser in Oak. Second, add Oak to HTML so programs could run inside a web page, right in the browser.

They got straight to work. In 1995, the team built a browser similar to NCSA Mosaic, one of the most widely used browsers at the time. They called it WebRunner, a nod to the film *Blade Runner*, and later renamed it HotJava. WebRunner could not only parse HTML pages but also run programs written in Oak.

![The WebRunner (Hot Java) interface](img3.webp)

Oak had found a new job.

## Oak Becomes Java

In 1995, just as Gosling’s team was about to release Oak and the WebRunner browser, there was one last hiccup: Oak was already a registered trademark.

Oak Technology (OAKT) was an American semiconductor manufacturer, and Oak was its registered trademark. So Gosling’s team couldn’t call the language Oak anymore. What were they supposed to call it now?

Gosling looked around for inspiration. Then he spotted a bottle of coffee on a colleague’s desk. The label said Java. Gosling smiled. That’ll do.

And that’s how Oak became Java. While they were at it, WebRunner became HotJava.

![Java coffee. Was this the brand Gosling drank? Who knows.|500](img4.png)

## The Big Debut

At the launch, Gosling showed the audience the HotJava browser. They already knew browsers like Mosaic and Netscape, so they weren’t particularly impressed. Then Gosling asked them to look at a picture with a little ball in it. Still nothing. It was just a picture. Other browsers could display pictures too.

Then Gosling dragged the ball with his mouse, and the ball actually moved with the pointer. Wherever the pointer went, the ball followed. The audience was hooked. Their heads followed the ball, too: wherever it went, their heads turned.

By today’s web standards, making a little ball follow a mouse pointer is child’s play. But remember, JavaScript didn’t exist yet (it arrived in December 1995), and Flash came even later, in 1996. The story goes that a journalist caught that magical little interaction and wrote an article titled “*It moved, They are moved*.”

Java’s debut was a hit, and the industry took notice.

Netscape, then the browser with the biggest market share, approached Sun about getting Java programs to run in its browser too. When **Sun’s chief scientist John Gage announced at SunWorld that Java’s first public release (Java 1.0a2, bundled with the HotJava browser) was out on May 23, 1995**, Netscape executive vice president Marc Andreessen immediately announced that Netscape would support Java.

------

![](img5.webp)

On May 23, 1995, Gosling’s team crowded excitedly around an FTP server’s screen, watching downloads come in from around the world as if they were watching a stock ticker.

“Look, we’ve got one from Brazil!” A round of cheers.

“Hey, there’s another one from Mexico!” More cheers…

Within days, the FTP server’s connection was maxed out.

Java had made it.

🔚

![](img6.png)

Recommended Reading