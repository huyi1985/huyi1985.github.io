%% 
These days, for most programmers—and especially the CRUD boys—“What’s a covering index?” is such a tired interview question that even fresh grads can probably recite the answer in their sleep. (Whether it’s useful in practice is another story. Watch me toss in a `SELECT * ...` and there goes the benefit.)

Back in the day, though, **D. Richard Hipp**, the creator of the famous SQLite database, hadn’t even heard of the concept. But just a few hours after learning about it from a fellow database developer (read: rival) from MySQL at a conference, he added covering index support to SQLite on the flight home.

Richard told this story in an interview. He’d been invited to fly to Germany for a PHP conference because PHP had just integrated SQLite, and the organizers wanted him to give a talk about it. As luck would have it, MySQL co-founder David Axmark was there too.

In his talk, David explained how MySQL implemented **covering indexes**, and it was a revelation for Richard. A covering index contains multiple columns, and if a query only needs columns in that index, the database can get everything it needs straight from the index without looking up the original table. It’s a neat trick for speeding up queries.

Inspiration struck on the flight home. Richard’s row happened to be nearly empty, so with plenty of room to spread out, he rolled up his sleeves, opened his laptop, and knocked out the new feature right there over the Atlantic. Talk about productivity! 
%%

# Even the Father of SQLite Once Had No Idea What a Covering Index Was

These days, for most programmers—especially those who spend their days doing CRUD—“What’s a covering index?” is about as basic as interview questions get. It’s been asked so often that even fresh grads can rattle off the answer.

But honestly, how often do you get to use one in practice? Throw in a `SELECT * ...` and there goes the benefit~😂

Here’s the thing, though: back in the day, even SQLite creator D. Richard Hipp had no idea what a covering index was! You read that right: this database veteran had never come across the concept. He first heard about it when he happened to meet MySQL co-founder David Axmark at a PHP conference in Germany. And by the time his flight home landed, he’d already added covering index support to SQLite!

Richard recalled in an interview that PHP had just integrated SQLite, so the conference organizers invited him to Germany to talk about it. As luck would have it, David Axmark from MySQL was there too. In his talk, David explained how MySQL implemented covering indexes, and it was a revelation for Richard. The idea is simple: if all the columns a query needs are already in the index, the database can pull the results straight from the index instead of going back to the original table. It’s a neat way to give queries a speed boost!

On the flight home, Richard was fired up. He cracked open his laptop, rolled up his sleeves, and finished the new feature somewhere over the Atlantic 💻✈️✨

That’s what’s so great about tech: one conference and one conversation might be all it takes to spark an idea that “changes the world”!

![](img1.bmp)