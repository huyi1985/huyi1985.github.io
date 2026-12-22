# How Programmers Remember Lyrics: A Song That Fits in One Line of Regex

The background music at Japan’s DAISO stores (roughly the equivalent of China’s MINISO) is a song called “HAPPY PRICE PARADISE -あるお店の物語-.” It’s been playing on a loop since 2020.

The entire song uses just six English words, split into three pairs. The words in each pair sound alike (well, maybe only if you’re Japanese):

- happy / hyper
- price / prime
- paradise / paradigm

Each line is three words long. At first it sounds like they’re singing the same thing over and over, but listen closely and you’ll notice the words change a little from one section to the next. It’s a serious earworm. Apparently, some shoppers have walked in to buy something and ended up forgetting what they came for.

Each line has three slots, with two possible words for each slot. So that “slogan” that sounds exactly the same every time is actually one of the following six lines:

- happy price paradise
- hyper price paradise
- happy prime paradise
- happy price paradigm
- hyper prime paradigm

You might not have guessed it, but the lyrics **fit in a single line of regex**:

`/h(appy|yper) pri(ce|me) paradi(se|gm)/`

To capture the way the English words are pronounced in Japanese, someone online wrote a regex using katakana:

`(ハ(ッピ|イパ)ープライ[スム]パラダイ[スム](ダイソー)?)+`

- happy → ハッピー
- hyper → ハイパー
- price → プライス
- prime → プライム
- paradise → パラダイス
- paradigm → パラダイム

As you can see, *price* and *prime* differ only in their final sound (プライ**ス** / プライ**ム**), and the same goes for *paradise* and *paradigm* (パラダイ**ス** / パラダイ**ム**). The “DAISO” (ダイソー) chant doesn’t come at the end of every line, so the regex uses `?` to make it optional.

Someone else turned the lyrics into a UML state diagram, reusing the two states for **ス** and **ム**:

![Japanese lyrics state diagram with branching and looping arrows, katakana boxes, and start/end ovals](img1.webp)

Of course, diagramming song lyrics is nothing new. “Hey Jude” got its own famous “flowchart,” which even made it onto T-shirts.

![White T-shirt printed with a Hey Jude lyrics flowchart ending in a “na” loop](img2.webp)


The technical term for the “Hey Jude” flowchart is **railroad diagram** (more formally, a syntax diagram). The lines fan out like railroad tracks: branches give you choices, loops tell you what you can repeat, and any path that takes you from the entrance all the way to the exit produces a grammatically valid sentence.

The best-known set of railroad diagrams is up on json.org. When Douglas Crockford defined JSON in 2001, he used railroad diagrams to show its syntax at a glance.

![JSON syntax railroad diagrams with braces around object fields and brackets around array values](img3.webp)