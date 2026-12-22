# Naughty Words in IT Jargon, Part ①: promiscuous

Tech jargon has a pedigree all its own. In early hacker culture, sarcasm and rebellion were practically badges of honor. If you took yourself too seriously, you didn’t belong. Irreverent, crude, and downright profane slang became standard vocabulary in hacker circles, and some of it even made its way into official documentation and source code.

Today’s naughty term is “**promiscuous**,” straight from the Linux kernel log.

![](img1.png)

As shown below, when you run `tcpdump` to capture packets going in and out of a network card, the card enters “**promiscuous mode**.” That means it stops being picky about packets, not that it’s sleeping around.

![device enp0s3 entered promiscuous mode](img2.webp)

So what is **promiscuous mode**? On a network with a **shared transmission medium**, like early Ethernet, all packets travel along the same physical wire. In theory, every host connected to the network **can “hear” every packet**.

Normally, a network card **filters out packets that aren’t addressed to it**. In promiscuous mode, though, it accepts every packet on the wire, whether or not the destination MAC address is its own. If a packet shows up at the door, the least you can do is offer it a seat.

A malicious user only had to enable promiscuous mode on one machine to eavesdrop on traffic between other hosts on the network. That was one of the big reasons early Ethernet was insecure. So why allow promiscuous mode at all?

Because it’s genuinely handy. You might use `tcpdump` or Wireshark to capture and analyze network traffic, use an intrusion detection system (IDS) to watch for unusual activity, or capture and analyze low-level packets while developing or debugging a network stack. All of that requires a network card that can accept packets addressed to other machines.

![](img3.webp)

Promiscuous mode may have a reputation for sleeping around, but used right, it’s a Swiss Army knife for network troubleshooting. In the wrong hands, it’s a burglar’s lockpick.

🔚

![](img4.png)