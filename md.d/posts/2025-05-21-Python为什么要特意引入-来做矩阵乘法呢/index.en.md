# Why did Python introduce `@` just for matrix multiplication?

Starting with Python 3.5, `@` became the matrix multiplication operator, as specified in PEP 465.

First, `A @ B` is closer to mathematical notation. In math, matrix multiplication is usually written as A⋅B (often with the dot left out), not as a function call like `dot(A, B)` or `A.matmul(B)`. With `A @ B`, the code looks almost like the formula itself. That makes it easier to write, easier to read, and easier to maintain.

Second, `@` avoids ambiguity. In numerical computing, there’s more than one way to multiply matrices: there’s element-wise multiplication (also called the Hadamard product), and there’s ordinary matrix multiplication. Using `*` for both makes them easy to mix up. This is especially true in NumPy, where `numpy.ndarray` and `numpy.matrix` interpret `*` differently—a recipe for bugs.

![](img1.png)

PEP 465 also gives a few reasons for choosing `@` over other symbols for matrix multiplication:

* `@` is easy to type on a wide range of keyboard layouts.
* `@` looks like a little swirl, which brings to mind the way matrix multiplication sweeps across rows and down columns.
* The asymmetry of `@` hints that matrix multiplication isn’t commutative.
* …