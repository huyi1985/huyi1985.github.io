# Python 3.14 のイースターエッグ

Python 3.14 で**仮想環境を作成**すると、その `bin` ディレクトリには `python3` や `python3.14` といったおなじみのファイルに混じって、なんと `𝜋thon` という変わったファイルがある。

![Stack Overflow の質問ページで赤丸で囲まれた 𝜋thon](img1.png)


```bash
/tmp/venv/bin$ ll
total 72
...
-rwxr-xr-x  1 user  user   290B Mar  5 10:57 pip3.14*
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python@ -> python.exe
lrwxr-xr-x  1 user  user    60B Mar  5 10:57 python.exe@ -> /Users/user/Documents/code/src/cpython/build/gil/python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python3@ -> python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 python3.14@ -> python.exe
lrwxr-xr-x  1 user  user    10B Mar  5 10:57 𝜋thon@ -> python.exe
```

実は、`𝜋thon` は `python.exe` へのシンボリックリンクにすぎない。これはいかにも Python 3.14 らしいイースターエッグだ。**3.14 は 𝜋 の最初の3桁で、Python の `Py` は 𝜋 と同じく「パイ」と発音する**。

![GitHub のコードレビューで pythonπ を πthon に変更した箇所とコメント](img2.png)

面白いことに、数学定数 **π** に敬意を表したソフトウェアは Python だけではない。バージョン番号を 𝜋 にちなんだものにしているもう一つの例が、計算機科学界のレジェンド、ドナルド・クヌース（Donald Knuth）が作った組版システム **TeX** だ。

TeX 3.0 がリリースされたのは1990年。それ以降、バージョン番号は 3.1、3.14、3.141、3.1415……と、更新のたびに π に近づいている。この方式では、TeX が 4.0 にたどり着くことはない。ひたすら π に近づいていくその姿には、完璧さを極限として追い求めるという考え方が表れている。

もちろん、Python コミュニティがこんな遊び心を見せたのは、これが初めてではない。`import this` や `import antigravity` といったイースターエッグも試してみよう。

![QRコードの横にある WeChat の検索欄に「コンピューターの珍談・逸話」と表示されている](img3.png)