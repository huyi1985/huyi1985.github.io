# Can a GAN Generate Level Maps for the Famicom’s *Battle City*?

Over the past couple of days, I tried a fun little proof of concept (POC): **Can a GAN (generative adversarial network) create level maps that could pass for originals from the Famicom version of *Battle City*?**

![A level map from the Famicom version of *Battle City*](img1.png)

I’m still a beginner when it comes to machine learning, neural networks, and all that. I haven’t quite made myself sit down and study them properly. But over the years, I’ve come across a few classic examples of what **GANs** can do. One is generating fake maps so convincing they can throw off an adversary’s judgment. Another is apps that seem to “restore” a pixelated image to its original form, when really the model is just making an educated guess. If you’ve never seen the original, that “looks real enough” image the model gives you might as well be real. As the saying goes, “When the false is taken for true, the true becomes false.”

**GAN** stands for **Generative Adversarial Network**, a common deep-learning architecture. It has two parts: a **generator** and a **discriminator**.

The **generator** plays the counterfeiter, trying to make data that looks real. The **discriminator** plays the counterfeit detector, trying to tell the real data from the fakes. As the two square off, each gets better at its job. It’s an arms race: whenever the counterfeiter gets a little cleverer, the detector has to get cleverer still.

Back to the game: the original Famicom release of *Battle City* contains 36 levels (one is used only for the demo), which gives us 36 maps. Each level map is essentially a **13×13 grid**. Each cell holds an integer from 0 to 13 representing one of **14 terrain types**: 4 means brick wall, 10 means water, 11 means bushes, and so on.

![A level map is essentially a 13×13 grid, with each cell holding an integer from 0 to 13 to represent one of 14 terrain types](img2.webp)

So the question is simple: **Can a GAN learn what makes these 13×13 maps tick, then generate new ones that make players think, at first glance, “Yep, that’s an original level”?**

I have to say, today’s AI tools are ridiculously good. I’d never written any GAN training code before, but all I had to do was describe what I wanted, and in minutes the AI gave me the whole thing: the model definition, the training loop, and the code to debug and test it.

At a high level, this GAN is a generator plus a discriminator.

The **generator** takes a 100-dimensional random noise vector as input (in other words, 100 random numbers) and passes it through three fully connected layers to produce a **13×13×14** tensor. The 13×13 is the map size, and the 14 values at each cell give the probability distribution over the 14 terrain types.

The **discriminator** flattens the input 13×13×14 map tensor, then progressively reduces its dimensions through three fully connected layers of its own. It outputs a single number between 0 and 1: the estimated probability that the map comes from a real level.

![The GAN consists of a generator and a discriminator](img3.webp)

To see how the results actually looked in-game, I also wrote a script to inject them into the ROM. It encoded a GAN-generated 13×13 map and overwrote the map data for Level 1. Then I fired up the emulator to see what I’d got.

![A GAN-generated level map](img4.webp)

As you can see, the GAN can churn out random, “valid” maps, but they lack the clear spatial structure of the originals. Some *Battle City* levels have neatly ordered geometric layouts, while others are built around unmistakable visual patterns. By comparison, the GAN’s maps look more like someone threw a bunch of terrain tiles together and called it a level. There’s clearly plenty of room for improvement.

![Some levels are built around unmistakable visual patterns](img5.png)