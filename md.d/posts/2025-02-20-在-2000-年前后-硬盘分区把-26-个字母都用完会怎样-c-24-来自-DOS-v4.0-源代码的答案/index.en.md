# What Happened Around 2000 If Your Hard Drive Partitions Used Up All 26 Letters? — c(24), the Answer from the DOS v4.0 Source Code

Around 2000, the then-mainstream Windows 95 and 98 didn’t come with a graphical disk partitioning tool. Before you could even start installing Windows, you had to create your partitions with a command called **fdisk**, then format the C drive.

As you can see below, **fdisk** had nothing but an interactive text interface: white text on a black background. To manage your partitions, you worked through a series of prompts, typing a number to select a menu option.

![](img1.webp)

Hard drives back then were not only expensive but also tiny, ranging from a few gigabytes to a few dozen at most. There was hardly any reason to create a ton of partitions. Three to five usually did the job.

In DOS and Windows 9x (back before you could mount a partition as a folder), each partition got an uppercase letter: the first got C, the second got D, and so on. Now suppose you’ve created enough partitions to get all the way to Z, but there’s still free space on the disk. What happens if you try to create another partition with **fdisk**?

Luckily, these days it’s easy to try this in a virtual machine.

![](img2.png)

As shown here, we created all 22 partitions from D through Y in one go, leaving up to 673 MB to allocate to the Z drive.

Let’s give Z 100 MB. Even though there’s still more than 500 MB free, **fdisk** throws an error: Maximum number of Logical DOS Drives installed.

![](img3.png)

So **fdisk** lets you create at most one primary partition, C, plus 23 logical partitions, D through Z.

---

On April 25, 2024, Microsoft open-sourced MS-DOS 4.0 (🔗 [https://github.com/microsoft/MS-DOS/tree/main/v4.0](https://github.com/microsoft/MS-DOS/tree/main/v4.0)). Using the error message “Maximum number of Logical DOS Drives installed.” as a clue, we can track down exactly where the 24-partition limit (one primary partition plus 23 logical partitions) comes from.

![](img4.png)

> https://opensource.microsoft.com/blog/2024/04/25/open-sourcing-ms-dos-4-0/

The error message is stored in a variable called `error_27`, which is used here:

![](img5.png)

> https://github.com/microsoft/MS-DOS/blob/main/v4.0/src/CMD/FDISK/C_MENUS.C#L1058

As the comments on lines 1055 and 1056 explain, reaching this `else` branch means we’ve hit the partition limit. Instead of asking the user how big to make the new partition, it displays the “Maximum number of ...” error message.

So what’s the `if` condition that goes with this `else`?

![](img6.png)
> https://github.com/microsoft/MS-DOS/blob/main/v4.0/src/CMD/FDISK/C_MENUS.C#L943

Take a look at line 943. Who’d have thought? Even Microsoft’s senior engineers went ahead and hard-coded a `24`. Whatever happened to “Using constants is an important practice for writing robust, maintainable, and readable code”? Here, `c()` is a type cast: `#define c(c) ((char)(c))` converts `24` to an 8-bit unsigned integer.

And that’s how the code keeps from running out of letters: it caps the number of partitions at 24. There are 26 letters in the alphabet, but A and B are reserved for floppy drives.

There is, however, a way to “get around” the `defined_drives < c(24)` check: take several hard drives, partition them one at a time, keeping each below the 24-partition limit, and then install them all together. After all, **fdisk** isn’t omniscient. It has no way of knowing how many drives you’ll end up installing.

If you actually do this, you’ll see the warning “*Warning: Logical drives past Z exist and will be ignored.*” at startup. The system also assigns drive letters to each hard disk’s primary partition first. In this example, the first disk on its own has 24 partitions, C through Z, while the second disk on its own has two, C and D. With both disks installed, D goes to the second disk’s primary partition. The first disk’s old D through Y shift to E through Z, and its old Z drive doesn’t get a letter at all.

![](img7.png)

![](img8.bmp)

---



```
➜  MS-DOS-main fgrep -rn 'error_27' .
./v4.0/src/CMD/FDISK/C_MENUS.C:1058:            display(error_27);
./v4.0/src/CMD/FDISK/FDISKMSG.H:111: extern char far *error_27 ;                                            /* AN000 */
./v4.0/src/CMD/FDISK/PROFILE.C:418:        display(error_27);
./v4.0/src/CMD/FDISK/FDISKMSG.C:1091: char far *error_27 =
./v4.0/src/CMD/FDISK/FDISK.MSG:1089: char far *error_27 =

```
![](img9.png)

## Multiple Hard Drives



## Using “Partition,” “Volume,” and “Drive” Interchangeably

Mounting an NTFS Volume in a Folder