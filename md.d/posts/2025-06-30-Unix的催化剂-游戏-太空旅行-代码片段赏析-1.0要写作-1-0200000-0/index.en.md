# The Game That Catalyzed Unix · A Look at _Space Travel_’s Code: Why 1.0 Is Written “1;0200000;0”

In 1968, management pulled the plug on a project Ken Thompson had poured himself into. His department began to reorganize, and overnight his development environment went from a freeway to a muddy back road. When he asked for a new machine so he could keep working, his bosses flatly refused. But Ken didn’t stop tinkering, and he couldn’t stop thinking about the **spaceflight simulation game he’d written himself: _Space Travel_**.

![A screenshot of _Space Travel_](img1.png)

Many readers have probably heard what happened next more than once.

Ken noticed an old PDP-7 sitting in a corner of the lab and decided to port _Space Travel_ to it so he could play whenever he felt like it. The port was a slog: the PDP-7 had no decent development tools, so much of the work had to be done from scratch. But in the process, Ken and his colleagues started building their own toolchain and, bit by bit, put together a brand-new system on that old machine. That system was the first version of Unix.

You may have read that story plenty of times. But **what did the code for the PDP-7 version of _Space Travel_ actually look like?** Far fewer people have seen it. Today, let’s take a look at one little snippet.

![A code snippet from the PDP-7 version of _Space Travel_](img2.png)

## A Planetary Property Called “prsq”

These two snippets are among the easiest parts of the program to figure out. On the left is a list of 32 celestial bodies, including the Sun, Earth, and Mars. On the right are 32 lines of data, each with three numbers separated by semicolons. Since there are as many lines as there are names, it’s easy to guess that the numbers describe some property of those bodies. The label `prsq:` tells us what it’s called: “prsq.”

So what is “prsq”? It stands for “**P**lanet **R**adius **S**quared.” What’s actually stored here, though, isn’t the radius squared itself, but the ratio of each body’s squared radius to Earth’s squared radius. In other words, Earth’s radius squared is the unit of measure. And since Earth is the reference, its value is naturally 1.0.

Earth comes second in the `name` list on the left. So what’s the second entry in the `prsq` list on the right?

![Why is Earth’s prsq 1;0200000;0?](img3.png)

`1;0200000;0`—the first number is indeed `1`, but what’s that `2` doing in there? In any case, this is the neatest line in the entire list. The others look like gibberish.

Let’s see if we can make sense of these numbers.

## Decoding “1;0200000;0”

To make sense of this old data, we first need to know what kind of machine the PDP-7 was and how it represented fractions.

The PDP-7 was a 1960s minicomputer, and it differed from today’s computers in all sorts of ways. “Mini,” they called it. Just look at how much room one of these things took up.

![The PDP-7, a 1960s minicomputer](img4.webp)

One feature of the PDP-7 was its **18-bit memory words**. A word held 18 bits rather than the familiar 8 bits of a byte.

You may also have noticed the leading zeros in the `prsq` list: those are octal numbers. Each octal digit represents 3 binary digits, or bits, and 18 divided by 3 is exactly 6. So 18 bits fit neatly into 6 octal digits. What if we used hexadecimal, as we commonly do today? Each hex digit represents 4 bits, and 18 divided by 4 is 4.5. That leaves you treating the leftmost digit differently from the rest, which is fiddly and easy to get wrong.

Here’s what the three semicolon-separated octal numbers on each line mean:

The first is the simplest: it gives the **exponent**, which is the power to which 2 is raised. It can be positive or negative.

The second octal number (6 digits, or 18 bits) is a little more complicated. In binary, the leftmost bit gives the **sign** of the **mantissa**: `1` for negative, `0` for positive. The remaining 17 bits make up the **first half of the mantissa**. From left to right, the bits have successively smaller weights: 2⁻¹, 2⁻², 2⁻³, and so on, down to 2⁻¹⁷ for the last bit.

The third octal number also represents 18 bits (pad it with zeros on the left if needed). It holds the **second half of the mantissa**. From left to right, the weights are 2⁻¹⁸, 2⁻¹⁹, and so on, all the way down to 2⁻³⁵.

To turn these three octal numbers back into a decimal value, multiply each mantissa bit by its weight and add up the results. Then multiply by `1` or `-1` to apply the sign, and finally by 2 raised to the given exponent.

Let’s try that with the ratio of Earth’s squared radius to itself. This one we can do in our heads:

`1;0200000;0: +1 × 2¹ × 2⁻¹ = 2 × 0.5 = 1`

It really is 1. Now let’s work out the ratio of the Sun’s squared radius to Earth’s:

![Calculating the ratio of the Sun’s squared radius to Earth’s by hand](img5.png)

The result is about `11924.6400`. That’s slightly different from what we get by using `696000 km` for the Sun’s radius and `6371 km` for Earth’s: `696000² ÷ 6371² = 11934.4736`.

We can also turn this rule into code and calculate `prsq` for the other celestial bodies (see the reference code at the end of the article).

The `prsq` code makes up a tiny part of the game, and it’s one of the more “readable” parts at that. Even so, it’s pretty opaque at first glance. Programmers back then really did have to think close to the hardware, and that took both skill and patience.

Incidentally, modern assembly languages let us write decimal fractions the way we normally would. But once a number lands in memory, even something as simple as `1.0` isn’t so easy to recognize. Looking at `000001c0: 00 00 80 3f`, can you tell at a glance that there’s a 4-byte `float 1.0` at memory address `0x000001c0`?