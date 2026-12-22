https://zenn.dev/natsuakane/articles/c7ad7c7bb5bf1b

# A Japanese Middle Schooler Created a Programming Language That Looks Like Chinese

natsuakane is a 13-year-old Japanese middle schooler who created a Chinese-like programming language called Wei-lang (https://github.com/natsuakane/Wei-lang). In his own Japanese-style Chinese: “我制作偽中国語之機械言語” (“I made a machine language in fake Chinese”).

![](img1.png)

Wei is the pinyin for “伪,” meaning “fake,” and lang is short for “language.” Let’s see what makes Wei-lang distinctive by looking at a program that computes the nth Fibonacci number.

```
関数「普伊墓那値」引数「数」行
「結果」是「数」
「数」大一場合「結果」是「普伊墓那値」（「数」引二）足「普伊墓那値」（「数」引一）
「結果」
終

「表示」（「普伊墓那値」（「入力」（『整数』）））
「表示」（「新行」）
```

Save this code in a file called fibonacci.wei, then run it with the weilang command and enter 10:
```
$ ./weilang fibonacci.wei
10
55
```

The program prints 55, which is indeed the 10th Fibonacci number.

The biggest difference between Wei-lang and mainstream programming languages is that **the code is full of Chinese characters**. All the punctuation is full-width, too. (Try indenting with regular half-width spaces and you’ll get an error.)

Translated into Python, the code would look something like this:

```python
def fibonacci(num):
    result = num
    if num > 1:
        result = fibonacci(num - 2) + fibonacci(num - 1)
    return result

print(fibonacci(int(input())), end='')
print("\n", end='')
```

![](img2.png)

Notice how some of the characters in the Wei-lang code are enclosed in corner brackets, 「」. These mark the names of functions, parameters, and variables.

For example, `「数」` is the parameter called `num` in the Python code, while `「結果」` is the local variable `result`. Both `「表示」` and `「入力」` are followed by `（）`, so it’s not hard to guess that they’re function names. The Japanese words “表示” and “入力” mean “display” and “input,” respectively, so they correspond to `print()` and `input()`.

![](img3.png)

In mainstream programming languages, identifiers such as function and variable names are usually made up of Latin letters and digits, as in C, Java, and Go, or start with a special symbol, as in PHP’s `$var` or MySQL’s `@var`. But you don’t normally see a name like `「数」` that needs a special symbol on both ends. There’s an upside to bracketing each argument, though: you can drop the `,` separator from a function’s argument list. In `（「甲」「乙」）`, for instance, there’s no need for a comma between the two arguments.

You might recognize every character in the function name `「普伊墓那値」` and still have no idea what they mean together. This is an example of *ateji* (当て字), the Japanese practice of using characters for their sounds rather than their usual meanings to write foreign words. It’s like scribbling Chinese characters next to English words to remind yourself how to pronounce them when you’re first learning English.

Wei-lang also takes a page from Rust when it comes to return values: the value of the last expression, `「結果」` in this case, is what the function returns.

![](img4.png)

Some characters in the code aren’t enclosed in 「」. Apart from the digits 零一二三四五六七八九, these serve as operators and keywords. For example, ` 関数 ` is like Python’s `def`: it starts a function definition. ` 是 ` is the assignment operator `=`, while ` 大 ` is the comparison operator `>`. ` 引 ` and ` 足 ` come from the Japanese verbs 引く and 足す and mean subtraction and addition, respectively. The word ` 場合 ` often appears in Japanese constructions meaning “if … then …,” so it fits neatly as an `if` keyword.

Judging by where they appear, ` 行 ` and ` 終 ` correspond to `{` and `}` in languages like C and Java. ` 終 ` means “end,” so it makes a pretty good closing brace. As for what ` 行 ` has to do with an opening brace, I haven’t figured that out yet.

Incidentally, the character “行” can be split into “彳” and “亍” (*chì chù*), which themselves carry a sense of left and right. 彳 means a step with the left foot, and 亍 a step with the right; put them together as 彳亍 and they mean walking slowly. The two characters have even been used to translate the left- and right-hand parts of Dirac notation in quantum mechanics.

---
Although natsuakane describes Wei-lang as a Chinese-like programming language, many of its characters aren’t used the way they would be in Chinese. It might be more accurate to say, “Wei-lang is a programming language written in Chinese characters.”

Wei-lang is implemented in C++, and its source code is under 1,800 lines long. Despite its size, it has the basic features you’d expect from a programming language. It uses LL(1) top-down parsing and techniques such as polymorphism and the composite design pattern. It’s hard to believe all this code came from a middle schooler.

natsuakane has said that figuring out how to write code that looks like Chinese is a lot of fun.

🔚


![](img5.png)