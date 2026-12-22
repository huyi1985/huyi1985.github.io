Today, let’s talk about the term **ephemeral**.

In computing, when we talk about things that don’t last, the first word that comes to mind is probably **temporary**. That’s presumably where the Windows `Temp` folder and the Linux `tmp` directory get their names.

But sometimes we use **ephemeral** to mean **temporary**, as in **ephemeral ports** in networking and **ephemeral storage** in cloud environments.

Ephemeral storage is easy enough to understand: it’s a temporary disk attached to a virtual machine, such as an AWS EC2 instance. When the instance is stopped or terminated, that temporary disk space goes with it.

When you create or terminate a virtual machine (an EC2 instance) in AWS, you’ll see warnings along the lines of “This data isn’t permanent” and “This data will be lost.”

Here’s the warning when you create a virtual machine.

![](img1.png)

And here’s the warning when you terminate one.

![](img1.png)

Compared with ephemeral storage, **ephemeral ports** might be a little less familiar. Let’s start with a short program to see them in action.

```go
func main() {

  for i := 0; i < 1<<31; i++ {

    conn, err := net.Dial("udp", "127.0.0.1:55555")

    if err != nil {

      fmt.Println("udp", err)

      break

    }

    fmt.Fprintf(conn, "Hi UDP Server, How are you doing?")

    p := make([]byte, 2048)

    _, err = bufio.NewReader(conn).Read(p)

    conn.Close()

    if err == nil {

      fmt.Println("OK!")

      break

    } else {

      fmt.Printf("Error %d: %v\n", i, err)

    }

  }

}
```

If there’s no local UDP server listening on port `55555`, will this program eventually print `OK!` and exit? Incidentally, if you do want a UDP server listening on port `55555`, this one command will do it: `nc -ul -p 55555`.

Here’s what the program outputs:

```
// 第1次执行

...

Error 26321: read udp 127.0.0.1:48373->127.0.0.1:55555: read: connection refused

OK!

// 第2次执行

...

Error 18214: read udp 127.0.0.1:48900->127.0.0.1:55555: read: connection refused

OK!

// 第3次执行

Error 48479: read udp 127.0.0.1:35313->127.0.0.1:55555: read: connection refused

OK!
```

The number of failures varies, but the program gets there in the end. Why does it say `OK!`, though? Let’s fire up tcpdump and see what happened.

```
tcpdump -i any icmp or udp



11:02:09.075192 IP localhost.49963 > localhost.55555: UDP, length 33

11:02:09.075197 IP localhost > localhost: ICMP localhost udp port 55555 unreachable, length 69



11:02:09.075505 IP localhost.50020 > localhost.55555: UDP, length 33

11:02:09.075511 IP localhost > localhost: ICMP localhost udp port 55555 unreachable, length 69



11:02:09.075809 IP localhost.44737 > localhost.55555: UDP, length 33

11:02:09.075815 IP localhost > localhost: ICMP localhost udp port 55555 unreachable, length 69



11:02:09.076009 IP localhost.55555 > localhost.55555: UDP, length 33
```

Look at the last line: the source and destination ports are both `55555`. It connected to itself! Before that, the packets sent from other source ports all failed. We know that from ICMP, which reports “localhost udp port 55555 unreachable.”

On every iteration of the `for` loop, the source port in the UDP packet is an **ephemeral port**. I’m not sure exactly how the operating system picks it, but the upshot is that there’s a chance it’ll pick the destination port.

It’s easy enough to keep the socket from talking to itself. You can, for example, bind it to a specific source address and port:

```
// conn, err := net.Dial("udp", "127.0.0.1:55555")

localAddr := &net.UDPAddr{IP: net.ParseIP("127.0.0.1"), Port: 30000}

remoteAddr := &net.UDPAddr{IP: net.ParseIP("127.0.0.1"), Port: 55555}

conn, err := net.DialUDP("udp", localAddr, remoteAddr)
```

That’s it for the technical stuff. Now, what does **being temporary** have to do with the old saying that **beauties are fated to die young**?

Compared with the rather clinical “ephemeral port” and “ephemeral storage,” the dictionary definitions of **ephemeral** have a little more feeling to them. Take Apple’s built-in Dictionary app, for example:

Chinese–English Dictionary

> ephemeral adjective
> 
> ① figurative (short-lived) brief (duǎnzàn de) _‹pleasures,__sunshine,__season›_
> 
> ② Botany, Zoology short-lived (duǎnshēng de) _‹insects,__animals,__plants›_

English–Japanese Dictionary

> e･phem･er･al | ɪfém(ə)r(ə)l, -fíːm- | adjective
> 
> used only for a short period (like a ticket);
> 
> 〈of insects, plants, etc.〉 lasting only one day, short-lived, fleeting (transitory).

So **ephemeral** can also describe a life that’s over in a flash: born in the morning, dead by nightfall.

The Japanese entry uses the word **はかない** (pronounced *hakanai*), which can also be written 【儚い】. Even if you’ve never studied Japanese, you might recognize 【儚い】 if you’re into anime or Japanese music. It turns up in the *Slam Dunk* theme song “Until the End of the World _（世界が终るまでは…）_,” for example:

> はかなき想い…
> 
> Faint longings…
> 
> このTragedy Night
> 
> On this tragic night

(はかなき is just another grammatical form of はかない; the meaning is the same.)

【儚い】 has quite a few meanings. They’re all related, but they cover a lot of ground:

- Fleeting

- Fragile, impermanent

- Illusory, faint, unreliable

- Pitiful, tragic


Depending on the context, it can carry even more emotional weight, taking on meanings like “futile” or “fruitless.”

It can describe a romance, too. The feelings between the two protagonists in Ichiyō Higuchi’s *Childhood Friends*, for instance, could be called **儚い恋**—a fleeting love.

So we go from something simply not lasting very long, to the feeling that it’s fleeting and fragile, to the sense that everything you did was in vain. Isn’t that “fragile” the very idea behind the old saying that beauties are fated to die young?