# たった2つのif-return文が生んだコンピューター文化のシンボル：dev/null

Unixの世界には、「ブラックホール」のような特殊ファイル（デバイス）がある。`/dev/null`だ。ひっきりなしにエラーを吐くプログラムを「黙らせたい」なら、エラー出力をこのファイルにリダイレクトするだけでいい：`command 2>/dev/null`。

数十年の時を経て、`/dev/null`はコンピューター文化のシンボルになった。そこには冗談や比喩、皮肉、そしてちょっぴり自虐が混じっている。

「**Send complaints to /dev/null**（苦情は /dev/null へ）」と言われたら、その真意は「文句を言っても無駄。知ったことじゃない」だ。「**My mail got archived in /dev/null**（メールは /dev/null にアーカイブされた）」なら、「メールは全部消された」という意味。「**Redirect to /dev/null**（/dev/null にリダイレクトしろ）」はもっと直接的で、「目の前から消えてくれ、邪魔するな」といったところだ。

2002年、AppleはPowerBook G4の広告に「**Sends other UNIX boxes to /dev/null**（ほかのUNIXマシンは /dev/null 行き）」というコピーを使った。何でも飲み込む`/dev/null`のイメージを借りて、このノートPCの性能がほかのUnixシステムを圧倒することをほのめかしたのだ。iPhone Dev Teamもかつて「**Send donations to /dev/null**（寄付は /dev/null へ）」と冗談めかして、「寄付は一切受け付けません」と伝えていた。

![AppleのPowerBook G4の広告](img1.webp)

ギーク文化の旺盛な生命力に乗って、`/dev/null`はさらに広い世界へと進出した。ついには擬人化され、オフィスの誰もが知る架空の同僚、**Dave Null**や**Devin Null**に。苦情も迷惑メッセージも、引き受けるのはいつだって彼らだ。LinkedInをのぞけば、**Dave Null**という名前の優秀な求職者が何人も見つかるほどだ。

![LinkedInのDave Nullたち](img2.webp)

同名のテーブルトークRPGをもとにした2000年のロールプレイングゲーム _Vampire: The Masquerade – Redemption_ には、**Dev/Null**という吸血鬼ハッカーが登場する。

![ゲームに登場する吸血鬼ハッカー、Dev/Null](img3.webp)

電子音楽アーティストのPete Cassinに至っては、**Dev/Null**をそのままアーティスト名にして、ギークらしさを自身のスタイルに取り込んでいる。

![電子音楽アーティストのDev/Null](img4.webp)

ところが、1970年代のUnix V7のソースコードをひもとくと、驚くことに、これほど影響力のある文化的シンボルを支えているのは、たった2つのそっけない`if-return`文だ。

![/dev/nullを実装するソースコードは、たった2つのif-return文](img5.png)
```c
// usr/sys/dev/mem.c
/*
 * Memory special file
 * minor device 0 is physical memory
 * minor device 1 is kernel memory
 * minor device 2 is EOF/RATHOLE
 */

...
 
mmread(dev)
{
    ...
    if(minor(dev) == 2)
        return;
    ...
}

mmwrite(dev)
{
    ...
    if(minor(dev) == 2) {
        u.u_count = 0;
        return;
    }
    ...
}
```

`if(minor(dev) == 2) return;` ——**そのまま戻って**、ファイルを最後まで読み終えたことにする。

`if(minor(dev) == 2) { u.u_count = 0; return; }` ——カウンターをゼロにして**そのまま戻り**、書き込んだことにする。

わずか100文字にも満たないコードが、マイナーデバイス番号2の「ブラックホール」デバイス、`/dev/null`ならではの振る舞いを定義し、Unixの世界でおなじみの使い方を生み出した。面白いことに、ソースファイルの冒頭のコメントでは、`/dev/null`を親しみを込めて **「RATHOLE」**、つまり「ネズミの穴」と呼んでいる。

`/dev/null`の存在意義は、**何もしない**ことに尽きる。入り組んだ複雑なシステムでは、ときに「何もしない」ことこそが、いちばん強力な機能なのだ。

🔚