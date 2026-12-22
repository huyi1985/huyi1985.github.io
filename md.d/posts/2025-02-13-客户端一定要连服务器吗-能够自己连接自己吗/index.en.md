# Does a Client Have to Connect to a Server? Can It Connect to Itself?

As we know, in computer networking, **clients and servers always come in pairs**. If there’s a web server, there has to be a web browser; if there’s a mail server, there has to be a mail client to send and receive messages… Without a server, the client’s requests go unanswered. And without a client, even the most powerful server never gets a chance to show what it can do.

In this age when everyone and everything is connected, a little mom-and-pop restaurant might be one of the few places where you can still order without a **client app**. After all, they have a **server** who brings the food right to your table. Sorry, that was a terrible joke.

A client and a server are like a couple: there’s always a bit of back-and-forth. An HTTP request doesn’t always get the `200 OK` it was hoping for, just as “Will you marry me?” doesn’t always get a sweet “YES.” But when the relationship falls apart and all civility goes out the window, you can bet that one “Screw you!” will get another in return. It’s just like the two FIN packets in TCP’s four-way teardown: each side gets to say goodbye.

![360_F_623010338_7gwfgduLTJgZhnqkL1vXd3xg8OAdUrNL](img1.webp)

But does a client really have to connect to a server? Could it connect to itself instead? Let’s set the traditional client–server model aside and try a little networking experiment.

The easiest way to see whether a client can connect to itself is to use a command we already have on hand, such as `nc`, the Swiss Army knife of networking:

```bash
$ nc -h
OpenBSD netcat (Debian patchlevel 1.218-4ubuntu1)
usage: nc [-46CDdFhklNnrStUuvZz] [-I length] [-i interval] [-M ttl]
...

$ nc -v -w 1 -p 56789 127.0.0.1 56789
Connection to 127.0.0.1 56789 port [tcp/*] succeeded!
```

![nc-1](img2.png)

Look at that: “succeeded!” The client really did connect to itself!

> On Apple’s macOS, however, this command returns an error: `nc: connectx to 127.0.0.1 port 56789 (tcp) failed: Invalid argument`.

We just used `nc` to try connecting from source port `56789` to destination port `56789`. Here’s what each argument does:
* `-v`: Enables verbose output so we can see whether the connection succeeded.
* `-w 1`: Sets a one-second timeout so the connection attempt doesn’t hang for long.
* `-p 56789`: Sets the source port to `56789`. Normally, `nc` uses a randomly selected ephemeral source port when making a connection, but here we force it to use `56789`. This is the key.
* `127.0.0.1`: The destination IP address is the local machine.
* The final `56789`: The destination port is also `56789`.

Pay special attention to `-p 56789`. Without it, `nc` will **pick a random ephemeral port** as its source port instead of using `56789`, which matches the destination port. Without `-p`, the command will most likely fail because there’s no server listening on port `56789`.

```bash
$ nc -v -w 1  127.0.0.1 56789
nc: connect to 127.0.0.1 port 56789 (tcp) failed: Connection refused
```

![nc-2](img3.png)

In other words, **the client can connect to itself only if the source and destination ports are the same**. The most straightforward way to make them match is to set the source port with `-p` instead of letting `nc` pick one at random.

Since the source port is a randomly selected ephemeral port, in theory we could keep trying until it happens to match the destination port. Sooner or later, the client ought to get lucky and connect to itself.

```bash
$ while true; do nc -v -w 1 127.0.0.1 56789 && break; done
nc: connectx to 127.0.0.1 port 56789 (tcp) failed: Connection refused
nc: connectx to 127.0.0.1 port 56789 (tcp) failed: Connection refused
nc: connectx to 127.0.0.1 port 56789 (tcp) failed: Connection refused
...
```

![nc-3](img4.png)

But `nc` seems to take special care not to let the randomly selected source port match the destination port. In the Wireshark capture, the source port goes up by `1` with each attempt, but it skips right over `56789`.

![image-20250212161235458](img5.png)

Keeping the destination port out of the running makes sense: `nc` is often used to check whether a server is up. If the server is unreachable and the randomly selected source port happens to match the destination port, the check could report a successful connection and send you down the wrong path while troubleshooting.