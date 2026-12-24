# 1979年のUNIX V7、その1行のCコードに見るオブジェクト指向の多態性の真髄

1979年1月、ベル研究所は UNIX V7 をリリースした。

当時、オブジェクト指向プログラミング（OOP）は、まだ輪郭のぼんやりした学術的な概念にすぎなかった。Smalltalk-76 がゼロックスのパロアルト研究所（PARC）で頭角を現し始めたばかりで、C++ の登場は1985年まで待たなければならなかった。もっとも、C++ の生みの親である Bjarne Stroustrup は、すでにその前身となる「C with Classes」の開発に着手していた。

ところが、UNIX V7 のカーネルには、**わずか1行でオブジェクト指向の多態性の真髄を示す C コード**があった。

```c
(*cdevsw[major(dev)].d_ioctl)(dev, uap->cmd, uap->cmarg, fp->f_flag);
```

```c
// usr/sys/dev/tty.c:161

(*cdevsw[major(dev)].d_ioctl)(dev, uap->cmd, uap->cmarg, fp->f_flag);
 ^        ^          ^         ^
 |        |          |         |
 |        |          |         +-- 实际调用，传递参数
 |        |          +-- 取出函数指针
 |        +-- 提取主设备号作为数组`cdevsw`的索引
 +-- 函数指针解引用
```

![わずか1行の C コードに見るオブジェクト指向の多態性の真髄](img1.png)

この1行は、UNIX V7 で新たに追加されたシステムコール `ioctl()` のディスパッチ処理の中核だ。`ioctl()` は、端末モードの設定、ハードウェアの状態取得や動作制御など、デバイスファイルに対する固有の制御操作に使われる。**`class` も継承も仮想関数もない**時代に、素の C だけで、多態性をエレガントに実現している。

今日でいう「インターフェース」や「抽象基底クラス」にあたる「契約」は、`struct cdevsw` で定義されている。

```c
// usr/sys/h/conf.h:18

/*
 * Character device switch.
 */
extern struct cdevsw
{
	int	(*d_open)();
	int	(*d_close)();
	int	(*d_read)();
	int	(*d_write)();
	int	(*d_ioctl)();
	int	(*d_stop)();
	struct tty *d_ttys;
} cdevsw[];
```

![「インターフェース」にあたる `cdevsw`](img2.png)

「実装クラス」にあたるデバイスドライバは、これらの関数の実装を用意する必要がある。UNIX V7 では、`cdevsw[]` がグローバルなドライバテーブルになっている。

![2次元の関数ポインタテーブル](img3.png)

```c
// usr/sys/conf/c.c:40

struct cdevsw cdevsw[] = {
    /* major 0 */ { cnopen, cnclose, cnread, cnwrite, cnioctl, nulldev, 0 },
    /* major 1 */ { dzopen, dzclose, dzread, dzwrite, dzioctl, dzstop, dz_tty },
    /* major 2 */ { syopen, nulldev, syread, sywrite, syioctl, nulldev, 0 },
    /* major 3 */ { nulldev, nulldev, mmread, mmwrite, nodev, nulldev, 0 },
    // ...
};
```

これは、**2次元の関数ポインタテーブル**だ。第1の軸はメジャーデバイス番号（major number）、第2の軸は操作の種類（open/close/read/write/ioctl/stop）に対応する。ユーザーが `ioctl(fd, cmd, arg)` を呼び出すと、システムコールは次のように処理を進める。

1. デバイスの特定：ファイルディスクリプタ `fd` からデバイス番号 `dev` を取得する
2. インデックスの算出：`major(dev)` でメジャーデバイス番号を取り出す（たとえば `1` は `DZ11` を表す）
3. 関数の特定：`cdevsw[1].d_ioctl` で実装関数 `dzioctl` を見つける
4. 動的な呼び出し：関数ポインタを介して、引数を渡して呼び出す

多態性の本質は、**同じ操作でも、対象となるオブジェクトが違えば、その意味や実装が異なり得る**ことだ。システムコール `ioctl()` では、次のように実現されている。

- 共通インターフェース：すべてのデバイスドライバが `d_ioctl()` に対応する実装を用意する（抽象メソッドのオーバーライドに相当する）
- 異なる実装：`dzioctl()`、`cnioctl()`、`syioctl()` は、それぞれ異なる実装を持つ
- 動的バインディング：実行時にデバイスの種類に応じて適切な実装を選ぶ
- 詳細のカプセル化：呼び出し側は具体的なデバイスの種類を知る必要がない

2026年の今、私たちは `abstract class` や `interface`、`trait` にすっかり慣れている。だが1979年に素の C で多態性を実現するには、技術力だけでなく、設計を見通す力が必要だった。

この1行の C コードが教えてくれるのは、次のことだ。

1. **多態性は言語機能に依存しない**：肝心なのは発想であって、シンタックスシュガーではない
2. **制約が創造性を引き出す**：C 言語の制約が、かえって見通しのよい設計を生んだ
3. **シンプルさは究極の複雑さだ**：一見シンプルな1行を、背後でアーキテクチャ全体が支えている
4. **優れた設計は時代を超える**：47年たった今も、このパターンは数え切れないほど多くのシステムで使われている