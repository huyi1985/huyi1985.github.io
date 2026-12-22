## A “Made-in-Japan Humanoid Robot” Takes a Walk on Video—but Guess What Got All the Attention? The Developers Are Baffled

“The development team is baffled…” Highlanders CEO Hiroya Masuoka wrote on his X account on March 17, after seeing the reaction to a video of his robotics startup’s humanoid prototype walking. So what happened?

Masuoka posted the video on X on March 16. It shows the company’s humanoid prototype **wobbling as it walks**. Highlanders bills the robot as made in Japan, and according to Masuoka’s post, its movements are controlled by AI trained through reinforcement learning. It’s still a little unsteady while the team tunes it, but they’ve managed to get it walking on feet that are small relative to its body.

 Highlanders’ humanoid robot prototype walking (1/5; source: video posted by CEO Masuoka)

 Highlanders’ humanoid robot prototype walking (2/5; source: video posted by CEO Masuoka)

 Highlanders’ humanoid robot prototype walking (3/5; source: video posted by CEO Masuoka)

 Highlanders’ humanoid robot prototype walking (4/5; source: video posted by CEO Masuoka)

 Highlanders’ humanoid robot prototype walking (5/5; source: video posted by CEO Masuoka)

On X, some users were excited to see a robot like this made in Japan. “It’s impressive that we can do this much here,” one wrote. Others pointed to shortcomings in its gait, calling it **less stable than Chinese humanoid robots**. But a whole lot of people wanted to talk about the design: “Those are some really nice thighs,” wrote one. “Those thighs are thick!” said another.

Masuoka made it clear that this wasn’t quite the reaction the team had expected: “For some reason, we’re getting a ton of comments along the lines of ‘Those thighs are REALLY nice! (?)’ and the development team is baffled…”

Highlanders is a University of Tokyo spinout founded in 2023. With a vision to “use robots to do away with labor,” the company researches and develops humanoid and quadruped robots. It also runs “KUMAKARA MAMORU,” a project that uses its four-legged robots to help prevent harm from bears.

 Highlanders’ “HLQ Pro” quadruped robot, used in KUMAKARA MAMORU (1/2)

 Highlanders’ “HLQ Pro” quadruped robot, used in KUMAKARA MAMORU (2/2)

 It can also go up and down steps (1/2)

 It can also go up and down steps (2/2)

## Is Rakuten’s Latest AI Based on a Model From China’s DeepSeek? We Asked the Company

“Was it built on a DeepSeek AI model?” That question has been popping up on X about Rakuten Group’s (hereafter Rakuten) Japanese-language LLM, “**Rakuten AI 3.0**.” Some of the Hugging Face pages where **the model** was released show references to “DeepSeek,” the AI model from the Chinese developer of the same name. When ITmedia AI+ asked Rakuten about it, the company declined to identify the base model, saying it was “not disclosed.”

 Rakuten Group logo

Rakuten AI 3.0 was released on March 17. Rakuten touts its strong Japanese-language performance and offers it on Hugging Face under the Apache 2.0 license, which permits commercial use. Its development received funding under the third round of GENIAC, an initiative supporting AI development at Japanese companies run by the Ministry of Economy, Trade and Industry and the New Energy and Industrial Technology Development Organization.

However, references to “DeepSeek-V3,” an AI model released by DeepSeek, appeared on Hugging Face pages describing Rakuten AI 3.0’s configuration, among other places. That prompted a wave of posts on X suggesting that Rakuten AI 3.0 might have been built on DeepSeek-V3.

 DeepSeek also appears in the tags

It’s **not unusual** for Japanese companies to build AI models tailored to Japanese on top of models released by overseas developers. But Rakuten’s announcement said only that the model was “based on the best models from the open-source community and developed using Rakuten’s own high-quality bilingual data, technical expertise, and research findings.” That lack of detail raised questions about transparency.

There have also been reports that DeepSeek’s AI service sends user inputs to China and produces problematic answers. The concern about where inputs are sent applies specifically to the service and should be considered separately from the model itself. Even so, some X users expressed unease at the mere involvement of Chinese-made AI.

What does Rakuten say?

When asked what Rakuten AI 3.0’s base model was, a Rakuten representative declined to answer, saying the information was “not disclosed.” The representative attributed the DeepSeek references on some Hugging Face pages to the way the site works. “The site automatically calculates things like the number of parameters in the AI model, and DeepSeek ends up being displayed. But just because it says DeepSeek doesn’t mean it is DeepSeek,” the representative said.

That said, Rakuten AI 3.0’s design file, “config.json,” specifies DeepSeek-V3 as the architecture, so the model appears to use DeepSeek-V3 as its underlying framework. What remains unclear is whether it also uses the weights produced by training DeepSeek-V3—the values that change as an AI model learns.

The representative also said Rakuten had taken steps to ensure safety. “Rakuten AI 3.0 is being developed in Rakuten’s isolated cloud environment. No data is sent outside it at all,” they said. “As for the output, we’ve trained the model further on Rakuten’s own data tailored to the needs of users in Japan, and tuned it to process inputs accurately.”

According to Rakuten, training Rakuten AI 3.0 did not involve any user information linked to Rakuten ID, the login shared across its services. The company also said it has not yet deployed Rakuten AI 3.0 in any of its AI services and is still considering how it might use the model in the future.