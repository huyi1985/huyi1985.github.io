When asked to calculate `0.1 + 0.2 = `, computers (or rather, programming languages) often give `0.30000000000000004` instead of `0.3`.

This happens because computers represent fractions differently from the way we write them in everyday decimal notation. The discrepancy often leaves people thinking that even a precision machine can get such a simple bit of arithmetic wrong.

So an engineer named Erik Wiffin built 0.30000000000000004.com to explain why computers can’t “correctly” calculate `0.1 + 0.2`.

![](img1.png)

The funny thing is, the domain name is hard to remember and easy to mistype. But a programming language that can’t even get `0.3` “right” can take you there with no trouble at all. Just run the following code in your browser’s developer console:
```javascript
window.location = `https://${0.1 + 0.2}.com`
```