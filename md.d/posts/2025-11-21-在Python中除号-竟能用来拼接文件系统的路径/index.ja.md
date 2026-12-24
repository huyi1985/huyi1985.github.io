# Pythonでは、なんと除算演算子「/」でファイルシステムのパスをつなげられる

AIが書いたこんなPythonコードを見たら、「またAIが間違えたんじゃないの？」と思いませんか？

![除算演算子「/」でパスをつないで、エラーにならないの？](img1.png)

```python
from pathlib import Path

base = Path("/home/user")
config_file = base / "config" / "settings.json"
```

除算演算子 ` / ` で変数と文字列をつないで、パスを組み立てられるのでしょうか？

いくらなんでも、`/` は引用符 `""` の中に書くものじゃないのでしょうか？

たしかに直感的な書き方ですが、エラーにならないのでしょうか？

では、その謎を解き明かしていきましょう。Pythonはどうやって `/` をこんなに「賢く」したのでしょう？ `1 / 2 = 0.5` を計算できるだけでなく、なんとパスまでつないでくれるのです。

## 種明かし：演算子のオーバーロード

この手品の仕組みは、実はいたって単純です。Pythonならではの設計で、**演算子をオーバーロードでき、しかも二項演算子にはそれぞれ通常版と反射版の2種類がある**のです。

**演算子のオーバーロード**とは、自分で定義した型でも `+` や `/` といった演算子を使えるようにする仕組みです。

足し算を例に取ると、自作の型に通常版のメソッド `__add__()` を定義しておけば、`a + b` を実行したとき、実際に呼ばれるのは `__add__(a, b)` です。

ここまでは特に珍しくありません。演算子のオーバーロードをサポートする言語では、たいてい内部で同じような処理をしています。

Pythonならではなのは、`a + b`、つまり `__add__(a, b)` で処理できなかったときにも、まだ奥の手があることです！ Pythonは今度は `__add__()` の「鏡写し」にあたる反射版のメソッド、`__radd__(b, a)` を呼び出します。接頭辞の `r` は、このメソッドが反射版であることを示しています。

除算演算子 `/` も足し算と同じで、通常版の `__truediv__()` と反射版の `__rtruediv__()` という2つの「割り算」メソッドがあります。

Pythonが `a / b` を実行するとき、裏で起きていることを擬似コードで書くと、こんな具合です。

![Pythonが a / b を実行するときの擬似コード](img2.png)

```python
# 伪代码展示执行流程
def binary_divide(a, b):
    # Step 1: 尝试正向操作
    result = a.__truediv__(b)
    if result is not NotImplemented:
        return result

    # Step 2: 正向失败，尝试反向
    result = b.__rtruediv__(a)  # 注意：参数顺序是先 b 后 a !
    if result is not NotImplemented:
        return result

    # Step 3: 都失败了，抛出异常
    raise TypeError(f"unsupported operand type(s) for /: '{type(a).__name__}' and '{type(b).__name__}'")
```

具体的に **pathlib** ライブラリを見てみると、除算演算子 `/` は次のようにオーバーロードされています。

![pathlibで除算演算子をオーバーロードしている箇所](img3.png)

```python
class PurePath:
	... ...
	
	def with_segments(self, *pathsegments):
	    ... ...
	        
        return type(self)(*pathsegments)
	
    def __truediv__(self, key):
        try:
            return self.with_segments(self, key)
        except TypeError:
            return NotImplemented

    def __rtruediv__(self, key):
        try:
            return self.with_segments(key, self)
        except TypeError:
            return NotImplemented
    
    ... ...
```

ここで使われている `with_segments()` は、いくつでもパスの断片を受け取ることができ、それらをつないで新しい `Path` オブジェクトを返します。

たとえば、`path = Path("/home/user") / "documents"` は次のように処理されます。

1. Pythonが `(Path.)__truediv__(Path("/home/user"), "documents")` を呼び出す
2. 内部で `self.with_segments(self, "documents")` を呼び出す。**ここでの `self` に注目**。`Path("/home/user")` のこと
3. 新しい `Path("/home/user/documents")` が返る

一方、`path = "/home/user" / Path("music")` のように「文字列の後ろに `Path` をつなぐ」反射演算では、処理の流れが少し複雑になります。

1. Pythonが `(str.)__truediv__("/home/user", Path("music"))` を試す
2. `str` 型は `Path` オブジェクトでどう「割れば」いいのか分からないので、結果は `NotImplemented` となる
3. Pythonが**自動的に反射演算を試し**、`(Path).__rtruediv__(Path("music"), "/home/user")` を呼び出す
4. 内部で `self.with_segments("/home/user", self)` を呼び出す。**引数の順番に注目**！ `"/home/user"` が第1引数になり、ここでの `self` は `Path("music")` になる！
5. `Path("/home/user/music")` が返る

`str / Path` でもうまくいくのはこういうわけです。**反射版のメソッドが処理を引き継ぎ、引数の順番をうまく入れ替えてくれる**のです。

でも、`Path / str` でパスをつなげられるなら、なぜ `str / Path` にまで対応するのでしょうか？ そもそも、なぜ反射演算が必要なのでしょう？

いちばんの利点は、使う側がどちらの型を先に置くか気にしなくていいことです。どちらの書き方でもちゃんと動きます。それどころか、こんなふうに混ぜて書くことだってできます。`path3 = "a" / Path("b") / "c" / Path("d")`。