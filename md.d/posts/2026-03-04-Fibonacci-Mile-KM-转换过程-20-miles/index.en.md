# Fibonacci Miles → Kilometers: How to Convert 20 Miles

## The Core Idea

Powers of the Fibonacci matrix have this property:

$$
\begin{pmatrix} 1 & 1 \\ 1 & 0 \end{pmatrix}^n \cdot \begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} F(n+1) \\ F(n) \end{pmatrix}
$$

The ratio of consecutive Fibonacci numbers approaches the golden ratio, which is close to the number of kilometers in a mile: $\frac{F(n+1)}{F(n)} \to \varphi \approx 1.618 \approx 1.609\ \text{km/mile}$

## Step 1: Zeckendorf Decomposition

Write 20 as a sum of nonconsecutive Fibonacci numbers:

$$
20 = \underbrace{13}_{F(7)} + \underbrace{5}_{F(5)} + \underbrace{2}_{F(3)}
$$

## Step 2: Matrix Powers

For each term, use a matrix power to find the next Fibonacci number, $F(n+1)$, and take it as the approximate distance in kilometers:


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

Add them up:

$$
21 + 8 + 3 = 32\ \text{km}
$$

## Comparison

$$
\text{Fibonacci approximation}: 20\ \text{miles} \approx 32\ \text{km}
$$

$$
\text{Standard conversion}: 20 \times 1.60934 = 32.1868\ \text{km}
$$

$$
\text{Error}: |32 - 32.1868| = 0.1868\ \text{km} \quad (\text{about } 0.58\%)
$$