#  One Line of HTML, and the Nginx Community Has Dragged It Out for Over a Year

Most of us have probably spent far too long going back and forth over some tiny request at work. What you might not expect is that open-source communities do the same thing.

The Nginx community has spent **over a year debating whether its error pages should support dark mode**. It’s a pretty simple story.

In March 2025, a developer submitted a patch to Nginx with a cheeky title: **"🌙 Saving Millions of Eyes: Dark Mode Support for Nginx Error Pages"**. The PR description had an even better pun: **💡 Dark error pages – a bright future for Nginx!**

![Closed Nginx dark mode pull request featuring a “MY EYES” cartoon with smoking eyes](img1.webp)

Adding dark mode isn’t exactly complicated. It takes one line of HTML:

```html
<meta name="color-scheme" content="light dark">
```

Basically, it tells the browser: this page supports both light and dark mode. You take it from here.

The submitter made a solid case: less eye strain when browsing at night, lower power consumption on OLED screens, and compliance with modern web standards. And since Nginx powers more than 30% of the world’s websites, that one line could go a long way.

But the patch was quickly rejected. On March 17, a maintainer closed the PR with a straightforward explanation: Nginx’s default error pages should stay simple, and the tag was unnecessary. If users didn’t like the default white page, they could customize it with `error_page`.

That’s when things got more interesting. On March 20, F5, the company behind Nginx, ran a public poll asking whether people wanted dark mode support. The result: **598 thumbs up, 60 thumbs down**. More than 90% voted in favor. It was a landslide.

![Nginx error page dark mode poll with 598 thumbs up and 60 thumbs down](img2.webp)

But the poll didn’t change anything. Two and a half months later, on June 5, someone finally asked: Did anything come of that poll?

![GitHub discussion #722 asks whether the Nginx dark mode vote changed anything](img3.webp)

No response. Zero replies. Three weeks later, on June 27, the developer who’d submitted the original PR opened a Discussion and asked again: What’s next for dark mode?

![GitHub discussion asking whether to merge PR #567 for dark mode on Nginx error pages](img4.webp)

Still no response. Still zero replies.

More than a year later, there’s still no solution and no clear answer. The original PR to add dark mode support is still locked.