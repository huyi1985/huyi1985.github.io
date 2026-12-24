# フィボナッチ数でマイルをキロメートルに換算する手順（20マイル）

## 基本原理

フィボナッチ行列の累乗には、次の性質があります。

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} F(n+1) \\ F(n) \end{pmatrix}
$$

隣り合うフィボナッチ数の比は黄金比 $\varphi$ に近づきます。この値は、マイルからキロメートルへの換算係数に近い値です。$\frac{F(n+1)}{F(n)} \to \varphi \approx 1.618 \approx 1.609\ \text{km/mile}$

## ステップ1：ゼッケンドルフ分解

20を、数列上で隣り合わないフィボナッチ数の和に分解します。

$$
20 = \underbrace{13}_{F(7)} + \underbrace{5}_{F(5)} + \underbrace{2}_{F(3)}
$$

## ステップ2：行列の累乗を計算

各項 $F(n)$ について、行列の累乗を使って次のフィボナッチ数 $F(n+1)$ を求め、それをキロメートルに換算したときの近似値とします。


$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^7 \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} 21 & 13 \\ 13 & 8 \end{pmatrix} \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} \boxed{21} \\ 13 \end{pmatrix}
$$

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^5 \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} 8 & 5 \\ 5 & 3 \end{pmatrix} \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} \boxed{8} \\ 5 \end{pmatrix}
$$

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^3 \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} 3 & 2 \\ 2 & 1 \end{pmatrix} \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix}
= \begin{pmatrix} \boxed{3} \\ 2 \end{pmatrix}
$$

これらを足し合わせます。

$$
21 + 8 + 3 = 32\ \text{km}
$$

## 結果の比較

$$
\text{フィボナッチ数による近似値}: 20\ \text{miles} \approx 32\ \text{km}
$$

$$
\text{正確な換算値}: 20 \times 1.60934 = 32.1868\ \text{km}
$$

$$
\text{誤差}: |32 - 32.1868| = 0.1868\ \text{km}\quad（約0.58\%）
$$