%% Why is the Unix touch command called touch, and what does it have to do with new/create/update?

The touch command updates a file’s access time (atime) and modification time (mtime), or creates a new file. English isn’t my first language, so I’ve always wondered what touch has to do with update or create (or, if we’re going by the system call, the misspelled creat).

The act of touching makes me think of a famous painting: Michelangelo’s The Creation of Adam in the Sistine Chapel. God extends a finger on his right hand, and Adam raises his own in response. Their fingertips almost touch. There really is a sense of “creation” in that moment.

The other day, while reading Seven Languages in Seven Weeks, I came across a bit of Scala code illustrating the difference between mutable and immutable. From the context, touch does seem to have something to do with change/update, though the finer shades of meaning are lost on me. %%

**Why is the Unix command `touch` called _touch_? How is it related to new/create or update?**

The Unix `touch` command is used to **update** a file’s access time (`atime`) and modification time (`mtime`), or to **create** (misspelled `creat` in the system call) a new file. Since English isn’t my first language, I’ve always wondered why this kind of action is called _touch_.

The word makes me think of Michelangelo’s _The Creation of Adam_, where God and Adam reach out and their fingers nearly ***touch***. In that moment, _touch_ seems to carry a sense of **creation**.

While reading _Seven Languages in Seven Weeks_ recently, I saw a Scala example explaining mutable vs. immutable data. In that context, **_touch_** also seemed to suggest a small change or **update**.

I’m not sure I fully understand the nuance. Would love to hear how native speakers or longtime Unix users interpret the choice of the word.

```scala
scala> var mutable = "I am mutable"
mutable: java.lang.String = I am mutable

scala> mutable = "Touch me, change me..."
mutable: java.lang.String = Touch me, change me...

scala> val immutable = "I am not mutable"
immutable: java.lang.String = I am not mutable

scala> immutable = "Can't touch this"
<console>:5: error: reassignment to val
```