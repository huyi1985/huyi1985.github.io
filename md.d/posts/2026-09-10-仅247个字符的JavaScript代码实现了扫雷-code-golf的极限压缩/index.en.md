# Minesweeper in Just 247 JavaScript Characters: Code Golf Taken to the Extreme

Would you believe it? A (sort of) playable game of Minesweeper—with an 8×8 grid, randomly placed mines, left-click to reveal, right-click to flag, and automatic expansion of mine-free areas—takes just **247 characters** of JavaScript.

Not 247 **lines**. 247 **characters**. Here it is in all its glory:

![Dark blog screenshot showing a syntax-highlighted block of 247-character JavaScript Minesweeper code](img1.webp)

Believe it or not, you can drop this code straight into a browser and run it.

> TODO: Insert video demo

This technique (or trick) of getting something done in as few characters as possible is called **code golf**. The name comes from golf: the fewer strokes, the better. Here, the shorter the code, the better. The rules are brutally simple: character count is the only thing that decides who wins.

A few years ago, just for fun, yui, the author of “247-character Minesweeper,” squeezed the game down to 658 characters in one evening. A few weeks later, yui had whittled it down to 399, then shelved it, figuring there was nothing left to cut. A few months passed. Then yui dusted it off, made a quick tweak, and realized it could go even shorter. One thing led to another, and the final count was 247.

With a little formatting, you can see that the whole thing defines just two functions:

![Syntax-highlighted Minesweeper JavaScript defining two arrow functions, b and m](img2.png)

- **`b()`** runs the game logic, handling clicks, revealing cells, and placing flags.
- **`m()`** renders the interface, recursively drawing each cell of the 8×8 grid and putting a counter on the last line to show how many safe cells remain.

And `m()` itself isn't defined until the first call to `b()`.

Minesweeper needs to keep track of two kinds of state: the board the player sees, with its numbers, flags, and mines, and the actual locations of the mines. Normally you'd create two arrays, but this code doesn't create a single one. Instead, it uses the functions `b()` and `m()` as arrays. The trick is that JavaScript **functions** are objects, so **you can use indexed properties to store and retrieve values**. Here, `b[t]` stores the state of cell `t` and `m[]` stores the mine layout. As `t` counts down from `73` to `0`, the code covers the whole 8×8 board using a single index.

Hang on: `73 - 8 × 8 = 9`. Where did those nine extra slots come from? The answer is tucked away in `t % 9 ? ... : "<p>"`. The 8×8 grid has 64 cells, but there's a sneaky “hidden column” at the end of each row: a `<p>` tag that acts as a line break. That's eight for the eight rows, plus one final marker when the recursion hits `t=0`. So `64 + 8 + 1 = 73`. Just right.

While we're at it, even the closing tags got cut to save characters. Browsers don't let you nest an `<a>` inside another `<a>` or a `<p>` inside another `<p>`. A new opening tag automatically closes the previous element, so there's not a single `</a>` or `</p>` in the whole chunk of HTML.

Little tricks like this are everywhere. For example, by combining `??=` with the fact that assignments are expressions, the code squeezes mine placement and updates to the remaining safe-cell count (which starts at `64`) into a single line:

```js
x = b[t] ??= (C -= m[t] = Math.random() < .1, 1)
```

`Math.random() < .1` gives each cell a 10% chance of containing a mine. The booleans `true` and `false` are then coerced to `1` and `0`, quietly doing the job of “subtract `1` from `C` if there's a mine.”