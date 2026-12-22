# Remembering Grandma’s Four-Square-Meter Mahjong Arena + Estimating the Odds of a Heavenly Hand with Monte Carlo and the Poisson Distribution

When I was a kid, mahjong was a regular cultural and sporting activity at Grandma’s place. The participants included Grandma and Grandpa, Grandma’s sisters, Grandpa’s brothers, the dear old couple’s children, the children of the dear old couple’s respective siblings, and even the dear old couple on the other side of one of their children’s marriages. There were plenty of players, but the venue was a living room of less than four square meters, so they had to pick a date, split into men’s and women’s groups, and form their own foursomes for a friendly exchange.

That not-quite-four-square-meter living room lay at the very heart of Grandma’s home. To the north was the little kitchen, to the south the bedroom, to the west the wall with the front door, and to the east two rooms, one big and one small, with the bathroom wedged between them. Once the guests had assembled and the auspicious hour was at hand, a mahjong altar would rise in the middle of the living room. Four players, some with teacups or handfuls of sunflower seeds, others with cigarettes or hard candies in their mouths, took their places according to the stations of the Azure Dragon, White Tiger, Vermilion Bird, and Black Tortoise. The moment the four walls of tiles went up, the transport hub connecting kitchen, bathroom, and bedroom ground to a halt. It was as if four mighty generals stood guard at the four corners of the realm: the barbarians beyond the borders knew their place and pledged allegiance, the seas were calm and the Yellow River ran clear, and rites and music flourished in harmony across the Central Plains.

Above the altar hung a lamp on a springy, coiled cord that let you raise or lower it. As night fell, the rising stars of the mahjong scene succumbed to sleep one by one. The veterans took the stage in turn, pulled down the lamp, and revived the full-capacity work ethic of their youth: focus all efforts on construction, devote yourselves wholeheartedly to development, watch the player on your left, keep an eye on the one on your right, and bring down the one across the table.

Just by being around it all, I more or less learned to play mahjong. I also learned about the “Heavenly Hand” (*tianhe*), a way to win that takes an absurd amount of luck. Alas, in our four-square-meter arena, where even a concealed self-draw counted as a big hand, I never witnessed such a miracle. And who knows how much Grandma had to chip in from her pension after supposedly “winning money” on her piddling little hands, just to take my younger cousin and me out for that high-end Western cuisine: KFC.

![](img1.webp)

## Let’s Ask a Computer: Just How Rare Is a Heavenly Hand?

Luckily, I can write a little Python now, so I figured I might as well get a computer to tell me how rare a Heavenly Hand really is. While I was at it, I could work out the odds of getting lucky enough to land one after a lifetime of diligent service at the mahjong table, toiling night and day.

This way of estimating how likely something is by having a computer repeatedly run random simulations, as if it were rolling dice, is known as the **Monte Carlo method**. What would be tedious and fiddly to calculate by hand is often a breeze for a computer that excels at repetitive number crunching. A few lines of code can simulate a million draws in under a minute. Just count how often the first 14 tiles already make a winning hand—that is, how often you get a Heavenly Hand—then divide by the total number of simulations. That gives you a rough estimate of the odds.

Drawing tiles at random from a set of 136 is essentially the same as picking 14 numbers at random from 1 to 136, without replacement. There’s also an existing library that can tell you whether the tiles make a winning hand. Put the two together and you have a simulation (see the reference code at the end). Here’s what it produced:

![](img2.png)

As you can see, **the odds of a Heavenly Hand are roughly a few in a million**. (This doesn’t account for games with wild tiles, so the actual odds should be higher.) If you’re really lucky, you might even get a seven-pairs Heavenly Hand.

So how do you work out your chances of getting one in your lifetime? Once you know the odds of a Heavenly Hand, you only need one more number: how many hands you’ll play in your life. Of course, there’s no way to know the exact figure, but a ballpark estimate will do: 10,000 hands, 50,000, 100,000…

Here’s how the chance of getting at least one Heavenly Hand changes with the number of hands played:

```
局数：10,000，打出天和的概率：0.03921(3.921%)
局数：30,000，打出天和的概率：0.1131(11.31%)
局数：50,000，打出天和的概率：0.1813(18.13%)
局数：80,000，打出天和的概率：0.2739(27.39%)
局数：100,000，打出天和的概率：0.3297(32.97%)
局数：500,000，打出天和的概率：0.8647(86.47%)   <- 努力的目标
局数：1,000,000，打出天和的概率：0.9817(98.17%)
```

So if you want a Heavenly Hand, you’d better set your sights on half a million hands. This calculation uses the binomial distribution. Any online binomial distribution calculator will give you similar results; just remember to subtract the probability of zero successes from 1.

There’s actually an even simpler way to get a handle on your luck. Since the probability of a Heavenly Hand is so small and the number of hands is so large, you can use something called the **Poisson distribution**. Multiply the probability of a Heavenly Hand by the number of hands played, and you get a value called lambda (written `λ`). That’s the number of Heavenly Hands you can expect over the course of your mahjong career.

```
局数：10,000，λ = 0.04，打出天和的概率：0.03921(3.921%)
局数：30,000，λ = 0.12，打出天和的概率：0.1131(11.31%)
局数：50,000，λ = 0.2，打出天和的概率：0.1813(18.13%)
局数：80,000，λ = 0.32，打出天和的概率：0.2739(27.39%)
局数：100,000，λ = 0.4，打出天和的概率：0.3297(32.97%)
局数：500,000，λ = 2.0，打出天和的概率：0.8647(86.47%)
局数：1,000,000，λ = 4.0，打出天和的概率：0.9817(98.17%)
```

Or think of lambda this way: Suppose there are parallel universes, and you play `N` hands of mahjong in each of them. Some versions of you get a Heavenly Hand; others don’t manage to win even a piddling little hand. If you add up all the Heavenly Hands across those universes and take the average, that’s your lambda.

----

A few years ago, the partition between the living room and kitchen at Grandma’s place came down. There was a little more room, but the mahjong altar went up less and less often.

Between smoking and sipping tea, cracking sunflower seeds and sucking on candy, and keeping tabs on the players to the left and right, the four athletes had plenty to keep them busy. I doubt they had much energy left to calculate any lambdas. Maybe they never played mahjong to win big hands. Maybe they just wanted to sit together for a while.

Under her overall policy of pursuing progress while maintaining stability, Grandma couldn’t always avoid discarding someone else’s winning tile, and her performance figures sometimes suffered. But my cousin and I never got any less KFC time.

🔚

![](img3.png)