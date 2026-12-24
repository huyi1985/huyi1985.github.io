# NoSQL データベースの元祖——コンピューター界の大御所 ken の傑作 DBM

インターネットとビッグデータの時代に入り、データが急増し、その種類も多様化したことで、従来のリレーショナルデータベース（MySQL、SQL Server など）はさまざまな課題に直面するようになった。こうした背景から生まれたのが、Redis や MemCache などのキーバリューストア型 NoSQL データベースだ。

> 実は、NoSQL に厳密な定義はない。**N**ot **O**nly **SQL**（SQL だけではない）と捉えるなら、従来の SQL データベースを発展させ、より幅広い用途に対応できることを強調した呼び方だ。一方、**NO**t **SQL**（SQL ではない）と捉えるなら、従来のデータベースとは異なり、SQL やリレーショナルモデルに依存せず、大量の非構造化データや半構造化データをより柔軟に扱えることを指す。

今回紹介する **DBM は、キーバリューストア型 NoSQL データベースの元祖ともいえる存在だ**。

DBM（**D**ata**B**ase **M**anager の略）は、Unix の世界から生まれたキーバリューデータベースだ。1970 年代、Unix の発展に伴い、データを効率よく保存・検索したいアプリケーションが増えていった。そこでコンピューター界の大御所、ケン・トンプソン（Ken Thompson）が自ら書いたのが、キーと値のペアでデータを保存する小さなデータベースシステム、DBM だ。ユーザー情報やシステム設定の管理といった Unix 環境でよくある用途に向けて、軽量で高速なデータストアを実現するのが狙いだった。

![[dbm.c.png]]

DBM はシンプルな**データベースエンジン**にすぎない。ライブラリとして利用者（プログラマー）に一連の API を提供するだけで、SQL 文はサポートしない（だから NoSQL の一種というわけだ）。DBM のデータベースは、ハードディスク上に置かれたハッシュテーブルだと思えばいい。

> **データベースエンジン（database engine）**
> 
> ストレージエンジンとも呼ばれ、データベース管理システム（DBMS）がデータベース（ファイル）に対して CRUD（作成・読み取り・更新・削除）を行うための基盤となるコンポーネント。多くの DBMS には専用の API があり、利用者はそれを通じて内部のストレージエンジンを直接操作できる。

ケン・トンプソンといえば、コンピューター科学界の伝説的な人物で、ハッカー界隈ではふつう ***ken*** と呼ばれている。
Unix の共同開発者の一人であるだけでなく、C 言語の前身である B 言語や、C 言語を現代風に発展させた Go 言語の開発にも携わった。さらに、正規表現や UTF-8 エンコーディングの設計にも関わっている。

![ケン・トンプソンの肖像](img1.png)

まさかこの大御所、データベースまで作っていたとは。

今では DBM は、ケンが作ったオリジナルの DBM から派生した ndbm、gdbm、lmdb などのデータベースの総称としても使われる。ときには、それらを操作するライブラリやルーチンを指すこともある。

派生版の ndbm には、こんな小ネタがある。

> NDBM は **New** DBM という名前なのに、もうかなりの年季が入っている。2700 年以上の歴史があるのに、名前の由来であるネアポリス（Neapolis）が文字どおりには「**新**しい街（New Town）」を意味するナポリみたいなものだ。

最初期のキーバリューデータベースの一つである DBM は、後の多くのデータベースシステムに影響を与えた。その代表格が、広く普及し、インストール数では世界第 2 位ともいわれるデータベースエンジン、SQLite だ。SQLite のバージョン 1 は、DBM の派生版である gdbm に薄いラッパーをかぶせただけだった。バージョン 1 の README にはこう書いてある。

> SQLite：GDBM を土台にした SQL データベース

----


> NDBM は今や古株だ。紀元前 600 年ごろにギリシャ人が「新しい街（ネアポリス）」と名づけ、今もナポリと呼ばれている街と同じである。それでも NDBM は、今なお DBM の基準となる実装だ。
>
> —— Kew, Nick (2007). *The Apache Modules Book: Application Development with Apache*. Prentice Hall Professional. ISBN 9780132704502. p.80


では、「世界最高の言語」PHP で DBM を触ってみよう。PHP を使うのは、DBA（[https://www.php.net/manual/en/book.dba.php](https://www.php.net/manual/en/book.dba.php)）という拡張機能が用意されているからだ。もっとも、これを使ったことのある人はそう多くないだろうけど。

```bash
$ php -r "var_dump(dba_handlers());" 
array(5) {
  [0]=>
  string(4) "ndbm"
  [1]=>
  string(3) "cdb"
  [2]=>
  string(8) "cdb_make"
  [3]=>
  string(7) "inifile"
  [4]=>
  string(8) "flatfile"
}
```

まずは `dba_handlers()` 関数で、この環境で使える DBM を確認しよう。ここにある ndbm と cdb は、どちらも DBM の派生版だ。次に、短いコードで DBM（ndbm）のデータを追加・削除・更新・取得する方法を見てみよう。

```php
<?php
$id = dba_open("/tmp/test.db", "n", "ndbm"); // mode `n` for create, truncate and read/write access
if (!$id) {
    echo "dba_open failed\n";
    exit;
}

dba_replace("key", "This is an example!", $id);
if (dba_exists("key", $id)) {
    echo dba_fetch("key", $id), PHP_EOL;
    dba_delete("key", $id);
}
var_dump(dba_fetch("key", $id));

dba_close($id);
```

`dba_open()` の第 3 引数は、「DBM 系」データベースの名前だ（PHP の DBA 拡張ではハンドラーと呼ぶ）。デザインパターンでいえば、DBA がインターフェース、ハンドラーが実装クラスに相当する。MySQL のアーキテクチャにたとえるなら、DBA が MySQL Server、ハンドラーがプラガブルストレージエンジンにあたる。

この例では `ndbm` ハンドラーを使う。実行結果は次のとおりだ。

```bash
/tmp $ php dbm.php
This is an example!
bool(false)
```

`strings` コマンドを使えば、DBM データベースに保存されたデータをのぞくこともできる。

```php
// $id resource returned from `dba_open`
dba_replace("key", "This is an example!", $id);
dba_replace("foo", "bar", $id);
dba_sync($id);
```

```bash
$ strings test.db.db
barfoo
This is an example!key
```

ndbm という名前には、こんな小ネタがある。

> NDBM は今や古株だ。紀元前 600 年ごろにギリシャ人が「新しい街（ネアポリス）」と名づけ、今もナポリと呼ばれている街と同じである。それでも NDBM は、今なお DBM の基準となる実装だ。
>
> —— Kew, Nick (2007). *The Apache Modules Book: Application Development with Apache*. Prentice Hall Professional. ISBN 9780132704502. p.80

NDBM は **New** DBM という名前なのに、もうかなりの年季が入っている。ナポリも、2700 年以上の歴史があるのに、名前の由来をたどると「**新**しい街」という意味なのだ。