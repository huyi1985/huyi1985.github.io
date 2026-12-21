---
title: PHP 又一个Bug：写成 httpS://就绕过加密了
date: '2026-11-20'
tags:
- 文件
- PHP
- 函数
- 参数
- 字符
- 处理器
- 网络
- HTTP
- HTTPS
- Web
- API
- URL
- curl
- 数据
- 开发
---

# PHP 又一个Bug：写成 httpS://就绕过加密了

这次出问题的是 PHP 的常用内置函数 `file_get_contents()`。

这个函数可以用来读本地文件，若参数换成 HTTP 网址，也能把网页内容下载回来，所以很多人图省事，拿它代替 curl 调用接口，比如：

```php
$response = file_get_contents('https://api.example.com/');
```

最近，比利时开发者 Mattias Geniar 在网上发帖说，这个函数有个坑：只要把 HTTP 网址开头的协议写成大写的 `HTTPS://`，或者**只把 S 大写**的 `httpS://`，`file_get_contents()` 就不再建立 SSL 加密连接，**导致请求直接以明文发出去**。请求头里的 Bearer Token、POST 提交的数据等，都会暴露在网络上。

![比利时开发者 Mattias Geniar](img1.webp)

`file_get_contents()` 的机制是，先看参数中 `://` 前面的协议名，再把活儿交给对应的处理器（PHP 里叫 wrapper）：`file://` 读本地文件，`ftp://` 走 FTP，`http://` 和 `https://` 共用同一个 HTTP 处理器。查找处理器时，PHP 不区分大小写，`HTTPS`、`https` 甚至 `httpS` 都能找到 HTTP 处理器，这一步没有问题。毕竟按 RFC 3986 的规定，网址里的协议名本来就不区分大小写。

问题出在下一步。进了 HTTP 处理器之后，要不要加密，是 `ext/standard/http_fopen_wrapper.c` 里的这一段决定的：

```c
use_ssl = (ZSTR_LEN(resource->scheme) > 4)
          && ZSTR_VAL(resource->scheme)[4] == 's';

/* choose default ports */
if (use_ssl && resource->port == 0)
    resource->port = 443;
else if (resource->port == 0)
    resource->port = 80;
```

只有协议名长度超过 4，且第 4 个字符（下标 `[4]`，从 0 数起）是小写 `s`，才启用 SSL 加密。换成大写 `S`，条件不成立，默认端口都会选成不带加密的 80……

![](img2.webp)

波兰开发者 Łukasz Jachowicz 看到这个令人哭笑不得的Bug时说，这个问题“20 年没人发现”，最后还补了一句：“I'm tired, boss.”（老板，我累了。）

🔚

**合集里还有更多关于PHP的有趣故事，欢迎继续探索哦～**