ゲーム

https://en.wikipedia.org/wiki/Vampire:_The_Masquerade_%E2%80%93_Redemption

# 苦情はすべて /dev/null までお願いします

## オタクジョークから学んだコンピューター科学の豆知識
https://medium.com/@ishitasinha/please-send-all-complaints-to-dev-null-557e3fb3b40e

このあいだ、普段は主に Bash スクリプトを書いている友人と話していた。コロナ禍が続くなか、彼は髪をド派手なピンクに染めることにしたらしい。Instagram に投稿した写真には、こんなキャプションがついていた。「苦情はすべて /dev/null までお願いします」。

私もコンピューターエンジニアなのに、このジョークにはさっぱりピンとこなかった。そこで、そもそも /dev/null って何なのか調べてみた。Instagram のノリについていきたい、という妙な動機だったけど、まあ、知識は知識だ！

## Ishita Sinha の記事をメールで受け取る

Medium に無料登録すると、この著者の新着記事を受け取れます。

購読する

さて、あの一言がどういう意味なのか、さっそく見てみよう。

1. UNIX や UNIX 系のシステムでは、バッファリングを行わない仮想デバイス、つまり特殊ファイルを指す。
2. 不要な出力ストリームを捨てるのに使う。出力ストリームにとってのブラックホールみたいなもので、ここに書き込んだものは永久に消え、二度とお目にかかれない。
3. ファイルを空にするのにも使える。空にしたファイルを読み込むと、すぐに EOF（ファイルの終端）に達する。
4. ファイルサイズは常に 0 で、作成時刻はシステムの起動時刻と同じ。
5. リダイレクト演算子「>」と組み合わせて、次のように使える。

![端末に日時が表示され、date の出力を /dev/null にリダイレクトすると何も表示されない](img1.png)

コード例

