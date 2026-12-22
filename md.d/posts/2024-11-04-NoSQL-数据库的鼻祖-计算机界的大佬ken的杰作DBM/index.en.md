# The Granddaddy of NoSQL Databases: Computing Legend ken’s Masterpiece, DBM

With the arrival of the internet and big data, the sheer growth and variety of data posed new challenges for traditional relational databases such as MySQL and SQL Server. That’s the backdrop against which key-value NoSQL databases like Redis and MemCache emerged.

> NoSQL doesn’t really have a strict definition. It can mean **N**ot **O**nly **SQL**, emphasizing that these databases build on traditional SQL databases to serve a wider range of use cases. Or it can mean **NO**t **SQL**, emphasizing that they take a different approach: they don’t rely on the SQL query language or the relational model, so they can handle large volumes of unstructured or semi-structured data more flexibly.

The subject of this article, **DBM, is the granddaddy of key-value NoSQL databases**.

DBM (short for **D**ata**B**ase **M**anager) is a key-value database from the Unix world. In the 1970s, as Unix evolved, more and more applications needed an efficient way to store and retrieve data. To solve that problem, computing legend Ken Thompson wrote DBM, a small database system that stores data as key-value pairs. The goal was to provide a lightweight, fast data store for everyday Unix tasks, such as keeping track of user information and system settings.

![[dbm.c.png]]

DBM is just a simple **database engine**: it gives users (that is, programmers) a set of APIs through a library and doesn’t support SQL statements (hence the NoSQL label). You can think of a DBM database as a hash table stored on disk.

> **Database engine**
> 
> Also called a storage engine, it’s the underlying component that lets a database management system (DBMS) perform CRUD operations on database files. Most database management systems provide APIs that let users interact directly with the underlying storage engine.

Ken Thompson is a legend in computer science, better known in hacker circles as ***ken***.
He not only co-created Unix but also helped develop B, the precursor to C, and Go, a modern evolution of C. He also helped design regular expressions and the UTF-8 encoding.

![](img1.png)

Who knew he had a database system to his name, too?

Today, DBM is also used as an umbrella term for databases descended from Ken’s original DBM, such as ndbm, gdbm, and lmdb. Sometimes it refers to the libraries or routines used to work with those databases.

There’s a groaner about the name of one of those descendants, ndbm:

> NDBM may stand for **New** DBM, but it’s been around for quite a while. It’s like Naples (Neapolis): the city is more than 2,700 years old, yet its name literally means **New** Town.

As one of the earliest key-value databases, DBM influenced many later database systems, most notably SQLite, one of the most widely deployed database engines, with supposedly the second-highest installation count in the world. Version 1 of SQLite was little more than a wrapper around gdbm, a DBM descendant. The README for SQLite version 1 put it like this:

> SQLite: An SQL Database Built Upon GDBM

----


> Although NDBM is now old - like the city named New Town ('Neapolis') by the Greeks in about 600BC and still called Naples today - it remains the baseline DBM.
>
> —— Kew, Nick (2007). *The Apache Modules Book: Application Development with Apache*. Prentice Hall Professional. ISBN 9780132704502. p.80


Now let’s give DBM a spin using PHP, “the best language in the world.” Why PHP? It comes with an extension called DBA ([https://www.php.net/manual/en/book.dba.php](https://www.php.net/manual/en/book.dba.php)), though I’d guess not many people have ever used it.

```bash
$ php -r "var_dump(dba_handlers());" 
array(5) {
  [0]=>
  string(4) "ndbm"
  [1]=>
  string(3) "cdb"
  [2]=>
  string(8) "cdb_make"
  [3]=>
  string(7) "inifile"
  [4]=>
  string(8) "flatfile"
}
```

First, let’s use `dba_handlers()` to see which DBM backends the system supports. Both ndbm and cdb in this list are derived from DBM. Next, a short snippet shows how to create, read, update, and delete records in DBM (ndbm).

```php
<?php
$id = dba_open("/tmp/test.db", "n", "ndbm"); // mode `n` for create, truncate and read/write access
if (!$id) {
    echo "dba_open failed\n";
    exit;
}

dba_replace("key", "This is an example!", $id);
if (dba_exists("key", $id)) {
    echo dba_fetch("key", $id), PHP_EOL;
    dba_delete("key", $id);
}
var_dump(dba_fetch("key", $id));

dba_close($id);
```

The third argument to `dba_open()` is the name of the DBM-family database backend (called a handler in PHP’s DBA extension). In design-pattern terms, DBA is the interface, and the handler is the implementation class. In MySQL terms, DBA is like MySQL Server, and the handler is like a pluggable storage engine.

Here we’re using the `ndbm` handler. Here’s what we get when we run the script:

```bash
/tmp $ php dbm.php
This is an example!
bool(false)
```

We can also use the `strings` command to take a peek at the data stored in the DBM database.

```php
// $id resource returned from `dba_open`
dba_replace("key", "This is an example!", $id);
dba_replace("foo", "bar", $id);
dba_sync($id);
```

```bash
$ strings test.db.db
barfoo
This is an example!key
```

There’s a groaner about the name ndbm:

> Although NDBM is now old - like the city named New Town ('Neapolis') by the Greeks in about 600BC and still called Naples today - it remains the baseline DBM.
>
> —— Kew, Nick (2007). *The Apache Modules Book: Application Development with Apache*. Prentice Hall Professional. ISBN 9780132704502. p.80

NDBM may be called **New** DBM, but it’s been around for quite a while. Just like Naples: the city is more than 2,700 years old, yet its name literally means **New** Town.