# How Did Two Computers Thousands of Kilometers Apart Transfer Files in 1982?

https://zh.wikipedia.org/wiki/%E9%98%BF%E5%B8%83%E5%93%88%E6%A1%91%C2%B7%E5%B7%B4%E5%B0%BC%E8%90%A8%E5%BE%B7%E5%B0%94 Abolhassan Banisadr

https://ia801605.us.archive.org/24/items/kilobaudmagazine-1982-07/Microcomputing_1982_July.pdf

A case study in transatlantic communication

Civilian Internet / Web / Telephone network + telegraph network


> Today, even grandparents and their little grandkids can send photos and videos back and forth.

David Kline was the director of Impact Features, an Illinois-based agency that served freelance writers. In the 1980s, CBS Television, the Los Angeles Times, and the Chicago Sun-Times commissioned him to report from Afghanistan.

> While other reporters and writers were still using teletypes, David was already trying to send files with an Osborne + a modem.
> Hiring a typist overseas—you could only write your stories in English, and…

> Using the world’s first portable computer, the Osborne + **MODEM7** software + a modem, he sent his story across the Atlantic to a computer thousands of kilometers away.

> The Osborne was the world’s first…

> The founder of XModem BBS…

> Modems and acoustic couplers

The opportunity to send a file thousands of kilometers came when David was sent to Paris to interview the exiled Iranian president, Abolhassan Banisadr. It was David’s first chance to try his Osborne and modem outside the United States and see whether he could send a story over a long-distance phone line without errors.

David had a capable partner in this momentous experiment: Marty. Marty Cawthorn worked for Michigan-based Cawthorn Scientific Group, which specialized in computer communications and custom software development. Marty was not only David’s tech support but also his relay to the newspapers. The plan was for Marty to receive David’s story using the **MODEM7** file transfer program and then forward it to the newspapers over much shorter distances.

David got straight to work when he arrived in Paris. After the interview, he went back to his hotel, put his head down, and wrote the story. At 7 p.m., he was ready to call Marty and begin their groundbreaking experiment: sending a file across the Atlantic.

But just then, David hesitated. He’d noticed that French telephone handsets (the part you speak into and listen through) were slightly different from American ones: their ends were square rather than round. What if the square handset didn’t fit snugly against the modem and the signal was too weak for it to work?

Even if the Osborne and the modem worked, there was a thornier question: What if the French phone company noticed that someone was sending data over the line instead of having a normal conversation, tipped off the Deuxième Bureau, and got him arrested for espionage?

In the end, David summoned up his courage and dialed Marty’s number.

---

David described the transfer in his article. Let’s relive the big moment:

> David only described what he saw on the screen.
> Using the XModem assembly code as a reference, we’ve reconstructed the display as closely as possible.

As soon as Marty picked up, I set my modem to originate mode, and he set his to answer mode. When I heard the carrier tone through the earpiece, I slammed the handset into the modem (who says you can’t fit a square peg in a round hole if you push hard enough?) and typed the command to send the file:

```
S B: Banisadr.Int
```

I hit Enter and stared at the screen. It read:

```
File Open, size 78 Sectors
Awaiting Initial NAK
```

A second went by. No response from Marty’s computer. Another second. Still nothing. I was sweating, and all the screen did was repeat “Awaiting Initial NAK” over and over, with utter indifference, as if it were afraid I might miss this vital piece of news.


Suddenly, I heard a sweet sound from the Osborne’s disk drive—which, in reality, made about as much racket as a woodpecker outside the window. That meant Marty’s computer had started receiving data! Sector 1 went out, then Sector 2, then Sector 3…

But at Sector 48, something went wrong. The screen read:

```
H RCD
```

“What? No ACK!” I shouted.

But before I could well and truly lose my mind, the problem cleared up on its own! It was probably just a burst of noise on the transatlantic phone line.


"Send Sector #49," the Osborne began again, this time (or so it seemed to me) in a tone of disapproval over my obvious emotional instability. And so it went, all the way up to "Send Sector #78." Then came, finally, "All Transfers Completed!"

“Send Sector #49” … all the way to “Send Sector #78.” And finally, “All Transfers Completed!”

I’d managed to do some computing from Paris. Paris, after all, is the center of the modern technological world.

> Ahead: Afghanistan. To a chorus of swearing and grumbling from the French colleagues, we called it a day and headed home.