# 『紅楼夢』、王小波、そして Unicode の片隅にひそむ二つの漢字

これから紹介する二つの漢字は、めったにお目にかかれない（でも、口にする人はけっこういる）。

この二字は『紅楼夢』に出てくる。といっても、数ある版のうち、この二字が載っているものはほんのわずかだ。大半の版には影も形もなく、二字を含む一文がまるごと削られている版さえある。

この二字は別の字に化けて、王小波の『革命時代の愛』にも登場する。

世界のほとんどあらゆる言語の文字や記号を網羅する Unicode は、この二字を「CJK 統合漢字拡張 B」という領域に隠している。対応するフォントやソフトを使わないと、その正体は拝めず、四角い「豆腐」が見えるだけだ。

**その二字とは、U+23B20 と U+23B36 だ。**

> Unicode の文字は、よく `U+` に続けて4～6桁の16進数を書く形式で表す。たとえば、アルファベットの「A」は `U+0041` と表せる。

なぜ「豆腐」なのか。ブラウザーで U+23B20 や U+23B36 を検索してみると、こんなふうに豆腐みたいな四角が並ぶだけ、ということがよくあるからだ。（ここでは macOS 版の Chrome を使っている。）

![Chrome の検索結果で珍しい漢字二字が四角い枠で表示されている](img1.png)


もったいぶらないでよ。さっきから言ってるその二字って、いったい何なの？

では、『紅楼夢』の重要な版本の一つ、『脂硯斎重評石頭記』の第九回を開いてみよう。下の二ページ、とくに右ページの最終行と左ページの冒頭の行に注目してほしい。

![『脂硯斎重評石頭記』第九回の二ページの写真](img2.png)

二字は見つかっただろうか。まだなら、王小波の小説に出てくる王二の話を聞いてみよう。

> ……毡巴（ジャンバ）は勉強熱心なやつで、仕事中によく質問してきた。幾何の問題だったり、故事のいわれだったり。僕はわかるかぎり答えてやった。あるとき、「『毡巴を一本、中に突っ込む』ってどういう意味ですか」と聞かれて、さすがに参った。どこで読んだのか聞いても、教えてくれない。あとになって自分で思い当たった。『紅楼夢』で読んだに違いない！……それ以来、僕はあいつをジャンバだの、阿ジャンだの、チビジャンだのと呼ぶようになった。ある晩、短波ラジオでビートルズの曲を聴いて、次の日は仕事中ずっと、そのメロディーで歌っていた。ジャン、ジャン、ジャン、ジャン、ジャン、ジャン、ジャン……。

これでどの二字か、見当がついただろう。

はいはい、ニヤニヤするのはそのへんにして、どうしてこの二字が表示されないのか考えてみよう。まさか、下品すぎるから？

実はこの二字に限らない。「CJK 統合漢字拡張 B」（や、拡張 C、D、E など）に収録されている漢字の多くが「豆腐」になってしまう。

![珍しい漢字を表示できないときに現れる四角い枠](img3.png)

どの文字がちゃんと表示されて、どの文字が表示されないのか。それを理解するには、まず二つの用語を押さえておきたい。

コンピューターや組版の世界には、文字にまつわる二つの概念がある。**文字（character）とグリフ（glyph）**だ。ふだんは両者をあまり区別せず、目に見えるもの、とくに画面上に表示される文字や記号を、まとめて「文字」と呼ぶことが多い。

文字は、実はかなり抽象的な概念だ。書記記号や意味の単位を指し、たとえばアルファベットの「A」、漢字の「你」、記号の「@」は、いずれも文字だ。

文字は情報の符号化の基本単位でもある。ASCII や Unicode などの符号化規格では、各文字に固有の数値が割り当てられている。この値をコードポイント（符号位置）と呼ぶ。たとえば Unicode では、「A」に対応する値は 65（16進数で 0x41）だ。

一方、グリフは文字を目に見える形にしたものだ。一つの文字に対して、書き方や印刷上のデザインが異なる複数のグリフがありうる。たとえば「g」は、フォントによって少しずつ形が違う。

![フォントごとの小文字 g のグリフの比較](img4.png)


お気づきかもしれないが、ここでもう一つ鍵になるのがフォントだ。フォント（font）は、文字とグリフを結びつける橋のようなものだ。ならば、フォントを変えれば、あの二字も表示できるのでは？　そのとおり。たとえば Windows の SimSun-ExtB フォントなら表示できる。

