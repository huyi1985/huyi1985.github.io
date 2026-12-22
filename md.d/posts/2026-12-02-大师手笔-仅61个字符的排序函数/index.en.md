# A Master’s Touch: A Sorting Function in Just 61 Characters

How short can you make a C function that sorts an array of integers?

Doug McIlroy, a Bell Labs veteran who came up with the idea for Unix pipes, set himself this challenge to pass the time in retirement. He eventually whittled the answer down to one line of code—just 61 characters:

```c
s(a,n)int*a;{n-->1?s(a,n),s(a+1,n),n=*a,*a=a[1],a[n>*a]=n:0;}
```

![61-character C sorting function shown on one line and in formatted K&R style](img1.png)

The algorithm boils down to three steps: first, recursively sort all but the last element; then recursively sort all but the first; finally, compare the first two elements, `a[0]` and `a[1]`, and swap them if necessary.

![Five-element recursive sorting flowchart and call tree: sort first four, last four, compare first two](img2.webp)

It really is short. It really is slow, too.