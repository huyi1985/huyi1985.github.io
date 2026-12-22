# A DOOM-Style CAPTCHA: Kill Three Monsters to Prove You’re Not a Bot

At the end of the 20th century, as the internet took off (in China, people often seem to use “the internet” to mean the Web), automated programs like web crawlers and malicious scripts began abusing online resources on a massive scale. The result was a whole host of problems: fake accounts, spam comments, brute-force attacks, and content theft.

In 2000, researchers at Carnegie Mellon University proposed a way to stop automated programs from abusing the Web: the CAPTCHA. CAPTCHAs come in all shapes and sizes, from the original distorted letters to simple addition and subtraction problems, image-selection grids, and puzzles you complete by dragging a piece into place. But no matter the format, the reaction is always the same: “Not this again. What a pain.”

Recently, though, Vercel, a company focused on front-end web development, unveiled a new kind of CAPTCHA that’s actually pretty fun: play a round of the classic first-person shooter DOOM, and if you can kill at least three monsters, you’ve proved you’re not a bot.

![](img1.webp)

https://doom-captcha.vercel.app/

This isn’t the first DOOM-themed CAPTCHA, though. Back in 2021, a developer named Miquel Camps Orteza showed off a similar idea.

![](img2.png)

https://vivirenremoto.github.io/doomcaptcha/

Better yet, both CAPTCHAs even support two of DOOM’s cheat codes: iddqd and idkfa.

![](img3.png)

---

If you can come up with a problem that’s **easy for humans** but **hard for computers**, then any “user” who solves it can be treated as human. That’s the simple idea behind CAPTCHAs.

![](img4.webp)



People are playing a new DOOM-themed CAPTCHA

CAPTCHAs for telling whether a website visitor is a person or a bot tend to follow a few standard formats. Think distorted text (type the characters you can make out among the squiggly lines into a box), image recognition (select every square in a grid that contains a bicycle, for example), and checkbox verification (click the box that says “I’m not a robot”).

> Drag a puzzle piece into place to complete the picture; solve a grade-school math problem

human web / programatic web

CAPTCHAs are little skill tests websites use to make sure you’re a human and not a bot. Sometimes they ask you to retype some fuzzy text on the screen; sometimes they show you nine pictures and want you to click the ones with boats. There are plenty of different kinds of CAPTCHA these days, but they all have at least one thing in common: they suck.

But what if we lived in a world where CAPTCHAs didn’t suck? Miquel Camps Orteza is probably the only developer who ever asked himself that question, and the result was a CAPTCHA where you shoot little demons—and actually have fun solving it.

Now Guillermo Rauch, CEO of front-end-as-a-service company Vercel, has used the company’s [AI website builder](https://v0.dev/chat/4X85A52Dzde#vZBwKTIde4ZPopW5ExYEzIi38oM6vJzm) to put a new spin on the CAPTCHA, inviting users to play the classic single-player game DOOM and kill at least three monsters. You can check it out here.

It’s not a [completely original](https://www.pcgamer.com/captchas-are-annoying-but-this-doom-themed-one-is-actually-fun/) idea (the DOOM-as-a-CAPTCHA part, that is). But it still rose near the top of Hacker News, where the mostly developer crowd [weighed in](https://news.ycombinator.com/item?id=42566112). Some complained that it was too hard, someone called the project “metal as hell,” and another commented: “There are so many monsters, it took me 3–4 tries… just like a real CAPTCHA!”

It’s called DOOM CAPTCHA, and it gives you a short (almost too short) window to shoot three Doom imps. Oddly enough, the imps are in the Wolfenstein universe, but never mind the crossover: shooting imps is fun wherever they are.

On the [CAPTCHA’s GitHub page](https://vivirenremoto.github.io/doomcaptcha/), Camps Orteza wrote that they “had the idea on Friday, built the first version on Saturday morning, released it that night, and went live on Sunday.” They also point out that the CAPTCHA’s security is very easy to “break” and that the project is mostly for fun. In keeping with the theme, typing IDDQD while the CAPTCHA is active lets you skip it entirely.

Still, it gives you a glimpse of a world where CAPTCHAs aren’t exhausting, confusing, and sometimes downright baffling. If you’d like to give it a go, head over to [Camps Orteza’s GitHub page](https://vivirenremoto.github.io/doomcaptcha/).

https://doom-captcha.vercel.app/

> https://news.ycombinator.com/item?id=42566112
> "Does iddqd work? ;)
> "Too hard
> "Metal as hell
> "There are so many monsters, it took me 3–4 tries… just like a real CAPTCHA!"
> Mouse and strafing