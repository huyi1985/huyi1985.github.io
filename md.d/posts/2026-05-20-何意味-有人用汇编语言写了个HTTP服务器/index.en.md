# But Why? Someone Wrote an HTTP Server in Assembly

First, two questions:

Have you ever written a program in assembly?

Have you ever built your own HTTP server?

Most people would probably answer “no” to both. The reason is simple: it’s a lot of trouble, and there’s not much point.

If all you want is to print `Hello, World!`, a line or two in a high-level language like Go, Python, or Java will usually do. And HTTP servers? There are plenty of off-the-shelf options: Nginx, Apache, Caddy… Then there are the built-in libraries: Go’s `net/http`, Python’s `http.server`, Node.js’s `http`… Pick one, and you’ll be up and running in minutes.

And yet someone took these two things that today seem **both tedious and entirely unnecessary** and went ahead and did them both at once.

The project is called ymawky (🔗 https://github.com/imtomt/ymawky).

![ymawky generates directory listings so you can click links to open files](img1.png)

It’s an HTTP server written entirely in **AArch64 assembly**. AArch64 assembly targets ARM’s 64-bit instruction set—the machine instructions run natively by Apple Silicon, many mobile devices, and ARM servers today.

The whole project comes to about **6,600 lines of code**. Half are assembly instructions; the other half are comments and data definitions. It doesn’t depend on a single library: everything from string comparisons and memory copying to converting between integers and strings and encoding and decoding special characters in URLs is done in hand-written assembly.

![A snippet of assembly code that listens on a specified port and waits for HTTP requests](img2.png)
The ymawky HTTP server supports methods such as GET, POST, PUT, and DELETE, along with CGI scripts and 21 HTTP status codes.

It even has an Easter egg.

Send a request with the `BREW` method:

```
curl -s -i -XBREW 'http://127.0.0.1:8080/'
```

And the ymawky server returns:

```
HTTP/1.1 418 I'm a teapot
Content-Length: 0
Connection: close
Allow: GET, HEAD, OPTIONS, DELETE, PUT
Accept-Ranges: bytes
Server: ymawky
```

The `418` status code comes from RFC 2324, published on April 1, 1998. That day, with a perfectly straight face, the IETF released an April Fools’ RFC titled “Hyper Text Coffee Pot Control Protocol,” which set out to define a way to control coffee makers over HTTP.

The document defined methods like `BREW` and `POUR` for networked coffee pots. It also specified that if you ask a teapot to brew coffee, it should return `418 I'm a teapot`—because a teapot can’t brew coffee.

![Sammo Hung singing “I’m a little teapot, short and stout”](img3.webp)

In practical terms, ymawky has almost no real-world use. But as its author put it: if I just had AI generate an HTTP server in assembly for me, what would be the point?

In a way, that’s the whole point of ymawky.

🔚