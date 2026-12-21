# Maybe uint32 Isn’t to Blame After All: Why Does a 2011 Tweet Show Up as Posted in 1992?

Japanese comedian Eiko Kano once published a post on X (Twitter) with a rather surprising date: **September 2, 1992**. Twitter didn’t launch until 2006, so Kano, who was only 10 in 1992 and hadn’t yet made his showbiz debut, clearly couldn’t have posted it then.

![](img1.webp)

Decoding the **Snowflake ID** in the post’s URL (`145669840114425857`, whose top 41 bits store a timestamp in milliseconds) puts the actual posting date at **December 11, 2011**.

![](img2.webp)

One of the more convincing explanations so far is that the system mistakenly treated the millisecond timestamp `1323565370000` as a **32-bit unsigned integer**, causing an integer overflow:

```c
// post_id = 145669840114425857
// twitter_epoch_ms = 1288834974657
// posted_at_ms = (post_id >> 22) + twitter_epoch_ms = 1323565370000
1323565370000 mod 2³² = 715442832
```

In other words, for some reason the software didn’t keep the full timestamp. It kept only **715442832**, the remainder modulo **2³²**, and went on using that number as the timestamp. When interpreted as seconds rather than milliseconds, it lands right on **September 2, 1992**.

But there may be another twist!

I just noticed that the post’s date **changes depending on where you view it from**: in Singapore, it’s the version that time-traveled back to **1992**; in the US, it shows the correct year, **2011**.

![](img3.png)