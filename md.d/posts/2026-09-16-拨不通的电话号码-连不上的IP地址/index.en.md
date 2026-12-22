#  Phone Numbers You Can’t Dial, IP Addresses You Can’t Reach

I’ve been watching the mystery series *Thirteen Years of Dust* lately. In one scene, the police log in to the victim’s QQ account and use Windows’ built-in Resource Monitor to dig up a TCP connection the account made a few days earlier (yes, a few days earlier). They then trace the “**remote**” IP address `192.168.0.197` and pinpoint where the suspect was at the time: an internet café.

![Windows’ built-in Resource Monitor digs up a TCP connection made a few days earlier](img1.webp)

The suspect’s IP address, `192.168.0.197`, is obviously a private IP address. It wouldn’t show up in the public internet’s routing tables at all. Funnier still, the address has an **AS number** attached to it: `AS1748`.

![A private IP address with an AS number attached](img2.webp)

The internet is really a collection of interconnected **autonomous systems** (ASes). An autonomous system might be run by an internet provider, an institution, a company, or a school, each managing its own network. Every autonomous system has a globally unique AS number and uses a routing protocol called BGP to tell the rest of the internet: “Here’s who I am, and here’s what you can reach through me.” The AS number in the show, `AS1748`, belongs to Finnair.

But that’s not what I want to talk about today. Today’s topic is the **fictional numbers** that communication systems set aside specifically for making things up.

If you watch a lot of American TV, you’ve probably noticed that whenever someone makes a call, the number always seems to start with **555**.

In film and television, phone numbers are props, too, and they take a little thought. To keep viewers from calling real people, the American film and TV industry has long used fictional numbers beginning with **555**. Some have turned up on screen so often that they’ve become celebrities in their own right.

One fun example comes from the 2003 film *Bruce Almighty*. In the theatrical release, the phone number God leaves Bruce is a real one. Once the movie came out, some poor soul started getting flooded with calls from moviegoers. The home video and TV versions changed it to **555-0123**, a number in the **555-0100–555-0199 range reserved for fiction**.

![A hand holds a black pager with 555 0123 on its green screen](img3.webp)

Some shows, though, aren’t content with made-up numbers. The “Better Call Saul” ad in *Breaking Bad* gives a New Mexico phone number: (505) 503-4455. It’s not a prop; it’s a real, registered number, and if you call it, you’ll supposedly hear a recorded message from Saul. The point wasn’t to spare some unsuspecting stranger. It was an Easter egg, and the show’s creators were hoping viewers would actually call.

![Saul Goodman points from a “Better Call Saul!” billboard displaying 505 503-4455](img4.webp)

Just like 555 phone numbers, there are “fake” IP addresses set aside for this sort of thing. To keep a public IP address casually dropped into a textbook from pointing to some company’s server, **RFC 5737** reserves three blocks:

* 192.0.2.0/24      TEST-NET-1
* 198.51.100.0/24   TEST-NET-2
* 203.0.113.0/24    TEST-NET-3

RFC 5735 explicitly says these addresses **should not** appear on the public internet. So `203.0.113.42` in a technical document is just like 555-0123 in a TV show: a fictional number chosen so nobody gets bothered.

Phone numbers and IP addresses aren’t the only ones with fictional counterparts. There are **fictional domain names**, too. RFC 2606 sets aside names like `example.com` and `example.net`, along with entire top-level domains such as `.test`, `.invalid`, and `.localhost`, for use in examples. But unlike a fictional 555 number, `www.example.com` does actually work. There’s just not much to see when you get there.

![Example Domain page at example.com explains its use in documentation and includes a Learn more link](img5.webp)

What’s funny is that Hollywood made 555 instantly recognizable as a fake number years ago, but fake public IP addresses like `203.0.113.x` still haven’t caught on. Good luck finding a show that uses a TEST-NET address. **Private IP addresses** like `192.168.x.x`, on the other hand, make it onto the screen all the time.

🔚