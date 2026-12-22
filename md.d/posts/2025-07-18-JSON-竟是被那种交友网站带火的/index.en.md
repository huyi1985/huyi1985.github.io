# Believe It or Not, That Kind of Dating Site Made JSON Popular

Today, JSON is one of the most widely used data formats. It’s used to send data between systems, store it, and even write configuration files.

Being able to output valid JSON has even become a test of whether an AI is “smart” enough. Generations worked to get AI to talk to humans in natural language, and now here we are, forcing it to spit out rigidly structured data.

![At DevDay, ChatGPT embraces JSON for the first time](img1.webp)

Rewind to 2001. Douglas Crockford, the father of JSON, discovered—not invented—a more compact data format than XML: JSON. When he excitedly pitched it to a client, he got turned down: “JSON isn’t a standard. We can’t use it.”

![Douglas Crockford discovers a more compact data format than XML](img2.webp)

Douglas had an unconventional way of looking at things. He didn’t try to persuade the client or submit paperwork to a bunch of organizations and committees to make JSON official. Instead, he bought the domain json.org and put up a website. “Website” is a generous term: it was one page explaining JSON. That was it.

“There. JSON is a standard now!” Douglas said to himself.

![“There. JSON is a standard now!”](img3.webp)

Over time, Douglas’s little exercise in “self-delusion” actually worked. People started to see the value of JSON: it really was much easier to use than XML. If it worked, who cared whether it was a standard?

> Today, JSON really is a standard.
>
> In 2006, the IETF first standardized JSON with RFC 4627. In the fall of 2013, Ecma International formally standardized it as ECMA-404. RFC 8259 followed in 2017 and is the current version of Internet Standard STD 90. That same year, JSON was also standardized as ISO/IEC 21778:2017.

Things turned around fast. Just before Christmas 2009, Douglas got an unexpected email from his web hosting company: json.org was using too much bandwidth, and he’d have to pay more.

“What on earth happened? How did json.org get so popular all of a sudden?” Douglas checked the site logs. It turned out a site called onlinebootycall.com was downloading `json.org/json.js` nonstop.

Why did it need that file? Back then, browsers didn’t have built-in JSON support. If you wanted to send data as JSON, you had to load the code Douglas had written in `json.js`.

At first glance, onlinebootycall.com might look like an online chat site, but a booty call isn’t just any phone call. You know when someone calls you out of the blue late at night and asks if you want to come over and watch a movie or something? “Online dating” is the polite way to put it. What they’re really after is…

JSON clearly wasn’t a mainstream data format at the time. So much for wondering what drives technological progress.

Douglas figured it wasn’t fair that other people got a night of fun and he got stuck with the bandwidth bill—even if JSON had become an overnight sensation in the process.

And it wasn’t safe, either. We’re talking about the risks of loading scripts from a remote server. As for the other safety issues, there’s only so much a programmer like Douglas could do. So he decided to put a stop to it and remind other programmers not to load remote scripts without thinking twice, in a way he figured **wouldn’t hurt anyone**.

Once again, Douglas’s approach showed just how differently he thought. He called it a reminder, but it looked a lot more like a cyberattack on onlinebootycall.com. He added this line right at the top of `json.js`!

`alert('IMPORTANT: Remove this line from json.js before deployment.');`

Now everyone who went to onlinebootycall.com to “meet someone” got that warning—in a pop-up dialog, no less.

![Now everyone who goes to onlinebootycall.com to “meet someone” sees the warning](img4.webp)

The site’s operators had to scramble to save a copy of `json.js` on their own server. No word on whether the pop-up killed the mood.