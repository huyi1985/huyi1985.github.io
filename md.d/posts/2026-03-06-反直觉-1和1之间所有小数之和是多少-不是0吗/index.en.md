# Counterintuitive! What’s the Sum of All the Decimals Between -1 and 1? Isn’t It Zero?

Yesterday I came across a post about a math question with a counterintuitive answer.

![Chinese social media post with an open-book icon asking for the sum of reals in −1,1](img1.webp)

“What do you get if you add up all the real numbers in `[-1, 1]`?”

The answer is that it depends on the order in which you add them, and within the existing mathematical framework, **you can’t prove the answer is 0**!

Take any decimal in `[-1, 1]` and multiply it by `-1` to get its opposite. Add the two together and you’re guaranteed to get 0. It seems obvious that everything should cancel out, yet the result isn’t 0. How counterintuitive!

**So is the sum of all the floating-point numbers in `[-1, 1]` equal to 0?**

There’s one **crucial difference** between floating-point numbers and mathematical real numbers: floating-point numbers can represent only a finite set of real numbers, not every point on the number line. The most famous example is probably `0.1 + 0.2 != 0.3`. The reason you get `0.30000000000000004` is that `0.1` and `0.2` can’t be stored exactly in binary, and the accumulated rounding error gives you a result that doesn’t match your intuition.

Computers use the IEEE 754 standard for floating-point numbers, with 32-bit single-precision and 64-bit double-precision formats. **At heart, they’re binary numbers with a specific layout**: one sign bit, several exponent bits, and several significand bits.

So why not enumerate every 32-bit or 64-bit pattern and reinterpret each one as a floating-point number? (That’s not a type conversion from an integer `x` to `x.0`; it means reading the bits directly according to the IEEE 754 rules.) Then we can keep the numbers in `[-1.0, 1.0]`, add them up, and see if we get `0.0`.

It sounds like a simple job for a `for` loop. And surely the answer is `0.0`, right? After all, finite positive and negative floating-point numbers are symmetric: flip the sign bit of any positive floating-point number `x` and you get `-x`. Add them together and you get `0.0`. In practice, though, there are a lot more snags than you might expect.

## Iterating Through 2⁶⁴ Floating-Point Numbers Must Take a While, Right?

There are `2⁶⁴` bit patterns for 64-bit double-precision floating-point numbers. How big is that? `2⁶⁴ ≈ 1.8 × 10¹⁹`. So going through all of them must take a while. A few hours, maybe?

A modern CPU runs at around 3 GHz, which puts it in the ballpark of `10⁹` simple operations per second. Even if each loop iteration took just one clock cycle, we’d still need `1.8 × 10¹⁹ / 10⁹ = 1.8 × 10¹⁰` seconds. That’s not a few hours—it’s about **570 years**! So **iterating through every double-precision floating-point bit pattern is completely impractical**.

What about single precision? There are `2³² ≈ 4.3 × 10⁹` patterns in all. By the same rough estimate, going through them should take only a few seconds. That’s perfectly manageable. So let’s iterate through all `2³²` bit patterns, pull out the floating-point numbers in `[-1.0, 1.0]`, and add them up.

Here’s the code in Rust:

![Rust code scans all bit patterns, collecting and counting f32 values in −1, 1](img2.png)

```rust
let mut count: u32 = 0;
let mut numbers: Vec<f32> = Vec::new();

let start = Instant::now();

for bits in 0..=u32::MAX {
	let f = f32::from_bits(bits);

	if (-1.0..=1.0).contains(&f) {
		count += 1;
		numbers.push(f);
	}
}

let elapsed = start.elapsed().as_secs_f64();

println!("=== Brute Force: all u32 -> f32 ===");
println!("Total patterns:  {}", 1u64 << 32);
println!("In [-1, 1]:      {count}");
println!("Collect time:    {elapsed:.3} seconds");
```

Output:

