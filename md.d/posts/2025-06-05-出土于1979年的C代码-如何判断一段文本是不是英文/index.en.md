# C Code Unearthed from 1979: How Can You Tell If a Piece of Text Is English?
This bit of C code, written around 1979, comes from an early version of the `file` command, which identifies file types without relying on filename extensions. It defines a function called `english(bp, n)` that uses statistical clues to decide whether `bp`, a chunk of text of length `n`, is in English.

```c
// https://www.tuhs.org/cgi-bin/utree.pl?file=V7/usr/src/cmd/file.c
```

![](img1.png)

The function uses a few simple heuristics to decide whether the text is English, looking at:

* The proportion of vowels
* How often common English letters (e, t, a, i, o, n) appear
* The proportion of rare English letters (v, j, k, q, x, z)
* Whether punctuation looks right—in particular, whether it’s missing a space or newline after it
* The proportion of special symbols uncommon in ordinary prose, such as `<` and `>`, which often show up in shell scripts

Text that “looks” like English should be long enough, use punctuation normally, have plenty of vowels, and favor the most common English letters. And it shouldn’t be littered with weird symbols like a piece of code.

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
	if (badpun*5 > punct)
		return(0);
	vow = ct['a'] + ct['e'] + ct['i'] + ct['o'] + ct['u'];
	freq = ct['e'] + ct['t'] + ct['a'] + ct['i'] + ct['o'] + ct['n'];
	rare = ct['v'] + ct['j'] + ct['k'] + ct['q'] + ct['x'] + ct['z'];
	if (2*ct[';'] > ct['e']) return(0);
	if ( (ct['>']+ct['<']+ct['/'])>ct['e']) return(0); /* shell file test */
	return (vow*5 >= n-ct[' '] && freq >= 10*rare);
}
```