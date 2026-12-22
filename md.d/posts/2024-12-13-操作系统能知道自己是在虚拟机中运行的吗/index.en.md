# Can an Operating System Tell If It’s Running in a Virtual Machine?

“This is your last chance. After this, there’s no turning back. Take the **blue pill**, and the story ends: you wake up in your bed and go on believing whatever you want to believe. Take the **red pill**, and you stay in Wonderland: I’ll take you down the rabbit hole and show you how deep it goes… Remember, all I’m offering is the truth, nothing more…”

> This is your last chance. After this there is no turning back. You take the ***blue pill***, the story ends, you wake up in your bed and believe whatever you want to believe. You take the ***red pill***, you stay in *Wonderland*, and I show you how deep the *rabbit hole* goes… Remember, all I’m offering is the truth, nothing more…

This is one of the classic scenes from the first *Matrix* film. Morpheus asks Neo to make a choice: the red pill or the blue pill—to seek the truth or go on living a lie.

![](img1.png)

An operating system running in a virtual machine faces the same question as the people living (or rather, enslaved) in the Matrix: can it tell that its world isn’t real? In other words, can it tell whether it’s running on real hardware or inside a “Matrix” created by virtualization software like **Oracle** VirtualBox or VMware?

> Funny how the Oracle turns up in an article that opens with *The Matrix*.

The answer is **it depends, but there are clues an operating system can use to figure out where it is**.

---

Suppose we install Oracle VirtualBox on a Mac running macOS, then install Ubuntu in a new virtual machine. Does Ubuntu know it’s running in a virtual machine rather than directly on the Mac?

Just run one command in Ubuntu to find out:

```bash
$ systemd-detect-virt
oracle
```

![](img2.png)

The output is “oracle,” which shows that **Ubuntu knows it’s running in Oracle VirtualBox**.

The idea behind the command is simple: it follows a set of canned checks, poking around in the operating system’s “hidden corners” in search of the truth.

For example, one of the simplest checks is to scan these files:

* /sys/class/dmi/id/product_name
* /sys/class/dmi/id/sys_vendor
* /sys/class/dmi/id/board_vendor
* /sys/class/dmi/id/bios_vendor
* /sys/class/dmi/id/product_version

If it finds a name like `VirtualBox`, `VMware`, `Amazon EC2`, or `QEMU`, it can tell which virtual environment it’s running in.

> What is `/sys/class/dmi`?
> 
> On Linux, `/sys/class/dmi` is a path in a virtual filesystem (run `mount` and you’ll see `sysfs on /sys type sysfs (rw,noexec,nosuid,nodev)`). It provides access to information about the system’s hardware, especially data associated with DMI (Desktop Management Interface).
>
> DMI is an interface for managing hardware information on a computer. It provides details such as the system vendor (`sys_vendor`), motherboard vendor (`board_vendor`), and BIOS vendor (`bios_vendor`).

![](img3.png)

Among its other checks, `systemd-detect-virt` looks in places like `/proc/device-tree/` and `/sys/hypervisor/`. If it doesn’t find anything useful in these special files, it can also run `CPUID`, a special instruction on x86 processors, to get information about the virtual environment.

The command can also tell whether the operating system is running in a container such as Docker or LXC.

Besides `systemd-detect-virt`, the `hostnamectl` command can also report information about the environment the operating system is running in.

![](img4.png)

---

![](img5.png)

Neo takes the red pill. Morpheus then tells him it’s closer to 2199 than to 1999, the year he thought it was. Then Morpheus asks the big question: **What is real**?

“What is real? How do you define ‘real’? If by ‘real’ you mean what you can touch, smell, taste, and see, then ‘real’ is just electrical signals your brain interprets.”

> What is ***real***? How do you define real? If you’re talking about what you can feel, what you can smell, what you can taste and see, then *real is simply electrical signals interpreted by your brain*. 

As Morpheus points out, seeing is believing. `systemd-detect-virt` “thinks” the same way: it takes its cues first from what it sees in `/sys/class/dmi/id/`.

So could I tamper with those files and trick the operating system into thinking it’s running in a different virtual world? In theory, yes. But take a look at those file permissions.

```bash
-r--r--r-- 1 root root 4096 Dec  4 19:11 /sys/class/dmi/id/bios_vendor
-r--r--r-- 1 root root 4096 Dec  4 19:11 /sys/class/dmi/id/board_vendor
-r--r--r-- 1 root root 4096 Dec  4 19:13 /sys/class/dmi/id/chassis_vendor
-r--r--r-- 1 root root 4096 Dec  4 18:45 /sys/class/dmi/id/sys_vendor
...
```

The “Matrix” doesn’t want you to wake up.