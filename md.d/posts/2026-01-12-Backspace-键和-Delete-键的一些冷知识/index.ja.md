https://en.wikipedia.org/wiki/Backspace
https://zh.wikipedia.org/wiki/%E9%80%80%E6%A0%BC%E9%8D%B5
https://ja.wikipedia.org/wiki/%E3%83%90%E3%83%83%E3%82%AF%E3%82%B9%E3%83%9A%E3%83%BC%E3%82%B9%E3%82%AD%E3%83%BC

https://ja.wikipedia.org/wiki/%E5%89%8A%E9%99%A4%E3%82%AD%E3%83%BC
https://zh.wikipedia.org/wiki/%E5%88%AA%E9%99%A4%E9%8D%B5
https://en.wikipedia.org/wiki/Delete_key

# Backspace キーと Delete キーの豆知識

### Backspace はもともと文字を消すためのキー _ではなかった_

初期の **タイプライター** では、Backspace キーを押してもキャリッジが1文字分戻るだけだった。同じ位置にもう一度打ったり、別の文字を重ね打ちしたりはできても、すでに打った文字が「消える」わけではない。  
カーソルの直前にある文字を削除する機能になったのは、コンピューターの時代に入ってからだ。

### ASCII の **Delete 文字（127 / DEL）** はもともとキーボードとは無関係

ASCII コード表の最後にある制御文字で、もともとは **紙テープ（穿孔テープ）の時代** に「この文字は無効なので読み飛ばしてよい」と示すために使われていた。

- 紙テープのどこで打ち間違えても、その文字の位置に開けられる穴をすべて開けて（全ビットを 1 にして）しまえば、読み飛ばしてもらえた。
    
- それで _rubout_（「消去」）と呼ばれた。[Wikipedia](https://en.wikipedia.org/wiki/Delete_character?utm_source=chatgpt.com)

### Backspace に対応する ASCII コードは2種類ある

コンピューターの端末では、Backspace を押すと **ASCII 8（^H）** が送られることもあれば、**ASCII 127（^?）** が送られることもある。  
というのも：

- 初期の端末には、Backspace を押すと `^H` を送るものがあった。
    
- 一方、Backspace に ASCII 127（DEL、つまり `^?`）を割り当てる端末やシステムもあった。
    
- そのため、`stty` の erase が `^?` に設定されていても、実際に押すのは Backspace キー、ということがある。  
    こうした互換性の名残から、Unix 界隈では `^H` で「削除」を表すおふざけも生まれた（たとえば、文章中に `^H` を書いて、直前の文字を消したふりをする）。[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com)

## ざっくりまとめ

| 豆知識 | 内容 |
| ---------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| Backspace の昔の役割 | タイプライターの時代には、打つ位置を1文字分戻すだけで、文字は消さなかった。[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com) |
| なぜ `^H` と `^?` があるのか | 初期の端末の名残。実装によって割り当てが違っていた。[Wikipedia](https://en.wikipedia.org/wiki/Backspace?utm_source=chatgpt.com) |
| Mac の Delete という不思議な名前 | Mac では Backspace にあたるキーに Delete と書いてあるが、消すのはカーソルの後ろではなく手前の文字。[Wikipedia](https://en.wikipedia.org/wiki/Delete_key?utm_source=chatgpt.com) |
| Delete のもともとの意味 | ASCII の DEL は、紙テープ上で無効になった文字の目印だった。[Wikipedia](https://en.wikipedia.org/wiki/Delete_character?utm_source=chatgpt.com) |
| GUI でのキーの使われ方 | Delete はオブジェクトの削除にも使われる。Backspace はかつてブラウザーの「戻る」キーとしても使われていた。[窓の杜](https://forest.watch.impress.co.jp/docs/news/1003596.html?utm_source=chatgpt.com) |

^H epanorthosis 義訓（ぎくん） 当て読み（あてよみ）

### epanorthosis とは？

- **修辞技法**の一つ。
    
- 話の途中で**自分の発言を言い直したり、撤回したり、より強い表現に置き換えたりする**こと。

英語では次のように言える：

- semantic reading
    
- meaning-based furigana
    
- gikun（「義訓」をそのままローマ字にしたもので、学術分野でよく使われる）