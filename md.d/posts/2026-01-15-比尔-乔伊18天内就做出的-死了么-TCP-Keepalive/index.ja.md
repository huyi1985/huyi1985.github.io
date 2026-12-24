# ビル・ジョイが18日で作った「おーい、生きてるか？」：TCP Keepalive

**ビル・ジョイ**（Bill Joy）とは何者か？

![ブラウン管モニターとキーボードのそばに座り、ほほ笑むビル・ジョイ](img1.webp)

**viエディタ**の作者にして、**BSD UNIX**の設計者の一人。さらに**Sun** Microsystemsの共同創業者でもあり、『Fortune』誌からは**インターネット時代のエジソン**（The Edison of the Internet）と称された人物だ。

多くのプログラマーが憧れる「ビル」は、ビル・ゲイツではなく、ビル・ジョイなのだ。

**1981年**9月、TCPの中核仕様を定めたRFC 793が公開された。全85ページにわたるこの文書には、TCPの接続確立、データ転送、フロー制御、輻輳回避などの仕組みが詳しく記されている。ところが、ある重要な機能にはまったく触れられていなかった。接続の生存を確認するTCP Keepaliveだ。要するに、「おーい、TCP接続、生きてるか？」と聞く仕組みである。

ところが、そのわずか2か月後の1981年11月、ビル・ジョイはBSD UnixのTCP実装でこの仕組みを独自に考案した。この「標準外」の発明は、「死んだ」接続がシステムリソースをいつまでも占有し続ける問題を解消し、やがて事実上の標準となった。8年後にはRFC 1122に盛り込まれ、TCP実装の正式な要件となった。

この記事では、ビル・ジョイがTCP Keepaliveを生み出した18日間（1981-11-25～1981-12-12）をたどる。40年以上にわたって影響を与え続けるこの設計が、ゼロからどう形になっていったのかを見ていこう。

## 新しいタイマーを2種類追加する

1981年11月25日。

ビル・ジョイはTCPの実装コードに、既存の5種類に加えて、新たに2種類のタイマーを追加した。

![TCPタイマーの総数を7に設定し、2種類のキープアライブタイマーを定義するCコード](img2.png)

```c
#define TCPT_NTIMERS 7

#define  TCPT_KEEP       3  /* keep alive */
#define  TCPT_KEEPTTL    4  /* keep alive too long */
```

定期的に生存確認を行うタイマー（`TCPT_KEEP`）と、全体のタイムアウトを管理するタイマー（`TCPT_KEEPTTL`）だ。前者は一定間隔でプローブパケットを送る。いわば「生きてるよ」と出欠を取るためのものだ。後者は、返事がなくてもまだ「生きている」とみなして待つ時間の上限を決める。その時間を過ぎたら、接続は強制的に切断。強制切断なので、TCP接続の「緊急連絡先」にもお知らせはしない。

この時点では、ビル・ジョイは2種類のタイマーに番号を割り当てただけで、実装コードにはまだ手をつけていなかった。主にTCPのほかのモジュールのリファクタリングに力を入れていたのかもしれない。

## 前日の設計をひっくり返し、仕切り直す

およそ24時間後の1981年11月26日。`mount`コマンドの機能拡張を終えたビル・ジョイは、TCP Keepaliveの作業に取りかかるやいなや、前日の設計をひっくり返した。`t_timer`配列から`TCPT_KEEPTTL`タイマーを外し、代わりにアイドル時間カウンター`t_idle`を追加したのだ。

![4種類のタイマーと、星印で示されたアイドル時間カウンターt_idleを定義するCコード](img3.png)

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

どんなパケットでも受信すれば（家族から「無事だよ」と連絡が来たようなものだ）、`t_idle`は`0`にリセットされ、またゼロから時間を数え直す。そして`TCPTV_MAXIDLE`（240秒）というしきい値を超えると、接続が切断される。

11月26日の時点では、ビル・ジョイはまだ設計中だったようだ。タイマー満了時の処理は骨組みを用意しただけで、中身はまだなく、そのまま`return`していた。

![TCPのタイマー処理コード。timertypeの誤りをテントウムシで示し、キープアライブの分岐ではそのまま処理を抜ける](img4.png)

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

おまけに、このコードはコンパイルすら通らない。`switch`のところで、引数の`timer`を`timertype`と書き間違えているからだ。

## 「with crud (first working version)」

15日後の1981年12月12日、ビル・ジョイはコミットログにこう書いた。*with crud (first working version)*。初のTCP Keepalive、つまりTCP接続に「おーい、生きてるか？」と尋ねる仕組みの誕生だ！ crudには「汚れ」や「ガラクタ」といった意味がある。ここでは「とりあえず動くけど、コードはきれいじゃないし、バグも残ってるかも」くらいの意味だろう。

あのビル・ジョイが、**CRUD**（作成・読み取り・更新・削除）みたいな泥仕事をやるって？

コードの細部まで気になる読者はそう多くないだろうから、ここでは深入りしない。興味のある方は、記事末尾のコメント付きコードをご覧いただきたい。

----

ビル・ジョイとは何者か？

* TCP接続に「おーい、生きてるか？」と尋ねる仕組みを、設計（11-25）から実装完了（12-12）まで、わずか18日で作り上げた
* その18日間で60回以上もコードをコミットした
* RFC 793になかった機能を実装し、その後40年以上にわたって、TCPが**信頼できる**接続であり続けるための土台を築いた

![中国語のコメントが付いたTCPキープアライブタイマーのCコード](img5.png)

🔚

----

コメント付きコード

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