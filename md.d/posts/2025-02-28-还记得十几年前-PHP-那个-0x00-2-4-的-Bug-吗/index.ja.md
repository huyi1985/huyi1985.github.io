# 十数年前の PHP の「0x00+2=4」バグ、覚えてる？

十数年前、まだ「PHP は最高の言語だ」と言えば議論が巻き起こり、上海で PHPCon が開かれていた頃、16進数の足し算で `0x00+2=4` になるというバグを見かけたのを覚えている（https://bugs.php.net/bug.php?id=61095）。

![PHP の16進数の加算バグを報じる Linuxeden の記事。日付が赤枠で囲まれている](img1.png)

当時は CRUD が技術のすべてみたいなもので、PHP の MVC フレームワークを自作できれば（C 言語で PHP 拡張を書けるわけでもないのに）、PHP エンジニアの頂点に立ったも同然だった。Redis の作者 antirez が「What we lost (now that web programming is mainstream)」（Web プログラミングが主流になった今、私たちが失ったもの）というブログ記事でぼやいているとおりだ。

> It was mostly a boring task about constructing web interfaces with a DB as back end, and the actual data processing (that's the computer science part of algorithms and great code) was minimal. ... The most interesting thing remains to write a framework :) (this is why there are so many frameworks around, people like to write them more than actual applications)……
>
> —— http://oldblog.antirez.com/post/what-we-lost.html 2008-04-20
>
> （Web 開発の）仕事の大半は、データベースをバックエンドにした Web インターフェースを作るという退屈なものだった。実際にデータを処理する仕事（アルゴリズムや優れたコードがものをいう、コンピューターサイエンスらしい部分）はほんのわずかだった。……結局、一番面白いのはフレームワークを書くことだ :)（フレームワークがこんなにたくさんあるのもそのせいだ。みんな、実際のアプリケーションよりフレームワークを書くほうが好きなのだ）……

当時はそんな偏った見方をしていたので、このバグの原因を掘り下げようという気にはならなかった。今になって改めて
その理由を調べてみたら、これが意外と面白かった。

## TL;DR：要するに

原因はこうだ。式 `0x00+y` で `+` の前後にスペースがないと、まず式全体が16進数の `y` と誤認識される。その後、`+` に続く `y` が今度は正しく10進数として認識されるので、最終結果は `y（16進数） + y（10進数）` になる。こうして `0x00+2 -> 2（16進数）+ 2（10進数）= 4` という誤りが起きる。ほかの例は下図のとおり。

![PHP サンドボックスで、バージョンごとに16進数の加算結果を比較](img2.png)

## 詳しく調べてみる

まず、このバグがどのバージョンに影響していたのかを確認しよう。https://onlinephp.io/ で、次の

* 5.1.6
* 5.2.17
* 5.3.0
* 5.3.10
* 5.3.11

5つのバージョンを選び、それぞれで `echo 0x00+2, PHP_EOL;` を実行する。

![PHP サンドボックスでは、バージョンによって 0x00+2 の出力が 2 または 4 になる](img3.png)

影響を受けたのは 5.3.0～5.3.10。2009-06-30 から 2012-04-25 まで3年近く残り続け、5.3.11 でようやく修正された。一方、それより古い 5.1.x と 5.2.x にはこのバグがない。では、5.3.0 のリリース時に何が変わったのだろう？

> PHP 5.3.0 の tar アーカイブを入手できなかったので、以下では代わりに 5.3.4 を調べる。

最初に思いついたのは、字句解析で16進数を認識するルールが変わったのではないか、ということだ。そこで 5.2.17 と 5.3.4 の字句解析器の該当コードを見比べてみると、

![PHP の2つのバージョンで、同じ16進数の解析コードを並べて比較](img4.png)

行番号が違うだけで、コードはなんと一字一句同じだった！

ただし 5.3.4 では、`HNUM` の定義箇所に次の2行が増えている。

```c
/*!re2c
re2c:yyfill:check = 0;
```

つまり、5.3.4 では字句解析器の生成に re2c を使っている。一方、このコードがある `zend_language_scanner.l` の拡張子 `.l` からすると、それ以前の PHP は lex か flex を使っていたはずだ。

5.3.0 の ChangeLog を見ると、案の定、このバージョンから PHP は flex を re2c に置き換えていた。

> Replaced all flex based scanners with re2c based scanners. (Marcus, Nuno, Scott)
> —— https://www.php.net/ChangeLog-5.php#5.3.0

どうやらこのあたりが怪しい。まずは gdb で16進数を解析するコードを追ってみよう。

