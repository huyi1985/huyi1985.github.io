# Geek Humor: fool^H^H^H\^Hgentleman

> Be nice to this **fool^H^H^H^Hgentleman**; he's visiting from corporate HQ.  
> (Be nice to this so-and-so from headquarters.)

What does `^H` mean here? Is it some ancient emoticon?  

And is our colleague from HQ a “fool” or a “gentleman,” anyway?

To understand `^H`, we need to start with ASCII **control characters** and **how they’re written**. But let’s keep it simple and skip straight to the punchline:

- One `^H` is like pressing the Backspace key once (← Backspace or ⌫).
- Four `^H`s in a row erase exactly the four letters in “f-o-o-l,” leaving only “gentleman.”

On the surface, “fool” has been deleted. But what you say and what you think are two different things: it’s **a sly dig at the colleague from HQ**.

There you go: now you know what `^H` means. The rest of this article is dull^H^H^H^H fascinating!
## ASCII Control Characters and Caret Notation

To understand `^H`, we first need to talk about **ASCII control characters** and **caret notation**.

ASCII has a special set of characters called **control characters**. They aren’t meant to represent written text or appear on the screen. Instead, they control how a terminal or device behaves. The **newline** you enter by pressing Return is a classic example.

To make these invisible characters easier to write, people came up with not only abbreviations like `CR` and `LF`, but also a system called **caret notation**. The rule is clever: a `^` followed by a capital letter represents an ASCII control code. A maps to code 1 (`^A`), B maps to 2 (`^B`), and so on, all the way to Z at 26.

Since `H` is the eighth letter of the alphabet, `^H` represents **ASCII control code 8**. Its standard abbreviation is BS, which stands for **Backspace**.

In other words, when you see `^H` in a terminal, it’s telling you: “You just pressed Backspace and erased the previous character.” You can try the commands below to see what happens when you press Backspace:

```
$ stty -icanon 
$ jq . 
Hello^?  

# 用退格键删除字母o
# 体验完记得用 stty sane 复原终端
```

Caret notation isn’t limited to `^A` through `^Z`. There’s also:

- `^@` for NUL (ASCII 0)
- `^[` for ESC (ASCII 27)
- `^?` for DEL (ASCII 127)

You can also think of `^H` as doing the same job as:

- **HTML**: `<s>fool</s>`gentleman
- **Markdown**: `~~fool~~gentleman**`
- **Programming languages**: `/*fool*/gentleman`

It looks like the text has been “deleted,” but it’s really a way to show **what the writer thinks without quite saying it**.