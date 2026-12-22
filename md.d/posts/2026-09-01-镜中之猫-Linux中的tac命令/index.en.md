# The Cat in the Mirror: Linux’s tac Command

There’s a lesser-known “cat” in the Linux world called tac. Run tac file.txt, and the last line of the file comes out first, followed by the second-to-last. The whole file is printed backward, one line at a time (Figure 2).

![Linux penguin beside terminal panels showing cat printing five lines and tac reversing their order](img1.webp)

Unlike tail, which only shows the last few lines of a file, tac reverses the order of the entire file. It can come in handy alongside commands like head and grep when you want the newest log entries at the top, where they’re a little easier to read.

The name tac is a neat bit of wordplay. Hold cat up to a mirror and you get tac. The behavior is a mirror image, too: cat prints from start to finish, while tac starts at the end and works its way back.

The name cat is short for concatenate, meaning “to join things together.” It had nothing to do with cats to begin with, but the Linux world ran with the pun and raised a whole menagerie: batcat, the winged cat that highlights code; zcat, which decompresses files; netcat (nc), which makes network connections; kafkacat (kcat), which consumes Kafka messages; and lolcat, whose specialty is turning terminal output into a rainbow.