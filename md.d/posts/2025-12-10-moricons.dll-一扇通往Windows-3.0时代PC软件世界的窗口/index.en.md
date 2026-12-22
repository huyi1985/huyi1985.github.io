# moricons.dll: A Window into the PC Software World of the Windows 3.0 Era

In the Windows system directory, there’s a file called **moricons.dll**. It’s been part of Windows since the debut of **Windows 3.0**, and it’s stuck around ever since. Even in the latest version of Windows 11, you can still find it in the System32 folder.

The story begins in **1990**. Microsoft wanted Windows 3.0 to automatically assign icons to existing DOS programs so users could find their applications at a glance in **Program Manager**, the era’s equivalent of today’s Start menu. To do this, Microsoft bundled a collection of icons into a DLL. The plan was to call it “moreicons.dll,” but the DOS 8.3 filename convention meant the “e” had to go. And so **moricons.dll** was born.

![moricons.dll in Windows\System32](img1.webp)

The secret of those old icons was eventually cracked by engineer **Stephen Kitt**. He discovered that every icon had a corresponding entry in the **APPS.INF** file that shipped with Windows 3.0. Following his lead, an anonymous user wrote a Python script to extract all the icons from the DLL and cross-reference them with APPS.INF, producing a complete illustrated catalog.

![Engineer Stephen Kitt](img2.webp)

And just like that, **moricons.dll** brought the PC software world of more than thirty years ago back into view.

![A look at the old icons in moricons.dll](img3.png)

Today, these low-resolution, slightly fuzzy icons mean next to nothing to most users. As veteran Microsoft developer Raymond Chen put it, “It’s cheaper to spend 12 KB letting sleeping dogs lie than to risk a compatibility problem.” So Microsoft has simply left the file where it is.

For computer archaeology buffs, though, **moricons.dll** is still a window into the past. Through these tiny icons, we can explore the software ecosystem of the DOS and Windows 3.0 era and get a feel for the quirks and charm of early personal computing.