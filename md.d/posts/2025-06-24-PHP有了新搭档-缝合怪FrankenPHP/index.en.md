# PHP Has a New Sidekick: FrankenPHP, the Stitched-Together Monster!

Created by Kévin Dunglas, one of Symfony’s core developers, FrankenPHP is a high-performance application server written in Go. Its tight integration with Caddy, a next-generation web server, boosts performance while simplifying deployment and operations.

![](img1.webp)

FrankenPHP integrates the PHP interpreter—more precisely, the embed SAPI—directly into Caddy as a module. But that’s not all: developers can write extensions in Go for PHP to call, or go the other way and call PHP directly from Go. It’s a remarkably flexible setup.

So why call it “FrankenPHP”? The “Franken” comes from Mary Shelley’s science fiction novel _Frankenstein_. In the story, Dr. Frankenstein stitches together parts from different corpses and brings the resulting “monster” to life. FrankenPHP is put together much the same way: it takes the best of PHP, Go, and Caddy and assembles them into a whole new kind of runtime. Hence the logo: a zombie elephant with surgical stitches across its forehead.

![](img2.png)

One of FrankenPHP’s signature features is undoubtedly worker mode.

![](img3.png)

Traditional PHP apps work on a “new request, fresh start” basis. Every time an HTTP request comes in, the app has to start from scratch: load, run, tear down. That means repeating a lot of work that could otherwise be reused. In FrankenPHP’s worker mode, the app stays in memory and shares state between requests, so it doesn’t have to start up again each time. That saves resources and significantly improves performance.

The gains are especially noticeable with modern frameworks like Symfony and Laravel, which have complex structures and lots of dependencies. Better still, switching to worker mode doesn’t require a major overhaul. Popular frameworks like Laravel, Symfony, and Yii support it out of the box, so developers can turn it on and get a performance boost with little to no code changes.

According to benchmarks from Sylius, a company specializing in e-commerce solutions for midsize and large businesses, enabling worker mode cut response times by 80% and reduced the number of servers needed to handle the same workload by nearly 60%.