# A C “Code Fossil” Unearthed: An English Text Detector from 1979

![](img1.png)

Step right up, folks. What you see here is a piece of C code excavated from the ruins of Unix V7. Written by Ian Darwin, it dates back more than 40 years, to around 1979. It was part of the source code for an early version of the `file` command.

The `file` command identifies file types without relying on filename extensions. If you’ve tried opening a file with the wrong program, `file` can tell you what’s actually inside. You’ll still find it on most Unix-like operating systems today.

The function on display, `english(bp, n)`, looks at the characteristics of a piece of text to decide whether it’s written in English. In other words, it’s an early text language detector.

![](img2.png)

> The `file` command running in a Unix V7 emulator. It lists the types of all the files in the root directory. As you can see, `COPYRIGHT` is an English document.

Let’s take a closer look at how this digital artifact was designed and built. How does it differ from the C we write today? And can we still learn anything from its algorithm?

---
## K&R-Style Function Declarations

Let’s start with the first two lines, which declare the function. They’re probably the most striking departure from modern C in the whole program.

```c
english (bp, n)
char *bp;
```

In modern C, the function signature would look something like this:

```c
int english(char *bp, int n)
```

Back in 1979, C was only seven years old. ANSI C hadn’t been standardized yet, and **K&R-style syntax** was still the norm. Parameter types weren’t written in the parameter list; they were declared just after it. And if a parameter or return value was an `int`, you could usually leave the type out altogether. It may look a little odd today, but it was commonplace back then.

The function body breaks down into three main parts: **initialization**, **counting**, and **rule checks**.

## Initialization

First up is initialization. Local variable declarations haven’t changed all that much since then. Before we get into the details, here’s a quick guide to the key identifiers:

```c
english (bp, n)
char *bp;
{
# define NASC 128
	int ct[NASC], j, vow, freq, rare;
	int badpun = 0, punct = 0;
	if (n<50) return(0); /* no point in statistics on squibs */
	for(j=0; j<NASC; j++)
		ct[j]=0;
... ...
```

- **`bp`**: A pointer to the text being tested, specifically to the first character of the string
- **`n`**: The length of the text
- **`NASC`**: Sets the size of the counting array `ct`; ASCII has 128 characters
- **`ct`**: Counts how often each character occurs in the text
- **`j`**: The loop variable, since `i` is already in use as a global variable
- **`vow`**: Counts the **vow**els in the text
- **`freq`**: Counts occurrences of common English letters (e, t, a, i, o, n)
- **`rare`**: Counts occurrences of rare English letters (v, j, k, q, x, z)
- **`badpun`**: Counts punctuation marks that don’t follow English writing conventions—that is, marks not followed by a space or newline
- **`punct`**: The total count of **punct**uation marks

## Counting

Next comes the counting. Put simply, this part tallies how often each character appears in the text.

```c
	for(j=0; j<n; j++)
	{
		if (bp[j]<NASC)
			ct[bp[j]|040]++;
		switch (bp[j])
		{
		case '.': 
		case ',': 
		case ')': 
		case '%':
		case ';': 
		case ':': 
		case '?':
			punct++;
			if ( j < n-1 &&
			    bp[j+1] != ' ' &&
			    bp[j+1] != '\n')
				badpun++;
		}
	}
```

Here’s a neat little trick: the code uses the bitwise operation `| 040` to **convert letters to lowercase**. In ASCII, uppercase and lowercase letters differ by just one bit: the sixth bit, `0010 0000`, which is `32` in decimal or `040` in octal.

Take the letter `A`, for example. Bitwise-OR its ASCII code (`65`) with `040`, and you get lowercase `a`. Uppercase and lowercase letters thus land in the same lowercase bucket, making them easier to count and compare.

![](img3.webp)

Strictly speaking, though, this also maps characters in columns 1 and 2 of the ASCII table to columns 3 and 4, respectively, and characters in columns 5 and 6 to columns 7 and 8. So the counts for `)` and `*` can end up a little inflated.

## Rule Checks

And now for the main event: the rule checks.

```c
	if (badpun*5 > punct)
		return(0);
	vow = ct['a'] + ct['e'] + ct['i'] + ct['o'] + ct['u'];
	freq = ct['e'] + ct['t'] + ct['a'] + ct['i'] + ct['o'] + ct['n'];
	rare = ct['v'] + ct['j'] + ct['k'] + ct['q'] + ct['x'] + ct['z'];
	if (2*ct[';'] > ct['e']) return(0);
	if ( (ct['>']+ct['<']+ct['/'])>ct['e']) return(0); /* shell file test */
	return (vow*5 >= n-ct[' '] && freq >= 10*rare);
```

A few simple rules decide whether the text is English based on these statistical clues:

* Whether too much of the punctuation breaks the usual writing conventions (> 20%)
* The proportion of vowels (`vow`)
* How often common English letters (`freq`: e, t, a, i, o, n) occur
* The proportion of rare English letters (`rare`: v, j, k, q, x, z)
* The proportion of symbols that don’t typically appear in prose, such as < and >, which are common in shell scripts
* …

These rules may not have come from a formal paper on language statistics, but they do capture some basic features of written English. A piece of text that *looks* like English should be long enough, use punctuation properly, have plenty of vowels, favor common letters, and not be littered with odd symbols like a piece of code.

---

## Epilogue: Modern Echoes in Old Code

Today we have far more sophisticated and powerful tools for identifying the language of a text, from algorithms based on **naive Bayes classification** to statistical models trained on large collections of text. The **large language models (LLMs)** getting so much attention these days can even make fine-grained judgments about style, context, and an individual author’s habits.

By comparison, the `english()` function from 1979 is primitive, but it captures something of the elegance of early computing: **with limited resources, use the simplest method that solves a real problem as accurately as possible**.

Even after all these years gathering dust, there’s still something **ingenious** about this little piece of C code. It’s like spotting a rust-covered tool in a museum case and thinking, “They were already thinking that far ahead back then?”

🔚

🏛️ Where to find the ruins

* https://www.tuhs.org/cgi-bin/utree.pl?file=V7/usr/src/cmd/file.c Source code for the Unix V7 `file` command
* https://copy.sh/v86/?profile=unix-v7 Unix V7 emulator