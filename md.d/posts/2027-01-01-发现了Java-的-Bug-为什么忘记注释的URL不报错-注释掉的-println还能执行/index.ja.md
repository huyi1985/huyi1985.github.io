# Javaのバグを発見？ コメントにし忘れたURLでエラーが出ず、コメントアウトしたprintlnが実行されるのはなぜ？

前置きはこのくらいにして、まずは次のJavaコードを見てみましょう。

```java
// HelloWorld.java
class HelloWorld {
    public static void main(String[] args) {
        https://www.oracle.com/java/
        // \u000a System.out.println("Hello, world!");
    }
}
```

一見すると、このコードはコンパイルできなさそうです。3行目のURLはコメントに書くか、`String url = "https://...";` のように引用符で囲んで文字列にする必要があるはずです。

ところが、実際にコンパイルしてみると、なんとエラーが出ません！ それどころか、`java HelloWorld` を実行すると `Hello, world!` と表示されます！

なんとも不思議ですが、いったいなぜでしょう？ まさかJavaのバグ？

![まさかJavaのバグ？](img1.webp)

## IDEがくれたヒント

このコードをIntelliJ IDEAのような高機能なIDEで開くと、いくつかヒントが得られます。

![IntelliJ IDEAが示してくれたヒント](img2.png)

コードの色を見ると、`System.out.println("Hello, world!");` はグレーになっていません。つまり、コメント扱いではないということです。どうりで「Hello, world!」と表示されるわけですね。一方、URLの `https:` より後ろはグレーになっています。ドメイン名からその先のパスまで、すべてコメントになっているようです。とはいえ、後ろの `//juejin.cn...` がコメントだとしても、ぽつんと残った `https:` は構文エラーに見えませんか？ まあ、そこはあとで見ていきましょう。

黄土色の背景がついた `\u000a`（**000a** はUnicodeで改行文字を表すコード）にカーソルを合わせると、IDEが小さなポップアップを表示し、この `\u000a` を改行文字（line feed）に置き換えられると教えてくれます。

![IDEが `\u000a` を改行文字に置き換えられると表示している](img3.png)

左下に青字で表示されている「Replace with line feed character」をクリックすると、コードは次のようになります。

```java
class HelloWorld {
    public static void main(String[] args) {
        https://juejin.cn/user/2225854245503320
        // 
 System.out.println("Hello, world!");
    }
}
```

どうやら真相に近づいてきました。ここまででわかったのは、次のことです。

* URLの `//` 以降はコメントとして認識される
* Javaコンパイラが単一行コメントを解析するとき、`\u000a` という文字列のところでコメントが終わり、それ以降はコードとして解析される。これは、`\u000a` の前後を別々の行に書いたのと同じ
* `https:` のように単語の後ろにコロンを付けたものが行頭にあっても、構文エラーにはならない（でも、いったい何を表しているのでしょう？）

ここまではIDEがくれたヒントをもとに推理してきました。それが正しいか確かめるには、Javaコンパイラがこのコードをどう解析するのかを知る必要があります。

## Javaコンパイラで真相を探る

Javaのコードが `.class` ファイルに変換されるまでには、まず**字句解析器**、次に**構文解析器**による処理を経る必要があります。

**字句解析器**（lexer、scannerとも呼ばれます）の主な仕事は、Javaのコードを一連の**トークン**（字句単位）に変換することです。キーワード、識別子、定数、演算子などがトークンにあたります。一方、**構文解析器**（parser）の仕事は、トークンの並びが文法規則に従っているかを確認し、構文木と呼ばれる内部構造に変換することです。どちらもJavaコンパイラの重要な構成要素です。

Javaには `com.sun.tools.javac.parser` というパッケージがあり、その中にはJava自身で実装されたJavaの字句解析器と構文解析器が含まれています。

**コメントは字句解析の段階で処理され**、通常は捨てられます。そこでまず、Java組み込みの字句解析器（`com.sun.tools.javac.parser.Scanner` クラス）の解析結果を見てみましょう。

```java
class HelloWorld {
    public static void main(String[] args) {
        https://juejin.cn/user/2225854245503320
        // \u000a System.out.println("Hello, world!");
    }
}
```

このコードの解析結果は以下のとおりです（字句解析器を生成するコードは記事の末尾にあります。ここではちょっとした工夫でコメントを残しています）。

```
class
HelloWorld(token.identifier)
'{'
public
static
void
main(token.identifier)
'('
String(token.identifier)
'['
']'
args(token.identifier)
')'
'{'
https(token.identifier)
:
System(token.identifier)
        Associated Comments: 2
        // 
        //juejin.cn/user/2225854245503320
'.'
out(token.identifier)
'.'
println(token.identifier)
'('
Hello, world!(token.string)
')'
';'
'}'
'}'
```

インデントされたコメント情報を除けば、1行が1つのトークンに対応しています。ここから、次のことがわかります。

