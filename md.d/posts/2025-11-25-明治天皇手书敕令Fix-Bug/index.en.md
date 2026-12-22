# Emperor Meiji Signs a Bug Fix into Law

In the winter of Meiji 5 (1872), the Japanese government was racing to make a change that would affect the entire country: retire the lunisolar calendar it had used for a thousand years and switch to the Western solar calendar—the Gregorian calendar—starting **January 1, 1873**.

In the rush, they left out a crucial leap-year rule. They remembered “every four years is a leap year,” but forgot the second part: “Skip every hundredth year, unless it’s divisible by four hundred.” That meant 1900, an ordinary year, would be treated as a leap year.

More than twenty years later, with the twentieth century just around the corner, someone finally spotted the problem: Wait, 1900 isn’t a leap year!

So in 1898 (Meiji 31), the government rushed out a patch. Following the formal procedure of the day, Emperor Meiji signed and sealed it, Prime Minister Itō Hirobumi and Minister of Education Toyama Masakazu countersigned it, and the bug fix was officially pushed as Imperial Ordinance No. 90.

![](img1.webp)

![](img2.webp)

> In the imperial calendar, which counts years from Emperor Jimmu’s accession, any year divisible by 4 is a leap year. However, if subtracting 660 from that year gives a number divisible by 100, and the quotient after division by 100 is not divisible by 4, then it is a common year.

The imperial calendar **starts with Emperor Jimmu’s accession**, so its year numbers are **660 years ahead** of their Western equivalents. That’s why you first subtract 660 to convert the imperial year to the Western year. The first part of the ordinance also makes use of an implicit congruence: `(n + 660) ≡ n (mod 4)`.

Surely that’s one of the most high-ranking bug fixes ever.

-----

https://www.digital.archives.go.jp/file/154407.html

On Leap Years · Signed Original · Meiji 31

https://www.digital.archives.go.jp/file/154407.html

A Bug Fix Signed by the Emperor of Japan — The Meiji Era’s Great Leap-Year Crisis

In the winter of Meiji 5, the Japanese government was busy with a major undertaking: swapping the old lunisolar calendar for the Western solar calendar.
The proclamation was hastily posted on December 9, 1872, announcing that a month later, starting January 1, 1873, the whole country would be on the new calendar.

In modern tech terms, a rollout that rushed would look like this:

You can guess what happened next: they forgot the most important leap-year rule.

☀️ The Meiji Government Forgets How Leap Years Work: A Decimal-Point-Sized Blunder

The key leap-year rules of the solar (Gregorian) calendar are:

Multiples of 4 → leap years

But multiples of 100 → actually common years

Unless they’re multiples of 400 → leap years after all

In the rush to get the proclamation out, the Meiji government left out the exception.

What did that mean?
It meant they nearly treated 1900 as a leap year.

The problem? 1900 wasn’t a leap year at all!

If they’d gone ahead and added that leap day, Japan’s calendar would have been a day off as the twentieth century began—
like an operating system whose clock loses a second a day starting on New Year’s Day, and nobody knows what’s wrong.

👀 Crisis Detected: Good Thing Someone Read the Docs

Fast-forward to the late 1890s.
Someone sat down, ran the numbers, and realized something was off:

“Hey… are we getting an extra day off in 1900?”
“Why would we? It’s a leap year, isn’t it?”
“…Could you read the rule again?”
“Wait, there’s another condition?!”

Silence.

The whole Meiji government realized:
We’re about to ship a bug to the entire country just in time for the new century.

✒️ Bug Fix: A Patch Signed by the Emperor and Countersigned by Itō Hirobumi

In 1898 (Meiji 31), the government scrambled to draft a patch patch and followed the formal procedure of the day:

Emperor Meiji signed it by hand and affixed the imperial seal

Prime Minister Itō Hirobumi and the relevant ministers countersigned it

It was promulgated as Imperial Ordinance No. 90

Its title:

閏年ニ関スル件 (On Leap Years)

The gist was:

“From now on, when a year is divisible by 100,
it’s not a leap year unless it’s also divisible by 400.
Don’t get it wrong.”

It was a rare sight in history:
a calendar bug fix officially released by the highest authority in the land.

So 1900 wasn’t mistakenly treated as a leap year, and Japan stayed in sync with the rest of the world.

🎉 Recap: What Kind of Story Is This?

It’s a story about:

A rushed nationwide system migration

One little math rule that got left out

A bug that nearly had the whole country running on the wrong calendar for a hundred years

And a historic patch signed by the emperor himself

You can sum it up in one sentence:

“The Meiji government rushed the Gregorian calendar into production and left out a leap-year rule,
so the emperor issued an official patch—quite possibly the most distinguished bug fix in Japanese history.”