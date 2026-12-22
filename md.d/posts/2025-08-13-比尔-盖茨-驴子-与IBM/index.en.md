# Bill Gates, a Donkey 🫏, and IBM

The American computer industry was booming in the 1970s, and personal computers were coming out one after another. First came the Altair 8800 from MITS (Micro Instrumentation and Telemetry Systems), followed by microcomputers like Tandy Corporation’s TRS-80 and Apple’s Apple II. The field was wide open, and every contender had its moment in the spotlight.

Naturally, IBM wanted in on the action. After taking a close look at several popular computers, its executives decided to build their machine around an Intel microprocessor. For the software, IBM approached Microsoft, which had already supplied BASIC for most personal computers on the market.

At the time, Microsoft was a five-year-old company with only a few dozen employees. Not wanting a giant like IBM to look down on him, Bill Gates traded his ever-present T-shirt, jeans, and sneakers for a sharp suit and gleaming dress shoes, and sat down for talks with IBM.

> In July 1975, Bill Gates (20) and Paul Allen (22) officially founded Microsoft in Albuquerque, New Mexico. The company’s first deal was to sell MITS (Micro Instrumentation and Telemetry Systems) a BASIC interpreter that ran on its Altair 8800 computer, powered by an **Intel 8080** CPU.

In November 1980, Microsoft and IBM finally signed a contract to develop a personal computer together. Under the terms of the agreement, Microsoft had until the following summer to deliver an operating system for the **Intel 8088 CPU** (the system that would become MS-DOS), along with BASIC, FORTRAN, and other languages that could run on it.

---

Bill Gates and his team plunged straight into development. It was anything but easy. The deadline was tight and the technical problems were brain-melting, but the working conditions were harder to bear than either.

Microsoft had rented a few offices on the eighth floor of the National Bank Building in suburban Seattle. “National Bank Building” sounds like a pretty swanky address, but to prevent leaks, IBM insisted that Microsoft’s engineers and all their equipment squeeze into a tiny room that could be locked (reportedly less than six square meters). There were no windows and no air conditioning. Even when the temperature climbed above 38°C, IBM’s “overseers” wouldn’t let the Microsoft guys open the door to cool off. The heat made the hardware unreliable, too. Sometimes the engineers spent days just figuring out whether a problem was in the hardware or the software.

Even under those conditions, Gates found a way to have a little fun. He and his colleague Neil Konzen wrote a game to show off what the IBM PC and BASIC could do. That game was DONKEY (filename: DONKEY.BAS). Yes, a donkey. 🫏

