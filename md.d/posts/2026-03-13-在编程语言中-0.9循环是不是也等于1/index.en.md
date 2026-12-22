# Does 0.999… Equal 1 in Programming Languages, Too?

A few days ago, I wrote a short piece called “Counterintuitive! What’s the Sum of All the Decimals Between −1 and 1? Isn’t It 0?” I wasn’t expecting it to draw so many comments. I honestly don’t understand the math behind it, but this mathematically counterintuitive question (maybe mathematicians think it’s perfectly obvious) got me wondering what happens when you sum **floating-point numbers, the computer’s stand-ins for real numbers**, over a given range.

Strictly speaking, floating-point numbers aren’t a subset of the reals or the rationals. For one thing, math doesn’t have a special number called `NaN` (Not a Number)—or rather, a whole family of them. But without `NaN`, you’d have to wrap even basic arithmetic in `try-catch`.

For example, suppose there were no `NaN`. What should `sqrt(-1)` return? You might think a built-in complex number type would take care of everything. But then should `if sqrt(-1) < sqrt(-2)` be `true` or `false`?

The other day I thought of another slightly counterintuitive math question, though this one’s an old chestnut:

**Does 0.999999… (0.9 repeating) equal 1?**

![Black 0.999… on white, with the 9s shrinking toward the right](img1.webp)
**0.9 repeating = 1** is true in mathematics. But what about in programming languages?

Here’s where it gets interesting. **In mainstream programming languages**, a simple arithmetic expression **came out to 1 every time**, while **arbitrary-precision calculators and libraries got it “wrong.”**

## Computing `1/9*9` on a Computer

I tried calculating `1/9*9` in several mainstream programming languages. They all gave me **1.0**.

That’s because these general-purpose languages use **IEEE 754** double-precision floating-point arithmetic under the hood. `1/9` comes out to `0.1111111111111111` (16 significant digits). Multiply that by 9, and floating-point rounding just happens to nudge the result back up to `1.0`.

That “right answer” is really a case of **two rounding errors canceling each other out**. We got lucky.

The funny thing is, if you switch to an **arbitrary-precision** calculator like `bc`, you don’t get `1`.

`bc` is an **arbitrary-precision calculator** that comes with Unix/Linux systems. Use `scale` to set the number of decimal places:

```bash
$ echo "scale=10; 1/9*9" | bc
.9999999999

$ echo "scale=50; 1/9*9" | bc
.99999999999999999999999999999999999999999999999999
```

No matter how high you set `scale`, all you get is a `.` followed by a bunch of `9`s. It never reaches 1. Even if you set `scale` to 1000:

```bash
$ echo "scale=1000; 1/9*9" | bc
.9999999999999999999999999999999999999999999999999...（共1000个9）
```

Or crank it all the way up to the maximum, `scale=2147483647`:

```bash
$ echo "scale=2147483647; 1/9*9" | bc
Fatal error: Out of memory for malloc.
```

Bang! There goes all your memory.

The `bcmath` extension for PHP, “the world’s best language,” does arbitrary-precision arithmetic too:

```php
echo bcmul(bcdiv("1", "9", 50), "9", 50);
// 0.99999999999999999999999999999999999999999999999999
```

Same result: a string of `9`s that always falls just a tiny bit short of `1`.

As an aside, one of the maintainers of `bcmath` is a lovely young woman.

![Saki Takamachi, one of the maintainers of PHP’s bcmath extension](img2.webp)

## Why Does Arbitrary Precision Get It “Wrong”?

The key here is that **arbitrary precision isn’t infinite precision**.

In `bc`, `scale=50` means keeping 50 decimal places. The exact value of `1/9` is the infinitely repeating decimal `0.111111…`, but with `scale=50` it gets **truncated** to 50 places:

```
0.11111111111111111111111111111111111111111111111111
```

That’s no longer exactly `1/9`. It’s a teeny bit smaller. So when you multiply it by 9, of course you don’t get 1. You get:

```
0.99999999999999999999999999999999999999999999999999
```

IEEE 754 floating-point numbers, on the other hand, have only about 15–17 significant digits of precision, but they **round to the nearest representable value** (round to nearest, ties to even). The rounding errors in the two operations happen to cancel each other out, giving us the mathematically correct result.

So we end up with a curious result: **lower-precision floating-point arithmetic gets it right, while the higher-precision arbitrary-precision library gets it wrong**.

If you actually want an exact result, you need a **rational number** (fraction) type. For example, here’s Julia doing arithmetic with rationals (`Rational{Int64}`):

```julia
# `1//9`表示分数1/9，乘以9得到`9//9`，化简为`1//1`
julia> 1//9 * 9
1//1
```

Python’s `fractions` module can do it too:

```python
from fractions import Fraction
print(Fraction(1, 9) * 9)
# 1
```

Rational number types skip the decimal expansion and work directly with numerators and denominators, so there’s nothing to truncate.

## While We’re at It: Why 0.1 + 0.2 Doesn’t Equal 0.3

Here’s floating point’s most infamous moment: in most mainstream languages, `0.1 + 0.2` gives you:

```
0.30000000000000004
```

Python, JavaScript, Java, Ruby, C… not one of them is an exception. But PHP, once again “the world’s best language,” somehow gets it “right”:

```php
<?php
echo 0.1 + 0.2;
// 0.3
```

That’s because PHP’s default display precision (`precision=14` in `php.ini`) rounds the output. The value stored internally is exactly the same as in the other languages:

```php
<?php
printf("%.17g", 0.1+0.2);
// 0.30000000000000004

var_dump(0.1 + 0.2 == 0.3);
// bool(false)

echo bcadd("0.1", "0.2", 1);
// 0.3
```

So PHP only *looks* like it got the answer right. Deep down, it’s struggling just like every other language.

----

That’s the fun of floating point: **with less precision, you might fluke your way to the right answer; with more, you might still miss by a hair**. If you want mathematical exactness, it’s back to fractions.

After all, computers and mathematicians just don’t see things the same way.

🔚