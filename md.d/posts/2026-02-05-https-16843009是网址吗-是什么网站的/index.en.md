# Is https://16843009 a URL? What website does it go to?

No matter how you look at it, https://16843009 doesn’t look like a URL.

Even Zhao Dabao, the head doctor at Linjiang Village’s Know-It-All Psychology Clinic, played by Zhao Benshan, knows what a web address is supposed to sound like: “Double-you, double-you, double-you, rip-you-off dot no-big-deal.” You need **three W’s** and a **dot** (.), and more often than not it ends in “dot con”—sorry, `com`. Nobody’s conning you here.

![Zhao Benshan reads from a sheet onstage, with a red backdrop and Chinese subtitles](img1.webp)

URL or not, let’s type `https://16843009` into the browser’s address bar and see what happens.

Hit Enter, and a slick-looking page pops up. It’s the homepage for the public DNS service from Cloudflare (yes, the same Cloudflare that took a whole bunch of websites down last year). The URL in the address bar is now `https://one.one.one.one/`.

![Type https://16843009 into your browser to reach https://one.one.one.one/](img2.webp)

We can use `curl` to find out **what exactly happened when we pressed Enter in the browser**.
Run this command:

`$ curl -i https://16843009`

Here’s what comes back:

![HTTP/2 301 response headers showing a redirect to https://one.one.one.one/](img3.png)

```bash
HTTP/2 301
date: Wed, 04 Feb 2026 08:16:12 GMT
content-length: 0
location: https://one.one.one.one/
report-to: {"endpoints": <省略>,"group":"cf-nel","max_age":604800}
nel: {"report_to":"cf-nel","max_age":604800}
server: cloudflare
cf-ray: 9c88b97c9bbcf8fb-SIN
```

The key line is:

`location: https://one.one.one.one/`

That’s the server telling the browser, in no uncertain terms: **“What you’re looking for is over here. Go to this address instead.”**

In other words, visiting `https://16843009` redirects you to `https://one.one.one.one/`.

So here’s the question: `16843009` is just an ordinary integer. What does it have to do with `one.one.one.one`, which looks a lot more like a domain name?

Since `one.one.one.one` is a domain name, what IP address does it point to? No surprises here: it’s the colorful `1.1.1.1` splashed across the page.

![dig output for one.one.one.one showing A records 1.1.1.1 and 1.0.0.1](img4.png)

```bash
$ dig one.one.one.one
; <<>> DiG 9.18.39-0ubuntu0.22.04.2-Ubuntu <<>> one.one.one.one
...
;; QUESTION SECTION:
;one.one.one.one.		IN	A

;; ANSWER SECTION:
one.one.one.one.	1512	IN	A	1.1.1.1
one.one.one.one.	1512	IN	A	1.0.0.1
```

Peek at the page source and you’ll even find `1.1.1.1` drawn in text characters.

![Colorful Cloudflare 1.1.1.1 page above developer tools showing the address in ASCII art](img5.webp)

So `one.one.one.one` resolves to `1.1.1.1` (and the backup address, `1.0.0.1`).

That narrows the question down: **what exactly is the connection between the integer `16843009` and the IP address `1.1.1.1`?**

The answer is simple: **an IPv4 address is really just a 32-bit unsigned integer**. The **dotted-decimal** format `a.b.c.d` is just a way to make it easier for humans to read.

Here’s how the conversion works:

`a.b.c.d = a×256³ + b×256² + c×256 + d`

Plug `1.1.1.1` into the formula:

`1×256³ + 1×256² + 1×256 + 1 = 16843009`

So:

`16843009` is equivalent to `1.1.1.1`!

They’re just **two ways of writing the same IPv4 address**.

That explains why opening `https://16843009` in your browser is the same as opening `https://1.1.1.1`. Cloudflare happens to run a web service at `1.1.1.1` that redirects requests to `https://one.one.one.one/`.

## How many ways can you write an IPv4 address?

IPv4 addresses aren’t limited to the **four-part dotted-decimal** format `a.b.c.d`. Early implementations also supported several other forms, including:

- **32-bit integer**: `16843009`
- **Hexadecimal**: `0x01010101`
- **Octal**: `001.001.001.001`
- **Two-part dotted decimal (`a.b`)**: `1.65793` (65793 = 1×256² + 1×256 + 1)
* **Three-part dotted decimal (`a.b.c`)**: `1.1.257`

These forms are rarely used today, but they’ve stuck around at the protocol and implementation levels. You can still find traces of that history in the `curl` source code, for one:

![Debugger showing curl’s IPv4 normalization code and call stack for http://16843009](img6.webp)