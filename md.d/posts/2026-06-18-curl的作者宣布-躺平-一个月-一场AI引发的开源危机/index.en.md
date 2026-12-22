# curl’s Creator Is Taking a Month Off: An AI-Fueled Open Source Crisis

**In July 2026, the curl maintainers announced a pause on accepting security vulnerability reports. Not because the tool that powers tens of billions of networked devices worldwide was secure enough, but because the people keeping watch over it were running out of steam.**

## A Command Hiding in Tens of Billions of Networked Devices

To most developers, `curl` is just a simple command. Type `curl https://api.example.com` and you’ve got your data. But this handy little tool is practically everywhere: Android phones, Linux servers, Tesla infotainment systems, the PlayStation 5, NASA’s Mars probes…

**curl was born in 1998**. Swedish programmer **Daniel Stenberg** was tired of copying exchange rates from a web page by hand, so he **whipped up** a script to fetch them. No one expected this “lazy person’s tool” to become a pillar of internet infrastructure 28 years later.

![Daniel Stenberg reclines barefoot in a blue jacket on a lawn lounger](img1.webp)

On June 15, 2026, Daniel announced that the curl project would stop accepting all security vulnerability reports from July 1 through August 3. The release of curl 8.22.0, originally planned for August, was also pushed back to September 2.

He gave the break a name: “curl summer of bliss”—the **Summer of Bliss**.

## AI Reshaped Security Vulnerability Reporting

Daniel has maintained curl full-time since 2019. He **works more than 50 hours a week**, seven days a week, with no set time to clock out.

“It’s my job and my hobby, and no one’s counting my overtime,” he once wrote on his personal blog. What keeps curl going isn’t the backing of some company, but the **sense of duty that comes with being an old-school open source maintainer**: “We have pride, we have a conscience, and we can’t just stop caring about our code.”

That pride is why curl has hardly ever had a major security incident. The story took a turn around March 2026.

Starting in late 2024, AI code analysis tools matured rapidly. Security researchers began using large language models at scale to help find vulnerabilities. At first, all they brought were **bogus vulnerabilities dreamed up by the models**.

Daniel documented one typical case: someone used ChatGPT to generate a report about a WebSocket buffer overflow. It was neatly formatted, included a thorough analysis, and even came with a “recommended fix.” Daniel and the team spent nearly 20 minutes going over the code before confirming that the vulnerability simply didn’t exist.

By 2025, reports like these made up around 20% of all submissions, while the share of reports that turned out to be real vulnerabilities plunged from a historical rate of over 15% to less than 5%. “We’re getting vulnerability reports almost every day now,” Daniel wrote in a May blog post.

Behind those numbers was a crisis brought on by the widespread adoption of AI.

curl’s bug bounty program ran from 2019 to 2025, uncovering 87 real vulnerabilities and paying out more than $100,000 in total. But once AI analysis tools entered the picture, the bounty itself became a magnet for junk reports. On January 31, 2026, Daniel announced that the program was ending. His reason was blunt: “The endless stream of junk submissions is taking a serious toll on the maintainers.”

Once the bounty program shut down, though, things took an **unexpected turn**.

In March 2026, Daniel returned to HackerOne, a platform where security researchers submit vulnerability reports, and found that the reports had changed. Less junk, more substance. After a phase that was all about volume, researchers who actually knew security started putting AI tools to much better use.

“Almost every security report now uses AI tools,” Daniel wrote in an April analysis. The share of reports confirmed as real vulnerabilities climbed back to around 15%, roughly where it had been in 2024.

As quality went up, volume soared too. Reports came in twice as often in 2026 as in 2025, and four to five times as often as in 2024. In a single release cycle, the team confirmed 12 vulnerabilities, a project record.

“**High-quality chaos**” was Daniel’s name for this phase.

Meanwhile, commercial AI companies had their eyes on curl too. In April 2026, Anthropic announced that its AI model Mythos had scanned all 176,000 lines of curl’s C code. Of the five “vulnerabilities” it turned up, three were false positives, one was an ordinary bug, and only one was a real vulnerability—and a low-severity one at that.

Daniel’s verdict on the publicity was that it was “**primarily marketing**.” Either way, scans like these mean curl will stay in the spotlight.

## curl Isn’t Alone

After March, the pressure on the curl team finally crossed some invisible line.

For the first time, Daniel’s wife told him she was worried: “**Your work and your life are seriously out of balance.**” That conversation became the catalyst for the Summer of Bliss.

curl’s predicament isn’t unique. It’s a new problem for open source infrastructure in the AI era: as AI makes vulnerabilities much easier to find, the cost of keeping the open source ecosystem secure rises sharply. And it’s still often a handful of individuals, driven by a sense of duty, who bear that cost.

Apache Log4j shut down its bounty program at the end of February 2026 for much the same reason. Other major open source projects, including the Linux kernel, Firefox, and Python, have all confirmed that they’re seeing the same surge in vulnerability reports.

This is no longer just a story about a tired developer who wants to take a break. It’s a bigger question: **Who foots the bill for internet infrastructure?**

Some people have asked: Vulnerabilities don’t take vacations, and neither do hackers. So what’s the point of putting security reports on hold?

Daniel’s response was one sentence: “Then we get to read about it in August.”

We can wait until fall for curl 8.22.0.

🔚

Further Reading