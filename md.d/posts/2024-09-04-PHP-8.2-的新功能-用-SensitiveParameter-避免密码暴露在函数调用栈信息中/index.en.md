As we know, when a PHP script exits with an uncaught exception, it prints a stack trace. The trace lists each function call, starting with the innermost function that threw the exception, then moving outward through its callers until it reaches the virtual `main()` function. Each function’s name and arguments are printed to make debugging and troubleshooting easier.

![](img1.png)

But have you ever thought about the security risk that comes with this?

For example, starting with PHP 8.0, if you pass the name of an unsupported hashing algorithm (like `'MurmurHash'` here) to `password_hash()`, it throws an exception. The password, which was supposed to stay secret, ends up right there in the stack trace:

```php
<?php
function loginAction($username, $password) {
    $hash = password_hash($password, 'MurmurHash');
}

loginAction('foobar', '$3cr3t');
```

```
Fatal error: Uncaught ValueError: password_hash(): ↵
  Argument #2 ($algo) must be a valid password hashing algorithm in ...
Stack trace:
#0 /home/user/scripts/code.php(3): password_hash('$3cr3t', 'MurmurHash')
#1 /home/user/scripts/code.php(6): loginAction('foobar', '$3cr3t')
#2 {main}
  thrown in /home/user/scripts/code.php on line 3
```

> In PHP 8.0 and later, whether argument values appear in stack traces also depends on two configuration settings: `zend.exception_ignore_args` and `zend.exception_string_param_max_len`. Setting the former to `On` or the latter to `0` can help protect sensitive data, at the cost of making debugging a little less convenient.

Passwords for databases like MySQL face the same risk:

```php
<?php
$pdo = new PDO("mysql:host=localhost;dbname=world", 'my_user', 'my_password');
$result = $pdo->query("SELECT Name FROM City");
```

```
Fatal error: Uncaught PDOException: SQLSTATE[HY000] [2002]  ↵
  No such file or directory in ...
Stack trace:
#0 /home/user/scripts/code.php(2): PDO->__construct('mysql:host=loca...', 'my_user', 'my_password')
#1 {main}
  thrown in /home/user/scripts/code.php on line 2
```

To address this kind of security issue, PHP 8.2 introduced an attribute called `SensitiveParameter`. It marks sensitive parameters so their values aren’t exposed directly in stack traces.

![](img2.png)

Once a parameter is marked with this attribute, its value—say, a password—no longer shows up in that stack frame:

```
Stack trace:
#0 /home/user/scripts/code.php(3): password_hash(Object(SensitiveParameterValue), 'MurmurHash')
#1 /home/user/scripts/code.php(6): loginAction('foobar', '$3cr3t')
#2 {main}
  thrown in /home/user/scripts/code.php on line 3
```

```
Stack trace:
#0 /home/user/scripts/code.php(2): PDO->__construct('mysql:host=loca...', 'my_user', Object(SensitiveParameterValue))
#1 {main}
  thrown in /home/user/scripts/code.php on line 2
```

The values of the marked parameters have been replaced with `Object(SensitiveParameterValue)`.

How does that work?

In PHP 8.2 and later, when a parameter is marked with the `SensitiveParameter` attribute, the stack trace passed to functions like `var_dump()` or `logging()` contains an object of the new `SensitiveParameterValue` class instead of the actual argument value.

The class comes with several safeguards: it stores the value in a private property to prevent direct access from outside the class, forbids serialization, and exposes no debug information.