* `class` や `public` などのキーワードはトークン
* クラス名（`HelloWorld`、`System` など）、メソッド名やフィールド名（`main`、`out` など）、メソッドの引数名（`args`）は、いずれも `identifier` 型のトークン
* 各種記号もトークン
* 文字列「Hello, world!」全体で、`string` 型のトークン1つ
* `https` も `identifier` 型のトークン

`System(token.identifier)` というトークンに注目してください。ここには2つのコメントがひもづいています。1つは中身のないコメントです（正確にはスペースが1つあります。`\u000a` のところでEnterキーを押して改行したのと同じで、そこで単一行コメントが終わるため、スペース1つだけが残ります）。もう1つは、URLの「https:」より後ろの部分です。先ほどIDEのヒントから導いた結論と一致していますね！

さて、まだ1つ疑問が残っています。行頭にぽつんと残った `https:` は、なぜ構文エラーにならないのでしょうか？

「https」という単語に惑わされて、これはURLのプロトコルだから引用符で囲むべきだ、と思ってしまいがちです。でも、別の単語に置き換えてみると、すぐにピンとくるかもしれません。たとえば、こんな具合です。

```java
// 外部循环的标签
outerLoop: 
for (int i = 1; i <= 3; i++) {
    System.out.println("Outer loop i: " + i);
    for (int j = 1; j <= 3; j++) {
        System.out.println("  Inner loop j: " + j);
        if (j == 2) {
            // 使用 break 标签跳出外部循环
            break outerLoop;
        }
    }
}
```

Javaでは、`break` とラベル（label）を組み合わせることで、入れ子になったループをまとめて抜けられます。`https:` も `outerLoop:` と同じ、ただのラベルだったのです！ Java組み込みの構文解析器にも、識別子とコロンからなるラベルの処理が明記されています。該当するコードは[こちら]( https://github.com/openjdk/jdk/blob/master/src/jdk.compiler/share/classes/com/sun/tools/javac/parser/JavacParser.java#L2814)です。

---

これで真相がわかりました。コメントにし忘れたURLは確かに構文エラーではありませんし、`\u000a` のおかげ（せい？）で、「コメントアウトした」はずの文もちゃんと実行されます。どちらもJavaのバグではありません。

では、`\u000a` と `\n` は同じ文字なのでしょうか？ `System.out.println('\u000a' == '\n');` で確かめようとしたら、どうなると思いますか？ そして、その結果はバグと言えるのでしょうか？

Java組み込みの字句解析器で `HelloWorld.java` を解析するコード

```java
import com.sun.tools.javac.parser.*;
import com.sun.tools.javac.util.*;
import java.io.*;
import java.nio.file.Files;

public class DebugScanner {
    public static void main(String[] args) throws IOException {
        // 构造 ScannerFactory
        Context ctx = new Context();
        ScannerFactory scannerFactory = ScannerFactory.instance(ctx);

        // 要分析的源文件
        File sourceFile = new File("HelloWorld.java");

        CharSequence input = new String(Files.readAllBytes(sourceFile.toPath()));
        boolean keepDocComments = false;

        // 构造 Scanner，它实现了 Lexer 接口
        Lexer lexer = scannerFactory.newScanner(input, keepDocComments);
        MyJavaTokenizer myTokenizer = new MyJavaTokenizer(scannerFactory, input.toString().toCharArray(), input.length());

        // 逐个读取 token
        lexer.nextToken();
        Tokens.Token token = lexer.token();
        while (token.kind != Tokens.TokenKind.EOF) {
            if (token.kind == Tokens.TokenKind.IDENTIFIER) {
                System.out.println(token.name() + "(" + token.kind + ")");
                if (token.comments != null) {
                    System.out.println("\tAssociated Comments: " + token.comments.size());
                    for (Tokens.Comment comment : token.comments) {
                        System.out.print("\t");
                        myTokenizer.showBasicComment(comment);
                    }
                }
            } else if (token.kind == Tokens.TokenKind.STRINGLITERAL) {
                System.out.println(token.stringVal() + "(" + token.kind + ")");
            } else {
                System.out.println(token.kind);
            }
            lexer.nextToken();
            token = lexer.token();
        }
    }
}

// 小技巧，为了访问能够访问 BasicComment 上的方法，我们需要继承 JavaTokenizer
// 因为 BasicComment 是 JavaTokenizer 的 protected 的内部类
class MyJavaTokenizer extends JavaTokenizer {
    public MyJavaTokenizer(ScannerFactory scannerFactory, char[] array, int length) {
        super(scannerFactory, array, length);
    }

    public void showBasicComment(Tokens.Comment comment) {
        BasicComment basicComment = (BasicComment) comment;
        System.out.println(basicComment.getRawCharacters());
    }
}

// $ javac --add-exports jdk.compiler/com.sun.tools.javac.parser=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED DebugScanner.java
// $ java --add-exports jdk.compiler/com.sun.tools.javac.parser=ALL-UNNAMED --add-exports jdk.compiler/com.sun.tools.javac.util=ALL-UNNAMED DebugScanner
```

🔚