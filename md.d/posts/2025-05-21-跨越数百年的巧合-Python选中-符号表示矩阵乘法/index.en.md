# A Coincidence Centuries in the Making: Why Python Picked @ for Matrix Multiplication

Python 3.5 introduced @ as the operator for matrix multiplication, as specified in PEP 465. The proposal was eminently practical, but it did no “archaeological” digging: it made no reference to any of @’s earlier uses.

So the moment the proposal was implemented, a coincidence centuries in the making quietly fell into place.

Before we hop in our time machine and head back to the days when @ was already in wide use, let’s talk about why Python went to the trouble of introducing a new operator just for matrix multiplication.

First, `A @ B` **looks more like mathematical notation**. In math, matrix multiplication is usually written as A⋅B (with the multiplication dot ⋅ often omitted), not as a call like `dot(A, B)` or `A.matmul(B)`. With `A @ B`, the code looks almost exactly like the formula. It’s easier to write and easier to follow, making the code **more readable and maintainable**.

Second, `@` **avoids ambiguity**. In numerical computing, there’s more than one way to multiply matrices: you can multiply them element by element (the Hadamard product), or you can use ordinary matrix multiplication. If you write both with `*`, it’s easy to mix them up. NumPy makes this especially tricky: `numpy.ndarray` and `numpy.matrix` interpret `*` differently, so it’s easy to get the wrong result.

```python
# 按元素乘（也叫阿达玛乘积）
[[1, 2],     [[11, 12],     [[1*11, 2*12],
 [3, 4]]  x   [13, 14]]  =   [3*13, 4*14]]

# 普通的矩阵乘法
[[1, 2],     [[11, 12],     [[1*11 + 2*13, 1*12 + 2*14],
 [3, 4]]  x   [13, 14]]  =   [3*11 + 4*13, 3*12 + 4*14]]
```

PEP 465 also gave a few reasons for choosing @ over other symbols for matrix multiplication:

* The `@` symbol is easy to type on a variety of keyboard layouts
* @ looks like a little swirl, a visual reminder of the way matrix multiplication works across rows and down columns
* The asymmetry of @ hints that matrix multiplication isn’t commutative
* …

There’s also a little Easter egg to help you remember it: @ is pronounced “at,” and **at** is right there in m**at**rix.

After making their case, the authors couldn’t resist taking a jab at the “competition.” Why not use `$` as the multiplication sign? Because we don’t want to inherit PHP’s “technical debt.”

The proposal took plenty of modern coding concerns into account, but it overlooked one historical use of @. And from an “archaeological” point of view, @ may have an even better claim to the role of multiplication sign than our familiar *.

The story begins with an old invoice for medicines, with Abraham Lincoln’s portrait printed on it and his name doing the selling.

![](img1.webp)

The invoice is dated **July 9, 1900**, and comes from **Lincoln Proprietary Co.**, a patent medicine company based in Fort Wayne, Indiana. The company sold a range of herbal remedies under the “Lincoln” brand, trading on the president’s image and reputation to promote their supposed benefits.

Now look at the table near the bottom of the invoice. See how there’s an @ in the middle of every row? What does it mean here? They certainly weren’t sending emails or tagging someone to get their attention.

Here, @ means “at a unit price of.” Take **Lincoln Tea** on the first line. The unit price was 2.00 (the fifth column), and the customer bought four (the purple number in the second column). That makes the total 2.00 × 4 = 8.00 (the purple figures in the sixth and seventh columns). What could be more straightforward than that?

As an aside, Lincoln Tea was a natural herbal tea that supposedly supported the liver and kidneys and purified the blood. There’s no way to know whether President Lincoln ever drank it. But take a look at the second line of the invoice: a “male vitality” booster sold under the president’s name… Now that’s taking the endorsement a bit far.

Back to @. If it means “at a unit price of,” then this use **has multiplication built into it**: unit price × quantity = total price. In other words, **@ was already associated with multiplication more than a hundred years ago**.

One detail is especially telling: the invoice wasn’t handwritten. It was typed. That means @ already had a place on typewriter keyboards. And the fact that it earned a key of its own suggests that it was already widely used before the typewriter came along. At least for the people who needed a typewriter back then, @ saw more use than ×.

![](img2.webp)
> An early typewriter with an @ key: the Ford, 1895.

Trace @ back further and the story turns out to be older than you might think. As early as the 15th and 16th centuries, @ was already used in trade to denote units of weight or volume, such as how much wine fit in a standard bottle or how much flour came in a standard sack. That’s why its official Unicode name is **commercial at** — the “at” used in trade.

Whether it’s a price, a volume, or a weight per unit, the idea behind @ is the same: once you know how many units you have, you multiply to get the total. It’s shorthand for “how much per unit,” and it captures the multiplicative thinking behind bookkeeping and measurement.

Of course, when we multiply matrices today, we’re no longer doing simple scalar multiplication. We’re doing more complicated calculations with rows and columns, with projections and transformations in linear spaces. But at the end of the day, it’s still multiplication, and the result is still called a “product.”

Fittingly, in everyday English a product is also something you make or sell. Maybe that’s what multiplication is really about: **making a new product**.

----

When Python picked @ for matrix multiplication, it was as if merchants from centuries past had quietly passed the symbol down to us. On one side, a bookkeeper uses @ to tally an invoice. On the other, a programmer uses @ to train a neural network. Centuries apart, and without comparing notes, they both linked @ with multiplication.

Sometimes a coincidence centuries in the making is hiding in a single line of code.