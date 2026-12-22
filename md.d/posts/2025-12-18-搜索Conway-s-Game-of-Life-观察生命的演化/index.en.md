# Search for Conway's Game of Life and Watch Life Evolve

When I was a kid, I loved looking at the window screen after it rained.

After a shower, the countless little squares in the mesh turned into a makeshift animation screen. Some held a rainbow-colored film of water; others were empty. If you stared long enough, you could see the squares constantly changing “state”: one film would suddenly vanish, while another would quietly appear in a different square. Sometimes there was even a rhythm to it: a few squares would light up, then a few others would go dark. Clusters of water films formed irregular little “creatures” that shimmered in all the colors of the rainbow and slowly “crawled” across the screen.

It turns out that this childhood memory bears a striking resemblance to a mathematical model proposed in 1970 by the British mathematician John Conway. He called it the “Game of Life,” but despite the name, it isn't a game in the usual sense: **no players, no goals, no winners or losers**. Conway wanted to see how simple rules could give rise to rich behavior.

The Game of Life takes place on an infinite two-dimensional grid. Each cell is either “alive” or “dead,” and what happens to it depends entirely on a few simple rules and the state of its eight neighbors. For example, a dead cell with exactly three live neighbors comes to life in the next round, while a live cell with fewer than two live neighbors dies of loneliness…

![In the Game of Life, each cell is either “alive” or “dead”](img1.webp)

Out of curiosity, I typed “Conway's Game of Life” into a search engine. The results page wasn't quite what I expected:

🎬

Four buttons suddenly appeared on the right, including ▶️ and ⏸️, like the controls on a video player. Patches of pale blue squares gradually emerged in the background, their states changing in ways that looked random but seemed to follow some sort of pattern. Like the window screen after the rain, the page had come “alive.” Some pale blue polygonal “creatures” began to change shape and wriggle around. The squares on the right looked darker than the ones on the left. I wasn't imagining that, was I?

Google was showing me what Conway's Game of Life was in the most intuitive way possible.

I opened the browser's developer tools and spotted an extra `<canvas>` tag in the page's HTML. The whole evolution of “life” was playing out on that one canvas.

![An extra `<canvas>` tag in the page's HTML](img2.webp)

Staring at the page, I felt like a kid again, watching those little films of water flicker across the window screen. And all it took was a handful of simple rules. What looks like chance can intertwine with what is inevitable to give rise to “life.”