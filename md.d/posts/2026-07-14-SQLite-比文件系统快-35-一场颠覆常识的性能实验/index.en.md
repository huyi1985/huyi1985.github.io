> Do not modify the content between the `----` lines below

----
Using the outline and source material below, write an article in the style of a professional IT magazine, roughly 800–1,000 Chinese characters long. Suggest a few possible headlines and save the article in a new file.

【Outline】

Start with the lively social media debate over whether WeChat should use SQLite, then bring up those supposedly ironclad MySQL DBA rules: are you allowed to use a BLOB column or not? Move on to SQLite’s official article and pose the obvious question: shouldn’t reading and writing files directly be faster, since you’re skipping several layers of SQL and going straight to the filesystem? Then use reads to walk through SQLite’s experiment. What if you read just once? What if you read n times? Isn’t that really a statistical question—how many reads do you make on average?

【Social Media Posts】
The spark was a reply from [Yunfeng](https://www.oschina.net/news/291324) (@cloudwu). A former engine architect for NetEase’s *Fantasy Westward Journey* and *Westward Journey*, he carries considerable weight in the Chinese developer community. Here’s what he said:

> “WeChat’s developers have no idea how to **store data. In a chat app like this, text and media files should be stored separately. Text has no business being in a database like SQLite in the first place. Just keep one text file per conversation and append to it**. When you need to search, `grep` is plenty fast.”

Developer @tapopat dug up WeChat’s actual storage format during the discussion: every message in the chat history is compressed with zstd before being stored in SQLite, and message IDs are MD5 hashes. In other words, WeChat isn’t using SQLite as a simple row store. It has added a compression layer and hash-based indexing, making each message far more expensive to store than simply appending plain text. **A database engine optimized for relational queries gets used as a container for compressed BLOBs, and then users complain it’s slow. That’s not SQLite’s fault—the architecture went off the rails from the start.**

【Source Material】
# SQLite Is 35% Faster Than the Filesystem: A Benchmark That Defies Common Sense

To most engineers, databases and filesystems aren’t even in the same weight class. The filesystem sits down in the operating system kernel, close to the hardware: a handful of system calls—`open()`, `read()`, `write()`—are enough to get at the disk. A database, meanwhile, has to parse SQL, maintain B-trees, and handle transaction logs. It looks like the heavyweight whichever way you slice it. So when SQLite published an article on its own website titled “35% Faster Than The Filesystem,” claiming that storing small files directly in a SQLite database was 35% faster and took up 20% less space than keeping them as separate files on disk, it sounded more like a provocation.

But this wasn’t a one-off marketing benchmark. It was the latest result in a line of research stretching back more than a decade.

## How Big Does a BLOB Have to Be Before It Belongs in a Database?

The debate goes back to 2006, when Jim Gray of Microsoft Research published the oft-cited paper “To BLOB or Not to BLOB: Large Object Storage in a Database or a Filesystem.” His rule of thumb was simple: put objects smaller than 256 KB in the database and objects larger than 1 MB in the filesystem. In between, it depends on the mix of reads and writes and how often objects are overwritten. The paper wasn’t really about performance at any given moment. It was about fragmentation over the life of a system. Gray even coined the term “storage age”—the number of times an object has been overwritten—to put comparisons across different access patterns on a common footing.

In 2011, the SQLite team followed up with its own experiment, published as “Internal Versus External BLOBs.” The tests ran on Ubuntu with an Ext4 filesystem and the then-current SQLite 3.7.8. The results put Gray’s cutoff considerably lower. With the recommended 8,192-byte page size, storing a 10 KB BLOB in the database was 2.24 times as fast as storing it in a file. At 20 KB, it was 1.87 times as fast. The two broke roughly even around 100 KB, beyond which the filesystem regained the lead. The article also offered a recommendation that still gets cited today: for BLOB workloads, page sizes of 8,192 or 16,384 bytes give the best overall performance.

If the story ended there, the takeaway would be no more earth-shattering than “small files go in the database, big files go on disk.” The real surprise came six years later, when the SQLite team reran the tests with version 3.19.0. The new round made a stronger case for the database: for BLOBs around 10 KB, SQLite was faster on both reads and writes, with an advantage reaching 35%.

## kvtest: A Benchmark Tool in a Single C File

Behind that number is an unassuming command-line tool in the SQLite source tree called `kvtest.c`. Compile it with the SQLite amalgamation—the distribution that packages the entire engine as `sqlite3.c` and `sqlite3.h`—and you get an executable called `kvtest`. It offers just four subcommands: `init` generates a test database full of random BLOBs; `export` writes those BLOBs out unchanged as individual files on disk, optionally arranging them in a directory tree like `00/00/00`; `stat` reports basic database information; and `run` does the actual benchmarking.

```c
** kvtest init DBFILE --count N --size M --pagesize X
** kvtest export DBFILE DIRECTORY [--tree]
** kvtest run DBFILE [options]
```

The most interesting thing about `run` is that it offers three ways to read from the database, each a step closer to the hardware. The first uses a straightforward SQL statement, `SELECT v FROM kv WHERE k=?1`, prepared once and executed in a loop with a freshly bound parameter. The second switches to the incremental BLOB I/O interfaces, `sqlite3_blob_open()` and `sqlite3_blob_read()`, sidestepping SQL parsing and query execution to work directly with the page cache. The third maps the whole database file into virtual memory via `PRAGMA mmap_size`, turning reads into direct memory accesses. Each optimization nudges performance higher. On Windows, the first approach was five times as fast as reading files directly; with `mmap` in the mix, the advantage rose to more than tenfold. The more conservative “35% faster” figure came from the other end of the scale, where the gains were least pronounced: an aging Android phone.

The benchmark itself was fairly substantial. It covered five very different machines: a 2009 Windows 7 laptop with a mechanical hard drive, a 2016 Windows 10 laptop with an SSD, a 2015 MacBook Pro, an Ubuntu desktop with 32 GB of RAM, and a Galaxy S3 Android phone. On each machine, the team generated 100,000 incompressible BLOBs with randomly distributed sizes from 8 KB to 12 KB, for a total of around 1 GB. They stored them both in a database and as individual files, then benchmarked reads and writes on each setup.

## Why Opening a File Costs More Than You Think

The real answer lies in a system-call cost almost everyone overlooks. Store ten thousand small objects as separate files and every access has to pay for a full `open()` and `close()`. With SQLite, the database file only needs to be opened once, no matter how many records you access. An `open()` sends the kernel through a whole checklist: resolving the path, checking permissions, looking up the inode, and allocating a file descriptor. That cost has almost nothing to do with how much data is in the file. The smaller the file, the bigger the share taken up by this “fixed tax.” That’s why the balance tips toward the database as BLOBs get smaller. Once a file is only a few dozen kilobytes, or even a few kilobytes, moving the data can take less time than opening and closing the file descriptor.

The 20% gap in disk usage has a more straightforward explanation. A filesystem pads each file to a whole number of allocation units. Go just one byte over the boundary and the file takes up another whole block. SQLite packs its records tightly together into pages, so it loses space to gaps within pages rather than paying for block alignment on every individual file.

Writes tell a more interesting story, and one that’s closer to the messiness of real-world systems. Whether you’re writing to a database or straight to files, writes are generally 5 to 15 times slower than reads. On that score, it’s a tie. But the antivirus software enabled by default on Windows can make the contest lopsided. It scans each file that gets written, slowing writes spread across thousands of files by an order of magnitude. SQLite, which writes to just one file, is scarcely affected. And if you force an `fsync()` or `FlushFileBuffers()` on every file to make sure the data reaches disk, writing separate files can be more than ten times slower than writing to the database. SQLite can bundle a whole batch of writes into one commit and make the changes durable at the transaction boundary, instead of forcing the disk to sync after every file. The `--multitrans` option in `kvtest` is there to demonstrate exactly this: give every read or write its own transaction and SQLite’s advantage vanishes, or even turns into a disadvantage. The secret weapon was never a particularly clever B-tree. It was batched transactions.

## An Honest Caveat

The SQLite team closes its article with a notably restrained disclaimer. The gist is worth repeating: 35% is an approximation measured on a handful of devices the authors had on hand. It varies with hardware, operating system, implementation details, and random fluctuations. Some reviewers actually got the opposite result on their own machines, for reasons that remain unclear. And with a cold filesystem cache, the database’s advantage can shrink or disappear altogether. The authors phrase their conclusion carefully: SQLite’s read and write latency is “competitive with direct file I/O, and often faster, sometimes barely so.” That’s a far cry from a blanket claim that databases are always faster than filesystems. That willingness to qualify the result is precisely what makes the article more trustworthy than most performance blog posts.

The finding later got independent corroboration. In 2022, a developer used a similar methodology to rerun the comparison on Btrfs and Ext4 with a real-world workload. The code is open source in the dbench project on GitHub. The results pointed in the same direction: SQLite was roughly twice as fast. The exact multiplier varies with the methodology, but the broader finding—that putting small objects in a single database file generally doesn’t hurt performance and may even improve it—has held up through more than a decade of repeated experiments by different teams on different operating systems.

## Final Thoughts

Put Jim Gray’s 256 KB threshold from 2006, SQLite’s 100 KB threshold from 2011, and the 35% advantage for 10 KB objects in 2017 on the same timeline, and an interesting pattern emerges. The dividing line isn’t a physical constant. As SQLite gets better, it eats into territory that once belonged to the filesystem. The `SQLITE_DIRECT_OVERFLOW_READ` compile-time option, the incremental BLOB API, and `mmap` support have each chipped away at the advantage of raw file I/O. It’s a reminder that the intuition that “lower layers are faster” often holds only when the higher layer hasn’t been tuned. Once a database cuts the “tax” it pays on system calls and similar overhead, it can actually outrun the filesystem it relies on.

For engineers making a real design decision, the practical advice is simple. If your objects tend to be small—thumbnails, icons, configuration snippets, small documents—store them directly in SQLite, use the incremental BLOB API with a sensible page size (8,192 or 16,384 bytes), and commit in batches. You can usually save both disk space and I/O time, with transactional consistency and the convenience of a single-file backup thrown in. Big objects like videos and high-resolution images are still best left to the filesystem. But the next time someone says, “A database is obviously slower than the filesystem,” it might be worth asking: Have you measured it?


----
> Do not modify the content between the `----` lines above