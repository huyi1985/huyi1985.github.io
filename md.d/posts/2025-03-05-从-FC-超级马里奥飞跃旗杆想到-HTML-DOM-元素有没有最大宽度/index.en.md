# From Jumping Over the Flagpole in Super Mario Bros. on the Famicom to Asking: Do HTML DOM Elements Have a Maximum Width?

While poking around in the source code for the original Super Mario Bros. on the Famicom (https://gist.github.com/1wErt3r/4048722), I found a set of parameters that control things like Mario’s jump strength and the game world’s gravity. Tweak them a little and Mario can clear the flagpole. But as the video shows, once you go past the castle gate, what awaits you isn’t an invisible wall, much less a secret level or a warp pipe. It’s an endlessly scrolling backdrop of the same bushes and white clouds over and over.

[Insert video 1]

The Famicom stores the layout of its background tiles in a special area called a Name Table. A side-scroller like the original Super Mario Bros. uses two Name Tables (think of them as a pair of picture frames) to load the background in turns. One Name Table holds the current screen, while the other preloads the next screen of the level. Once the game has scrolled horizontally by more than the width of one Name Table, the Famicom automatically switches to the next one. The Name Table that just went offscreen loads the next chunk of level data (the screen after that). By swapping the two back and forth, the game can stitch screen after screen together seamlessly.

![](img1.png)

Given how the Famicom works, an endless landscape isn’t hard to explain. It’s just a little two-step: AB, BA, AB… Mario can run until he drops and still never see the end.

But then it occurred to me: HTML pages—or rather, browsers—don’t do that little two-step, do they? Surely elements like `<div>` and `<p>` can’t go on forever. They’ve got to have a maximum width.

That led to my **first question**: Can you make an endlessly scrolling background with a `<div>` and the CSS property `background-repeat: repeat-x;` to tile the image horizontally?

Let’s listen for the `scroll` event and find out. Whenever the scrollbar reaches the right edge of the `<div>` that serves as our picture frame (the game screen), we’ll double its width. CSS should immediately tile the background image across the extra space, giving us an endlessly scrolling background. Here’s the code:

🔗 https://gist.github.com/huyi1985/6b23168b17d20bbecc3b3373b9ba4c0b

![](img2.png)

Let’s give it a try (I’m using Google Chrome Version 133.0).

[Insert video 2]

At first glance, everything looks fine. But the console log—`scrollLeft = 0, scrollWidth = 18641350, clientWidth = 18641350`—shows that the `<div>` can’t grow forever: it tops out at 18,641,350. And if you drag the scrollbar thumb all the way to the right, you’ll see that the background does end after all, with a strip of white.

![](img3.png)

Next, I used the developer tools to check the actual width of the `<div>`:

![](img4.png)
It came out to 18,641,400. But the “Styles” pane on the right showed a width of `3.72827e+07px`.

That led straight to my **second question**: What happens when a DOM element like `<div>` or `<p>` contains more data than even the widest possible element can hold—say, the digits of a nonterminating, nonrepeating decimal, or an organism’s DNA sequence? If you keep scrolling until you reach the very end of the element, what do you see?

Time for another experiment. Suppose the browser stores the value of the CSS `width` property in a 32-bit int. Let’s set the width of a `<p>` to the largest value that would allow, `2147483647px`, and fill it with the first million digits of pi (π). To check whether all the digits fit, I added a smiley, `^_^`, at the end. If the smiley is visible, all million digits made it onto the page. If not, some got cut off.

🔗 https://gist.github.com/huyi1985/49ffc637d25ce9b21669128415309c56

![](img5.png)

Sure enough, not all the digits were visible. The developer tools showed that the `<p>` topped out at 16,777,200, nowhere near 2,147,483,647. The browser’s Find feature could still locate `^_^`, though. And that last `2`? Even it got clipped.