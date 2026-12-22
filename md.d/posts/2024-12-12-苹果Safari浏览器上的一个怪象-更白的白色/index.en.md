# An Oddity in Apple’s Safari Browser: A Whiter White

Open [https://fff.kidi.ng](https://fff.kidi.ng/) and take a look. Which looks whiter to you: the word “White.” or its background?

> The `fff` in the domain name is shorthand for the **hexadecimal color code** for white.

Here’s what [https://fff.kidi.ng](https://fff.kidi.ng/) looks like in Safari on a 2020 MacBook with an Intel i5 processor. (Try taking a screenshot and you’ll see why I had to use a photo here.)

![](img1.jpg)

----

**Which is whiter, the text or the background?** Let’s check with Digital Color Meter, the color picker built into macOS.

![](img2.png)

![](img3.png)

The text measures `RGB(255, 255, 255)`—white, even though it looks light gray. Now let’s check the background.

![](img4.png)

It’s the exact same `RGB(255, 255, 255)`. **It’s white too!** And yet the background clearly looks whiter.

> In theory, there’s no such thing as a **whiter white**: white itself is the full reflection of light across all wavelengths and is generally considered an achromatic mixture. Still, certain visual effects or unusually high brightness levels can make some whites look brighter or purer than others.

---

https://github.com/kiding/wanna-see-a-whiter-white lists a few conditions that need to be met for this effect to occur:

First, the browser has to support **HDR (High Dynamic Range)** content. HDR allows for higher brightness, greater contrast, and a wider color gamut, making images look more lifelike.

Second, the page needs to contain an HDR video to put the browser into HDR mode. See that little bright white square in the middle of the photo? That’s not glare from the screen—it’s a tiny video. If you view the page source, you’ll see the corresponding `<video>` tag:

![](img5.png)

The final ingredient is a bit of CSS:

```css
#whiter {
  filter: brightness(10);
  backdrop-filter: brightness(1);
}
```

> `brightness(10)` makes the element ten times as bright, while `brightness(1)` leaves the backdrop at its default brightness (`1` is the standard value).

As for why these conditions produce such a strange effect, **the exact reason still isn’t entirely clear**.

---

The result can also vary by device or browser. Sometimes it’s the word “White.” that looks brighter:

![Pasted image 20241211181133](img6.png)

And in Safari on a phone, you might not see “White.” at first. Tap the Share button at the bottom, though, and the “white ghost” finally appears.