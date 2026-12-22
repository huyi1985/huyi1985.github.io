# When a DNS Server Became an Encyclopedia of “A Hundred Thousand Whys”

A **DNS server** is like the internet’s version of **114, China’s directory assistance hotline**.

Thanks to DNS, we don’t have to remember strings of inscrutable numerical IP addresses. Just remember the domain name and you’re ready to surf the web. In other words, DNS maps names people can remember to addresses machines can understand and use.

When you type *example.com* into your browser, it automatically sends a query to a DNS server on your behalf:

“What was the IP address for this domain again?”

The DNS server then returns the answer: the IP address for *example.com* is *104.18.27.120*.

![Orange DNS diagram with dashed arrows linking a laptop and server via domain.com and IP address](img1.webp)

Looked at this way, DNS is basically an address lookup system. It (seemingly) only answers one kind of question: “What’s the IP address for this domain?”

But on the internet, someone is always trying to **push past the usual limits**. A few fun experiments are redefining what DNS can do.

One DNS server, `llm.pieter.com`, **doesn’t just return IP addresses for domain names**. It can answer your questions directly, like an encyclopedia.

Say you want to know the meaning of life (`what-is-the-meaning-of-life`). Here’s how to ask:

```bash
$ dig TXT +short what-is-the-meaning-of-life. @llm.pieter.com
```

This command uses the `dig` DNS client to ask `llm.pieter.com` for the answer to `what-is-the-meaning-of-life.` and print it in a compact format (`+short`).

Windows users can use `nslookup` or PowerShell instead:

```bat
C:> nslookup -type=TXT "what-is-the-meaning-of-life." llm.pieter.com

PS C:> Resolve-DnsName -Name "what-is-the-meaning-of-life." -Type TXT -Server llm.pieter.com
```

You can also try it with a web-based tool:

> 🔗 https://digwebinterface.com/?hostnames=what-is-the-meaning-of-life&type=TXT&short=on&useresolver=9.9.9.10&ns=self&nameservers=llm.pieter.com

Here’s what the `llm.pieter.com` DNS server has to say about the meaning of life:

> "The meaning of life is a deeply personal and philosophical question. It can vary for each individual and may involve finding purpose, happiness, or connection with others."

(The meaning of life is a very personal question with a philosophical bent. The answer may be different for everyone: it might be about finding a purpose in life, being happy, or connecting with other people.)

You can ask it math questions, too:

```bash
$ dig TXT +short what-is-e @llm.pieter.com
```

The answer is “The mathematical constant e is approximately equal to **2.71828**. It is an important ...”.

You can ask it all sorts of other questions: Where is Area 51? Where’s the edge of the universe? How does blockchain work? …

Try asking `what-is-llm.pieter.com`, too. The answer is pretty interesting.

## How It Works

There’s nothing particularly complicated behind this experiment. It’s basically a clever mash-up of **what DNS already does and a large language model (LLM)**.

The DNS protocol already supports a special record type called a **TXT record** (which is why the commands above explicitly specify `TXT`). **TXT records** can store **arbitrary text**, which means DNS can return a chunk of text instead of just an IP address (the familiar A record).

Here’s the whole process:

1️⃣ The user sends a DNS query.
2️⃣ The DNS server extracts the query name from the request. It’s supposed to be a domain name, but this time it’s one of our hundred thousand questions.  
3️⃣ The server inserts the question into a prompt for the LLM.  
4️⃣ It calls the LLM to generate a short answer.  
5️⃣ It puts the answer in the DNS response and sends it back to the client.

If you capture the packets with Wireshark, here’s what you’ll see:

![Wireshark capture highlighting the DNS TXT query name what-is-llm.pieter.com](img2.webp)

In the DNS packet (wrapped in a UDP packet), the `Name` field, which would normally contain a domain name, now contains a question.

![Wireshark shows a DNS TXT query for what-is-llm.pieter.com and its highlighted text response](img3.webp)

And the `Answers` field, where you might expect an IP address, now contains a string of text.

So DNS is just being used as a very lightweight transport here: LLM over DNS. At heart, it’s no different from asking an LLM a question on a web page.

-----

Going from “call 114 to look up an address” to “get answers to a hundred thousand whys” shows that many of the technologies we take for granted still have plenty of room for use (and abuse).

🔚

-----

The Value of a Terminator’s Life

https://digwebinterface.com/?hostnames=what-is-51area&type=TXT&showcommand=on&colorize=on&stats=on&useresolver=9.9.9.10&ns=self&nameservers=llm.pieter.com

https://pieter.com/~pieter/