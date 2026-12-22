# AI went on a drawing spree. Now someone’s fighting AI with AI—with a Chrome extension that blocks Ghibli-style images

ChatGPT recently unlocked a new AI image generation feature, and now a single sentence is all it takes to turn a photo into a “Ghibli-style” illustration. Within hours, Ghibli-style images and memes had taken over the internet.

People were having a field day “Ghiblifying” everything from everyday snapshots and pet photos to famous memes. Just type a prompt like “Turn this photo into a Ghibli-style illustration,” and in moments you or anyone else can look like you’ve just walked out of *Spirited Away* or *My Neighbor Totoro*. Even OpenAI boss Sam Altman couldn’t resist swapping his profile picture for a Ghibli-style version.

![](img1.png)

Plenty of articles have already covered Hayao Miyazaki’s visceral dislike of AI-generated animation and the legal questions about whether AI imitations of an art style infringe anyone’s rights. We’ll sit those debates out today and talk about something more fun: an 18-year-old programmer who goes by **faisalsayed10** had seen enough and built **No Ghibli, a Chrome extension** that uses AI image classification to block AI-generated Ghibli-style images on social media. If people are going to use AI to make these pictures, someone’s going to use AI to make them disappear. Fight AI with AI.

🔗 https://github.com/faisalsayed10/no-ghibli/tree/main


![](img2.png)

First, let’s see the extension in action:

![](img3.png)


Once the extension is switched on (right), it mercilessly blocks AI-generated Ghibli-style images like the one on the left. It doesn’t stop at the image, either: the user info and the text of the tweet get covered by the same dark gray frosted-glass overlay.

And as if that weren’t enough, **faisalsayed10** has even “thoughtfully” included a **delete mode**:

![](img4.png)

Turn it on and before you can even read a freshly loaded tweet—whoosh! It collapses into a thin slit and vanishes without leaving so much as a pixel behind. You can tell how much faisalsayed10 loves this trend.

---

The No Ghibli Chrome extension is pretty straightforward under the hood. At its core is a backend service with two parts: a **trained classification model** and an **HTTP server**. The model quickly sorts images into those with “Ghibli DNA” and those without. The HTTP server acts as the model’s spokesperson, relaying its verdict to the outside world. As shown below, pass an image URL to the **HTTP server**’s `/predict` endpoint and it returns the image’s class and the probability assigned to it—in other words, how sure the model is that it got it right.

![](img5.png)
The model itself is fairly simple, too: it’s a binary classifier based on MobileNet. Developed by Google, MobileNet is a lightweight convolutional neural network (CNN) designed for mobile and embedded devices. It has fewer parameters and runs more efficiently than conventional deep learning models, making it a good fit for phones, edge devices, and real-time processing.

Every input image is first converted to RGB and resized to 224 × 224 pixels, then preprocessed with MobileNet’s `preprocess_input()` function. MobileNet extracts the image features, which then pass through a fully connected (Dense) layer with a `sigmoid` activation function to produce the probability that the image is Ghibli-style.

![](img6.png)

```python
from tensorflow.keras import layers, models

# Load MobileNet with pretrained weights.
base_model = tf.keras.applications.MobileNet(
    input_shape=(224, 224, 3),
    include_top=False,  # Remove final classification layers
    weights="imagenet",
    pooling="avg",  # Global average pooling gives a fixed-length vector output
)
base_model.trainable = False  # Freeze the base model

# Create the new model by stacking a classification head on top of MobileNet.
inputs = tf.keras.Input(shape=(224, 224, 3))

# Preprocess inputs using MobileNet's own preprocessing function
x = tf.keras.applications.mobilenet.preprocess_input(inputs)

# Extract features using MobileNet
x = base_model(x, training=False)

# Add a Dense layer for binary classification (sigmoid activation outputs a probability)
outputs = layers.Dense(1, activation="sigmoid")(x)
model = models.Model(inputs, outputs)

# Compile the model
model.compile(optimizer="adam", loss="binary_crossentropy", metrics=["accuracy"])

model.summary()
```

---

Making pictures with AI and using AI to make them go away are both fun quirks of technological progress. Some people can’t get enough of the Ghibli filter; others can’t wait to block every last image. Whether you’re cheering on AI creativity or would rather not have your feed carpet-bombed with AI art, there’s room for tools that do both.

Maybe it won’t be long before we see more tools that fight AI with AI. The AIs might even get into a full-blown arms race of their own.

🔚

----

## Sources

https://github.com/faisalsayed10/no-ghibli/tree/main

https://habr.com/ru/news/895642/