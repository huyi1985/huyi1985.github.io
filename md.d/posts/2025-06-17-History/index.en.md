Someone once asked Ken Thompson, “If you could do it all over again, how would you redesign UNIX?”  
He laughed and said, “I’d spell `creat` with an e: `create`.”

That system call with a missing letter was born out of a decidedly geeky experiment.

Back in 1968, Ken and Dennis found a nearly forgotten PDP-7 minicomputer in a corner of the lab. They ported their homemade game 🎮 **Space Travel** to run on the machine’s bare hardware.

Once the game was up and running, Ken seized the opportunity to implement a file system he’d designed on paper during the MULTICS project. But a file system alone doesn’t make an operating system. Before long, they’d written their first command interpreter (a shell) and a set of basic tools for creating, deleting, and copying files.

That was the beginning of UNIX. And the `creat` system call—the one people still ask about on Stack Overflow and other tech forums—was born in that very code.

Here’s a snippet of the original `creat` assembly code 👇

https://archive.computerhistory.org/resources/access/text/2019/09/102785108-05-001-acc.pdf P43

### 🕰 The Origins of UNIX

**The year was 1968.**  

Ken Thompson and his colleagues in the Computer Research Group at Bell Labs had contributed significantly to the MULTICS project — a visionary computing environment. However, MULTICS had taken a wrong evolutionary turn. While it offered sophisticated features, it required substantial computing power. Its production versions proved too large and too slow, and the original design had to be scaled back during implementation.

Still, several working versions of MULTICS were completed, providing a pleasant computing environment. In contrast, Bell Labs’ alternative — a GE 645 emulating a GE 635 — was primarily batch-oriented, awkward, and unfriendly, despite its timesharing support.

Ken Thompson, along with Dennis Ritchie and Joseph Ossanna, didn’t want to lose the comfort MULTICS had provided. They began lobbying management for an **interactive time-sharing machine**, like the newly introduced **DEC-10**, on which they could build their own system. The DEC-10 was powerful and came with an impressive interactive environment — but it was **very expensive**.

**The year was 1968.**

Ken Thompson and his colleagues in Bell Labs’ Computer Research Group had made major contributions to MULTICS, a visionary computing environment. But somewhere along the way, MULTICS took a wrong turn. It offered sophisticated features at the cost of enormous computing demands. The production versions were big and slow, and much of the original design had to be cut back during implementation.

Even so, the team managed to get several versions of MULTICS working, and they were pleasant to use. Bell Labs’ alternative—a GE 645 emulating a GE 635—supported time-sharing, but it was still primarily a batch system, and a clumsy, unfriendly one at that.

Ken Thompson, Dennis Ritchie, and Joseph Ossanna weren’t keen to give up the comforts of MULTICS. They began lobbying management for an **interactive time-sharing system**, such as the newly introduced **DEC-10**, on which they could build their own operating system. The DEC-10 was powerful and had an excellent interactive time-sharing environment—but it was also **very expensive**.

---

### ❌ Management Says No (Repeatedly)

Ken’s request for a DEC-10 was **repeatedly rejected**. Management, disillusioned by MULTICS’ failure, was unwilling to fund another OS project that felt like “MULTICS on different hardware.”

At the same time, Ken was working on a program called **Space Travel**, which simulated the movement of celestial bodies and a spaceship landing on planets. Though he installed it on the GE system, he found its performance unsatisfactory and the cost exorbitant — reportedly **$75 per game**, according to Dennis.

Luckily, Ken and Dennis discovered a **little-used PDP-7** sitting in a corner. Using the GE system, they created a **paper-tape executable** of Space Travel to run on the PDP-7’s bare hardware.


Ken asked for a DEC-10 more than once, only to be **turned down every time**. Disappointed by the failure of MULTICS, management had no interest in funding another operating system project that looked like “MULTICS on different hardware.”

Meanwhile, Ken was developing a program called **Space Travel**. It simulated the motion of bodies in the solar system and let players pilot a spaceship and land on different planets. He got it running on the GE system, but it ran poorly and cost a fortune—according to Dennis, a single game could cost a whopping **$75**.

Luckily, Ken and Dennis spotted a **PDP-7 that hardly anyone used** sitting in a corner. They used the GE system to create a **paper-tape executable** of Space Travel and ran it on the bare PDP-7 hardware.

---

### 💾 In the Beginning...

With Space Travel running, Ken had a reason to implement the theoretical file system he had designed during the MULTICS project. Naturally, a full system required more — so the team wrote the first **command interpreter (shell)** and simple **file manipulation utilities**. Initially, they cross-compiled code from the GE to the PDP-7. Once an assembler was ready, the system became **self-hosting**.

This early system already had many **UNIX-like features**, including:

- `fork()` for multiprocessing
- A file system with **i-nodes**
- Special file types for directories and devices
- Support for **two users simultaneously**

### 💾 Starting from Scratch…

With Space Travel up and running, Ken finally had a reason to implement the **theoretical file system** he’d designed during the MULTICS project. Of course, a file system alone wasn’t enough, so the team wrote their first **command interpreter (shell)** and some **simple file utilities**. At first, they cross-compiled code for the PDP-7 on the GE system. Once they had an assembler, the system became **self-hosting**.

This early system already had many **features that would come to define UNIX**, including:

- `fork()` to support multiple processes
- A file system built around **i-nodes (index nodes)**
- Special file types for directories and devices
- Support for **two users at once**

---

### 🧩 From MULTICS to UNIX

MULTICS stood for **MULTiplexed Information and Computing System**. In 1970, Brian Kernighan jokingly dubbed their two-user version **“UNICS”** — **UNiplexed Information and Computing System** — as a light-hearted jab at the bloated MULTICS. (Some joked MULTICS meant “Many Unnecessarily Large Tables In Core Simultaneously.”)

Eventually, "UNICS" became simply **"UNIX"**, and the name stuck.

MULTICS stood for MULTiplexed Information and Computing System. In 1970, Brian Kernighan took a playful swipe at the bloated MULTICS by dubbing their two-user version “UNICS,” short for UNiplexed Information and Computing System. (Another joke had it that MULTICS stood for “Many Unnecessarily Large Tables In Core Simultaneously”—in other words, too many oversized tables in memory at once.)

Eventually, “UNICS” became “UNIX,” and the name stuck.

---

### 💡 The First UNIX Machine

The PDP-7 was **borrowed** and **underpowered**. The team submitted another proposal, this time for a **PDP-11/20**, with the concrete goal of researching **text processing**. Unlike the DEC-10, the PDP-11 was much cheaper. Management approved it.

In **1970**, UNIX was ported to the PDP-11/20 — a significant effort, as the system was entirely written in assembler. Tools like `roff` (a forerunner to `troff`) and a text editor were ported over, making the machine a legitimate **text-processing system**.

Coincidentally, the **Bell Labs patent office** was looking for such a system and chose the PDP-11/20 UNIX machine over commercial alternatives — making them the **first official UNIX users**.

💡 The First UNIX Machine
The PDP-7 was on loan, and it didn’t have much computing power. So the team put in another proposal, this time for a PDP-11/20, with a specific purpose in mind: text-processing research. The PDP-11 was much cheaper than the DEC-10, and this time management approved the purchase.

In 1970, UNIX was ported to the PDP-11/20. It was no small job, since the entire system was written in assembly language. The team also brought over tools such as roff (the predecessor of troff) and a text editor, turning the machine into a full-fledged text-processing system.

As luck would have it, the Bell Labs patent office was looking for just such a system. They chose the PDP-11/20 running UNIX over the commercial alternatives, making them the first official UNIX users.