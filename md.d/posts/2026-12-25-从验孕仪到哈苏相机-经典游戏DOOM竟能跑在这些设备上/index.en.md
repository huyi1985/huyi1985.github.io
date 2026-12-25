# From Pregnancy Tests to Hasselblad Cameras: Yes, These Things Can Run DOOM!

In December 2026, hardware hacker **Aaron Christophel**, better known online as **atc1441**, got the legendary game **DOOM** running on a Clearblue **digital pregnancy test**.

![Left to right: the pregnancy test with a test strip inserted, the modified menu with a DOOM option, the game's title screen, and the kill notification replaced with “PREGNANT”](img1.webp)

As you can see, the top half of the main screen still shows the test strip and the results window. Pop in a strip and it reads it automatically. But the bottom half now has three buttons: “DOOM,” “SETTINGS,” and “OFF.” Tap “DOOM” and the game fires up on the test’s tiny **240×320** touchscreen, complete with on-screen directional buttons and a FIRE button. Every time you kill a monster, the pregnancy result **PREGNANT** pops up right in the middle of the screen. Quit the game and it’s a regular pregnancy test again.

If that sounds wild enough already, hold on: long before the pregnancy test, DOOM was running on some decidedly odd hardware!

## The Tiny LCD Built Into a USB Flash Drive

It was **atc1441** who put DOOM on this flash drive, too. A month before his pregnancy-test makeover, he’d warmed up with this **MOVESPEED USB flash drive**. The little color screen in the middle was originally there to display temperature, capacity, and transfer speed.

![DOOM running on the MOVESPEED flash drive’s built-in screen](img2.webp)

The drive has two chips: one handles storage, the other runs the display. atc1441 left the storage chip alone, so playing the game doesn’t get in the way of copying files. The display chip was the one he modified. It asks the other chip, essentially, “How much data did you just read? How much did you write?”

With that signal, copying files onto the drive makes Doomguy walk forward. Reading files from it makes him turn right. Read and write at the same time, and he fires.

## A Self-Service Coffee Machine from 2013

The **Spengler PSL50** is a commercial self-service coffee machine that charges by the cup. You order on a touchscreen, and behind that screen is a version of **Linux from 2013**.

![Left: DOOM running on the coffee machine’s screen; right: the Linux-powered controller board inside the machine](img3.webp)

Developer Robin M. used a multimeter to find the board’s debug port, hooked up a wire, and “hacked” his way into the console. Once he had administrator access, he loaded DOOM onto it. And just like that, the screen you’d normally use to order a coffee was running DOOM.

## The Wink Relay Smart Wall Switch from 2014

Reddit user **Crafty_dingus** picked up a Wink Relay smart switch on eBay for about **$40**. This particular switch comes with a touchscreen.

![Left: the Wink Relay’s original smart-home interface; right: DOOM running on the touchscreen after the modification](img4.webp)

Following a video tutorial, Crafty_dingus booted into recovery mode, wiped the data, bypassed the manufacturer’s system, and installed the game using the built-in browser. He also enlisted **AI** to help adapt the DOOM source code so it could be installed on the switch. DOOM only responds to the virtual buttons on the touchscreen, though; the two physical switches on the panel still don’t work as controls.

## An $8,000 Hasselblad X2D

The **Hasselblad X2D 100C** is a medium-format mirrorless camera released in 2022. It packs 100 megapixels, a 3.6-inch touchscreen, and a built-in 1 TB SSD.

![DOOM running on the Hasselblad X2D’s screen, with the shutter button doubling as the fire button](img5.webp)

Camera researcher **Radium Wang** got DOOM running on the camera. Tap the directional buttons on the touchscreen to move, then press the shutter button to fire. He originally shared his firmware research code in a public GitHub repository, but if you visit it now, all you’ll find is one line: “No longer public at Hasselblad’s request.”

----

All of this raises a question: why put DOOM on anything with a screen?

DOOM came out in 1993. Back then, a 386 with 4 MB of RAM and DOS was enough to play it. The game ran at 320×200 in 256 colors, with software writing the pixels straight to video memory. No GPU required. In December 1997, DOOM developer id Software released the engine’s source code. Later, someone built a portable framework called **doomgeneric** that lets you port DOOM to a new device by implementing just five functions.

So even a little gadget like a pregnancy test has a shot at running DOOM, as long as it can run C code and has somewhere to draw pixels. That’s how **DOOM became the embedded world’s “Hello World”**. Hand someone a gadget with a screen, and sooner or later they’ll see if it can run DOOM.

🔚