# AIが画像を描きまくるなら、AIで対抗だ！ ジブリ風画像だけをブロックするChrome拡張機能が登場

先日、ChatGPTに新しいAI画像生成機能が加わった。今やひと言頼むだけで、写真を「ジブリ風」に変えられる。公開から数時間もたたないうちに、ネットはジブリ風の画像やミームで埋め尽くされた。

ネットユーザーは大はしゃぎで、日常のスナップやペットの写真、はては有名なミーム画像まで、次々と「ジブリ化」（Ghiblification）していった。「この写真をジブリ風にして」といった「指示」を入力するだけで、自分も他の人も、あっという間に『千と千尋の神隠し』や『となりのトトロ』から飛び出してきたような姿になる。OpenAIのトップ、サム・アルトマンまで我慢できなかったのか、自分のプロフィール画像をジブリ風に変えてしまった。

![画像生成を一時的に制限すると告知したアルトマンの投稿。横にはジブリ風のプロフィール画像](img1.png)

このAIブームをめぐっては、宮崎駿監督がAI生成アニメーションに示した強い嫌悪感や違和感も、AIによる画風の模倣が法的に権利侵害に当たるのかという問題も、すでにあちこちで取り上げられている。今日はその議論には首を突っ込まず、ちょっと面白い話をしよう。**faisalsayed10** というハンドルネームの18歳のプログラマーが、見かねて **Chrome拡張機能「No Ghibli」** を作ってしまった。AIの画像分類技術を使い、SNS上のAI生成ジブリ風画像だけをブロックするというものだ。AIで絵を描く人がいれば、AIでその絵を消す人もいる。まさにAIをもってAIを制す、だ。

🔗 https://github.com/faisalsayed10/no-ghibli/tree/main


![手描きのプロフィール画像とコントリビューション統計が並ぶfaydのGitHubプロフィール](img2.png)

まずは、この拡張機能の効果を見てみよう。

![左は男性の写真とジブリ風イラストを載せた投稿。右はぼかしがかかり、クリックで表示するよう案内が出ている](img3.png)


拡張機能をオンにすると（右図）、AI生成のジブリ風画像（左図）は容赦なくブロックされる。画像だけでなく、ユーザー情報や投稿本文まで、濃いグレーの「すりガラス」でまとめて覆われるのだ。

それでも足りないとばかりに、**faisalsayed10** はご丁寧にも **削除モード** まで用意した。

![拡張機能のパネルには174枚をブロック済みと表示され、ブロックと削除モードがどちらもオンになっている](img4.png)

これをオンにすると、更新で現れたばかりの投稿は、よく見る間もなくシュッと細い線に押しつぶされ、そのまま消えてしまう。1ピクセルたりとも残らない。faisalsayed10 がこのブームをどれだけうっとうしく思っているかが伝わってくる。

---

Chrome拡張機能「No Ghibli」の仕組みは、実はさほど複雑ではない。核となるバックエンドサービスは、**学習済みの分類モデル**と **HTTPサーバー**の2つで構成されている。モデルは画像を効率よく分類し、どの画像に「ジブリのDNA」が入っているかを見分ける。HTTPサーバーはモデルの「広報担当」として、判定結果を外部に返す。下図のように、画像のURLをパラメーターとして **HTTPサーバー**の `/predict` エンドポイントにリクエストを送れば、分類結果と、その画像がそのクラスに属する確率が得られる。つまり、モデルが「見間違いじゃない」とどれだけ自信を持っているかが分かるわけだ。

![APIのテスト画面で画像URLを送信すると、「ジブリ風ではない」という判定とスコア0.533が返る](img5.png)
使っているモデルもシンプルで、MobileNetをベースにした二値分類モデルだ。MobileNetはGoogleが提案した軽量な畳み込みニューラルネットワーク（CNN）で、モバイル機器や組み込み機器向けに設計されている。従来の深層学習モデルよりパラメーター数が少なく、計算効率も高いため、モバイル端末やエッジデバイス、リアルタイム処理に向いている。

入力画像はすべて、まず224 × 224ピクセルのRGB画像に変換され、MobileNetの前処理関数 `preprocess_input()` で前処理される。次に、MobileNetが抽出した画像の特徴を全結合層（Dense層）と `sigmoid` 活性化関数に通し、ジブリ風である確率を出力する。

![MobileNetとSigmoidで二値分類モデルを構築するコード](img6.png)

```python
from tensorflow.keras import layers, models

# Load MobileNet with pretrained weights.
base_model = tf.keras.applications.MobileNet(
    input_shape=(224, 224, 3),
    include_top=False,  # Remove final classification layers
    weights="imagenet",
    pooling="avg",  # Global average pooling gives a fixed-length vector output
)
base_model.trainable = False  # Freeze the base model

# Create the new model by stacking a classification head on top of MobileNet.
inputs = tf.keras.Input(shape=(224, 224, 3))

# Preprocess inputs using MobileNet's own preprocessing function
x = tf.keras.applications.mobilenet.preprocess_input(inputs)

# Extract features using MobileNet
x = base_model(x, training=False)

# Add a Dense layer for binary classification (sigmoid activation outputs a probability)
outputs = layers.Dense(1, activation="sigmoid")(x)
model = models.Model(inputs, outputs)

# Compile the model
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

model.summary()
```

---

AIで絵を描くのも、AIでAIに対抗するのも、技術の進歩が生んだ面白い現象だ。ジブリ風フィルターに夢中になる人もいれば、そんな画像は片っ端からブロックしたい人もいる。AIの創造力を楽しみたいにせよ、AI画像の「絨毯爆撃」がない世界のほうがいいにせよ、いろいろな技術があれば、それぞれの好みに合った使い方ができる。

そう遠くないうちに、同じような「AIでAIに対抗する」ツールがもっと登場するかもしれない。AI同士の攻防も、ますます激しくなったりして。

🔚

----

## 出典

https://github.com/faisalsayed10/no-ghibli/tree/main

https://habr.com/ru/news/895642/