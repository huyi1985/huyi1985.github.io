# Microsoft Once Hid a Crude Joke in the Linux Kernel

Take a look at this line of code. What do you see?

```c
#define HV_LINUX_GUEST_ID_HI 0xB16B00B5
```

Read `6` as `G`, `5` as `S`, `1` as `I`, and `0` as `O`, and the hexadecimal number `B16B00B5` spells **BIG BOOBS**.

![](img1.webp)

In July 2012, a Linux kernel developer spotted this hexadecimal number during a mailing list discussion about the driver code for **Microsoft’s Hyper-V virtualization platform**.

The number was the Linux virtual machine’s ID, its way of telling Hyper-V, “Here’s who I am.” Which raises the question: of all the values they could have picked for an ID, why go with a “string” that makes a joke out of women’s bodies?

Microsoft responded quickly. An engineer posted a sincere apology to the mailing list, thanked the community for pointing out the issue, and said a patch had already been submitted to fix the offensive string. As for the fix itself…

The commit was titled `Drivers: hv: Change the hex constant to a decimal constant`, and it changed just one line:

```diff
-#define HV_LINUX_GUEST_ID_HI 0xB16B00B5
+#define HV_LINUX_GUEST_ID_HI 2976579765
```

![](img2.webp)

Spot it? The value didn’t change at all. **They just switched from hexadecimal to decimal.**

🔚