# TypeScriptが書ければ日本語の文法がわかる——Typed Japaneseならできる（のか？）

先日、Yifeng Wang と Satoshi Terasaki が **Typed Japanese** というオープンソースプロジェクトを公開した。目指すのは、**TypeScript の型システムを使って、プログラマーの日本語学習を助ける**ことだ。TypeScript が書ければ、日本語の文法がわかる。というのも、**自然言語の文法規則だって、TypeScript の型システムに落とし込める**からだ。

> **TypeScript が書けるなら、日本語だってわかる！**
> https://github.com/typedgrammar/typed-japanese/

**Typed Japanese** は、TypeScript の型システムを使った型レベルのライブラリだ。日本語の文法規則を DSL（ドメイン特化言語）として記述することで、**開発者は TypeScript で日本語の文を書いて型注釈を付け、その文法が正しいかどうかを型チェッカーで検証できる**。

ここからは、**日本語の動詞の活用形**と**日本語の文をどう記述するか**の二つの観点から、このプロジェクトの肝を見ていこう。

## 日本語の動詞の活用形

まずは次の短いコードで、Typed Japanese が DSL を使って動詞の活用形をどう表現するか見てみよう。

```ts
// https://github.com/typedgrammar/typed-japanese/blob/main/blog.md#implementing-japanese-verb-conjugation-with-type-programming

// Define simplified Japanese verb types
type SimpleJapaneseVerb = {
  type: "godan" | "ichidan";
  stem: string;
  ending: string;
};

// Define conjugation forms
type JapaneseVerbForm = "辞書形" | "て形" | "た形";
```

まず、日本語の動詞を表す簡略版の型 `SimpleJapaneseVerb` を定義している。動詞は、活用の種類 `type`（五段または一段）、語幹 `stem`、語尾（送り仮名）`ending` で構成される。続いて、`辞書形`、`て形`、`た形` の3種類の活用形を定義している。

おそらく日本語教材の影響だろう。後ろに付くのが助詞「て」か助動詞「た」かという違いだけで、連用形の音便形を二つに分けている。「たら」が付くときには、「た形」とは別に「たら形」まで登場するのだろうか。

おもしろいのは次のコードだ。

```ts
// Simplified Japanese verb conjugation
type ConjugateSimpleJapaneseVerb<
  V extends SimpleJapaneseVerb,
  Form extends JapaneseVerbForm
> = Form extends "辞書形"
  ? `${V["stem"]}${V["ending"]}`
  : Form extends "て形"
  ? V["type"] extends "godan"
    ? V["ending"] extends "う"
      ? `${V["stem"]}って`
      : V["ending"] extends "く"
      ? `${V["stem"]}いて`
      : `${V["stem"]}${V["ending"]}`
    : V["type"] extends "ichidan"
    ? `${V["stem"]}て`
    : `${V["stem"]}${V["ending"]}`
  : Form extends "た形"
  ? V["type"] extends "godan"
    ? V["ending"] extends "う"
      ? `${V["stem"]}った`
      : V["ending"] extends "く"
      ? `${V["stem"]}いた`
      : `${V["stem"]}${V["ending"]}`
    : V["type"] extends "ichidan"
    ? `${V["stem"]}た`
    : `${V["stem"]}${V["ending"]}`
  : `${V["stem"]}${V["ending"]}`;

// Examples
type KauVerb = { type: "godan"; stem: "買"; ending: "う" };
type KauTeForm = ConjugateSimpleJapaneseVerb<KauVerb, "て形">; // "買って"
type KauTaForm = ConjugateSimpleJapaneseVerb<KauVerb, "た形">; // "買った"
```

`ConjugateSimpleJapaneseVerb` は**ジェネリック型エイリアス（generic type alias）**だ。先ほど定義した `SimpleJapaneseVerb` に制約された `V` が動詞を表し、もう一つの型パラメーター `Form` が活用形を表す。

そのあとにずらりと並んでいるのが、三項演算子（`a ? b : c`）に似た**条件型（conditional types）**だ。

```ts
Form extends "辞書形"
  ? ...
  : Form extends "て形"
  ? ...
  : Form extends "た形"
  ? ...
  : ...
```

TypeScript は `Form` に指定されたリテラル型（たとえば `"て形"`）に応じて分岐を選び、結果の型を決める。その結果を組み立てるのに使うのが、TypeScript の機能の一つである**テンプレートリテラル型（template literal types）**だ。型レベルで文字列を連結し、新しい型を作れる。

たとえば、`type KauTeForm = ConjugateSimpleJapaneseVerb<KauVerb, "て形">` と書くと、`"買って"` という新しい型が得られる。

ここでの `"買って"` は文字列そのものではなく型なので、次のようになる。

```ts
// const kau: KauTeForm = "買って" // ✅ OK
const kau: KauTeForm = "買うて" // ❌ Type '"買うて"' is not assignable to type '"買って"'.
```

