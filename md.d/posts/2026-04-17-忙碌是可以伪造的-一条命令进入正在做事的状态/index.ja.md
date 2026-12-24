# 忙しさは偽装できる。コマンドひとつで「作業中」に

オフィスでは、実はそれほど忙しくないのに、忙しい**ふり**をしなきゃいけないときがある。

キーボードをカタカタと鳴らし、ターミナルには文字がものすごい勢いで流れ、IDE、ブラウザー、チャットツールをひっきりなしに切り替える……

でも、この「仕事してます感」は、実は**ほとんど手間をかけずに再現できる**。忙しいふりすらしなくていい。**コマンドひとつ**で、あなたも仕事に追われててんてこ舞いの人になれるのだ。

`genact` はまさにそんなツールだ。**仕事がなくても、ターミナルの中に「作業」をでっち上げて**、いかにも忙しそうなプロに見せてくれる。

コマンドを1行打つだけで、数百ものソースファイルを抱える大規模プロジェクトのコンパイルが始まり、プログラミング言語のパッケージマネージャーが依存パッケージをインストールし始め、Webサーバーのログが次々と流れ出す……

![gccで大規模プロジェクトをコンパイルしているふり](img1.webp)

![RustプロジェクトでCargoが依存関係を処理する様子を再現](img2.webp)

でも実際のところ、genactは画面に文字列を出力しているだけで、それ以外は何もしていない。

今ならインストール不要で、ブラウザーからこのコマンドを試せる。`module` パラメーターの値を変えれば、作業内容も切り替えられる。たとえばこちら。🔗 https://svenstaro.github.io/genact/?module=uv。

選べる `module` は次のとおり：`ansible, bootlog, botnet, bruteforce, cargo, cc, composer, cryptomining, docker_build, docker_image_rm, download, julia, kernel_compile, memdump, mkinitcpio, rkhunter, simcity, terraform, uv, weblog, wpt`。

たかが「偽装」と侮るなかれ。genactはこういうところにけっこうこだわっている。たとえば**パッケージのバージョン番号をでっち上げる**ときも、単なる乱数で整数を選ぶのではなく、確率分布を使っている。

![指数分布とカイ二乗分布でパッケージのバージョン番号を生成するRustコード](img3.png)

```rust
pub fn gen_package_version(rng: &mut ThreadRng) -> String {
    let chi = ChiSquared::new(1.0).unwrap();   // 卡方分布
    let exp = Exp::new(2.0).unwrap();           // 指数分布

    format!("{major:.0}.{minor:.0}.{patch:.0}",
        major = exp.sample(rng),               // 主版本：指数分布
        minor = 10.0 * chi.sample(rng),        // 次版本：长尾分布
        patch = 10.0 * chi.sample(rng))        // 补丁：长尾分布
}
```

指数分布では値の多くが小さい範囲に集中するため、ソフトウェアのメジャーバージョン（`major`）はゆっくり上がっていく、という感覚にぴったり合う。一方、カイ二乗分布は裾が長く、マイナーバージョン（`minor`）やパッチ番号（`patch`）がまちまちのペースで進む様子を再現するのに向いている。

![カイ二乗分布と指数分布の特徴](img4.png)

`genact` が再現するのは数字だけではない。出力のリズムにも工夫がある。

本物のWebサーバーのログは、一定のペースで流れるわけではない。速くなったり遅くなったりする。トラフィックにはそもそも波があり、普段は静かでも、失敗したリクエストの再試行が大量に発生したり、クローラーが巡回してきたりすると、ログが一気に流れ出すからだ。

![ログの出力間隔のばらつきと集中的な出力を再現する、中国語のコメント付きRustコード](img5.png)

```rust
// 正常：10–1000ms 间隔
let mut line_sleep_length = rng.random_range(10..1000);
// 每次突发：10–50 条
let burst_lines = rng.random_range(10..50);

if burst_mode && count_burst_lines < burst_lines {
    // 突发模式：减少延迟时间，快速输出
    line_sleep_length = 30;
} else if count_burst_lines == burst_lines {
    // 突发模式结束，退出 burst
    burst_mode = false;
    count_burst_lines = 0;
} else if !burst_mode {
    // 正常阶段：5% 概率进入突发模式
    burst_mode = rng.random_bool(1.0 / 20.0);
}

print(line.to_string()).await;   // 输出日志
newline().await;                  // 换行
if burst_mode {
  count_burst_lines += 1;       // 只在突发模式时计数
}
csleep(line_sleep_length).await;  // 按模式延迟
```