**タイトル**: Claude Code の流出したソースコードを GitHub に公開した人が著作権違反を回避した方法がヤバすぎ

**出典**: Qiita - 人気の投稿

**日付**: 2026-03-31

**リンク**: https://qiita.com/LostMyCode/items/a867e1954b80e78cf146?utm_campaign=popular_items&utm_medium=feed&utm_source=popular_items

  

**おすすめの理由**:

またしてもClaude Codeのソースコードが流出。その後の顛末と、著作権侵害を回避するために取られた一手が、なんとも奇想天外です。

  

**記事の切り口**:

- 事件の背景にある技術的・法的な問題を解説する
- オープンソースと知的財産権の保護がぶつかる場面を考える
- こうした事件に技術コミュニティがどう反応し、どう受け止めるのかを探る
- 非公開のソースコードを守るのは、もはや難しい時代になったということです。


# Claude Code の流出したソースコードを GitHub に公開した人が著作権違反を回避した方法がヤバすぎ

LostMyCode・読了目安：2〜3分

---

3月31日、AnthropicのAIコーディングツール「Claude Code」の**全ソースコード**が突如としてネット上に流出しました。

原因はなんと、npmパッケージに含まれていた **.map（ソースマップ）ファイル**。

[![image.png](img1.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2F42469e66-ac0a-4fca-85f2-e0b5a04dbcc9.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=b5fafc0eb37b0d8a6e7fe73cd22a80ab)

Bunでビルドしたときにデフォルトで生成されるソースマップに、元のTypeScriptソースが丸ごと埋め込まれていたのです。

こうしてソースマップ経由でソースコードが流出しました。しかし、ヤバいのはここからです。

### [](chrome-extension://ecabifbgmdmgdllomnfinbmaellmclnh/data/reader/template.html#%E6%B5%81%E5%87%BA%E5%8D%B3%E3%83%90%E3%83%83%E3%82%AF%E3%82%A2%E3%83%83%E3%83%97dmca%E9%80%A3%E7%99%BA)流出→即バックアップ→DMCA連発

最初に流出を報告したのはFried_rice氏。

公開されたZIP（src.zip）には、Claude Codeのアーキテクチャ全体から、システムプロンプト、ツール群、未公開機能のフラグ（KAIROS、BUDDY、ULTRAPLANなど）、果てはUndercover Modeまで、何もかも入っていました。

すぐにrealsigridjin氏がGitHubにバックアップを作成しました。

[![image.png](img2.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2F6878eca2-c538-4094-9b62-0619e2d88413.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=eae4c76b7401f3b2a3e7534aecdae60b)

しかしAnthropic側は即座に動き、**DMCAに基づく削除要請**を連発。  
オリジナルのコードをそのまま公開していたリポジトリは次々と削除されていきました。  
「著作権侵害なんだから当然」。ここまでは普通の話です。

### [](chrome-extension://ecabifbgmdmgdllomnfinbmaellmclnh/data/reader/template.html#%E3%81%9D%E3%81%93%E3%81%A7%E5%BD%BC%E3%81%8C%E3%81%A8%E3%81%A3%E3%81%9F%E8%A1%9D%E6%92%83%E3%81%AE%E5%9B%9E%E9%81%BF%E7%AD%96)そこで彼がとった衝撃の回避策

ところが、realsigridjin氏が取った次の行動は**完全に規格外**でした。

**同じリポジトリをPythonで丸ごと書き直し、再公開したのです。**

- 元：TypeScript（Anthropicの公式コードそのもの）
- 新：Python（Codex／oh-my-codexを使ってAIが自動変換・再実装）

[![image.png](img3.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2F2ad3f7d2-dfa6-4e8a-8d79-eb8456b6e9d2.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=ce5a4c4746e57382deaf57437f7b5c90)

彼が作ったリポジトリは、**機能はほぼ同じ**なのに、「著作権侵害ではない」と主張できる形になりました。（ここは賛否が分かれそうですが、少なくともまだ削除されていません）

しかも、書き直しは**数時間で完了**。AIエージェントに「Claude CodeをPythonで再実装せよ」と指示しただけで済んだと言われています。

[![image.png](img4.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2Fcfb54e51-2c26-42b8-a93a-0eb9689265bd.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=43cc94985189643139970dac655710ea)

Gergely Orosz氏（＠GergelyOrosz）が的確に指摘した通りです。

> 「copyright does not protect derived works. Rewriting TypeScript code in Python means copyright no longer applies.」

（著作権は「派生作品」を保護しない。TypeScriptのコードをPythonで書き直せば、著作権は適用されなくなる）

### [](chrome-extension://ecabifbgmdmgdllomnfinbmaellmclnh/data/reader/template.html#%E3%81%AA%E3%81%9C%E3%81%93%E3%82%8C%E3%81%A7%E8%91%97%E4%BD%9C%E6%A8%A9%E9%81%95%E5%8F%8D%E3%82%92%E5%9B%9E%E9%81%BF%E3%81%A7%E3%81%8D%E3%82%8B%E3%81%AE%E3%81%8B)なぜこれで著作権違反を回避できるのか？

[![image.png](img5.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2Ff9bf1087-6f7c-4c73-8726-ee8f6a584eab.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=341f54032d67477eaf912f28c0f25c6f)

著作権法の基本原則は、**「表現」は保護するが、「アイデア・機能・アルゴリズム」は保護しない**というものです。

- 同じロジックを別の言語でゼロから書き直す＝「表現が違う」
- AIが自動変換したとしても、人間が「仕様を見て再実装した」と主張できる

つまり「翻訳版」や「別言語への移植版」は、**法的にはグレーゾーンのど真ん中**ですが、**実務上はDMCAに基づく削除要請が非常に通りにくい**のです。  
実際、このPython版は今も生き残っていて、スター数も爆速で伸び続けています。

Anthropicにとっては最悪の展開です。

- DMCAに基づく削除要請で元のコードを消しても「Python版」が残る
- 消そうとすれば「AIが作った派生作品まで著作権で縛るのか？」という大論争を巻き起こす
- 自分たちが作っているClaude Codeのようなツールの存在意義そのものを脅かす

補足：**ただし、「ゼロから」が重要です。**

元のコードを直接見てコピー＆ペーストしたり、構造を細かくまねたりすると、翻案権の侵害にあたる可能性があります。単なる「翻訳」や機械的な置き換えでは、表現の類似性が争点になります。

### [](chrome-extension://ecabifbgmdmgdllomnfinbmaellmclnh/data/reader/template.html#%E3%81%93%E3%82%8C%E3%81%8C%E6%84%8F%E5%91%B3%E3%81%99%E3%82%8Bai%E6%99%82%E4%BB%A3%E3%81%AE%E8%91%97%E4%BD%9C%E6%A8%A9%E5%B4%A9%E5%A3%8A)これが意味する「AI時代の著作権崩壊」

[![image.png](img6.webp)](https://qiita-user-contents.imgix.net/https%3A%2F%2Fqiita-image-store.s3.ap-northeast-1.amazonaws.com%2F0%2F576748%2F74c512eb-3e22-4e2f-bd68-d869ac7cc6d2.png?ixlib=rb-4.0.0&auto=format&gif-q=60&q=75&s=9109b877e5c59f42b953c7da5f2a0888)

この一件で明らかになったのは、非公開のソースコードを守るのは、もはや難しい時代になったということです。

- AIエージェントを使えば、57MBのTypeScriptを数時間でPythonに変換できる
- 言語を変えるだけで「著作権侵害ではない」と主張できる（とはいえ、ここは怪しい）
- 世界中の開発者が「流出→即リライト→公開」という流れを覚えてしまった

もはや「ソースコードを隠しておく」こと自体が、難しくなりつつあります。  
Anthropicがどれだけ安全第一を掲げようと、**npmへの公開時に一度ミスをすれば全ソースがさらされ、AIが一瞬で合法クローンを生み出す**時代が来てしまったのです。

### [](chrome-extension://ecabifbgmdmgdllomnfinbmaellmclnh/data/reader/template.html#%E6%9C%80%E5%BE%8C%E3%81%AB)最後に

＠realsigridjin氏の行動は、まさに「ヤバすぎ」。  
法的にはギリギリ、倫理的には超攻めていて、技術的には天才的。  
しかも、彼女が「Anthropicから訴えられるかも」と心配したからやった、というオチまで完璧です。

これが2026年の現実なんだな、と。  
Claude Codeの流出は単なる事故ではなく、**AIが著作権というルールを壊し始めた瞬間**だったのかもしれません。

追記  
4月1日現在、彼のリポジトリ instructkr/claw-code はまだ削除されていません。今後どうなるのか、注目です。

----

# GitHubのREADME

**⭐ 公開からわずか2時間で5万スターを突破。史上最速のリポジトリ ⭐**

[![スター数の推移](img7.svg)](https://star-history.com/#instructkr/claw-code&Date)

[![Claw](img8.jpeg)](https://github.com/ultraworkers/claw-code/blob/main/assets/clawd-hero.jpeg)
**⭐ 公開からわずか2時間で5万スターを突破。史上最速のリポジトリ ⭐**
**流出したClaw Codeのアーカイブを保存するだけでなく、より良いハーネスツールを作る**

[![GitHubでスポンサーになる](img9.svg)](https://github.com/sponsors/instructkr)

重要

[`dev/rust`](https://github.com/instructkr/claw-code/tree/dev/rust) ブランチで**Rustへの移植を進めています**。本日中にmainブランチへマージされる予定です。Rust版では、より高速でメモリ安全なハーネスのランタイムを目指しています。これがプロジェクトの決定版になる予定です。どうぞお楽しみに。

> この取り組みが役に立ったら、オープンソースのハーネス開発に関する研究を続けられるよう、[GitHubで @instructkr のスポンサーになる](https://github.com/sponsors/instructkr)ことをご検討ください。

---

## Rust版

[](https://github.com/ultraworkers/claw-code/tree/main#rust-port)

`rust/` 配下のRustワークスペースが、このプロジェクトをシステムプログラミング言語に移植した現行版です。

現在は以下のクレートが含まれています。

- `crates/api-client` — プロバイダーの抽象化、OAuth、ストリーミングに対応したAPIクライアント
- `crates/runtime` — セッション状態の管理、コンテキストの圧縮、MCPのオーケストレーション、プロンプトの組み立て
- `crates/tools` — ツールのマニフェスト定義と実行フレームワーク
- `crates/commands` — スラッシュコマンド、スキルの検出、設定の確認
- `crates/plugins` — プラグインモデル、フックのパイプライン、同梱プラグイン
- `crates/compat-harness` — アップストリームのエディター連携用の互換レイヤー
- `crates/claw-cli` — 対話型REPL、Markdownのレンダリング、プロジェクトのセットアップと初期化

Rust版のビルド方法：

```shell
cd rust
cargo build --release
```

## 事の発端

[](https://github.com/ultraworkers/claw-code/tree/main#backstory)

2026年3月31日の午前4時、スマホに通知が鳴りやまなくて目が覚めました。Claw Codeのソースコードが流出し、開発者コミュニティは大騒ぎ。韓国にいる彼女は、僕がそのコードを自分のマシンに置いているだけで、元の開発元から訴えられるんじゃないかと本気で心配していました。そこで、追い込まれたエンジニアなら誰でもやることをしました。腰を据えて主要機能をゼロからPythonに移植し、日が昇る前にプッシュしたのです。

この作業は最初から最後まで、[@bellman_ych](https://x.com/bellman_ych) が作った [oh-my-codex（OmX）](https://github.com/Yeachan-Heo/oh-my-codex) で進めました。OmXはOpenAIのCodex（[@OpenAIDevs](https://x.com/OpenAIDevs)）の上に構築されたワークフローレイヤーです。コードの並列レビューには `$team` モードを、アーキテクトレベルの検証を挟みながら処理を繰り返すのには `$ralph` モードを使いました。元のハーネスの構造を読み解くところから、テスト付きで動作するPythonのコード一式を仕上げるところまで、移植作業全体をOmXで取り仕切りました。

こうしてできたのが、非公開のソースコードを一切コピーせず、Claw Codeのエージェントハーネスの設計パターンを取り入れた、クリーンルーム方式のPython版です。今はOmXの作者である [@bellman_ych](https://x.com/bellman_ych) 本人と協力して、さらに開発を進めています。Python版の土台はすでにできていて、ちゃんと動きます。でも、まだ始まったばかりです。**もっと多くのことができるバージョンを開発中です。お楽しみに。**

Rust版の開発には、[oh-my-codex (OmX)](https://github.com/Yeachan-Heo/oh-my-codex)と[oh-my-opencode (OmO)](https://github.com/code-yeongyu/oh-my-openagent)の両方を使いました。OmXはプロジェクトのひな型づくりやオーケストレーション、アーキテクチャの方針決めを主導し、OmOは後半の実装を加速させ、検証を支援しました。

[https://github.com/instructkr/claw-code](https://github.com/instructkr/claw-code)

[![ツイートのスクリーンショット](img10.png)](https://github.com/ultraworkers/claw-code/blob/main/assets/tweet-screenshot.png)

## 熱心なClaw Codeファンへ：開発者が『ウォール・ストリート・ジャーナル』に登場

[](https://github.com/ultraworkers/claw-code/tree/main#the-creators-featured-in-wall-street-journal-for-avid-claw-code-fans)

私は以前から、**ハーネスエンジニアリング**に強い関心を持っています。エージェントシステムがどのようにツールをつなぎ、タスクを調整し、実行時のコンテキストを管理するのかを研究する分野です。最近になって急に興味を持ったわけではありません。今月初めには『ウォール・ストリート・ジャーナル』が私の取り組みを取り上げ、こうしたシステムを積極的に使い込んできたパワーユーザーの一人として紹介してくれました。

> ソウルでの夕食会に参加したAIスタートアップ勤務のSigrid Jinは、昨年、一人でClaw Codeのトークンを250億も使った。当時は利用制限が今より緩く、初期の熱心なユーザーはごくわずかな費用で数百億トークンを使うことができた。
> 
> Claw Codeに数え切れないほどの時間を費やしてきたJinだが、特定のAI開発企業に肩入れしているわけではない。ツールにはそれぞれ得手不得手があるという。推論ならCodexのほうが得意だが、Claw Codeはよりすっきりしていて共有しやすいコードを書く。
> 
> 2月、JinはClaw Codeの1歳の誕生日パーティーに参加するため、サンフランシスコに飛んだ。会場では、参加者がChernyと情報交換をしようと列を作っていた。参加者の中には、患者が必要な医療を受けられるよう案内するアプリを作ったベルギーの現役の循環器内科医や、Claw Codeを使って建築許可の承認を自動化するツールを作ったカリフォルニア州の弁護士もいた。
> 
> 「みんなで成果を持ち寄る会みたいなものでした」とJinは語った。「弁護士も、医師も、歯科医師もいました。みんな、ソフトウェア開発の経験はなかったんです」
> 
> — 『ウォール・ストリート・ジャーナル』、2026年3月21日、[_「暮らしのすべてを自動化する、1兆ドル規模の競争」_](https://lnkd.in/gs9td3qd)

[![ウォール・ストリート・ジャーナルの掲載記事](img11.webp)](https://github.com/ultraworkers/claw-code/blob/main/assets/wsj-feature.png)