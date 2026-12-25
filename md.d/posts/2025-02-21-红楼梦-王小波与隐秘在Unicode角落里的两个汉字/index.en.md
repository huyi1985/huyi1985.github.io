# *Dream of the Red Chamber*, Wang Xiaobo, and Two Chinese Characters Hiding in a Corner of Unicode

The two Chinese characters I’m about to tell you about aren’t often seen (though people say them all the time).

Both characters appear in *Dream of the Red Chamber*. But of the many editions of the novel, only a handful contain them. In most editions, there’s no trace of either character. Some even cut the entire sentence they appear in.

The two characters also turn up in Wang Xiaobo’s *Love in the Age of Revolution*, disguised as a pair of stand-ins.

Unicode, which covers almost every writing system and symbol in the world, tucks these two characters away in a block called “CJK Unified Ideographs Extension B.” Without the right font or software, you won’t see what they actually look like. All you’ll get is a block of “tofu.”

**The two characters are U+23B20 and U+23B36.**

> Unicode characters are often written with a `U+` followed by four to six hexadecimal digits. The letter “A,” for example, is `U+0041`.

Why call it “tofu”? Because if you look up U+23B20 or U+23B36 in your browser, chances are you’ll just see little boxes that look like blocks of tofu. (I’m using Chrome on macOS.)

![](img1.png)


Enough with the suspense. What are the two characters already?

Let’s turn to Chapter 9 of one of the major editions of *Dream of the Red Chamber*, *The Story of the Stone with Zhiyanzhai’s Reappraisals*. Take a look at the two pages below, especially the last line on the right-hand page and the first line on the left-hand page.

![](img2.png)

Found the two characters yet? If not, here’s what Wang Er, a character in Wang Xiaobo’s novel, has to say:

> …Zhanba was an inquisitive kid. He was always asking me questions at work, sometimes about geometry, sometimes about literary allusions, and I answered them as best I could. Once he asked me what “a zhanba poking its way in” (一个毡巴往里戳) meant. That one stumped me. I asked him where he’d read it, but he wouldn’t tell me. Later I figured it out myself: it had to be from *Dream of the Red Chamber*! … From then on I called him Zhanba, Ah-Zhan, Little Zhan, and so on. One night I heard a Beatles song on shortwave radio, and the next day at work I spent the whole day singing to that tune: Zhan zhan zhan zhan zhan zhan zhan…

Bet you can guess the two characters now.

All right, quit snickering. Let’s figure out why they won’t display. Are they just too filthy?

It’s not just these two characters, actually. Plenty of Chinese characters in CJK Unified Ideographs Extension B (and Extensions C, D, E, and so on) also show up as tofu.

![](img3.png)

To understand why some characters display properly and others don’t, we first need two terms.

In computing and typography, there are two related concepts: **characters and glyphs**. In everyday life, we don’t pay much attention to the distinction. We tend to call any letters or symbols we see “characters,” especially on a screen.

A character is actually quite abstract: it’s a written symbol or a unit of meaning. The letter “A,” the Chinese character “你,” and the symbol “@” are all characters.

Characters are also the basis of text encoding. Encoding systems such as ASCII and Unicode assign each character a unique number called a code point. In Unicode, for example, the character “A” is assigned the number 65 (0x41 in hexadecimal).

A glyph, on the other hand, is the specific visual form a character takes. A single character can have several glyphs, reflecting different ways of writing or printing it. The character “g,” for instance, doesn’t look quite the same in every font.

![](img4.png)


You may have noticed another key ingredient here: the font. Think of a font as a bridge between characters and glyphs. So can we get those two characters to appear just by switching fonts? Yes. SimSun-ExtB on Windows, for instance, can display them.

But what happens if that bridge doesn’t quite reach the other side—if the font doesn’t supply a glyph for the character?

That’s where it gets complicated. There’s no single answer without knowing the setup. What shows up depends on both the font and the software. Some programs automatically find a font with the right glyph; others don’t. Try typing `23B20` in Windows WordPad and then pressing `Alt + x` to see what happens. Watch the font name: does it switch automatically from the default SimSun to SimSun-ExtB?

And tofu isn’t the only fallback glyph. When the right glyph can’t be found, you might see something like
![](img5.png)
instead. If you have the **Last Resort font** installed (https://github.com/unicode-org/last-resort-font), you might even see symbols like these:

![](img6.png)


The line Wang Xiaobo quotes about “a zhanba poking its way in” comes from Chapter 28 of *Dream of the Red Chamber*. Interestingly, some editions, such as the edition with Qi’s preface, use two other “tofu” characters.

![](img7.png)
Want to know their Unicode code points?


Electronics are everywhere now. We can see just about anything on a screen, and it feels as though we’ve seen far more than people centuries ago ever did. And yet all they had to do to see those two characters was open a book.


----


> Ge Ling from *Stories from the Editorial Board*

https://www.quora.com/What-symbol-is-the-square-box-shown-for-non-representable-Unicode-characters What-symbol-is-the-square-box-shown-for-non-representable-Unicode-characters

> Introduce this Unicode block


https://unicode.org/faq/unsup_char.html

U+23B20 : https://codepoints.net/U%2B23B20?lang=en

![](img8.png)

https://codepoints.net/U%2B23B36
![](img9.png)

U+23B2C 毛 + 及
![](img10.png)

https://zi.tools/zi/%E2%BF%BA%E6%AF%9B%E5%85%AB 毛 + 八 20262 

CJK_Unified_Ideographs_Extension_B https://en.wikipedia.org/wiki/CJK_Unified_Ideographs_Extension_B


Appear only in certain editions of *Dream of the Red Chamber*; turn up as substitute characters in Wang Xiaobo’s work

P215 Zhiyanzhai’s Reappraisals 



Chapter 28 http://www.guoxue123.com/hongxue/0001/scjs/091.htm

https://www.fileformat.info/info/unicode/char/23b20/index.htm
https://www.fileformat.info/info/unicode/char/23B36/index.htm

https://blog.wenxuecity.com/myblog/5439/200507/4214.html A Polite Discussion of Swear Words in *Dream of the Red Chamber*

https://en.wikipedia.org/wiki/Private_Use_Areas

## Unicode

--> Does PHP 5.2’s json_decode have a bug?

https://learn.microsoft.com/en-us/globalization/encoding/unicode-standard

https://medium.com/free-code-camp/a-beginner-friendly-guide-to-unicode-d6d45a903515

https://pro.arcgis.com/en/pro-app/latest/help/data/geodatabases/overview/a-quick-tour-of-unicode.htm A quick tour of Unicode—ArcGIS Pro

https://learn.microsoft.com/en-us/globalization/encoding/unicode-standard Microsoft The Unicode standard

https://medium.com/free-code-camp/a-beginner-friendly-guide-to-unicode-d6d45a903515 A Beginner-Friendly Guide to Unicode 😎

**Turns out *Dream of the Red Chamber* even has Chinese characters that aren’t in Unicode**

  

The first two are writers; if you really want to force a connection, Wang Xiaobo was a programmer back in the day: C++, wrote his own input method


The connection between the three  

Chapter 9: A Ruckus in the Schoolroom

Wang Xiaobo: 毡巴 (Zhanba)

Unicode combining characters: can you type them?

Windows Private Character Editor; movable type: carve a new piece of type on the spot

Characters that show up as “tofu”

Write to Unicode

http://www.xn--fiqw8a84fj7obs4b.com/html/news/yanjiu/20237/news_1356.html