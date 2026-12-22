# Counterintuitive: What Do All the Decimals Between -1 and 1 Add Up To?

I came across a post about a math question with a counterintuitive answer.

“What do you get if you add up all the real numbers in `[-1, 1]`?”

The answer is that it depends on the order in which you add them. Within the current mathematical framework, you can’t prove that the answer is 0! You’d think you could take any number in `[-1, 1]`, multiply it by `-1` to get its opposite, and add the two to get 0. Talk about counterintuitive.

So what about all the floating-point numbers between `[-1, 1]`? Do they add up to 0?

There’s one key difference between floating-point numbers and mathematical real numbers. [Fill in: Floating-point numbers can represent only some real numbers. The most famous example is that 0.1 + 0.2 != 0.3. It actually equals ~.]

We know that [fill in: floating-point numbers come in single and double precision, which are essentially 32-bit and 64-bit binary numbers with a specific layout]. So we can enumerate all the 32-bit or 64-bit patterns—2^32 and 2^64 of them, respectively. In other words, we can count from 0 to the maximum `uint32` or `uint64` value and reinterpret each bit pattern as a float (not do the kind of conversion that turns x into x.0). Then we just keep the values in `[-1.0, 1.0]`, add them up, and see if we get 0.0. Right?

It looks like a job for a single `for` loop. And surely the answer is 0, since positive and negative floats are symmetric. In practice, though, there’s a lot more to it than you might think.

For double precision, 2^64 is a huge number, and going through `[0, 2^64)` would take a long time. A few hours, maybe? Ten hours or more? In reality, though, [do the math: express the count as a power of ten, use the clock speed of a modern CPU core to estimate the number of operations per second, and work out how long a full pass would take].

What about single precision? [Add: There are 2^32 patterns in all. How long would it take to go through them once?]

That’s manageable, so let’s go through all 2^32 bit patterns, pick out the values in `[-1.0, 1.0]`, and add them up. Here’s some sample code:

And the result is ~. It’s that much bigger than 0.0! Why?

If there’s already rounding error in something as simple as comparing 0.1 + 0.2 with 0.3, there’s bound to be some when we add up this many floats. Maybe sorting them first would help? But the result is still way off.

Now that we’ve sorted them, why not try the trick the mathematician Gauss used as a kid to add 1 + 2 + ... + 100? Add the first number to the last, the second to the second-to-last, and so on. This time we finally get 0, just as we’d expected.

What else could we tweak about this algorithm for summing n floating-point numbers? We could shuffle the floats in `[-1.0, 1.0]` before adding them. Would using a double-precision accumulator change the result?

Here’s how the different summation strategies compare:

Actually, there’s one more approach:

Recreating this counterintuitive math problem by enumerating the floating-point numbers in `[-1.0, 1.0]` reveals a few quirks:

* Total patterns:  4294967296. In [-1, 1]:      2130706434. That means nearly half of all single-precision bit patterns represent values between -1 and 1. Floating-point numbers aren’t evenly spaced along the real number line.
* [Explain why Sum (naive):     f32=4194304  f64=0.015625.] The f64 result is much closer to 0, while the f32 result is much larger.
* 

A bit of a tangent: whenever I see “single precision” and “double precision,” I can’t help thinking of the case where an international student shot and killed his adviser. If I remember right, it was during the thesis defense that the adviser asked why he hadn’t used double precision.