Does a client have to connect to a server? Can it connect to itself?

In this age when everyone and everything is connected, a little mom-and-pop restaurant might be one of the few places where you can still order without a **client**—because your food comes courtesy of a **server** of the human variety. Okay, that was a groaner.

A client and a server are like a couple, always talking back and forth. An HTTP request doesn’t always get the `200 OK` it was hoping for—just as “Will you marry me?” doesn’t always get a sweet “YES.” But when the relationship falls apart and things turn ugly, you can bet that “Screw you!” will get a “Screw you!” right back. It’s just like the two FIN packets in TCP’s four-way handshake for closing a connection: one “goodbye” from each side.

![360_F_623010338_7gwfgduLTJgZhnqkL1vXd3xg8OAdUrNL](img1.webp)

But does a client have to connect to a server? Could it connect to itself instead? Let’s set aside the traditional “client-server” model and try a little networking experiment.

The simplest way to see whether a client can connect to itself is to reach for a tool we already have, like `nc`, the so-called “Swiss Army knife of networking”:

![nc-1](img2.png)

Look! “succeeded!” The client really did connect to itself!

We just used `nc` to try connecting from source port `56789` to destination port `56789`. Here’s what each argument does:
* `-v`: Enables verbose output so we can see whether the connection succeeded
* `-w 1`: Sets a one-second timeout so the connection attempt doesn’t hang
* `-p 56789`: Sets the source port to `56789`. Normally, `nc` lets the system pick an ephemeral source port for the connection, but here we force it to use `56789`. That’s the key
* `127.0.0.1`: Uses the local machine as the destination IP address
* The final `56789`: Sets the destination port to `56789` as well