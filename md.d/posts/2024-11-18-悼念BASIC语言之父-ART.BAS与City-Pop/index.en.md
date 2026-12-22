# Remembering a Father of BASIC: ART.BAS and City Pop

**On November 12, 2024, Professor Thomas E. Kurtz, one of the inventors of BASIC, passed away at the age of 96**.

![](img1.jpg)

> The two inventors of BASIC: John Kemeny (left) and Thomas Kurtz (right)

As the news spread, countless programmers on Hacker News and other tech communities began sharing their own stories about BASIC:

```BASIC
10 PRINT "WE REMEMBER KURTZ"
20 GOTO 10
```

![](img2.png)

In memory of Thomas E. Kurtz, let’s revisit an early-1980s fusion of BASIC code and art, then give it a City Pop soundtrack.

---

In August 1981, IBM and Microsoft teamed up to launch the first IBM PC (the IBM 5150). To show what this groundbreaking personal computer could do, Microsoft wrote several demos in BASIC. One of them was a program called **ART.BAS**.

The name ART more or less gives it away: this is a **work that brings computing and art together**. Let’s fire it up again.

![art.bas](img3.gif)

> You can try it yourself at https://www.pcjs.org/software/pcx86/app/ibm/BASIC/1.00/. Here’s how:
> 1. Wait for `A>` to appear on the screen.
> 2. Type `basica art.bas` and press Enter.
> 3. When "ART Version 1.00" appears, press the space bar.

Since the piece is called “The City,” those **randomly generated rectangles** must be meant to capture a booming metropolis. Behold, the ever-changing skyline!

(Though honestly, if I hadn’t done “The Skyline Problem” on LeetCode, I’d never have guessed those were supposed to be skyscrapers.)

```bas
1410 IX1=RND*250+35
1420 IX2=RND*250+35
1430 IX2 = (IX1-IX2)/3 + IX2
1440 IY1=RND*110+55
1450 IY2=165
1460 LINE (IX1,IY1)-(IX2,IY2),RND*2+1,BF
1470 LINE (IX1,IY1)-(IX2,IY2),0,B
1480 LINE (IX1+1,IY1+1)-(IX2-1,IY2-1),0,B
...
```

---

Speaking of booming cities, a genre called **City Pop** captured that energy particularly well.

**City Pop** emerged in Japan in the **late 1970s and through the 1980s**. It reflected the country’s fast-changing city life and economic prosperity, with a sleek, stylish, unmistakably urban sound.

City Pop blends pop, rock, funk, jazz, disco, and R&B, giving the music a rich, layered sound. Many of its songs conjure up leisurely drives, beach vacations, and neon-lit city nights.

ART.BAS generates its soundtrack at random using the code below, and all you get is buzzing. But what if we paired its visuals with City Pop…

```BASIC
1410 IX1=RND*250+35
1420 IX2=RND*250+35
1430 IX2 = (IX1-IX2)/3 + IX2
1440 IY1=RND*110+55
1450 IY2=165
...
1490 IA = ABS((IX1-IX2)*(IY1-IY2))
1500 IS = (36400!-IA)/360 + 37
1510 SOUND IS,2
```

And there you have it: art. Enjoy!



By the way, Bill Gates himself wrote a game in BASIC for the IBM PC. For that story, see “Bill Gates, a Donkey 🫏, and IBM.”