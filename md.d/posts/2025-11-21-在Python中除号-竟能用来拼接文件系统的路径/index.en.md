# In Python, You Can Use the Division Operator `/` to Join Filesystem Paths

Take a look at this AI-generated Python code. Does it make you think the AI got it wrong again?

![Using the division operator / to join paths—won’t that raise an error?](img1.png)

```python
from pathlib import Path

base = Path("/home/user")
config_file = base / "config" / "settings.json"
```

Can you really use the division operator `/` to join a variable and a string into a path?

Surely the `/` belongs inside the quotation marks `""`, right?

It looks intuitive enough, but won’t it raise an error?

Let’s clear up the mystery and see how Python makes `/` so “smart”: not only does it know that `1 / 2 = 0.5`, it can join paths for us, too.

## The Trick Revealed: Operator Overloading

The trick is actually pretty simple. It comes down to a distinctive Python feature: **operator overloading, with both a forward and a reflected version of each binary operator**.

**Operator overloading** means that Python lets custom types support operators like `+` and `/`.

Take addition, for example. If a custom type defines the “forward” method `__add__()`, then when Python evaluates `a + b`, what actually gets called is `__add__(a, b)`.

That’s nothing unusual. Pretty much every language that supports operator overloading handles it this way under the hood.

What makes Python different is that if `a + b`—that is, `__add__(a, b)`—doesn’t work, it has another trick up its sleeve! Python turns to the mirror image of `__add__()` and calls `__radd__(b, a)` instead. The `r` prefix marks this as the reflected version.

Division works much the same way. The `/` operator has two methods of its own: the forward `__truediv__()` and the reflected `__rtruediv__()`.

In pseudocode, here’s what happens behind the scenes when Python evaluates `a / b`:

![Pseudocode for how Python evaluates a / b](img2.png)

```python
# 伪代码展示执行流程
def binary_divide(a, b):
    # Step 1: 尝试正向操作
    result = a.__truediv__(b)
    if result is not NotImplemented:
        return result

    # Step 2: 正向失败，尝试反向
    result = b.__rtruediv__(a)  # 注意：参数顺序是先 b 后 a !
    if result is not NotImplemented:
        return result

    # Step 3: 都失败了，抛出异常
    raise TypeError(f"unsupported operand type(s) for /: '{type(a).__name__}' and '{type(b).__name__}'")
```

Here’s how the **pathlib** library overloads the division operator `/`:

![pathlib overloads the division operator](img3.png)

```python
class PurePath:
	... ...
	
	def with_segments(self, *pathsegments):
	    ... ...
	        
        return type(self)(*pathsegments)
	
    def __truediv__(self, key):
        try:
            return self.with_segments(self, key)
        except TypeError:
            return NotImplemented

    def __rtruediv__(self, key):
        try:
            return self.with_segments(key, self)
        except TypeError:
            return NotImplemented
    
    ... ...
```

Here, `with_segments()` takes any number of path segments and returns a new `Path` object assembled from them.

For example, here’s what happens with `path = Path("/home/user") / "documents"`:

1. Python calls `(Path.)__truediv__(Path("/home/user"), "documents")`.
2. That method calls `self.with_segments(self, "documents")`. **Note** that `self` is `Path("/home/user")` here.
3. The result is a new `Path("/home/user/documents")`.

For the reflected operation—joining a string to a `Path`, as in `path = "/home/user" / Path("music")`—things get a little more involved:

1. Python tries the forward division operation on the string, conceptually `(str.)__truediv__("/home/user", Path("music"))`.
2. The `str` type doesn’t know how to “divide by” a `Path` object, so the forward operation isn’t supported.
3. Python **automatically tries the reflected operation**, calling `(Path).__rtruediv__(Path("music"), "/home/user")`.
4. That method calls `self.with_segments("/home/user", self)`. **Notice the argument order!** `"/home/user"` is now the first argument, and `self` is `Path("music")`!
5. The result is `Path("/home/user/music")`.

That’s why `str / Path` works too: **the reflected method takes over and swaps the arguments so the path segments stay in the right order**.

If `Path / str` already joins paths, why support `str / Path` too? In other words, why bother with the reflected operation?

The biggest perk is probably that you don’t have to worry about which side the `Path` is on: both forms work. You can even mix and match: `path3 = "a" / Path("b") / "c" / Path("d")`.