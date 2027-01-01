# Found a Java Bug? Why an Uncommented URL Compiles and a Commented-Out println Still Runs

Let’s cut to the chase and look at this bit of Java code:

```java
// HelloWorld.java
class HelloWorld {
    public static void main(String[] args) {
        https://www.oracle.com/java/
        // \u000a System.out.println("Hello, world!");
    }
}
```

At first glance, this shouldn’t compile. Surely the URL on line 3 needs to be either in a comment or in quotes as a string, as in `String url = "https://...";`.

But try compiling it and, to your surprise, there are no errors! Better yet, run `java HelloWorld` and it actually prints `Hello, world!`!

Neat trick, but how does it work? Could this be a Java bug?

![Could this be a Java bug?](img1.webp)

## The IDE Drops a Few Hints

Paste this code into a full-featured IDE like IntelliJ IDEA and you’ll get a few clues:

![Hints from IntelliJ IDEA](img2.png)

Judging by the syntax highlighting, `System.out.println("Hello, world!");` isn’t grayed out, so it isn’t commented out. No wonder it prints “Hello, world!” Meanwhile, everything after `https:` in the URL is gray, meaning the domain and the rest of the path are part of a comment. You might be wondering: even if `//juejin.cn...` is a comment, doesn’t that lonely `https:` still look like a syntax error? Hang on—we’ll get to that in a minute.

Hover over `\u000a`, highlighted in mustard yellow (**000a** is the Unicode code point for the line feed character), and the IDE pops up a hint saying that `\u000a` can be replaced with a line feed:

![The IDE suggests replacing `\u000a` with a line feed](img3.png)

Click the blue “Replace with line feed character” link in the lower-left corner, and the code becomes:

```java
class HelloWorld {
    public static void main(String[] args) {
        https://juejin.cn/user/2225854245503320
        // 
 System.out.println("Hello, world!");
    }
}
```

Looks like we’re getting somewhere. So far, we’ve found that:

* The `//` in the URL and everything after it are recognized as a comment.
* When the Java compiler encounters the character sequence `\u000a` in what looks like a single-line comment, the comment ends and whatever follows is parsed as code. It’s as if the text before and after `\u000a` had been written on separate lines.
* A word followed by a colon, like `https:`, can appear at the start of a line without causing a syntax error. (But what does it mean?)

We pieced all that together from the IDE’s clues. To make sure we’re right, let’s see how the Java compiler actually handles this code.

## Getting to the Bottom of It with the Java Compiler

Before Java source code can become a `.class` file, it has to pass through a **lexer** and then a **parser**.

The **lexer** (also called a scanner) turns Java code into a sequence of **tokens**. Keywords, identifiers, literals, and operators are all tokens. The **parser** checks whether that sequence follows the language’s grammar and turns it into an internal structure called a syntax tree. Both are key parts of the Java compiler.

Java ships with a package called `com.sun.tools.javac.parser`, which contains a lexer and parser for Java written in Java itself.

Since **comments are handled during lexical analysis** and usually discarded, let’s start by looking at the output from Java’s built-in lexer (the `com.sun.tools.javac.parser.Scanner` class).

```java
class HelloWorld {
    public static void main(String[] args) {
        https://juejin.cn/user/2225854245503320
        // \u000a System.out.println("Hello, world!");
    }
}
```

Here’s what the lexer produces. (The code that sets up the lexer is at the end of the article. It uses a little trick to keep the comments around.)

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

Each line in the token listing represents a token, apart from the indented comment details. We can see that:

* Keywords such as `class` and `public` are tokens.
* Class names (`HelloWorld`, `System`, and so on), method and field names (`main`, `out`, and so on), and method parameter names (`args`) are all `identifier` tokens.
* Punctuation marks are tokens too.
* The whole “Hello, world!” string is a single `string` token.
* `https` is an `identifier` token too.

Take a look at `System(token.identifier)`. It has two comments attached to it. One is empty (well, it contains a single space: `\u000a` acts like pressing Enter, ending the single-line comment and leaving just that space). The other is the part of the URL after `https:`. That matches what we worked out from the IDE’s hints!

That leaves one loose end: why isn’t that lonely `https:` at the start of the line a syntax error?

It’s easy to get thrown off by the word “https” and think it’s the URL scheme, so it ought to be in quotes. But swap in another word and you’ll probably recognize it right away:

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

Java lets you use `break` with a label to jump out of nested loops. Just like `outerLoop:`, `https:` is nothing more than a label! Java’s built-in parser spells out how it handles labels made up of an identifier and a colon. You can find the relevant code [here]( https://github.com/openjdk/jdk/blob/master/src/jdk.compiler/share/classes/com/sun/tools/javac/parser/JavacParser.java#L2814).

---

Mystery solved: the URL you forgot to comment out isn’t a syntax error after all, and thanks to (or should we say, courtesy of the troublemaker) `\u000a`, the “commented-out” statement still runs. Neither is a Java bug.

So are `\u000a` and `\n` the same character? What do you think will happen if you try to find out with `System.out.println('\u000a' == '\n');`? And would you call that result a bug?

Code for analyzing `HelloWorld.java` with Java’s built-in lexer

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