> **BASIC** (Beginner's All-purpose Symbolic Instruction Code) is an early programming language designed to help people with no programming experience get started quickly. **John G. Kemeny** and **Thomas E. Kurtz** developed it at Dartmouth College in **1964**, primarily so that students could write programs using simple commands.
> 
> Microsoft supplied BASIC for most early personal computers. In those days, when software was scarce, users often wrote their own applications in BASIC instead of buying them off the shelf.

---

Now let’s behold the masterpiece jointly developed by Bill Gates, the richest man in the world, and Neil Konzen, hailed as a programming whiz!

![](img1.webp)

Uh… that’s it?

> You can play the game here: 🔗https://www.pcjs.org/software/pcx86/app/ibm/basic/1.00/donkey/

The most important skill for playing this game probably isn’t switching lanes fast enough to dodge a donkey. It’s imagination. You have to imagine that the creature that looks like a cross between a cow and a unicorn is a donkey; that the little lurch every time your race car dodges it means you’re picking up speed; and that the monotonous noise from the speaker is the *whoosh* of a last-second escape… About the only thing that feels like a proper video game is the car shattering into pieces when you hit the donkey.

The two programming heavyweights wrote the game in just over 130 lines of BASIC. Those lines are riddled with `GOTO` statements, making for a tangled mess. It’s a chance to see not only what two software wizards could do, but also the charms of an ancient language born in 1964.

![](img2.png)

Read through the source code and one word springs to mind: messy. No blank lines, no indentation, and multiple statements crammed onto the same line. Look a little closer and the code smells start to waft out. The variable names are inconsistent: `CX` and `CY` are the **C**ar’s coordinates, but the **D**onkey’s are `DX` and `Y`, not `DX` and `DY`. And the names aren’t exactly self-explanatory. Can you tell what `SD` and `SM` mean at a glance? Maybe `SD` stands for _successes donkey_, the number of times the donkey wins. As for the `M` in `SM`, maybe it’s the first letter of some race car’s name. So much for Bill Gates’s coding style.

On the other hand, BASIC could do plenty of things that modern languages don’t have built in (libraries and extensions don’t count). For example, you could put text at a specific spot on the screen like this:

```basic
1620 LOCATE 3,5:PRINT "Donkey"
1630 LOCATE 3,29:PRINT "Driver"
1631 LOCATE 19,25:PRINT"Press Space  ";
```

It’s not that you can’t do the same thing in a modern language. It’s just not quite so straightforward. You either count out your whitespace very carefully or reach for a library like **curses**.

Then there are the donkey and race car sprites, whose shapes are defined entirely in code rather than stored in image files. BASIC has a built-in Turtle-like drawing command:

```basic
1970 DRAW"M+2,-4R8M+1,-1U1M+1,+1M+2,-1
1980 DRAW"M-1,1M+1,3M-1,1M-1,-2M-1,2"
1990 DRAW"D3L1U3M-1,1D2L1U2L3D2L1U2M-1,-1"
2000 DRAW"D3L1U5M-2,3U1"
```

> **Turtle** graphics are a drawing mode in Logo, a programming language for teaching children. A “turtle” on the screen acts like a pen: it moves in response to your commands and leaves a trail behind it. By telling the turtle where to go, you can draw all kinds of shapes.

The letters `M`, `D`, and `R` are commands, and the numbers that follow them tell the pen where or how far to go. For example, `M+2,-4` draws a straight line from the current position to a point two units to the right and four units up, **M**oving the pen to that endpoint. `D3` draws a straight line three units **D**own…

Hand those drawing commands over to Logo’s little turtle and, sure enough, you get a donkey:

![](img3.png)
> https://www.calormen.com/jslogo/

```
clearscreen
SETXY 24 48
SETXY 120 48
SETXY 132 60
SETXY 132 72
SETXY 144 60
SETXY 168 72
SETXY 156 60
SETXY 168 24
SETXY 156 12
SETXY 144 36
SETXY 132 12
SETXY 132 -24
SETXY 120 -24
SETXY 120 12
SETXY 108 0
SETXY 108 -24
SETXY 96 -24
SETXY 96 0
SETXY 60 0
SETXY 60 -24
SETXY 48 -24
SETXY 48 0
SETXY 36 12
SETXY 36 -24
SETXY 24 -24
SETXY 24 36
SETXY 0 0
SETXY 0 12
```

Oh, and the first drawing command is missing its closing quotation mark (`"`). The program runs anyway!

The cleverest bit is that it takes just four lines of code to make the dashed centerline of the road stream backward, creating the effect (or illusion) of a race car speeding ahead.

```basic
...
1510 DIM B%(300)
1520 FOR I=2 TO 300:B%(I)=-16384+192:NEXT
1530 B%(0)=2:B%(1)=193
...
1760 IF Y AND 3 THEN PUT (140,6),B%
...
```

It’s like those pictures on the back of plastic rulers we played with as kids: rock the ruler back and forth a little and the picture changes. It looks like animation, but it’s really just two images taking turns.

![img](img4.gif)

---

Microsoft’s partnership with IBM laid the groundwork for its dominance of the operating system market. And years later, Bill Gates still remembered writing DONKEY as if it were yesterday.

Speaking at Tech Ed in 2001, Gates recalled how DONKEY came to be:

> Neil Konzen and I stayed up late one night writing a little application to show what the BASIC built into the IBM PC could do. That was Donkey.bas. We were pretty excited about it.