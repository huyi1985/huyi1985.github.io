# Decoy Font: A Typeface Designed to “Fool” AI

AI is getting better and better at “reading” images. These days, text in a picture rarely escapes the eagle eyes of OCR systems and large vision models. That raises a new research question: How can we keep text readable for humans while stopping AI from recognizing it—or even tricking it into **reading a carefully crafted decoy message instead**?

Recently, **an open-source typeface called Decoy Font** offered a creative answer.

![Sample text rendered in Decoy Font](img1.png)

What does the image say? SORRY ROBOT or HAPPY HUMAN?

Bring your phone a little closer, or try squinting. Did the words change?

That’s the trick behind Decoy Font: the same piece of “text” can carry two completely different messages at once. There’s no encryption or text obfuscation involved. Instead, the font takes advantage of differences in how humans and AI process images, so AI “sees” something else entirely.

A classic example of the same idea is the optical illusion that looks like Einstein up close but turns into Marilyn Monroe from farther away. The image overlays information at different spatial frequencies. Depending on how far away you’re standing, your eyes naturally pick up on different parts of the image.

![A classic illusion that layers spatial frequencies: Einstein up close, Marilyn Monroe from a distance or when you squint](img2.webp)

Decoy Font brings that idea to type design. Each character is actually made up of two layers:

- **High-frequency information**: Thin strokes outline the characters of a decoy message meant to fool AI;
- **Low-frequency information**: Blurry patches of background color form the message humans are meant to read.

Squint, and you can make out the intended message. Many AI vision models, on the other hand, are more likely to read the decoy. That’s how Decoy Font can throw off OCR or AI-powered scraping.

Most large vision models and OCR systems currently rely on local textures, edges, and sharp outlines to recognize text. As a result, the high-frequency outlines tend to win out, while the message a human reader can make out goes unnoticed.


![Decoy Font successfully fools Yuanbao](img3.webp)


In short, humans and AI aren’t reading the same thing.

Of course, that doesn’t mean AI will never see through the trick. As the developer points out, this is more of a visual adversarial technique than encryption in any real sense. AI systems could still recover the hidden message in the future by blurring the image before reading it, analyzing it at multiple scales, or following a specially crafted prompt.

Decoy Font isn’t a reliable security measure, but it already suggests a few fun uses:

- Making it harder for OCR to pick up sensitive information automatically;
- Designing new kinds of CAPTCHAs;
- Making playful “secret messages” that are easy for humans to read but hard for AI to decipher

The creator of Decoy Font also plans to extend the technique to more languages, including Chinese. Compared with Latin letters, Chinese characters have more complex stroke patterns and more uniform dimensions, giving designers more room to layer information at different spatial frequencies. In theory, the technique could hide messages even more effectively in Chinese typefaces than in English ones.