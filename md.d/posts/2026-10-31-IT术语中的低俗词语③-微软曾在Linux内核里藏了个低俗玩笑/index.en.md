# Crude Words in IT Jargon ③: Microsoft Once Hid a Crude Joke in the Linux Kernel

Take a look at this line of code. Can you read what it says?

```c
#define HV_LINUX_GUEST_ID_HI 0xB16B00B5
```

Read `6` as `G`, `5` as `S`, `1` as `I`, and `0` as `O`, and the hexadecimal number `B16B00B5` spells **BIG BOOBS**.

![Dictionary entry for “boob” with Chinese translations for mistake, breast, and idiot](img1.webp)

In July 2012, a Linux kernel developer spotted this hexadecimal number during a mailing list discussion about the driver code for **Microsoft’s Hyper-V virtualization platform**.

The number was part of a Linux virtual machine’s ID, its way of telling Hyper-V, “Here’s who I am.” Which raises the question: of all the values you could pick for an ordinary ID, why pick a “string” that makes a joke about women’s bodies?

Microsoft responded soon enough. Its engineers offered a sincere apology on the mailing list, thanked the community for pointing out the problem, and said they’d submitted a patch to fix the offensive string. As for the fix, well…

The commit was titled `Drivers: hv: Change the hex constant to a decimal constant`, and it changed just one line:

```diff
-#define HV_LINUX_GUEST_ID_HI 0xB16B00B5
+#define HV_LINUX_GUEST_ID_HI 2976579765
```

![Kernel commit diff replacing hexadecimal 0xB16B00B5 with its decimal equivalent, 2976579765](img2.webp)

See what they did there? The value didn’t change at all. **They just switched it from hexadecimal to decimal.**

🔚

IT jargon has a history of its own. In early hacker culture, sarcasm and rebellion were practically badges of belonging: if you took things too seriously, you didn’t quite fit in. Slang that was cheeky, crude, or outright profane became part of the community’s everyday vocabulary, and some of it even found its way into official documentation and source code.

https://github.com/GZR-Kernels/kernel_google_trm-4.9/commit/bd8a4f06d0310326f89fd58fed74f2db8e345056