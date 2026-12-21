# “There are four ways to write 回,” so I wrote some Python

“Kong Yiji looked positively delighted. He tapped the counter with the long nails of two fingers, nodded, and said, ‘Right, right! … There are four ways to write 回, did you know that? …’”

So I wrote a little Python script and asked Unicode for the answer.

Unicode has a database just for Chinese characters called Unihan (the Unicode Han Database). It contains a file named Unihan_Variants.txt that records variant forms, with three columns on each line.

Find the line whose first column is U+56DE, the code point for 回, and whose second column is kSemanticVariant (for variants with exactly the same meaning), and out pop the other three ways to write 回: 囘 (U+56D8), 廻 (U+5EFB), and 囬 (U+56EC).