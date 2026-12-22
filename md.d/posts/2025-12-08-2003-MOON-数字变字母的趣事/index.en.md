# 2003=MOON: The Fun of Turning Numbers into Letters

In episode 123 of *Detective Conan*, “The Weather Girl Kidnapping Case,” a strange string of numbers suddenly appears on Conan’s pager (this episode aired in 1998, after all): 9109, 110, **2003**, 00… They’re actually coded calls for help from the kidnapped weather presenter. By chance, Conan turns his pager sideways, and it hits him: **“2003” isn’t a number—it says MOON**.

![“2003” isn’t a number—it says MOON](img1.webp)

Look at those four digits sideways and **3 looks like an M, 0 looks like an O, and 2 looks like a wonky N**. She’s trying to tell him: I’m being held somewhere I can see the moon! (If she could call the paging service, why didn’t she just call the police?)

You might remember that early calculators and digital watches used **seven-segment displays**. Each digit from 0 to 9 is made up of some combination of seven little horizontal and vertical bars. Most elevator floor displays still use the same style.

Seven-segment displays were designed mainly for Arabic numerals, but they can just about manage simple letters like H, L, P, and U. Turn the display upside down—rotate it a full 180 degrees (or grab yourself a giant cauldron)—and something weird happens: some of the digits turn into letters:

* 3 → E  
* 4 → h  
* 5 → S  
* 6 → g

The clue that cracks the case in the anime—turning 2003 into MOON—uses the same trick, just with a 90-degree turn.

![What seven-segment digits look like when rotated](img2.webp)

When I watched this episode as a kid, I was hooked on the idea of turning numbers into letters. I tried to find strings of digits that could spell English words. But I didn’t know how to program yet, and working through the dictionary by hand was mind-numbing, so I soon gave up. (I probably abandoned the project before I even got to *abandon*.)

As it happens, **Brian Kernighan**, one of the core members of the early Unix team, found himself on almost exactly the same “case.”

It was around 1972 when, just like Kogoro Mouri, he got a call for help. On the other end was a researcher from another department:

“I noticed that when you turn a calculator upside down, some of the digits become letters. A 3 turns into an E, for example, and a 7 turns into an L. Don’t you have an English dictionary on your computer? Could you look up all the words you can spell with those digits?”

“So what letters can you see when you hold the calculator upside down?” Kernighan asked.

“B, E, H, I, L, O, S,” came the reply.

![What letters can you see when you hold the calculator upside down?](img3.webp)

Case just about closed!

Kernighan hung up, put his hands back on the keyboard, and, without writing a single line of code, simply typed one command:

`grep '^[behilos]*$' /usr/dict/web2`

`/usr/dict/web2` was the second edition of *Webster’s New International Dictionary*, with more than 230,000 English words. The command says: **show only the words made up entirely of the letters b, e, h, i, l, o, and s**.

The system came back with an answer in an instant: **“There is only one truth”—and 263 words.** The vast majority were so obscure that even native English speakers wouldn’t recognize them. Kernighan printed the list and mailed it to the researcher.

The researcher never called back. Presumably he was too busy spelling words on his calculator.

🔚

More related stories