5.2.17 では、16進数を表す文字列 `hex` とその長さ `len` の初期値はそれぞれ `"00"` と `2` だ。これは正しい。`"0x00"` から先頭の `"0x"` を取り除けば、確かに長さ `2` の文字列 `"00"` が残る。

![GDB が先頭のゼロを取り除くループで停止。赤枠内の hex は 00、len は 2](img5.png)

続いて、`while` ループで先頭の 0 をすべて取り除くと、`hex` は空文字列になり、`len` も 0 になる。これを `strtol()` で整数に変換すれば、当然ながら結果は 0 だ。ここまでは何もおかしくない。

ところが 5.3.4 では、同じコードなのに結果が違う。

![GDB の赤枠内では hex に行末までのコードが含まれ、len は 2](img6.png)

注目してほしいのは、re2c に切り替わってから、`hex` の初期値が `"00"` だけではなく、後ろの `+2, PHP_EOL;\n` まで含む行末までの文字列になっていることだ。`len` の初期値は相変わらず `2` で、こちらは正しい。問題は `hex` の初期値にある。`while` ループで先頭の 0 をすべて取り除いても、`hex` は空文字列にならず、`"+2, PHP_EOL;\n"` が残る。

`"+2, PHP_EOL;\n"`` `は数字だけの文字列ではないが、`strtol()` は先頭の符号も解釈し、数字として読めるところまでを整数に変換する。つまり、`strtol("+2, PHP_EOL;\n") = 2` だ。これが、`0x00 + 2 = 4` と、正しい答えより 2 大きくなる理由だ。

原因がわかれば、修正は簡単だ。5.3.11 では、`strtol()` を呼び出す前に `if (len == 0)` という判定が追加された。

![PHP 5.3.11 のスキャナーのソースコード。長さが 0 かどうかの判定が強調されている](img7.png)

ただ、まだ一つ疑問が残る。同じ `char *hex = yytext + 2;` という代入文なのに、なぜ `hex` の初期値が変わるのか？ 実は、ここでの `yytext` はマクロで、実際に参照しているのは構造体 `struct _zend_php_scanner_globals` の `yy_text` フィールドの値だ。

re2c を使う 5.3.x では、`yy_text` フィールドの値は `YYCURSOR`（入力文字列のうち、ルールにマッチしたトークンの先頭文字を指すポインタ）だ。一方、flex を使っていた以前のバージョンでは、`yy_text` フィールドの値は flex が管理しており、トークンを構成する文字をすべて含み、ヌル文字 `\0` で終わる文字列になっている。

要するに、このバグは flex から re2c への置き換えで生じた。根本にあったのは、マッチしたトークンの返し方の違いだ。先頭文字へのポインタを返すのか、それともトークンだけを切り出した文字列を返すのか。構造体 `struct _zend_php_scanner_globals` とマクロで抽象化すれば、両者の違いを吸収できそうに見える。だが実際にはそうはいかず、開発者は `yyleng` も使って例外的なケースを判定する必要があった。

---

0x00+2=4 のバグが修正されてから（2012-02-24）、ほどなく PHP 5.4.0 がリリースされようとしていた。5.4.0 では2進数リテラル（たとえば `0b001010`）への対応が追加されたのだが、おかげでこのバグは姿を変えて再登場した（https://bugs.php.net/bug.php?id=61225）。今度は 0b0+1=2 だ。


![レトロなパソコンのアイコンが入った QR コード。WeChat の検索で「计算机奇闻逸事」](img8.bmp)

---

## 参考資料

https://bugs.php.net/bug.php?id=61225

http://www.linuxeden.com/html/news/20120223/120628.html Bug #61095 - PHP で初歩的な足し算のバグが発覚！

## zend_language_scanner

### 5.2.17

```c
./Zend/zend_language_scanner.c:16:#define yytext zendtext
./Zend/zend_language_scanner.c:311:#define yytext SCNG(yy_text)

```

### 5.3.x

```
./Zend/zend_ini_scanner.l:311:	SCNG(yy_text) = YYCURSOR;
```


## lex vs re2c：入力中の16進数を解析する

lex

```l
%{
// 使用 flex 识别标准输入中的十六进制数
// $ sudo apt install flex
// $ flex lex_hex.l && gcc -ll -o lex_hex lex.yy.c
// $ echo "<?php echo 0x00+2, 0x00+0x02" | ./lex_hex

#include <stdio.h>      /* printf */
#include <stdlib.h>     /* strtol */
%}

%option noyywrap

HNUM	"0x"[0-9a-fA-F]+

%%
.      { /* ignore all other characters */ }

{HNUM} {
printf("Found hex: 0x%lx(%ld)\n", strtol(yytext, NULL, 16), strtol(yytext, NULL, 16));
}

%%

```

re2c

```

```