# DNSサーバーが「なぜなに百科」になったら

**DNSサーバー**は、インターネットの「**114番の電話番号案内**」のようなものだ。

おかげで私たちは、見分けもつきにくい数字の羅列、つまりIPアドレスをいちいち覚えなくていい。ドメイン名さえ覚えておけば、ネットサーフィンができる。言い換えれば、DNSの役割は、人間が覚えやすい名前を、機械が理解して使えるアドレスに対応づけることだ。

ブラウザーに *example.com* と入力すると、ブラウザーはあなたに代わって、自動でDNSサーバーに問い合わせる。

「このドメイン名のIPアドレスって、何だっけ？」

するとDNSサーバーは、*example.com* に対応するIPアドレスは *104.18.27.120* だと返してくれる。

![オレンジ色のDNSの模式図。ノートPCとWebサーバーが破線の矢印で結ばれている](img1.webp)

こうして見ると、DNSは要するに「アドレスを調べる」仕組みで、「このドメイン名のIPアドレスは？」といった決まった質問にしか答えられない（ように見える）。

ところがインターネットの世界には、いつだって**既存の枠を飛び越えようとする**人がいる。そんな面白い実験の数々が、DNSに何ができるのかを見直すきっかけになっている。

`llm.pieter.com` というDNSサーバーは、**ドメイン名に対応するIPアドレスを返すだけにとどまらず**、「百科事典」のように、質問そのものに答えてくれる。

たとえば「人生の意味」（`what-is-the-meaning-of-life`）を知りたければ、こう聞いてみよう。

```bash
$ dig TXT +short what-is-the-meaning-of-life. @llm.pieter.com
```

このコマンドは、DNSクライアントの `dig` を使い、DNSサーバー `llm.pieter.com` に `what-is-the-meaning-of-life.` を問い合わせ、結果を簡潔な形式（`+short`）で表示するものだ。

Windowsユーザーなら、代わりに `nslookup` や PowerShell を使える。

```bat
C:> nslookup -type=TXT "what-is-the-meaning-of-life." llm.pieter.com

PS C:> Resolve-DnsName -Name "what-is-the-meaning-of-life." -Type TXT -Server llm.pieter.com
```

Web版のツールでも、そのまま試せる。

> 🔗 https://digwebinterface.com/?hostnames=what-is-the-meaning-of-life&type=TXT&short=on&useresolver=9.9.9.10&ns=self&nameservers=llm.pieter.com

さて、DNSサーバー `llm.pieter.com` によると、人生の意味とは――

> "The meaning of life is a deeply personal and philosophical question. It can vary for each individual and may involve finding purpose, happiness, or connection with others."

（人生の意味とは、きわめて個人的で哲学的な問いです。その答えは人によって異なり、生きる目的や幸せを見つけること、あるいは他者とのつながりを築くことにあるのかもしれません。）

数学の質問だってできる。たとえば、こんな具合だ。

```bash
$ dig TXT +short what-is-e @llm.pieter.com
```

答えは「数学定数 e はおよそ **2.71828** です。これは重要な……」。

ほかにもいろいろ聞ける。エリア51はどこにある？ 宇宙の果てはどこ？ ブロックチェーンはどう動く？ ……

ついでに `what-is-llm.pieter.com` と聞いてみよう。なかなか面白い答えが返ってくる。

## 裏側の仕組み

この実験の仕組みは、実はそれほど複雑ではない。要は、**DNSに備わっている機能と大規模言語モデル（LLM）を組み合わせた、新しい使い方**なのだ。

DNSプロトコルは、もともと **TXTレコード**という種類のレコードに対応している（先ほどのコマンドでわざわざ `TXT` を指定したのはこのためだ）。**TXTレコード**には**任意のテキスト**を格納できる。つまり、DNSはIPアドレス（おなじみのAレコード）だけでなく、テキストそのものも返せるわけだ。

全体の流れをまとめると、こうなる。

1️⃣ ユーザーがDNSクエリを送る
2️⃣ DNSサーバーがリクエストから問い合わせ内容を取り出す。本来ならドメイン名が入るところに、今回は「なぜなに百科」への質問が入っている  
3️⃣ 質問をプロンプトに組み込み、LLMへの入力を作る  
4️⃣ LLMを呼び出して短い回答を生成する  
5️⃣ 生成した回答をDNSレスポンスに入れ、クライアントに返す

Wiresharkでパケットをキャプチャーすると、その様子がわかる。

![WiresharkでDNSのクエリ名に含まれる質問がハイライトされている](img2.webp)

UDPパケットに格納されたDNSメッセージを見ると、本来はドメイン名が入る `Name` フィールドに質問が入っている。

![WiresharkにDNSのTXTクエリが表示され、テキストの回答がハイライトされている](img3.webp)

一方、ふつうならIPアドレスが入る応答の `Answers` フィールドには、テキストが入っている。

つまり、ここではDNSをとても軽量な「通信経路」として使っているだけだ（LLM over DNS）。やっていることは、WebページでLLMに質問するのと本質的には何も変わらない。

-----

「114番でアドレスを調べる」から「なぜなに百科が質問に答える」へ。使い慣れた技術も、実はまだまだ使い倒し（悪用し）きれていない、というわけだ。

🔚

-----

ターミネーターの命の価値

https://digwebinterface.com/?hostnames=what-is-51area&type=TXT&showcommand=on&colorize=on&stats=on&useresolver=9.9.9.10&ns=self&nameservers=llm.pieter.com

https://pieter.com/~pieter/