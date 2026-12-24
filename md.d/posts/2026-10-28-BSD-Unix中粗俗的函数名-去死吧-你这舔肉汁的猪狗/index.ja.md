# BSD Unixの下品な関数名：くたばれ、この肉汁すすりの豚犬め！

1987年ごろ、カリフォルニア大学バークレー校のコンピュータシステム研究グループがBSD Unixを開発していたころのこと。あるプログラマーが、とんでもなく口の悪い関数名をつけた。`die_you_gravy_sucking_pig_dog()`。直訳すれば「くたばれ、この肉汁すすりの豚犬め！」だ。

![悪口めいた名前のBSDシャットダウン関数が表示されたコードウィンドウ](img1.png)

名前だけ聞くと誰かに悪態をついているようだが、やっていることは至ってまっとうだ。システムをシャットダウンするか、再起動する。シャットダウンのカウントダウンがゼロになると、まずシステムログに、誰がシャットダウンや再起動を指示したのかを記録する。次にASCIIのベル文字 `\007` を2つ送って端末のベルを2回鳴らし、「お迎えの時間」が来たことを告げる。そして、いよいよシャットダウンなり再起動なりを実行する。

ただし、ユーザーが `-k` オプション（`killflg`）を指定して、いわゆる「just kidding（冗談だよ）」モードにすると、実際にはシャットダウンしない。ベルが2回鳴ったあと、画面に「but you'll have to do it yourself」、つまり「でも、あとは自分でやってくれ」と表示される。

この関数名には、「ひと言も断らずに俺のマシンを落とす」ようなやつへの作者の軽蔑が隠しようもなくにじみ出ている。ああそうか、シャットダウンするって？　だったらくたばれ、この肉汁すすりの豚犬め！

🔚

```c
die_you_gravy_sucking_pig_dog()
{
	syslog(LOG_NOTICE, "%s by %s: %s",
	    doreboot ? "reboot" : dohalt ? "halt" : "shutdown", whom, mbuf);
	(void)sleep(2);

	printf("\r\nSystem shutdown time has arrived\007\007\r\n");
	if (killflg) {
		printf("\rbut you'll have to do it yourself\r\n");
		finish();
	}
	if (dofast)
		doitfast();
	if (doreboot) {
		execle(REBOOT, "reboot", "-l", nosync, 0);
		syslog(LOG_ERR, "shutdown: can't exec %s: %m.", REBOOT);
		perror("shutdown");
	}
	else if (dohalt) {
		execle(HALT, "halt", "-l", nosync, 0);
		syslog(LOG_ERR, "shutdown: can't exec %s: %m.", HALT);
		perror("shutdown");
	}
	(void)kill(1, SIGTERM);		/* to single user */
	finish();
}
```