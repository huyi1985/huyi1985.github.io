# 1979年から発掘されたCコード：テキストが英語かどうか、どう見分ける？
発掘されたこのCコードは1979年ごろに書かれたもので、拡張子に頼らずファイルの種類を見分ける、初期の `file` コマンドのソースコードの一部だ。ここで定義されている `english(bp, n)` という関数は、長さ `n` のテキスト `bp` が英語かどうかを、統計的な特徴から判定する。

```c
// https://www.tuhs.org/cgi-bin/utree.pl?file=V7/usr/src/cmd/file.c
```

![文字や句読点を数えて英語を判定する、初期のfileコマンドのCコード](img1.png)

この関数は、次のような言語の統計的特徴に着目し、いくつかの単純な経験則でテキストが英語かどうかを見分ける。

* 母音字の割合
* 英語でよく使われる文字（e、t、a、i、o、n）の出現頻度
* 英語ではめったに使われない文字（v、j、k、q、x、z）の割合
* 句読点の使い方が自然かどうか、つまり直後に空白や改行が抜けていないか
* `<` や `>` など、シェルスクリプトではよく使われるが、自然言語ではあまり見かけない特殊記号の割合

「英語っぽい」テキストなら、そこそこの長さがあり、句読点の使い方もまともで、母音字が十分に多く、英語でおなじみの文字が幅を利かせているはずだ。コードみたいに妙な記号だらけではいけない。

```c
english (bp, n)
char *bp;
{
# define NASC 128
	int ct[NASC], j, vow, freq, rare;
	int badpun = 0, punct = 0;
	if (n<50) return(0); /* no point in statistics on squibs */
	for(j=0; j<NASC; j++)
		ct[j]=0;
	for(j=0; j<n; j++)
	{
		if (bp[j]<NASC)
			ct[bp[j]|040]++;
		switch (bp[j])
		{
		case '.': 
		case ',': 
		case ')': 
		case '%':
		case ';': 
		case ':': 
		case '?':
			punct++;
			if ( j < n-1 &&
			    bp[j+1] != ' ' &&
			    bp[j+1] != '\n')
				badpun++;
		}
	}
	if (badpun*5 > punct)
		return(0);
	vow = ct['a'] + ct['e'] + ct['i'] + ct['o'] + ct['u'];
	freq = ct['e'] + ct['t'] + ct['a'] + ct['i'] + ct['o'] + ct['n'];
	rare = ct['v'] + ct['j'] + ct['k'] + ct['q'] + ct['x'] + ct['z'];
	if (2*ct[';'] > ct['e']) return(0);
	if ( (ct['>']+ct['<']+ct['/'])>ct['e']) return(0); /* shell file test */
	return (vow*5 >= n-ct[' '] && freq >= 10*rare);
}
```