# How the Progress Bar at the Bottom of the Windows 9x Boot Screen Came to Life

I wonder how many people still remember the Windows 95 or Windows 98 boot screen.

It’s almost 2025, so maybe the better question is: Have you ever seen the Windows 95 boot screen from 30 years ago?

The classic multicolored Windows logo floats in a blue sky dotted with white clouds.

“Look how blue the sky is. Walk toward it and you can melt into all that blue. Just keep walking, and don’t look to either side…”

But look down at the bottom. There’s a moving status bar (a pixelated progress bar) that shows the system is loading, so you have a little less to worry about while you wait.

The status bar looks like a little animation layered over the background, but it’s actually part of the still image itself. Microsoft’s artists and programmers came up with a clever trick to make the bar appear to flow.

That trick is called **palette animation**.

Animation usually means that something about a graphic changes: its shape, position, size, and so on. Palette animation creates the effect simply by changing the colors in certain areas. None of the graphics actually “move.” They’re all still.

Let’s use Windows 95 to see how this little trick works.

---------

The Windows 95 boot screen is stored in `C:\logo.sys`. Don’t let the `.sys` extension fool you: it’s a BMP bitmap you can open in Paint, and it comes in a rather odd size: 320 × 400 pixels. Back in the day, plenty of users got creative by editing or replacing this file to make their own boot screens (though they didn’t always get the progress bar to move).

![](img1.png)

A BMP bitmap has a fairly simple structure, with four main parts:
* Bitmap File Header
* DIB header
* Color palette
* Pixel data

The file header and DIB header contain information such as the file size in bytes, the image width and height, and the horizontal and vertical resolution.

When an image can have at most 256 colors, the colors it uses are stored in a palette first (just as you’d squeeze your watercolors onto a palette before painting). That way, instead of storing an RGB color value for every pixel (at least 8 × 3 = 24 bits), you only need to store the number of its color in the palette (just 8 bits). It’s a bit like paint by numbers: each blank area has a number in it, and all you have to do is fill it in with the matching color.

**The key to palette animation is shifting the colors around**. For example, replace color 1 with color 2, color 2 with color 3, color 3 with color 4, and so on. The other ingredient is a pattern that looks like it’s moving when the colors change.

So how do you know which colors are reserved for animation and can be shifted, and which ones need to stay put? Shuffle them at random and you’ll ruin the background.

That’s where the DIB header comes in. It has a field that indicates how many colors are important to the image. The Windows 95 boot screen has 256 colors in its palette. Subtract the number in that field, and what’s left is the set of colors you can shift. They’re all at the end of the palette.

The Windows 95 boot screen lists 236 important colors, leaving 256 − 236 = 20 colors for the status bar animation. Those are the last 20 colors in the palette.

> You can find out how many colors are marked as important by reading the 50th byte of `logo.sys`. An easier way is to use the `file` command to display the BMP file’s information.
>
> $ file logo.sys
> logo.bmp: PC bitmap, Windows 3.x format, 320 x 400 x 8, resolution 230 x 6 px/m, 236 important colors, cbSize 129078, bits offset 1078
>
> Note the “236 important colors.”

----

Once you know the trick, all you need is a little program to manipulate the palette. Put the 255th color in the 256th slot, the 254th in the 255th, and so on, then put the 256th color in the 237th slot. In other words, shift every color one slot down and wrap the last one back around to the first slot in the group. Repeat, saving a separate bitmap after each shift. Then “play” those bitmaps at regular intervals, and you’ve recreated the Windows 95 boot screen.

Here’s what it looks like.

Watch the color blocks outlined in orange. The blue blocks weave through the bottom two rows like a snake in a game of Snake.

Once you understand how it works, you can make more elaborate palette animations: fade between colors, invert them, or make the bar flow left and then right.

Some Famicom games used palette animation too, such as on the title screen of *Lunar Pool*. Take a look at the blocks of color in the lower-right corner as they keep changing. In this case, though, it looks more like flickering neon than anything actually moving.

---

One last aside. Windows 9x had a shutdown screen as well as a boot screen. Early PCs couldn’t cut their own power, so the system had to tell you when you could press the switch on the case or pull the plug. The shutdown screen was also a bitmap, stored in `C:\Windows\Logos.sys`.

![](img2.png)

The English version of Windows 95 said, “It's now ***safe*** to turn off your computer.” I’ve always thought the mainland Chinese translation sounded a little stiff. The literal wording for “safely” makes the computer sound like a hazardous object that could injure you if you handled it wrong. Taiwan’s version, which says something more like “go ahead and turn it off,” sounds much better.

![](img3.webp)