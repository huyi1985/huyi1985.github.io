# Using Monte Carlo and the Poisson Distribution to Estimate the Odds of a Heavenly Hand in Mahjong

Today, let’s see how a little programming and probability can help us estimate the odds of winning a mahjong hand with *tenhou*, or a “heavenly hand.”

Have a computer “roll the dice” over and over in random simulations, then use the results to estimate how often something happens. That’s the **Monte Carlo method**. Here, all we need to do is count how many times the opening 14 tiles already make a winning hand—that’s a heavenly hand—and divide by the total number of trials. That gives us a rough estimate of the odds.

Randomly drawing from 136 mahjong tiles is no different, in principle, from randomly picking 14 numbers from 1 to 136 without replacement. And there’s already a library that can tell us whether a hand is a winner. Put the two together and you’ve got a simulation.

The results are in Figure 2, and the sample code is in Figure 3. Related notes @: mahjong, a Python library 🐍 that knows how to play mahjong 🀄️

As you can see, the odds of a heavenly hand are a few in a million. If you’re especially lucky, you might even get one with seven pairs.

So how do you figure out the odds of getting a heavenly hand in your lifetime? Once you know the odds per hand, you only need one more number: how many hands you’ll play in your life. A ballpark figure will do: 10,000 hands, 50,000, 100,000…

Since the odds of a heavenly hand are tiny and the number of hands played is large, we can use something called the **Poisson distribution**. Multiply the probability of a heavenly hand by the number of hands played to get a value called lambda (λ). This λ is the most likely number of heavenly hands you’ll get over your mahjong career. For example, if the odds are 4 in a million and you play 100,000 hands, your chances of getting at least one heavenly hand are about 32.97%, with λ = 0.4.

![](img1.png)



# GPT 
# How Hard Is It to Get a Heavenly Hand? Let’s Run the Numbers with Monte Carlo and Poisson

Play mahjong long enough and you’ll hear some pretty wild stories:  
“A friend of a friend once won right off the deal. Seriously—it was a heavenly hand!”

Sounds like an urban legend, right? But we’re the numbers-and-code crowd, and hearsay won’t cut it. Let’s do the math: How rare is a heavenly hand, really? And what are the chances I’ll ever get one?

In this post, we’ll use a little programming and probability to estimate **the actual odds of winning with a heavenly hand**.

---

## What Is a “Heavenly Hand”?

Simply put, a heavenly hand is when **the dealer’s opening tiles already make a winning hand—no extra draw, no calling chi or pon**.

There’s no cooler way to start a hand. But it also means your first 14 tiles have to make a complete winning hand right out of the gate. Common sense says the odds are so low you might as well forget about them.

But how low, exactly? Let’s see if a simulation can give us a ballpark figure.

---

## The Monte Carlo Method: Just Keep Trying

Don’t feel like working out a complicated combinatorics formula? Fair enough. Let’s use the **Monte Carlo method** instead.

In plain English, that means running lots of random trials to get an estimate.

We simulate a few million deals. Each time, we shuffle the tiles, deal the dealer’s opening 14, and check whether the hand wins on the spot.

It might sound crude, but don’t knock it. Run enough trials and you can get a pretty reliable estimate.

---

## A Simple Simulation in Python

The code below is the heart of the simulation: generate a random starting hand and see whether the dealer gets a heavenly hand.

Once it’s done, you might see a result like this:  
**The probability is about 0.000012**, or roughly one in a million.

---

## Could You See a Heavenly Hand in Your Lifetime?

Here’s where a little probability comes in handy.  
Suppose you play **100,000 hands of mahjong** in your lifetime, and the probability of a heavenly hand is 0.000012 each time. What are the odds of seeing at least one?

We can plug the numbers straight into a formula:

python

CopyEdit

`p = 0.000012 n = 100_000 prob = 1 - (1 - p) ** n print(f"一生中至少遇到一次天和的概率 ≈ {prob:.2%}")`

The result is **around 70%**.  
So don’t write it off as a tall tale. Play enough mahjong and you really might see someone win straight off the deal.

---

## A Clearer Picture with the Poisson Distribution

If you’ve studied a little probability, you might remember this:

> When an event is rare (p is small) but you run a lot of trials (n is large), the **Poisson distribution** can approximate the binomial distribution.

Here, λ (lambda) is n × p: the number of heavenly hands you’d *expect* to see over your lifetime.

Let’s run the numbers with the Poisson distribution:

python

CopyEdit

`import math  λ = 100_000 * 0.000012  # 1.2 prob = 1 - math.exp(-λ) print(f"泊松分布估算，一生中至少一次天和的概率 ≈ {prob:.2%}")`

We still get **about 70%**, so the approximation holds up pretty well.

---

## To Sum Up

- The odds of a heavenly hand are roughly one in a million;
    
- If you play enough, your chances of seeing one in your lifetime can be as high as 70%;
    
- No superstition or lucky breaks needed to do the math: a simulation and a little probability can show us the real numbers behind the legend.
    

Next time you pick up your starting tiles, take a second look. Maybe fate has picked you for the next heavenly hand.

---

# Ref

https://qiita.com/FJyusk56/items/8189bcca3849532d095f What’s the Python “mahjong” library all about?

https://pypi.org/project/mahjong/

prompt
```
以《# 用蒙特卡洛法+泊松分布探究麻将天和的概率》为题，写一篇技术博客，适合在微信公众号等平台发布，提纲如下，要求语气轻松，像讲故事，避免过多编程技巧讲解和数学知识，不要使用emoji，避免翻译腔

介绍麻将的天胡，如何罕见
介绍蒙特卡洛法
用python代码实现蒙特卡洛法，估计天胡的概率
利用二项分布计算一生中出现一次天胡的概率
介绍当n很大，p很小时，二项分布与泊松分布的关系
解释计算出来的lambda
结尾
```