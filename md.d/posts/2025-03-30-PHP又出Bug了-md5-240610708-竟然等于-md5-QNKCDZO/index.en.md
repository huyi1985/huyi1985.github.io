# Another PHP Bug? md5('240610708') Is Equal to md5('QNKCDZO')?!

As the screenshot below shows, `'240610708'` and `'QNKCDZO'` are two completely different strings, and sure enough, their MD5 hashes are different too. So why does PHP insist that the hashes are equal? Stranger still, this “problem” has been around since PHP 4.3.10 came out in late 2004, and every version since has treated them as **equal**!

Is this another PHP bug, or is there more to the story? Let’s find out!

![](img1.png)

It certainly looks like a PHP bug. But it’s actually a **side effect of the loose comparison operator `==`**. And it’s not just a quirky bit of trivia: using `==` to compare hashes can leave a security hole in your code!

First, let’s see what these two distinct MD5 hashes have in common:

```php
0e462097431906509019562988736854
0e830400451993494058024219903391
```

Both hashes **start with `0e`, and everything after `0e` is a digit**.

When PHP sees a string of the form `'0e[0-9]+'`, it tries to parse it as **a number written in scientific notation**:

```php
0e462097431906509019562988736854
  => 0 × 10的462097431906509019562988736854次方 = 0
  
0e830400451993494058024219903391
  => 0 × 10的830400451993494058024219903391次方 = 0
```

Zero times anything is zero, so what PHP is really checking is `0 == 0`. Of course that returns `true`—and that’s what makes this look like a bug.

---

Looking at the PHP source code, when both operands of the loose comparison operator `==` are strings, PHP calls `zendi_smart_strcmp()`. The first thing that function does is try to convert the strings to numbers using `is_numeric_str_function()`. If both conversions succeed, it compares the numbers instead.

For strings in scientific notation that match `'0e[0-9]+'`, it doesn’t matter what digits come after the `e`: the result is always floating-point zero. And zero equals zero, so `==` returns `true`.

![](img2.png)

---

Now that we know how PHP’s `==` can treat two different MD5 hashes as equal, let’s look at why that matters.

This can lead to a serious security vulnerability. Suppose a system authenticates users with `md5($password . $salt) == $stored_hash`. An attacker might find a different string that isn’t the right password but whose salted MD5 hash matches `'0e[0-9]+'`. If `$stored_hash` from the database also starts with `0e` followed only by digits, the attacker could bypass the password check.

So how do we close this security hole?

Since the problem comes from the loose comparison operator `==`, the simplest fix is to switch to `===` for a strict comparison. Better yet, use `hash_equals()`, a secure function introduced in PHP 5.6 specifically for **comparing hashes**. It trades some performance for protection against timing attacks. As a comment in the source code puts it: *This code is security-sensitive. Whatever you do, don’t optimize it for speed!*

> A timing attack works by **measuring tiny differences in how long code takes to run** and using them to infer secret information. With an ordinary `===` comparison, for instance, the time it takes can depend on where the first mismatched character appears. If two strings match all the way up to the last character, the comparison can take longer than if they differ at the very first character.

![](img3.png)

Better still, use `password_hash()` to generate password hashes and `password_verify()` to check them. Both have been available since PHP 5.5. Don’t use MD5 for security-sensitive hashing.

Bottom line: MD5 hasn’t been secure for a long time, and PHP’s loose `==` comparison only makes matters worse. Don’t use MD5 for authentication.