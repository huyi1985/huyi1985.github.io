# Bill Joy’s 18-Day “Are You Dead Yet?”: TCP Keepalive

Who exactly is **Bill Joy**?

![Bill Joy smiles beside a CRT monitor and keyboard, with daisies on the desk](img1.webp)

He wrote the **vi editor**, helped design **BSD UNIX**, and co-founded **Sun** Microsystems. *Fortune* magazine dubbed him **“The Edison of the Internet.”**

For many programmers, the Bill they look up to isn’t Bill Gates. It’s Bill Joy.

In September **1981**, RFC 793 was published, defining the core TCP specification. The 85-page document went into detail on how TCP establishes connections, transfers data, controls flow, and avoids congestion. But it didn’t say a word about one key feature: TCP Keepalive, a way of checking whether a connection is still alive. Hey, TCP connection, are you dead yet?

Just two months later, in November 1981, Bill Joy came up with the mechanism independently in BSD Unix’s TCP implementation. This off-spec innovation solved the problem of “dead” connections tying up system resources forever. It eventually became a de facto standard, and eight years later it made its way into RFC 1122 as a formal requirement for TCP implementations.

Let’s follow Bill Joy’s 18-day journey (1981-11-25–1981-12-12) as he builds TCP Keepalive from scratch, step by step, and creates a design that’s still with us more than 40 years later.

## Two New Timers

November 25, 1981.

Bill Joy added two new timers to the five already in the TCP implementation:

![C macros set TCP’s timer count to 7 and define TCPT_KEEP and TCPT_KEEPTTL](img2.png)

```c
#define TCPT_NTIMERS 7

#define  TCPT_KEEP       3  /* keep alive */
#define  TCPT_KEEPTTL    4  /* keep alive too long */
```

One was a periodic heartbeat timer (`TCPT_KEEP`); the other was an overall timeout timer (`TCPT_KEEPTTL`). The first would send a probe at regular intervals, like asking the other end to check in. The second set a limit on how long the connection could go without a check-in and still be considered “alive.” Once that time was up, the connection would be forcibly closed. And since it was a forced closure, nobody would be calling the TCP connection’s “emergency contact.”

At this point, Joy had only assigned numbers to the two timers. He hadn’t started implementing them yet, perhaps because he was busy refactoring other parts of TCP.

## Scrap Yesterday’s Design and Keep Going

About 24 hours later, on November 26, 1981, Joy had just finished extending the `mount` command when he got back to TCP Keepalive. The first thing he did was scrap yesterday’s design. He took the `TCPT_KEEPTTL` timer out of the `t_timer` array and added an idle-time counter, `t_idle`.

![C code showing a four-slot timer array and a starred t_idle counter](img3.png)

```c
#define TCPT_NTIMERS 4

...

struct tcpcb {
    /* ... 其他字段 ... */

    short t_timer[TCPT_NTIMERS];  /* 定时器数组 */
    short t_idle;                 /* ⭐ 空闲时间计数器 */

    /* ... 其他字段 ... */
};
```

Whenever a packet came in (think of it as a family member checking in), `t_idle` would reset to `0` and start counting again. Once it crossed the `TCPTV_MAXIDLE` threshold (240 seconds), the connection would be closed.

On November 26, Joy was apparently still working out the design. He’d put the timer-handling scaffolding in place, but hadn’t implemented the logic yet. The keepalive case simply hit `return`:

![TCP timer code flags timertype with a bug icon; TCPT_KEEP immediately returns](img4.png)

```c
/*
 * TCP timer went off processing.
 */
tcp_timers(tp, timer)
	register struct tcpcb *tp;
	int timer;
{

	...
	
	switch (timertype) {
			^~~~~~~~~ 🐞
	...
	
	case TCPT_KEEP:
		return;
	}
}
```

The code wouldn’t even compile: in the `switch`, he’d typed `timertype` instead of the parameter name, `timer`.

## “with crud (first working version)”

