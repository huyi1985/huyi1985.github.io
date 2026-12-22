# Converting x Miles to Kilometers with a Binary Matrix and the Golden Ratio—Just for Fun

Once you know that 1 mile equals 1.609344 kilometers, converting miles to kilometers is just a matter of multiplication.

For example, how many kilometers is 20 miles?

`20 × 1.609344 = 32.186880` kilometers, or about 32 kilometers.

Now let’s try **a delightfully weird way** to convert 20 miles to kilometers. We’re doing this purely for fun:

![Three matrix products give boxed values 21, 8, and 3, totaling 32 kilometers](img1.webp)

And what do you know? It’s 32 kilometers again!

## Why does this work?

The trick relies on a famous property of the Fibonacci sequence, `1, 1, 2, 3, 5, 8, 13, 21, 34, ...`: **the ratio of successive terms converges to the golden ratio**.

$$
\frac{F(n+1)}{F(n)} \to \varphi = \frac{1 + \sqrt{5}}{2} \approx 1.618
$$  
And as it happens, 1 mile is about 1.609 kilometers, just 0.5% off the golden ratio $\varphi$.

This **coincidence** means that if the number of miles happens to be a Fibonacci number, **the next Fibonacci number gives you an approximation in kilometers**. For example, the 7th Fibonacci number is 13. Convert 13 miles to kilometers and you get about 20.92, which is close to 21, the 8th Fibonacci number.

What about any positive whole number of miles? **Zeckendorf’s theorem** guarantees that it can be written uniquely as a sum of nonconsecutive Fibonacci numbers. So all you have to do is replace each term in the sum with the next Fibonacci number and add them up to get an approximate distance in kilometers.

For example, 20 can be written as `13 + 5 + 2`. Those are the 7th, 5th, and 3rd Fibonacci numbers, respectively.

To compute the `n`th Fibonacci number, we can use a neat property of the powers of the **Fibonacci matrix**, a **2 × 2 matrix made up entirely of 0s and 1s**:

$$

\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n = \begin{pmatrix} F(n+1) & F(n) \\ F(n) & F(n-1) \end{pmatrix}

$$

In other words, the `n`th power of the Fibonacci matrix contains the `n`th Fibonacci number and its immediate neighbors. Multiply that matrix on the right by the column vector $\begin{pmatrix} 1 \\ 0 \end{pmatrix}$, and you get both the next Fibonacci number $F(n+1)$ and the current one $F(n)$ in one go—the former is the approximate distance in kilometers, and the latter is the distance in miles.

So raising the matrix to the 7th, 5th, and 3rd powers gives us three pairs of Fibonacci numbers: the 8th and 7th, the 6th and 5th, and the 4th and 3rd.

Also, as the figure shows:

![Exact and Fibonacci mile-to-kilometer curves nearly overlap, with percentage error falling below](img2.png)

For small distances in miles, this weird little method can be quite a bit off. But as the distances get larger, the error tends to settle around the inherent 0.5% bias.

There’s no real point to it. It’s just for fun.

🔚

🧑‍💻 Reference code

![Python code converting miles to kilometers by multiplication and by Fibonacci matrix powers](img3.png)