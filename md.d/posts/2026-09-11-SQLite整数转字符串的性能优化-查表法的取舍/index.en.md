# Faster Integer-to-String Conversion in SQLite: The Lookup Table Trade-Off

The most straightforward way to turn an integer into a string is to keep taking the remainder modulo 10 and dividing by 10, picking off digits one at a time from right to left. SQLite spends just over 200 bytes of storage to handle two digits at once.

The source contains a table called `sqlite3DigitPairs`, which packs `00` through `99` into 200 characters:

During conversion, `x % 100` grabs the last two digits. Multiply that by 2 to get an offset, fish the corresponding two characters out of the table, then write them both to the output buffer in a single `u16` store.

Processing two digits at a time cuts the number of remainder and division operations in half. The lookup also saves you from generating each character individually (by adding `'0'`).

Trade a sliver of read-only storage for half as many integer remainder and division operations: classic low-level performance tuning.

🔚

🏛️ Where to find the relic

- SQLite source code (the amalgamated `sqlite3.c`; search for `sqlite3DigitPairs` / `sqlite3Int64ToText`): https://www.sqlite.org/download.html


```c
// SQLite 源码 sqlite3.c
static const union {
  char a[201];
  short int forceAlignment;
} sqlite3DigitPairs = {
  "00010203040506070809"
  "10111213141516171819"
  "20212223242526272829"
  "30313233343536373839"
  "40414243444546474849"
  "50515253545556575859"
  "60616263646566676869"
  "70717273747576777879"
  "80818283848586878889"
  "90919293949596979899"
};
```


```c
// sqlite3Int64ToText() 内部
while( x>=10 ){
  int kk = (x%100)*2;
  *(u16*)(&u.a[i-2]) = *(u16*)&sqlite3DigitPairs.a[kk];
  i -= 2;
  x /= 100;
}
```