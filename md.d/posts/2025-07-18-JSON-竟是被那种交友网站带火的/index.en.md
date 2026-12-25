# JSON Took Off Thanks to *That* Kind of Dating Site

Today, JSON is one of the most widely used data formats. It’s used to exchange data between systems, store it, and even write configuration files.

Being able to produce valid JSON has even become a test of whether an AI is “smart” enough. Generations of researchers worked to get AI to talk to humans in natural language, and now here we are, forcing it to spit out rigidly structured data.

![ChatGPT embraces JSON for the first time at DevDay](img1.webp)

Rewind to 2001. Douglas Crockford, the father of JSON, discovered—not invented—a more compact data format than XML: JSON. When he enthusiastically pitched it to a client, the answer was: “JSON isn’t a standard. We can’t use it.”

![Douglas Crockford discovers a more compact data format than XML](img2.webp)

Douglas had a rather unconventional response. He didn’t try to persuade the client, nor did he submit paperwork to a bunch of organizations and committees to get JSON officially recognized. Instead, he bought the domain json.org and put up a website. “Website” might be generous: it was a single page explaining JSON. That was it.

“There. Now JSON is a standard!” Douglas said to himself.

![“There. Now JSON is a standard!”](img3.webp)

Over time, Douglas’s little exercise in “self-delusion” actually worked. People began to see the appeal: JSON really was much easier to use than XML. If it worked, who cared whether it was a standard?

> Today, JSON really is a standard.
> 
> In 2006, the IETF first standardized JSON with RFC 4627. In the fall of 2013, Ecma International formally standardized it as ECMA-404. RFC 8259 followed in 2017 and is the current version of Internet Standard STD 90. That same year, JSON was also standardized as ISO/IEC 21778:2017.

Things turned around fast. Just before Christmas 2009, Douglas got an unexpected email from his web hosting company: json.org was using too much bandwidth, and he’d have to pay more.

“What on earth happened? How did json.org suddenly get so popular?” Douglas checked the site logs. It turned out that a site called onlinebootycall.com was downloading `json.org/json.js` over and over again.

Why did it need that file? Back then, browsers didn’t have built-in JSON support. If you wanted to exchange data in JSON, you had to load the code Douglas had written in `json.js`.

At first glance, onlinebootycall.com looked like a chat site. But a booty call isn’t just any old phone call. It’s when someone calls you up late at night and asks if you want to come over and watch a movie or something… “Online dating” is the polite way to describe an online booty call. What it really is, well…

JSON was hardly mainstream at the time. Just goes to show what really drives technological progress.

Douglas didn’t see why he should foot the bandwidth bill for everyone else’s one-night stands, even if JSON itself seemed to have found overnight fame.

It wasn’t safe, either. We’re talking about the risks of loading scripts from a remote server, of course. As for the other safety concerns, what could Douglas do? He was just a programmer. So he decided to put a stop to it and remind other programmers not to load remote scripts so casually, in a way he thought **wouldn’t hurt anyone**.

Once again, his approach was a little unorthodox. He called it a reminder, but it looked more like a cyberattack on onlinebootycall.com. Douglas added this line to the top of `json.js`!

`alert('IMPORTANT: Remove this line from json.js before deployment.');`

And just like that, everyone who went to onlinebootycall.com to “meet someone” got the warning—in a pop-up dialog box, no less.

![Now everyone who goes to onlinebootycall.com to “meet someone” gets the warning](img4.webp)

The folks running the site had to scramble to host `json.js` on their own server. Whether the whole thing killed the mood for their users is anyone’s guess.