つまり、`type KauTeForm = "買って"` と定義されているので、`KauTeForm` 型の変数 `kau` **に代入できる文字列は `"買って"` だけ**だ。

日本語の初心者がうっかり `"買うて"` と書くと、型が一致せず、`Type '"買うて"' is not assignable to type '"買って"'` という型エラーが出る。

注意したいのは、`KauTeForm` はあくまで型レベルの処理だということだ。実行時に `"買って"` という値が自動で生成されるわけではない。実際にその値を使いたければ、別途明示的に用意する必要がある。

同じ要領で、次の例も見てみよう。

```ts
type IkuVerb = { type: "godan"; stem: "行"; ending: "く" };
type IkuTeForm = ConjugateSimpleJapaneseVerb<IkuVerb, "て形">;
// const iku: IkuTeForm = "行いて" // ✅ OK
const iku: IkuTeForm = "行って"    // ❌ Type '"行って"' is not assignable to type '"行いて"'.
```

このとおり、`extends ? ... : ...` のような条件型で例外まできちんと扱わないと、「行く」の「て形」が「行いて」と誤って推論され、かえって日本語の初心者を惑わせてしまう。

ここで少し整理しておこう。`function ConjugateVerb(verb, form)` のような、おなじみの関数の定義や呼び出しと比べると、主な違いは次の4点だ。

1. 関数の引数 → ジェネリック型パラメーター
2. `if / else` による条件分岐 → 条件型
3. 文字列の連結 → テンプレートリテラル型
4. 関数呼び出し → 型宣言や型のインスタンス化

この4点をまとめると、**動詞ごとの活用形**は単なる `string` 型の値ではなく、**TypeScript の型システム内で、それぞれ固有のテンプレートリテラル型として表される**ということだ。

では、この4点を踏まえて、日本語の文をどう定義するのか見ていこう。

## 「一語一型」から「一句一型」へ

マジックナンバー 114514 が表す「いいよ、来いよ」を例に、TypeScript の型システムで日本語の文をどう記述し、型を付けるのかを見てみよう。

まず、一つの文を表す**単文型** `PhraseWithParticle` と、複数の文をつなぐ**複文型** `ConnectedPhrases` を次のように定義する。

```ts
// https://github.com/typedgrammar/typed-japanese/blob/main/blog.md#compound-sentence-type-gymnastics-good-times-come-on 

// Phrase with particle
type PhraseWithParticle<
  Phrase extends string,
  P extends Particle
> = `${Phrase}${P}`;

// Phrases connected by Japanese comma
type ConnectedPhrases<P1 extends string, P2 extends string> = `${P1}、${P2}`;
```

次に、形容詞「いい」と動詞「来る」に対応する型を定義する。

```ts
// Define the i-adjective "いい" (good), note that it has irregular conjugation
type いい = IAdjective & { stem: "い"; ending: "い"; irregular: true };
type いいよ = PhraseWithParticle<ConjugateAdjective<いい, "基本形">, "よ">;

// Define the irregular verb "来る" (to come)
type 来る = IrregularVerb & { dictionary: "来る" };
type 来いよ = PhraseWithParticle<ConjugateVerb<来る, "命令形">, "よ">;
```

こうすれば、独立した複数の単文をつないだ複文の構造も、TypeScript の型システムで表現できる。

```ts
// Connect the two short sentences -> "いいよ、来いよ"
type いいよ来いよ = ConnectedPhrases<いいよ, 来いよ>;
```

ところで、最初の「よ」は名詞の「世」じゃないのか？ 終助詞（`Particle`）なのは二つ目の「よ」のほうだろう。

---

Typed Japanese は、TypeScript の型システムだけで成り立っている。**ジェネリック型エイリアス（generic type alias）＋条件型（conditional types）＋テンプレートリテラル型（template literal types）**で日本語の文法を記述し、プログラミング言語の型チェッカーを自然言語の文法チェッカーとして使っているわけだ。

「行いて」のような誤りはあるものの、Typed Japanese は型システムの表現力を示すだけでなく、AI を使った語学学習にも新しい発想をもたらしてくれる。大規模言語モデルが日本語の文法解析結果を出力する際に、JSON ではなく型システムで言語構造を記述する。そんな新しい中間表現を使えば、文法をより厳密に検証できる。

茶道の大成者、千利休の美意識に通じる「一期一会」という言葉には、どの出会いも一度きりで、どの茶会も二度と同じものにはならない、という意味がある。

同じように、TypeScript の型プログラミングの世界でも、単語の形一つひとつに固有の型を与える「一語一型」から、さらに一歩進んで「一句一型」へと向かっていく。

🔚

![QRコードの横にあるWeChatの検索欄に「コンピューター奇聞逸話」と表示されている](img1.png)