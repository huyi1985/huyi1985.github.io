# “There are four ways to write 回,” so I wrote some Python

Kong Yiji looked delighted. He tapped the counter with the long nails on two fingers, nodded, and said, “Yes, yes! … There are four ways to write 回. Did you know that? …”

So I wrote a little Python script and asked Unicode for the answer.

![Three other ways to write 回: 囘 (U+56D8), 廻 (U+5EFB), and 囬 (U+56EC)](img1.webp)

Unicode has a database just for Chinese characters called Unihan (the Unicode Han Database). It contains a file called Unihan_Variants.txt that records character variants, with three columns on each line.

Just find the line with U+56DE (the code point for 回) in the first column and kSemanticVariant (which marks variants with exactly the same meaning) in the second. That turns up three other ways to write 回: 囘 (U+56D8), 廻 (U+5EFB), and 囬 (U+56EC).


![A little Python script to ask Unicode for the answer](img2.png)