```
=== Brute Force: all u32 -> f32 ===
Total patterns:  4294967296
In [-1, 1]:      2130706434
Collect time:    6.041 seconds
```

## The Result Is 4194304!

Now we can add up the floating-point numbers in `[-1.0, 1.0]` one by one, in the order we collected them:

![Rust summation loop with a comment showing f32=4194304 and f64=0.015625](img3.png)

```rust
let mut sum32: f32 = 0.0;
let mut sum64: f64 = 0.0;
for &f in numbers {
    sum32 += f;
    sum64 += f as f64;
}

// 结果为：
// f32=4194304  f64=0.015625
```

With an `f32` accumulator, the result is `4194304` (that’s `2²²`)—a far cry from `0`! Even with an `f64` accumulator, we’re still off by `0.015625`. Still not zero.

If even `0.1 + 0.2` doesn’t come out to exactly `0.3`, this many floating-point additions are bound to introduce some error. Maybe sorting the numbers from smallest to largest before adding them would help?

```
Sum (sorted):    f32=2122729.5  f64=-0.015625
```

Still not `0`.

Now that we’ve sorted the numbers, why not take a page from young Gauss and his trick for calculating `1+2+...+100`: pair up the ends? Add the smallest negative number to the largest positive number, then the second smallest to the second largest, and so on. Positive and negative `f32` values are exactly symmetric (`sorted[i]` and `sorted[n-1-i]` are opposites), so every pair adds up to `0`. Surely this time we’ll get `0`.

![Rust code sums pairs from opposite ends, adding the middle element for odd lengths](img4.png)

```rust
for i in 0..n / 2 {
    let pair32 = sorted[i] + sorted[n - 1 - i];
    sum32 += pair32;
}
if n % 2 == 1 {
    sum32 += sorted[n / 2];
}
```

This time we finally get `0`, just as intuition told us we would.

## A Few Interesting Observations and More Ways to Sum

By enumerating all the single-precision floating-point numbers in `[-1.0, 1.0]` to simulate this counterintuitive math problem, we can see a few interesting things:

* **Floating-point numbers are very unevenly distributed**: Nearly half of all 4.3 billion `f32` bit patterns—2.13 billion of them—represent numbers in `[-1, 1]`. In other words, floating-point numbers are packed tightly near 0 and get sparser the farther away you go
* **The order of addition determines the result**: This is a neat echo of the original math question’s claim that “the sum of (infinitely many) real numbers depends on the order of addition”
* **More precision isn’t a cure-all**: Even with an `f64` (double-precision) accumulator, there’s still some error left after 2.1 billion additions
* **Big numbers swallow small ones**: Once a single-precision accumulator reaches about `2²⁴ = 16777216`, adding a number whose absolute value is less than `1` can have no effect at all

How else could we tweak the algorithm for summing `n` floating-point numbers?

**Shuffle first, then sum**: Randomly shuffle the floating-point numbers in `[-1.0, 1.0]` before adding them. Mixing positive and negative numbers gives them more chances to cancel than in the naive pass, but the result can vary from run to run. Randomness comes with uncertainty.

**Kahan summation**: This numerical algorithm is specifically designed to reduce the error that accumulates when you add floating-point numbers. It uses an extra compensation variable, `c`, to track the low-order bits lost in each addition and compensate for them in the next:

![Rust code for compensated floating-point summation with Chinese comments](img5.png)

```rust
let mut sum: f32 = 0.0;
let mut c: f32 = 0.0;        // 补偿变量
for &f in numbers {
    let y = f - c;            // 补偿上次丢失的部分
    let t = sum + y;          // 加到累加器
    c = (t - sum) - y;        // 计算本次丢失的部分
    sum = t;
}
```

----

Intuition can sometimes lead us astray.

In the world of floating-point numbers, even when positives and negatives look perfectly symmetric, the order and precision of the computation can quietly change the result. Even plain old addition can surprise you.

🔚

Related articles