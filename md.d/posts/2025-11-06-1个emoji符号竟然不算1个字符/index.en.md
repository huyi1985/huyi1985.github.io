# Wait, one emoji doesn’t count as one character?!

While trying to fix a bug, I typed a few lines of JavaScript into my browser console. The results caught me completely off guard:

![A few lines of JavaScript typed into the browser console](img1.png)

At first glance, each emoji looks like a single character, just in color. But the results showed that some emoji really do count as one character, others count as two, and some go all the way up to five.

A quick detour into the bug I was trying to fix. In the screenshot below, clicking “Decompress” is supposed to fill the grid on the left with text, one character per cell, like the grid paper we used to write essays on as kids. But in this bit of text (anyone recognize which Famicom game this screen is from?), there’s clearly just one space after the soccer ball emoji. Once the text lands in the grid, though, a second space appears out of nowhere.

![Can anyone tell which Famicom game this screen is from?](img2.webp)

Strings without emoji didn’t pick up any extra spaces, so I figured something was going wrong when I calculated **the length of an emoji**.

The reason is a little complicated, but here’s the short version:
* The calendar emoji (📅, can you see the emoji before the comma?) is a standalone symbol with the Unicode code point `U+1F4C5`, so the array returned by `Array.from()` has a length of `1`.
* The soccer ball emoji (⚽️) consists of two code points: `U+26BD` and `U+FE0F`. The second is called Variation Selector-16. It tells the system to display the symbol as a colorful emoji. Without it, you just get a plain black-and-white symbol.
* The family emoji (🧑‍🧑‍🧒) is even more complicated. It consists of five code points: three emoji for the family members—Dad, Mom, and me—and two Zero Width Joiners (ZWJs). A ZWJ joins multiple symbols so the system can render them as a single “family” icon. It’s the glue of the emoji world.

![The ZWJ is the glue of the emoji world](img3.webp)

As these examples show, an emoji can be made up of several Unicode code points, so it’s not always easy to say whether it counts as one “character.” We see a single icon or expression, but under the hood it may be a combination of symbols and control characters. In other words, what looks like “one character” doesn’t always correspond to one code point in storage or one element in an array.

🔚 Time for a coffee ☕️

----

## Ref

https://tw.piliapp.com/emojis/family/

```js
c = Array.from("📅")
['📅']
c.length
// 1

s = Array.from("⚽️")
// (2) ['⚽', '️']

f = Array.from("🧑‍🧑‍🧒")
// (5) ['🧑', '‍', '🧑', '‍', '🧒']
```