というわけで、今回はここまで。これで、[https://wiki.c2.com/?DevNull](https://wiki.c2.com/?DevNull=) から拾ってきた下の漫画みたいな /dev/null ジョークも、次からはわかるはず。

Enter キーを押すか、画像をクリックすると原寸大で表示できます

![漫画では、宇宙人が見守るなか、ワームホールが /dev/null に送られたビットを吐き出し、山を作っている](img2.webp)

## Wikipedia

# ヌルデバイス

出典：フリー百科事典『ウィキペディア（Wikipedia）』

エレクトロポップバンドについては、[Null Device](https://en.wikipedia.org/wiki/Null_Device "Null Device")を参照。

[/dev/zero](https://en.wikipedia.org/wiki//dev/zero "/dev/zero")とは異なります。

一部の[オペレーティングシステム](https://en.wikipedia.org/wiki/Operating_system "Operating system")では、**ヌルデバイス**は、書き込まれたデータをすべて破棄しながら、書き込みは成功したと報告する[デバイスファイル](https://en.wikipedia.org/wiki/Device_file "Device file")である。このデバイスは、[Unix](https://en.wikipedia.org/wiki/Unix "Unix")および[Unix 系](https://en.wikipedia.org/wiki/Unix-like "Unix-like")システムでは `/dev/null`、[TOPS-20](https://en.wikipedia.org/wiki/TOPS-20 "TOPS-20") では `NUL:`、[CP/M](https://en.wikipedia.org/wiki/CP/M "CP/M") や [DOS](https://en.wikipedia.org/wiki/DOS "DOS") では `NUL`（内部名は `\DEV\NUL`）と呼ばれる。[OS/2](https://en.wikipedia.org/wiki/OS/2 "OS/2") および新しい [Windows](https://en.wikipedia.org/wiki/Windows "Windows") では `nul`[[1]](https://en.wikipedia.org/wiki/Null_device#cite_note-1)（[Windows NT](https://en.wikipedia.org/wiki/Windows_NT "Windows NT") での内部名は `\Device\Null`）、[Amiga](https://en.wikipedia.org/wiki/Amiga "Amiga") の OS では `NIL:`、[[2]](https://en.wikipedia.org/wiki/Null_device#cite_note-2) [OpenVMS](https://en.wikipedia.org/wiki/OpenVMS "OpenVMS") では `NL:` である。[[3]](https://en.wikipedia.org/wiki/Null_device#cite_note-3) [Windows PowerShell](https://en.wikipedia.org/wiki/Windows_Powershell "Windows Powershell") では `$null` がこれに相当する。[[4]](https://en.wikipedia.org/wiki/Null_device#cite_note-4) ヌルデバイスを読み込む[プロセス](https://en.wikipedia.org/wiki/Process_\(computing\) "Process (computing)")にはデータが一切渡されず、ただちに [EOF](https://en.wikipedia.org/wiki/End-of-file "End-of-file") が返る。[[5]](https://en.wikipedia.org/wiki/Null_device#cite_note-uxman-5) IBM のオペレーティングシステムである [DOS/360 とその後継](https://en.wikipedia.org/wiki/DOS/360_and_successors "DOS/360 and successors")[[a]](https://en.wikipedia.org/wiki/Null_device#cite_note-6)および [OS/360 とその後継](https://en.wikipedia.org/wiki/OS/360_and_successors "OS/360 and successors")[[b]](https://en.wikipedia.org/wiki/Null_device#cite_note-7)では、この種のファイルを [JCL](https://en.wikipedia.org/wiki/Job_control_language "Job control language") で `DD DUMMY` として割り当てる。

プログラマーの俗語、とりわけ Unix 界隈では、[ビットバケツ](https://en.wikipedia.org/wiki/Bit_bucket "Bit bucket")[[6]](https://en.wikipedia.org/wiki/Null_device#cite_note-8)や[ブラックホール](https://en.wikipedia.org/wiki/Black_hole_\(networking\) "Black hole (networking)")と呼ばれることもある。

## 歴史

[Version 4 Unix](https://en.wikipedia.org/wiki/Version_4_Unix "Version 4 Unix") では、/dev/null は空の通常ファイルとして記載されている。[[7]](https://en.wikipedia.org/wiki/Null_device#cite_note-9)

[Version 5 Unix](https://en.wikipedia.org/wiki/Version_5_Unix "Version 5 Unix") のマニュアルには、現在と同じ動作をする /dev/null デバイスが記載されている。[[8]](https://en.wikipedia.org/wiki/Null_device#cite_note-10)

## 用途

ヌルデバイスは通常、プロセスの不要な出力[ストリーム](https://en.wikipedia.org/wiki/Stream_\(computing\) "Stream (computing)")を捨てたり、入力ストリームに渡す空の[ファイル](https://en.wikipedia.org/wiki/Computer_file "Computer file")の代わりに使ったりする。一般には[リダイレクト](https://en.wikipedia.org/wiki/Redirection_\(computing\) "Redirection (computing)")を使う。たとえば `tar -c -f /dev/null "example directory"` とすれば、[TAR アーカイブユーティリティ](https://en.wikipedia.org/wiki/Tar_\(computing\) "Tar (computing)")を試しに実行し、実際にファイルを書き出さずにエラーが出るかどうかを確認できる。

`/dev/null` デバイスは[特殊ファイル](https://en.wikipedia.org/wiki/Device_file#Character_devices "Device file")であって[ディレクトリ](https://en.wikipedia.org/wiki/Directory_\(file_systems\) "Directory (file systems)")ではない。そのため、Unix の `[mv](https://en.wikipedia.org/wiki/Mv_\(Unix\) "Mv (Unix)")` コマンドでファイルやディレクトリを丸ごとその中に移動することはできない。

`[cat](https://en.wikipedia.org/wiki/Cat_\(command\) "Cat (command)") /dev/null` は `[:](https://en.wikipedia.org/wiki/True_and_false_\(commands\)#Null_smileys "True and false (commands)")` で置き換えられる場合がある。

## コンピューター文化での言及

ヌルデバイスは、Unix プログラマーの[専門用語](https://en.wikipedia.org/wiki/Jargon "Jargon")や[比喩](https://en.wikipedia.org/wiki/Metaphor "Metaphor")の定番ネタである。たとえば「苦情は `/dev/null` までお願いします」「メールが `/dev/null` にアーカイブされた」「`/dev/null` にリダイレクトしてやる」は、それぞれ「苦情は送るだけ無駄」「メールが消された」「あっちへ行け」を冗談めかして言ったものだ。[iPhone Dev Team](https://en.wikipedia.org/wiki/IPhone_Dev_Team "IPhone Dev Team") は、寄付を受け付けていないという意味で「寄付は `/dev/null` まで」とよく言っている。[[9]](https://en.wikipedia.org/wiki/Null_device#cite_note-11) 同じような言葉遊びで「デイブ（またはデビン）・ヌル」という架空の人名を使い、「苦情はデイブ・ヌルまで」などと言うこともある。[[10]](https://en.wikipedia.org/wiki/Null_device#cite_note-Goodman_2004_p._170-12) 1996年には、[レオ・ラポート](https://en.wikipedia.org/wiki/Leo_Laporte "Leo Laporte")が MSNBC のコンピューター・テクノロジー番組 _[The Site](https://en.wikipedia.org/wiki/The_Site "The Site")_ 向けに、[バーチャルリアリティ](https://en.wikipedia.org/wiki/Virtual_reality "Virtual reality")のアニメーションキャラクター、[Dev Null](https://en.wikipedia.org/wiki/Dev_Null "Dev Null") を生み出した。Dev/null は、コンピューターゲーム [Vampire: The Masquerade – Redemption](https://en.wikipedia.org/wiki/Vampire:_The_Masquerade_%E2%80%93_Redemption "Vampire: The Masquerade – Redemption") に登場する吸血鬼ハッカーの名前でもある。チタン製の [PowerBook G4](https://en.wikipedia.org/wiki/PowerBook_G4 "PowerBook G4") の2002年の広告には、「ほかの UNIX マシンを /dev/null 送りにする」とある。[[11]](https://en.wikipedia.org/wiki/Null_device#cite_note-macnn-13)

ヌルデバイスは技術系ジョークでもおなじみの題材だ。[[12]](https://en.wikipedia.org/wiki/Null_device#cite_note-14) たとえば「システムの `/dev/null` の使用率がすでに 98% に達しています」とユーザーに警告する、といった具合である。[ドイツ](https://en.wikipedia.org/wiki/Germany "Germany")の雑誌 _[c't](https://en.wikipedia.org/wiki/C%27t "C't")_ は、1995年の[エイプリルフール](https://en.wikipedia.org/wiki/April_Fools%27_Day "April Fools' Day")号で、入力データを内蔵 [LED](https://en.wikipedia.org/wiki/Light-emitting_diode "Light-emitting diode") の明滅に変換し、[効率よく廃棄](https://en.wikipedia.org/wiki/Entropy "Entropy")できるという、改良型の `/dev/null` [チップ](https://en.wikipedia.org/wiki/Integrated_circuit "Integrated circuit")を紹介した。

Dev/Null は、エレクトロニック・ダンス・ミュージックのプロデューサーで、ジャングルの DJ としても活動する人物の名義でもある。[[13]](https://en.wikipedia.org/wiki/Null_device#cite_note-15)


# ヌルデバイス

出典：フリー百科事典『ウィキペディア（Wikipedia）』

エレクトロポップバンドについては、[Null Device](https://en.wikipedia.org/wiki/Null_Device "Null Device")を参照。

[/dev/zero](https://en.wikipedia.org/wiki//dev/zero "/dev/zero")とは異なります。

一部の[オペレーティングシステム](https://en.wikipedia.org/wiki/Operating_system "オペレーティングシステム")では、**ヌルデバイス**という[デバイスファイル](https://en.wikipedia.org/wiki/Device_file "デバイスファイル")がある。書き込まれたデータはすべて捨てるが、書き込み自体は成功したと報告する。[Unix](https://en.wikipedia.org/wiki/Unix "Unix")および[Unix系](https://en.wikipedia.org/wiki/Unix-like "Unix系")システムでは `/dev/null`、[CP/M](https://en.wikipedia.org/wiki/CP/M "CP/M")や[DOS](https://en.wikipedia.org/wiki/DOS "DOS")では `NUL:`（[TOPS-20](https://en.wikipedia.org/wiki/TOPS-20 "TOPS-20")を参照）または `NUL`（内部名は `\DEV\NUL`）、[OS/2](https://en.wikipedia.org/wiki/OS/2 "OS/2")や比較的新しい[Windows](https://en.wikipedia.org/wiki/Windows "Windows")では `nul`[[1]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-1)（[Windows NT](https://en.wikipedia.org/wiki/Windows_NT "Windows NT")での内部名は `\Device\Null`）、[Amiga](https://en.wikipedia.org/wiki/Amiga "Amiga")のOSでは `NIL:`、[[2]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-2) [OpenVMS](https://en.wikipedia.org/wiki/OpenVMS "OpenVMS")では `NL:` と呼ばれる。[[3]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-3) [Windows PowerShell](https://en.wikipedia.org/wiki/Windows_Powershell "Windows PowerShell")では `$null` がこれに相当する。[[4]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-4) どの[プロセス](https://en.wikipedia.org/wiki/Process_\(computing\) "プロセス（コンピューティング）")が読み出しても、データは一切返らず、ただちに[EOF](https://en.wikipedia.org/wiki/End-of-file "ファイル終端")になる。[[5]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-uxman-5) IBMのOSでは、[DOS/360とその後継](https://en.wikipedia.org/wiki/DOS/360_and_successors "DOS/360とその後継")[[a]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-6)でも[OS/360とその後継](https://en.wikipedia.org/wiki/OS/360_and_successors "OS/360とその後継")[[b]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-7)でも、このようなファイルの割り当てには[JCL](https://en.wikipedia.org/wiki/Job_control_language "ジョブ制御言語")で `DD DUMMY` を指定する。

プログラマーの間では、特にUnix界隈で、[ビットバケツ](https://en.wikipedia.org/wiki/Bit_bucket "ビットバケツ")[[6]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-8)や[ブラックホール](https://en.wikipedia.org/wiki/Black_hole_\(networking\) "ブラックホール（ネットワーク）")と呼ばれることもある。

## 歴史

[Version 4 Unix](https://en.wikipedia.org/wiki/Version_4_Unix "Version 4 Unix")では、/dev/null は空の通常ファイルとして説明されている。[[7]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-9)

[Version 5 Unix](https://en.wikipedia.org/wiki/Version_5_Unix "Version 5 Unix")のマニュアルには、現在と同じ動作をする /dev/null デバイスが記載されている。[[8]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-10)

## 使い方

ヌルデバイスは、プロセスの不要な出力[ストリーム](https://en.wikipedia.org/wiki/Stream_\(computing\) "ストリーム（コンピューティング）")を捨てたり、入力ストリームに空の[ファイル](https://en.wikipedia.org/wiki/Computer_file "コンピューターファイル")を手軽に与えたりするのに使われる。通常は[リダイレクト](https://en.wikipedia.org/wiki/Redirection_\(computing\) "リダイレクト（コンピューティング）")で行う。たとえば `tar -c -f /dev/null "example directory"` とすれば、実際にファイルを作らずに[TARアーカイブユーティリティ](https://en.wikipedia.org/wiki/Tar_\(computing\) "tar（コンピューティング）")を試しに実行し、エラーが出ないか確認できる。

`/dev/null` は[特殊ファイル](https://en.wikipedia.org/wiki/Device_file#Character_devices "デバイスファイル")であって[ディレクトリ](https://en.wikipedia.org/wiki/Directory_\(file_systems\) "ディレクトリ（ファイルシステム）")ではない。そのため、Unixの `[mv](https://en.wikipedia.org/wiki/Mv_\(Unix\) "mv（Unix）")` コマンドでファイルやディレクトリを丸ごとその中に移動することはできない。

`[cat](https://en.wikipedia.org/wiki/Cat_\(command\) "cat（コマンド）") /dev/null` は `[:](https://en.wikipedia.org/wiki/True_and_false_\(commands\)#Null_smileys "trueとfalse（コマンド）")` で置き換えられる。

## コンピューター文化のなかのヌルデバイス

Unixプログラマーの間では、ヌルデバイスは技術系の[業界用語](https://en.wikipedia.org/wiki/Jargon "業界用語")や[比喩](https://en.wikipedia.org/wiki/Metaphor "比喩")の定番ネタだ。「苦情は `/dev/null` まで」「メールは `/dev/null` に保管された」「`/dev/null` にリダイレクトしろ」といった具合で、それぞれ「苦情なんて送らなくていい」「メールは消された」「あっち行け」を冗談めかして言ったものだ。[iPhone Dev Team](https://en.wikipedia.org/wiki/IPhone_Dev_Team "iPhone Dev Team")がよく使う「寄付は `/dev/null` へ」も、寄付は受け付けていないという意味である。[[9]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-11) 「デイブ・ヌル（またはデヴィン・ヌル）」という架空の人名も、「苦情はデイブ・ヌルまで」のように、同じような冗談に使われることがある。[[10]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-Goodman_2004_p._170-12) 1996年には、[レオ・ラポート](https://en.wikipedia.org/wiki/Leo_Laporte "レオ・ラポート")がMSNBCのコンピューター・技術番組_[The Site](https://en.wikipedia.org/wiki/The_Site "The Site")_向けに制作した、[バーチャルリアリティ](https://en.wikipedia.org/wiki/Virtual_reality "バーチャルリアリティ")上のアニメーションキャラクターに[Dev Null](https://en.wikipedia.org/wiki/Dev_Null "Dev Null")という名前がつけられた。コンピューターゲーム[Vampire: The Masquerade – Redemption](https://en.wikipedia.org/wiki/Vampire:_The_Masquerade_%E2%80%93_Redemption "Vampire: The Masquerade – Redemption")にも、Dev/nullという名の吸血鬼ハッカーが登場する。2002年のチタン製[PowerBook G4](https://en.wikipedia.org/wiki/PowerBook_G4 "PowerBook G4")の広告には、「ほかのUNIXマシンは /dev/null 行き」とある。[[11]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-macnn-13)

ヌルデバイスは技術系ジョークの格好の題材でもある。[[12]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-14) たとえば、ユーザーに「システムの `/dev/null` はすでに使用率98%です」と警告する、といった具合だ。[ドイツ](https://en.wikipedia.org/wiki/Germany "ドイツ")の雑誌_[c't](https://en.wikipedia.org/wiki/C%27t "C't")_は、1995年の[エイプリルフール](https://en.wikipedia.org/wiki/April_Fools%27_Day "エイプリルフール")号で、改良型の `/dev/null` [チップ](https://en.wikipedia.org/wiki/Integrated_circuit "集積回路")を紹介した。入力データを内蔵[LED](https://en.wikipedia.org/wiki/Light-emitting_diode "発光ダイオード")の明滅に変え、[効率よく捨てる](https://en.wikipedia.org/wiki/Entropy "エントロピー")という代物だ。

Dev/Nullは、エレクトロニック・ダンス・ミュージックのプロデューサー兼ジャングルDJの名義でもある。[[13]](https://en.wikipedia.org/wiki/Null_device?utm_source=chatgpt.com#cite_note-15)


# [なぜ /dev/null という名前になったのか？](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that)

質問：8年11か月前

更新：[3年4か月前](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?lastactivity "2022-07-22 16:27:21Z")

閲覧数：920回

12

[](https://unix.stackexchange.com/posts/332906/timeline)

ヌルデバイスの由来を調べています。なぜ、たとえば `/dev/empty` ではなく、`/dev/null` と名づけられたのでしょうか？

[FreeBSDのマニュアルページ](https://www.freebsd.org/cgi/man.cgi?null\(4\))には「ヌルデバイスはAT&T UNIX Version 7で登場した」とありますが、そもそもなぜその名前が選ばれたのか、手がかりになる資料や記述が見つかりません。

もしその名前がもっと古いOSで使われていたのなら、元のデバイスがどう動いていたのか、そしてなぜ_その_名前が選ばれたのかを知りたいです。

- [devices](https://unix.stackexchange.com/questions/tagged/devices "「devices」タグが付いた質問を表示")
- [history](https://unix.stackexchange.com/questions/tagged/history "「history」タグが付いた質問を表示")

[共有](https://unix.stackexchange.com/q/332906/316247 "この質問への短い固定リンク")

[編集](https://unix.stackexchange.com/posts/332906/edit "この投稿を編集して改善")

フォロー

通報

[2016年12月30日 21:39に編集](https://unix.stackexchange.com/posts/332906/revisions "この投稿の編集履歴をすべて表示")

[

![Michael Homerのユーザーアバター](img3.png)

](https://unix.stackexchange.com/users/73093/michael-homer)

[Michael Homer](https://unix.stackexchange.com/users/73093/michael-homer)

78.9k　金バッジ17個　銀バッジ221個　銅バッジ239個

2016年12月26日 22:18に質問

[

![Giacomo Tesioのユーザーアバター](img4.png)

](https://unix.stackexchange.com/users/301/giacomo-tesio)

[Giacomo Tesio](https://unix.stackexchange.com/users/301/giacomo-tesio)

985　金バッジ1個　銀バッジ9個　銅バッジ19個

- [](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "このコメントは投稿に役立つ情報を補足しています")
    
    `/dev/null` は、POSIXで標準化されているごく少数のパス名の一つです。[Unix系ではないシステムでさえ、この名前を使っています](https://en.wikipedia.org/wiki/Null_device)（おそらく、Unixが先に使ったからでしょう）。
    
    – [Gilles 'SO- stop being evil'](https://unix.stackexchange.com/users/885/gilles-so-stop-being-evil "評判スコア: 866,012")
    
     [2016年12月26日 22:59にコメント](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com#comment586078_332906)
    
- 1
    
    [](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "このコメントは投稿に役立つ情報を補足しています")
    
    @Gilles なるほど。でも、なぜですか？ この名前がついた経緯は何なんでしょう？
    
    – [Giacomo Tesio](https://unix.stackexchange.com/users/301/giacomo-tesio "評判スコア: 985")
    
     [2016年12月27日 14:42にコメント](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com#comment586330_332906)
    
- 2
    
    [](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "このコメントは投稿に役立つ情報を補足しています")
    
    歴史的な経緯を尋ねる質問だと伝わりやすくなるよう、質問の核心だけを残して、ほかは削りました。意図が変わってしまったようなら、元に戻してください。
    
    – [Michael Homer](https://unix.stackexchange.com/users/73093/michael-homer "評判スコア: 78,928")
    
     [2016年12月30日 21:40にコメント](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com#comment588006_332906)
    
- 2
    
    [](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "このコメントは投稿に役立つ情報を補足しています")
    
    FreeBSDのマニュアルページは間違ってはいませんが、少し誤解を招く書き方です。`/dev/null` という名前のヌルデバイスは、1970年代半ばのVersion 6 Unixにすでにありました。（ちなみに、`/dev/zero` が追加されたのはずっと後です。）残念ながら、裏付けとなる資料は手元にありません。
    
    – [G-Man Says 'Reinstate Monica'](https://unix.stackexchange.com/users/80216/g-man-says-reinstate-monica "評判スコア: 24,058")
    
     [2017年1月1日 23:12にコメント](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com#comment588685_332906)
    
- [](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "このコメントは投稿に役立つ情報を補足しています")
    
    「Unixでは『常にブロックするファイル』を使ってシグナルを待てる」。実は、シグナルを待つためのシステムコールがすでにあります。`pause()` です。
    
    – [Mark Plotnick](https://unix.stackexchange.com/users/49439/mark-plotnick "評判スコア: 26,053")
    
     [2017年1月5日 15:52にコメント](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com#comment590481_332906)
    

[コメントを追加](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "コメントは、追加情報を求めたり、改善を提案したりするために使ってください。質問への回答はコメント欄では控えてください。")  |  [残り**3**件のコメントを表示](https://unix.stackexchange.com/questions/332906/why-was-dev-null-called-that?utm_source=chatgpt.com# "展開してこの投稿のすべてのコメントを表示します")

懸賞をかける


`null` という名前が選ばれたのは、[書き込まれたデータを何でも捨ててしまう](https://en.wikipedia.org/wiki/Null_device)からです。いわば、虚無に投げ込むようなもの。だから「ブラックホール」とも呼ばれます。

これは[キャラクタデバイス](https://www.kernel.org/doc/html/latest/admin-guide/devices.html)で、実際のメモリ領域にはつながっていないストリームです。ちょっと面白いことに、`mknod -m 666 /dev/null c 1 3` で[自分専用の `/dev/null` を作ることもできます](http://thelinuxstuff.blogspot.com.br/2012/08/how-do-you-create-devnull-device-and-use.html)。

また、[読み出そうとすると `EOF` が返ります](http://pubs.opengroup.org/onlinepubs/9699919799/basedefs/V1_chap10.html)。

「null」は「何もない」「値がない」といった意味です。

一方、「empty（空っぽ）」という言葉は、何かを入れる器があることを前提としています。器があってこそ「空っぽ」と言えるわけです。

コンピュータ科学では、ゼロも一つの値です。だから「何もない」を表す別の言葉が必要になります。たとえば「ヌルポインタ」は、実質的には何も指していないポインタです。

「/dev/null」は、いわば「無のデバイス」です。何かを跡形もなく消したければ、このデバイスに渡せばいいのです。

一方、/dev/empty に何かを渡したら、その「空っぽ」のデバイスはもう空っぽではありません。渡したものが入った器になってしまいます。