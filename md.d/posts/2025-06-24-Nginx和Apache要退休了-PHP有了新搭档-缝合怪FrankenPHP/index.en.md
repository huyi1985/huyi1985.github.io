# Are Nginx and Apache Headed for Retirement? Meet PHP’s New Stitched-Together Sidekick: FrankenPHP!

Ever gotten a headache just setting up an environment for a PHP app? First you install Nginx or Apache, then you configure PHP-FPM or mod_php to connect the web server to the PHP interpreter via a server API (SAPI). Only then can your app actually run. None of those steps is particularly hard, but there are enough fiddly settings to get on your nerves—and the occasional gotcha to trip you up.

Now that old-school combo might have some competition.

Today’s star, **FrankenPHP**, isn’t just a PHP runtime: it comes with a web server built in. Once you’ve installed FrankenPHP, all it takes is one command:

```bash
$ frankenphp php-server
```

And your PHP web server is up and running!

## What Is FrankenPHP?

Created by Kévin Dunglas, one of Symfony’s core developers, FrankenPHP is a **high-performance application server written in Go**. Its tight integration with **Caddy, a next-generation web server**, boosts performance while making deployment and day-to-day operations simpler.

![](img1.webp)

> Kévin Dunglas, the creator of FrankenPHP

FrankenPHP embeds the PHP interpreter—or, more precisely, PHP’s embed SAPI—directly into Caddy as a module. Developers can even write extensions in Go for PHP to call, or go the other way and call PHP directly from Go.

Why the name “FrankenPHP”? The “Franken” comes from Mary Shelley’s science fiction novel _Frankenstein_. In the story, Dr. Frankenstein stitches together body parts from different corpses and brings his creation to life, making a “monster.” FrankenPHP is put together much the same way: it takes the best bits of PHP, Go, and Caddy and stitches them into a new kind of runtime. Hence the logo: a zombie elephant with surgical stitches across its forehead.

![](img2.png)

One of FrankenPHP’s signature features is **worker mode**.

![](img3.png)

```php
// https://github.com/php/frankenphp/blob/v1.7.0/testdata/worker-with-counter.php
<?php

$numberOfRequests = 0;
$printNumberOfRequests = function () use (&$numberOfRequests) {
    $numberOfRequests++;
    echo "requests:$numberOfRequests";
};

while (frankenphp_handle_request($printNumberOfRequests)) {

}
```

Traditional PHP apps start fresh for every request. Whenever an HTTP request comes in, the app has to load, run, and tear down, repeating work it could otherwise reuse. In FrankenPHP’s worker mode, **the PHP app stays in memory and can retain state between requests**. Skipping all those restarts saves resources and can make the app considerably faster.

The gains are especially noticeable with modern frameworks like Symfony and Laravel, which have complex setups and lots of dependencies. Better yet, switching to worker mode doesn’t mean tearing up your codebase. Popular frameworks such as Laravel, Symfony, and Yii already support it natively, so you can turn it on and get a performance boost with little or no code changes.

In tests by Sylius, which specializes in e-commerce solutions for midsize and large businesses, enabling worker mode **cut response times by 80% and reduced the number of servers needed to handle the same workload by nearly 60%**.

## The Ecosystem Today and What’s Next

FrankenPHP has already picked up more than 8,000 stars on GitHub and drawn plenty of interest from developers. More importantly, several major cloud platforms now officially support it, including Upsun, Laravel Cloud, and Clever Cloud. What started as one engineer’s side experiment has grown into something you can trust to run in production.

![](img4.webp)

An even bigger milestone came recently: FrankenPHP became an official project backed by the PHP Foundation. That’s not just a vote of confidence in FrankenPHP’s technical approach. It’s also a clear sign that the Foundation is stepping up its efforts to modernize the PHP ecosystem.

Going forward, some of FrankenPHP’s documentation will be folded into the official PHP website, and installation could get simpler, with one-command deployment as a possibility. FrankenPHP is also set to get a push as one of PHP’s officially recommended high-performance runtimes. That doesn’t mean the traditional PHP-FPM setup is going away. It just gives developers a leaner, faster option when deciding how to deploy their apps.

## PHP’s Next Speed Boost?

FrankenPHP isn’t a monster conjured out of thin air: it’s built on top of Caddy, a modern web server. But all that stitching is neatly tucked away, so developers can get started with very little friction.

Swap out Nginx or Apache for FrankenPHP, and you can see an immediate performance boost without touching a line of business logic. Your app is already running faster before you’ve even started “optimizing” it.

FrankenPHP is still in its early days, but it shows plenty of promise. If the community keeps embracing it and adoption spreads, PHP might finally shake that reputation for being slow.

We may see Nginx and Apache gradually give way to FrankenPHP in more and more PHP projects. This stitched-together monster might just kick off PHP’s next performance revolution.

🔚

![](img5.png)

## Ref

>【FrankenPHP】The PHP Foundation Will Officially Support FrankenPHP Going Forward
>
> https://qiita.com/rana_kualu/items/b381b593b899515df7ab
> https://qiita.com/rana_kualu/items/b381b593b899515df7ab