では、その橋が頼りなく、フォントに対応するグリフがなかったら、何が起きるのだろう？

話は少しややこしい。条件を絞らないかぎり、一概には言えないのだ。何が表示されるかはフォントにもソフトにもよる。必要なグリフを収録した別のフォントを自動で探してくれるソフトもあれば、そうでないものもある。試しに Windows のワードパッドで `23B20` と入力し、`Alt + x` を押してみよう。フォントの変化にも注目。既定の「宋体」から「SimSun-ExtB」に自動で切り替わらなかっただろうか。

それに、グリフが見つからないときの代役は「豆腐」だけではない。たとえば、
![グリフがないときに表示されるさまざまな代替記号](img5.png)
といったものもある。**Last Resort フォント**（https://github.com/unicode-org/last-resort-font）をインストールしていれば、こんな記号が見られるかもしれない。

![Last Resort フォントでグリフがないときに表示される代替記号](img6.png)


王小波が触れた「毡巴を一本、中に突っ込む」は、『紅楼夢』の第二十八回に出てくる。面白いことに、戚序本など一部の版では、また別の二つの「豆腐」漢字が使われている。

![『紅楼夢』戚序本の第二十八回に登場する珍しい漢字二字](img7.png)
この二字の Unicode コードポイントも知りたい？


いまや電子機器はどこにでもあり、画面を通してありとあらゆるものを見られる。昔の人よりずっと見聞が広いような気がする。けれど昔の人は、紙をめくるだけであの二字を見られたのだ。


----


> 『編集部の物語』 戈玲

https://www.quora.com/What-symbol-is-the-square-box-shown-for-non-representable-Unicode-characters What-symbol-is-the-square-box-shown-for-non-representable-Unicode-characters

> Unicode のこの領域を紹介


https://unicode.org/faq/unsup_char.html

U+23B20 : https://codepoints.net/U%2B23B20?lang=en

![珍しい漢字 U+23B20 のグリフ](img8.png)

https://codepoints.net/U%2B23B36
![CJK 統合漢字拡張 B の漢字 U+23B36 のグリフ](img9.png)

U+23B2C 毛及
![U+23B2C のコードポイント情報ページに表示された「毛」と「及」からなる漢字](img10.png)

https://zi.tools/zi/%E2%BF%BA%E6%AF%9B%E5%85%AB 毛八 20262 

CJK_Unified_Ideographs_Extension_B https://en.wikipedia.org/wiki/CJK_Unified_Ideographs_Extension_B


『紅楼夢』の特定の版にしか登場せず、王小波の作品では別の字に置き換えて登場

P215 脂硯斎重評 



第28回 http://www.guoxue123.com/hongxue/0001/scjs/091.htm

https://www.fileformat.info/info/unicode/char/23b20/index.htm
https://www.fileformat.info/info/unicode/char/23B36/index.htm

https://blog.wenxuecity.com/myblog/5439/200507/4214.html 『紅楼夢』の下品な言葉をお上品に語る

https://en.wikipedia.org/wiki/Private_Use_Areas

## Unicode

--> PHP 5.2 の json_decode にバグはある？

https://learn.microsoft.com/en-us/globalization/encoding/unicode-standard

https://medium.com/free-code-camp/a-beginner-friendly-guide-to-unicode-d6d45a903515

https://pro.arcgis.com/en/pro-app/latest/help/data/geodatabases/overview/a-quick-tour-of-unicode.htm Unicode の概要 — ArcGIS Pro

https://learn.microsoft.com/en-us/globalization/encoding/unicode-standard Microsoft Unicode 標準

https://medium.com/free-code-camp/a-beginner-friendly-guide-to-unicode-d6d45a903515 初心者向け Unicode ガイド 😎

**『紅楼夢』には、なんと Unicode に未収録の漢字まである**

  

最初の二人は作家。無理やり関連づけるなら、王小波はプログラマーの大先輩。C++、自作の入力メソッド


三者のつながり  

第九回 塾での大騒動

王小波 毡巴

Unicode の結合文字は入力できる？

Windows の外字エディター、活字はそのつど彫る

「豆腐」で表示される文字

Unicode に手紙を書く

http://www.xn--fiqw8a84fj7obs4b.com/html/news/yanjiu/20237/news_1356.html