Fifteen days later, on December 12, 1981, Bill Joy wrote in his commit log: *with crud (first working version)*. And there it was: the first TCP Keepalive, TCP’s very own “Are you dead yet?” Here, “crud” probably meant the first implementation was a little ugly and might still have a few bugs.

So Bill Joy *could* do the dirty work of **CRUD**—create, read, update, and delete?

I doubt many readers want to go through the code line by line, so I’ll leave it there. If you’re curious, there’s an annotated snippet at the end.

----

So, who exactly is Bill Joy?

* He went from designing TCP’s “Are you dead yet?” (11-25) to a complete implementation (12-12) in just 18 days
* He made more than 60 commits in those 18 days
* He implemented a feature that wasn’t in RFC 793, helping lay the groundwork for what we’ve come to expect from TCP over the past 40-plus years: a **reliable** connection

![TCP keepalive timer code in C with Chinese comments](img5.png)

🔚

----

Annotated version

```c
/*
 * TCP 定时器处理函数
 * 当任何一个 TCP 定时器到期时被调用，根据 timer 参数分发到对应处理逻辑
 */
tcp_timers(tp, timer)
    /* TCP 控制块指针，包含连接的所有状态 */
    register struct tcpcb *tp;    
    
    /* 定时器类型：0=REXMT, 1=PERSIST, 2=KEEP, 3=2MSL */
    int timer;                    
{

	...

    /* 根据定时器类型分发处理 */
    switch (timer) {

    /*
     * Keepalive 定时器超时
     * 用于检测对端是否存活（崩溃或网络断开）
     */
    case TCPT_KEEP:
        /* 检查连接状态：未建立或空闲超时（4分钟）则丢弃连接 */
        if (tp->t_state < TCPS_ESTABLISHED ||
            tp->t_idle >= TCPTV_MAXIDLE) {
printf("drop because of keep alive\n");
            /* 丢弃连接：发送 RST，通知上层 ETIMEDOUT，释放资源 */
            tcp_drop(tp, ETIMEDOUT);
            return;
        }
printf("send keep alive\n");
        /* 发送探测报文：SEQ=snd_una-1（窗口外旧序号），ACK=rcv_nxt */
        /* 窗口外序号触发对端标准 ACK 响应，不影响数据流 */
        tcp_respond(tp->t_template, 
          tp->rcv_nxt, tp->snd_una-1, 0);

        /* 重新设置定时器：TCPTV_KEEP（=60 秒）后再次检查 */
        tp->t_timer[TCPT_KEEP] = TCPTV_KEEP;
        return;
    }
}

tcp_slowtimo()
{
    /* 遍历所有 TCP 连接 */
    for (tp = ...; tp != NULL; tp = ...) {

        /* 增加空闲时间计数器 */
        tp->t_idle++;

        /* 处理所有定时器 */
        for (i = 0; i < TCPT_NTIMERS; i++) {
            if (tp->t_timer[i] && --tp->t_timer[i] == 0) {
                tcp_timers(tp, i);  /* 定时器到期，调用处理函数 */
            }
        }
    }
}
```


```c
# Author: Bill Joy <root@ucbvax.Berkeley.EDU>
# Date:   Sat Dec 12 20:59:45 1981 -0800

/*
 * TCP timer processing.
 */
tcp_timers(tp, timer)
	register struct tcpcb *tp;
	int timer;
{

	...

	switch (timer) {

	...
	
	/*
	 * Keep-alive timer went off; send something
	 * or drop connection if idle for too long.
	 */
	case TCPT_KEEP:
		if (tp->t_state < TCPS_ESTABLISHED ||
		    tp->t_idle >= TCPTV_MAXIDLE) {
printf("drop because of keep alive\n");
			tcp_drop(tp, ETIMEDOUT);
			return;
		}
printf("send keep alive\n");
		tcp_respond(tp->t_template, tp->rcv_nxt, tp->snd_una-1, 0);
		tp->t_timer[TCPT_KEEP] = TCPTV_KEEP;
		return;
	}
}
```