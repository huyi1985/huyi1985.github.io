# Another PHP Bug: Write `httpS://` and Encryption Goes Out the Window

This time, the culprit is `file_get_contents()`, one of PHP’s most commonly used built-in functions.

It can read local files, but give it an HTTP URL and it’ll fetch a web page for you, too. So plenty of people take the easy route and use it instead of curl to call an API:

```php
$response = file_get_contents('https://api.example.com/');
```

Belgian developer Mattias Geniar recently posted about a nasty gotcha: write the scheme in all caps as `HTTPS://`, or **capitalize just the S** as in `httpS://`, and `file_get_contents()` won’t establish an encrypted SSL connection. **Instead, it sends the request in plain text.** Bearer tokens in request headers, data submitted via POST, and anything else in the request are exposed on the network.

![Belgian developer Mattias Geniar](img1.webp)

Here’s how `file_get_contents()` works: it looks at the scheme before `://` in its argument, then hands the job off to the appropriate handler (called a *wrapper* in PHP). `file://` reads a local file, `ftp://` uses FTP, and `http://` and `https://` share the same HTTP wrapper. PHP looks up wrappers without regard to case, so `HTTPS`, `https`, and even `httpS` all find the HTTP wrapper. So far, so good: RFC 3986 says URL schemes are case-insensitive, after all.

The trouble comes in the next step. Once the HTTP wrapper takes over, this bit of code in `ext/standard/http_fopen_wrapper.c` decides whether to use encryption:

```c
use_ssl = (ZSTR_LEN(resource->scheme) > 4)
          && ZSTR_VAL(resource->scheme)[4] == 's';

/* choose default ports */
if (use_ssl && resource->port == 0)
    resource->port = 443;
else if (resource->port == 0)
    resource->port = 80;
```

SSL encryption kicks in only if the scheme is more than four characters long and its fifth character (index `[4]`, counting from zero) is a lowercase `s`. Make it an uppercase `S` and the check fails. Even the default port falls back to good old unencrypted port 80…

![PHP editor showing three HTTPS capitalization variants with TLS and plaintext annotations](img2.webp)

When Polish developer Łukasz Jachowicz saw this bug—you had to laugh or you’d cry—he remarked that it had gone unnoticed for “20 years,” then added: “I'm tired, boss.”

🔚

**There are plenty more fun PHP stories in the collection if you feel like poking around!**