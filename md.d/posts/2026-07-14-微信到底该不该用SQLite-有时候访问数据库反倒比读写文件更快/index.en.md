# Should WeChat Really Use SQLite? Can a Database Sometimes Be Faster Than Reading and Writing Files?

A debate over **how WeChat should store chat messages** recently got developers talking.

![Yunfeng’s post recommending text files over SQLite for WeChat chat logs](img1.webp)

It started when Yunfeng (@cloudwu), a former engine architect at NetEase, quipped:

> “WeChat’s developers have no idea how to store data. … Text doesn’t belong in some database (SQLite) in the first place. Just use one text file per conversation and append to it. …”

Then a developer reportedly dug up some technical details: “Every message in the chat history is compressed with zstd before being stored in SQLite. … **A database engine optimized for relational queries, used as a container for compressed BLOBs**. …” (I haven’t been able to track down the original comment yet.)

A **BLOB** (**Binary Large Object**) is a database field type commonly used to store large chunks of binary data, such as images, audio, and video. Databases may support BLOBs, but in real-world projects, hardly anyone is willing to brave the DBA’s side-eye and actually use them. The usual approach is to put the files on disk or in object storage and keep only their paths in the database.

The reason seems obvious: the filesystem is closer to the disk. A few system calls—`open()`, `read()`, and `write()`—get you straight there. A database, on the other hand, has to go through layers of SQL parsing, B-tree lookups, transaction logging, and so on. A longer route must mean more overhead, right?

But SQLite’s official article “35% Faster Than The Filesystem” reports benchmark results that **show exactly the opposite**.

As the article explains, SQLite’s bundled `kvtest` benchmarking tool generated 100,000 random BLOBs ranging from 8 KB to 12 KB, stored them both as individual files and as rows in a database table, and then ran repeated read tests. The result: **SQLite read them more than 30% faster while using about 20% less storage space**.

![SQLite read latency versus direct file reads (100,000 BLOBs averaging 10 KB, random access via SQL)](img2.webp)

The main reason is that accessing 100,000 separate files means making 100,000 `open()` calls and 100,000 `close()` calls. To access the same records in a database, you usually only need to keep a single connection open, avoiding all that overhead from opening and closing individual files.

Behind every `open()` call are steps like path resolution, permission checks, and inode lookups. That overhead is largely independent of file size. So **the fewer files you access, the larger the share of total time taken up by this “fixed cost.”**

So, files or SQLite? At heart, this debate may be more about statistics than about finding a black-and-white answer.

If you’re reading just one BLOB, SQLite has no clear advantage. It adds overhead from SQL parsing, B-tree lookups, and so on, and may not be any faster than a single `open()` + `read()`. SQLite’s real advantage is that it can spread the fixed cost of opening a file—regardless of its size—across thousands of reads.

The reason SQLite’s bundled `kvtest` tool measured a speedup of about 35% is precisely that it performs 100,000 reads. It’s **a benchmark designed to magnify the effect of amortizing that cost**. The comparison below makes this easier to see: it uses `strace` to tally system calls and measure how long they take.

![Left: SQLite stores 100,000 BLOBs, with just 4 calls to openat() and a total runtime of 4.75 seconds. Right: The filesystem stores 100,000 BLOBs as separate files, with 100,002 calls to openat() and a total runtime of 18.27 seconds.](img3.png)

![Read just one BLOB, and SQLite’s advantage disappears](img4.png)