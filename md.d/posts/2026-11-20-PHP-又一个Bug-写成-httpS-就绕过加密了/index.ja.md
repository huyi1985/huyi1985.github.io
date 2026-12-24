# PHPにまたバグ：`httpS://`と書くだけで暗号化がスキップされる

今回やらかしたのは、PHPでよく使われる組み込み関数 `file_get_contents()` だ。

この関数はローカルファイルを読み込めるだけでなく、引数にHTTPのURLを渡せば、Webページの内容もダウンロードできる。手軽なので、APIを呼び出すときにcurlの代わりに使う人も多い。たとえばこんな具合だ。

```php
$response = file_get_contents('https://api.example.com/');
```

最近、ベルギーの開発者Mattias Geniarが、この関数の落とし穴をネットで報告した。URLの先頭をすべて大文字の `HTTPS://` にするか、**Sだけを大文字にした** `httpS://` にするだけで、`file_get_contents()` はSSLで暗号化された接続を確立せず、**リクエストをそのまま平文で送ってしまう**。リクエストヘッダーのBearerトークンも、POSTで送信したデータも、ネットワーク上にむき出しになる。

![ベルギーの開発者Mattias Geniar](img1.webp)

`file_get_contents()` はまず、引数の `://` より前にあるスキーム名を見て、対応する処理系（PHPでは「ラッパー」と呼ぶ）に仕事を任せる。`file://` ならローカルファイルを読み、`ftp://` ならFTPを使う。`http://` と `https://` は同じHTTPラッパーを使う。ラッパーを探すとき、PHPは大文字と小文字を区別しないので、`HTTPS` でも `https` でも、はたまた `httpS` でもHTTPラッパーが見つかる。ここまでは何も問題ない。そもそもRFC 3986では、URLのスキーム名は大文字と小文字を区別しないと定められている。

問題はその次だ。HTTPラッパーに処理が渡ったあと、暗号化するかどうかを決めるのは、`ext/standard/http_fopen_wrapper.c` にあるこのコードだ。

```c
use_ssl = (ZSTR_LEN(resource->scheme) > 4)
          && ZSTR_VAL(resource->scheme)[4] == 's';

/* choose default ports */
if (use_ssl && resource->port == 0)
    resource->port = 443;
else if (resource->port == 0)
    resource->port = 80;
```

スキーム名が4文字より長く、5文字目（0から数えてインデックス `[4]`）が小文字の `s` のときだけ、SSLによる暗号化が有効になる。大文字の `S` にすると条件を満たさず、デフォルトポートまで暗号化なしの80番になってしまう……。

![PHPエディター上で、HTTPSの大文字・小文字の表記3パターンを比較したコード](img2.webp)

ポーランドの開発者Łukasz Jachowiczは、この笑うに笑えないバグを見て「20年間、誰も気づかなかった」とコメントし、最後にこう付け加えた。「I'm tired, boss.」（ボス、もう疲れたよ。）

🔚

**まとめには、PHPにまつわる面白い話がまだまだあります。ぜひのぞいてみてくださいね〜**