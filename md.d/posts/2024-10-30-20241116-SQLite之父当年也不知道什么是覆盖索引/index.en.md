In today’s absurdly cutthroat IT and internet job market, “What is a covering index?” sounds like one of those tired, by-the-book interview questions that even fresh grads could answer in their sleep. (Whether I’d ever use one in practice is another story. I mean, one `SELECT *` and…)

And yet back in the day, **D. Richard Hipp**, the creator of the famous SQLite database, had never heard of the concept either. What sets Richard Hipp apart from us mere mortals is that within hours of hearing about it from a fellow database developer (read: archrival) at MySQL, he added covering index support to SQLite on the flight home from the conference.

![img](img1.jpg)

> SQLite creator **D. Richard Hipp** (United States, born 1961-04-09)

Richard Hipp told this story in an interview (<https://corecursive.com/066-sqlite-with-richard-hipp>). I’ve brought over the audio clip. Below are my translation and the original transcript.

> Note: Adam is the host of the interview.

**Richard:** ... I’d never heard of a **covering index** before. Once I was invited to fly out to a PHP conference somewhere in Germany. PHP had already integrated SQLite, so the organizers wanted me to give a talk about it. So I flew out to the conference. As it happened, David Axmark, one of the founders of MySQL, was there too.

In his talk, David explained how MySQL implemented **covering indexes**. I immediately thought it was a brilliant idea. A covering index is an index with multiple columns. If you query on the first few columns and the results you want are in the remaining columns, the database engine can use the index alone without going back to the original table. That makes the query faster.

**Adam:** It sounds like a key-value store, only on the index.

**Richard:** Right, right. So on the Delta flight home, the plane wasn’t very full, and I had a whole row to myself. I rolled up my sleeves, spread out, opened my laptop, and implemented covering indexes for SQLite somewhere over the Atlantic.


![img](img2.jpg)

David Axmark, one of the founders of MySQL AB (Sweden, born 1962-05-28)

Here’s the original transcript:

> **Richard:** ... I had never heard of, for example, a **covering index**. I was invited to fly to a conference, it was a PHP conference in Germany somewhere, because PHP had integrated SQLite into the project. They wanted me to talk there, so I went over and I was at the conference, but David Axmark was at that conference, as well. He’s one of the original MySQL people.
> 
> David was giving a talk and he explained about how MySQL did **covering indexes**. I thought, “Wow, that’s a really clever idea.” A covering index is when you have an index and it has multiple columns in the index and you’re doing a query on just the first couple of columns in the index and the answer you want is in the remaining columns in the index. When that happens, the database engine can use just the index. It never has to refer to the original table, and that makes things go faster if it only has to look up one thing.
>
> **Adam:** It becomes like a key value store, but just on the index.
> 
 > **Richard:** Right, right, so, on the fly home, on a Delta Airlines flight, it was not a crowded flight. I had the whole row. I spread out. I opened my laptop and I implemented covering indexes for SQLite mid-Atlantic.
* * *

I think the line “the answer you want is in the **remaining** columns in the index” sent Adam down the wrong track, though. A covering index doesn’t really have much to do with a key-value store, does it? It’s not as if the columns in the `WHERE` clause are the key and the columns in the `SELECT` clause are the value.