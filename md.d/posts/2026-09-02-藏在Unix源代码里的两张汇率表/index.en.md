# Two Exchange Rate Tables Hidden in the Unix Source Code

One of these exchange rate tables comes from Unix V6, released in May 1975, and its rates are frozen as of September 6, 1974. The other comes from Unix V7, released in January 1979, and its rates are frozen as of November 10, 1978.

![Exchange rate table in the Unix V6 source code](img1.png)

![Exchange rate table in the Unix V7 source code](img2.png)

Both tables were used by the `units` command. It’s an interactive unit converter: you tell it what unit you have and what unit you want, and it gives you the conversion factor:

```
you have: USD
you want: CNY
        * 6.6124179
        / 0.15123061
```

As Figure 3 shows, the line starting with “*” gives you the number to multiply by, while the line starting with “/” gives you the number to divide by. Either way, you get the result in the desired unit. The two numbers are reciprocals.

Both exchange rate tables live in the `/usr/lib/units` data file. In the table header, `epoch` marks the reference date, and `wall st j` stands for *The Wall Street Journal*.

Getting online wasn’t easy in those days, so the rates had to be hard-coded. The manual offers a word of warning: “Don't base your financial plans on the currency conversions.”

Figure 3 shows the `units` command running on a modern Linux system. Today’s GNU `units` comes with a script called `units_cur` that can fetch the latest exchange rates online and update the local currency table. The script, however, threw an error.

![Terminal shows units converting USD to CNY and units_cur returning a 404 error](img3.png)