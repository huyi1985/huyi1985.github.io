%% Unixのtouchコマンドはなぜtouchという名前なのか。new/create/updateとはどう関係しているのか

touchコマンドは、ファイルのアクセス時刻（atime）と更新時刻（mtime）を更新したり、新しいファイルを作成したりするためのものだ。英語が母語ではないので、なぜtouchがupdateやcreateに結びつくのか、ずっと不思議に思っている（システムコールの表記に倣うなら、つづりを間違えたcreatと書くべきだけど）。

touchという動作から連想するのは、システィーナ礼拝堂にあるミケランジェロの名画『アダムの創造』だ。神が右手の指を伸ばし、アダムもそれに応えて指を伸ばす。二人の指先は、触れそうで触れない。この瞬間には、たしかに「創造」の意味がありそうだ。

ここ数日、『Seven Languages in Seven Weeks』を読んでいて、Scalaのミュータブルとイミュータブルの違いを説明するコードを見つけた。文脈からすると、touchはchangeやupdateとも少し関係がありそうだ。ただ、今の自分の英語力では、その微妙なニュアンスまではつかめない。 %%

**Unixの `touch` コマンドは、なぜ _touch_ という名前なのか。new/createやupdateとはどう関係しているのか？**

Unixの `touch` コマンドは、ファイルのアクセス時刻（`atime`）と更新時刻（`mtime`）を**更新**したり、新しいファイルを**作成**したりするためのものだ（システムコールの名前では、つづりを間違えて `creat` になっている）。英語が母語ではないので、なぜこういう操作を _touch_ と呼ぶのか、ずっと不思議に思っている。

この言葉を聞くと思い浮かぶのが、ミケランジェロの _『アダムの創造』_ だ。神とアダムが互いに手を伸ばし、二人の指先が今にも ***触れそう（touch）*** になる。あの瞬間の _touch_ には、どこか**創造**のニュアンスがあるように思える。

最近 _Seven Languages in Seven Weeks_ を読んでいて、Scalaでミュータブルなデータとイミュータブルなデータの違いを説明する例に出会った。その文脈では、**_touch_** にもちょっとした変更や**更新**の意味合いがあるように思えた。

でも、まだそのニュアンスをつかみきれていない。英語のネイティブスピーカーやUnixを長く使っている人は、この名前をどう受け取るのか、ぜひ聞いてみたい。

```scala
scala> var mutable = "I am mutable"
mutable: java.lang.String = I am mutable

scala> mutable = "Touch me, change me..."
mutable: java.lang.String = Touch me, change me...

scala> val immutable = "I am not mutable"
immutable: java.lang.String = I am not mutable

scala> immutable = "Can't touch this"
<console>:5: error: reassignment to val
```