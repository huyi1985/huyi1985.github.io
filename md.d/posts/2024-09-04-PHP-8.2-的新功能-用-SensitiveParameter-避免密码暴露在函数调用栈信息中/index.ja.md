ご存じのとおり、PHP のプログラムが例外で終了すると、関数の呼び出し履歴（スタックトレース）が出力されます。例外が発生した最も内側の関数から、その呼び出し元、さらにその呼び出し元へと、仮想的な `main()` 関数にたどり着くまで、呼び出しが順に並びます。各関数の名前や引数も表示されるので、デバッグや原因の切り分けに役立ちます。

![PHP の例外出力に含まれるスタックトレース](img1.png)

でも、この仕組みにセキュリティ上の落とし穴があることに気づきましたか？

たとえば PHP 8.0 以降では、`password_hash()` 関数に未対応のハッシュアルゴリズム名（ここでは `'MurmurHash'`）を渡すと、例外がスローされます。その結果、本来は秘密にしておくべきパスワードが、スタックトレースにそのまま出てしまいます。

```php
<?php
function loginAction($username, $password) {
    $hash = password_hash($password, 'MurmurHash');
}

loginAction('foobar', '$3cr3t');
```

```
Fatal error: Uncaught ValueError: password_hash(): ↵
  Argument #2 ($algo) must be a valid password hashing algorithm in ...
Stack trace:
#0 /home/user/scripts/code.php(3): password_hash('$3cr3t', 'MurmurHash')
#1 /home/user/scripts/code.php(6): loginAction('foobar', '$3cr3t')
#2 {main}
  thrown in /home/user/scripts/code.php on line 3
```

> 実は PHP 8.0 以降では、スタックトレースでの引数の表示は、`zend.exception_ignore_args` と `zend.exception_string_param_max_len` という 2 つの設定項目でも制御できます。前者を `On` にするか、後者を `0` にすれば、デバッグの利便性と引き換えに、機密データをある程度保護できます。

MySQL などのデータベースのパスワードにも、同じリスクがあります。

```php
<?php
$pdo = new PDO("mysql:host=localhost;dbname=world", 'my_user', 'my_password');
$result = $pdo->query("SELECT Name FROM City");
```

```
Fatal error: Uncaught PDOException: SQLSTATE[HY000] [2002]  ↵
  No such file or directory in ...
Stack trace:
#0 /home/user/scripts/code.php(2): PDO->__construct('mysql:host=loca...', 'my_user', 'my_password')
#1 {main}
  thrown in /home/user/scripts/code.php on line 2
```

こうしたセキュリティ上の問題に対処するため、PHP 8.2 では `SensitiveParameter` というアトリビュートが導入されました。機密性の高いパラメータにこの印を付けておけば、渡された値がスタックトレースにそのまま表示されるのを防げます。

![SensitiveParameter でパスワードに印を付けた PHP コード](img2.png)

このアトリビュートを付けたパラメータについては、パスワードなどの値がスタックトレースに表示されなくなります。

```
Stack trace:
#0 /home/user/scripts/code.php(3): password_hash(Object(SensitiveParameterValue), 'MurmurHash')
#1 /home/user/scripts/code.php(6): loginAction('foobar', '$3cr3t')
#2 {main}
  thrown in /home/user/scripts/code.php on line 3
```

```
Stack trace:
#0 /home/user/scripts/code.php(2): PDO->__construct('mysql:host=loca...', 'my_user', Object(SensitiveParameterValue))
#1 {main}
  thrown in /home/user/scripts/code.php on line 2
```

印を付けた引数の値は、すべて `Object(SensitiveParameterValue)` に置き換わっています。

では、これはどういう仕組みなのでしょうか？

実は PHP 8.2 以降では、パラメータに `SensitiveParameter` アトリビュートが付いていると、`var_dump()` や `logging()` で扱うスタックトレース上では、引数の実際の値が、PHP 8.2 で新たに追加された `SensitiveParameterValue` クラスのオブジェクトに置き換えられます。

このクラスにはいくつもの制約があります。データは外部から直接アクセスできないようにプライベートプロパティに格納され、シリアライズは許可されず、デバッグ情報も一切出力されません。