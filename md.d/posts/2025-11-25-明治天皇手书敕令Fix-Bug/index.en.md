# Emperor Meiji Signs a Bug Fix into Law

In the winter of Meiji 5 (1872), the Japanese government was busy rolling out a nationwide change: retiring the lunisolar calendar it had used for a thousand years and switching to the Western solar calendar—the Gregorian calendar—starting **January 1, 1873**.

In the rush, a crucial leap-year rule slipped through the cracks. They remembered “every four years is a leap year,” but forgot the second rule: “Skip century years unless they’re divisible by 400.” That meant 1900 would be treated as a leap year even though it was a common year.

More than twenty years later, with the twentieth century just around the corner, someone finally spotted the problem: Wait, 1900 isn’t a leap year!

So in 1898 (Meiji 31), they rushed out a patch. Following the formal procedure of the day, Emperor Meiji signed it and affixed his seal, and Prime Minister Itō Hirobumi and Minister of Education Toyama Masakazu countersigned it. The bug fix was officially pushed as Imperial Ordinance No. 90.

![“Concerning Leap Years,” promulgated May 11, 1898, page 1](img1.webp)

![“Concerning Leap Years,” promulgated May 11, 1898, page 2](img2.webp)

> In the imperial calendar, which counts years from Emperor Jimmu’s accession, a year divisible by 4 is a leap year. However, if subtracting 660 from the year gives a number divisible by 100, and the quotient after dividing by 100 is not divisible by 4, the year is a common year.

The imperial calendar counts from **Emperor Jimmu’s accession**, so its year numbers are **660 years** ahead of their Gregorian counterparts. That’s why you subtract 660 to “correct” the imperial year to its Gregorian equivalent. The first half of the ordinance also quietly relies on the congruence `(n + 660) ≡ n (mod 4)`.

That has to be one of the most high-level bug fixes in history.

🔚