# The Most Confident (and Most “Arrogant”) Documentation in Computing History

The **Unix V3** (February 1973) man page for `init(VII)` ends with what might be the most confident—or most “arrogant”—note in computing history:

![Excerpt from the Unix V3 init(VII) man page](img1.png)

In the entire archive of historical Unix releases, this may be the **only** man page that dared to declare, for all to see, “**BUGS: none possible**.” Two lines that went down in documentation history as the most confident—or, if you prefer, the most “arrogant.”

The man page is unsigned, but `init` was most likely written by **Ken Thompson**. He built virtually all of Unix’s process startup machinery himself, from booting the system to calling `fork` to start a `getty` process for each terminal.

On the PDP-11, all of `init` fit into a few hundred lines of assembly. Ken probably figured: **What could possibly go wrong in a program this short?**

![Bearded man in a striped shirt rests his head beside a chessboard and clock](img2.webp)

By **Unix V4**, though, that “confidence” had suddenly vanished. Here’s how the `init` man page ended:

![Excerpt from the Unix V4 init(VII) man page](img3.webp)

The `DIAGNOSTICS` and `BUGS` sections were gone altogether.

(I think I just found a bug. The date on the Unix V4 `init` man page is wrong—why is it the same as V3’s? Come to think of it, even V3’s date is wrong: June 1972 should be the release date for UNIX V2.)

To dare to claim “BUGS: none possible,” you need a few things to be true:

- **Tiny codebase**: The whole program fits in one person’s head
- **Fixed hardware**: The same few PDP-11s and the same handful of terminal types
- **Very few users**: Just that small group of researchers at Bell Labs
- **The author is the maintainer**: The person who wrote the code is the only one fixing its bugs

Under those conditions, saying “bugs are impossible” might not have been an exaggeration, let alone arrogance.

But after Unix V4, those conditions gradually faded away. Unix gained more users, hardware platforms began to diverge, and `init` came to rely on external scripts. The system grew too complex for any one person to wrap their head around.

From the “bugs are impossible” **init** of Unix V3 to today’s **systemd** (over a million lines of code and a full-fledged bug tracker), the evolution of `init` captures, in miniature, how software engineering went from a craft to an industry.