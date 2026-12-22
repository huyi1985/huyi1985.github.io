# If You Can Write TypeScript, You Can Understand Japanese Grammar—Can Typed Japanese Pull It Off?

Yifeng Wang and Satoshi Terasaki recently released an open-source project called **Typed Japanese**. Its goal is to **help programmers learn Japanese using TypeScript’s type system**. If you can write TypeScript, you can understand Japanese grammar—after all, **the grammar rules of a natural language can be mapped onto TypeScript’s type system**.

> **If you can write TypeScript, you can understand Japanese!**
> https://github.com/typedgrammar/typed-japanese/

**Typed Japanese** is a type-level library that encodes Japanese grammar rules in a DSL (domain-specific language), so **developers can write and annotate Japanese sentences in TypeScript and use the type checker to see whether they’re grammatical**.

Let’s look at two ideas at the heart of the project: **how Japanese verbs conjugate** and **how to describe Japanese sentences**.

## Japanese Verb Conjugation

Let’s start with a short code snippet to see how Typed Japanese uses its DSL to describe verb forms.

```ts
// https://github.com/typedgrammar/typed-japanese/blob/main/blog.md#implementing-japanese-verb-conjugation-with-type-programming

// Define simplified Japanese verb types
type SimpleJapaneseVerb = {
  type: "godan" | "ichidan";
  stem: string;
  ending: string;
};

// Define conjugation forms
type JapaneseVerbForm = "辞書形" | "て形" | "た形";
```

The code first defines `SimpleJapaneseVerb`, a simplified representation of a Japanese verb. A verb has a class (`type`, either godan or ichidan), a `stem`, and an `ending` (the okurigana). It then defines three forms: `辞書形` (dictionary form), `て形` (te-form), and `た形` (ta-form).

I get the feeling this borrows from certain Japanese textbooks: the sound-changed continuative form gets split in two just because what comes after it is different—the particle て in one case and the auxiliary た in the other. I wonder whether adding たら would earn us a separate “たら形,” too.

Here’s where the code gets interesting:

```ts
// Simplified Japanese verb conjugation
type ConjugateSimpleJapaneseVerb<
  V extends SimpleJapaneseVerb,
  Form extends JapaneseVerbForm
> = Form extends "辞書形"
  ? `${V["stem"]}${V["ending"]}`
  : Form extends "て形"
  ? V["type"] extends "godan"
    ? V["ending"] extends "う"
      ? `${V["stem"]}って`
      : V["ending"] extends "く"
      ? `${V["stem"]}いて`
      : `${V["stem"]}${V["ending"]}`
    : V["type"] extends "ichidan"
    ? `${V["stem"]}て`
    : `${V["stem"]}${V["ending"]}`
  : Form extends "た形"
  ? V["type"] extends "godan"
    ? V["ending"] extends "う"
      ? `${V["stem"]}った`
      : V["ending"] extends "く"
      ? `${V["stem"]}いた`
      : `${V["stem"]}${V["ending"]}`
    : V["type"] extends "ichidan"
    ? `${V["stem"]}た`
    : `${V["stem"]}${V["ending"]}`
  : `${V["stem"]}${V["ending"]}`;

// Examples
type KauVerb = { type: "godan"; stem: "買"; ending: "う" };
type KauTeForm = ConjugateSimpleJapaneseVerb<KauVerb, "て形">; // "買って"
type KauTaForm = ConjugateSimpleJapaneseVerb<KauVerb, "た形">; // "買った"
```

`ConjugateSimpleJapaneseVerb` is a **generic type alias**. Its first parameter, `V`, represents a verb and is constrained to the `SimpleJapaneseVerb` type we just defined. Its second parameter, `Form`, specifies the conjugated form.

Then comes a whole chain of **conditional types**, which look like ternary expressions (`a ? b : c`):

```ts
Form extends "辞書形"
  ? ...
  : Form extends "て形"
  ? ...
  : Form extends "た形"
  ? ...
  : ...
```

TypeScript picks a branch based on the literal type passed as `Form` (such as `"て形"`). The result is built with another TypeScript feature: **template literal types**. These let you join strings at the type level to produce a new type.

For example, `type KauTeForm = ConjugateSimpleJapaneseVerb<KauVerb, "て形">` gives us the new type `"買って"`.

Here, `"買って"` is a type, not a string value, so:

```ts
// const kau: KauTeForm = "買って" // ✅ OK
const kau: KauTeForm = "買うて" // ❌ Type '"買うて"' is not assignable to type '"買って"'.
```

In other words, `type KauTeForm = "買って"` defines a type, so **the only string you can assign to `kau`, a variable of type `KauTeForm`, is `"買って"`**.

If a Japanese learner accidentally writes `"買うて"`, the mismatch triggers a type error: `Type '"買うて"' is not assignable to type '"買って"'`.

Keep in mind that `KauTeForm` exists only at the type level. It won’t automatically produce the value `"買って"` at runtime. If you actually need that value, you’ll have to supply it explicitly some other way.

Similarly:

```ts
type IkuVerb = { type: "godan"; stem: "行"; ending: "く" };
type IkuTeForm = ConjugateSimpleJapaneseVerb<IkuVerb, "て形">;
// const iku: IkuTeForm = "行いて" // ✅ OK
const iku: IkuTeForm = "行って"    // ❌ Type '"行って"' is not assignable to type '"行いて"'.
```

As you can see, if your conditional types (`extends ? ... : ...`) don’t cover all the cases, they can incorrectly infer “行いて” as the te-form of “行く”—and end up misleading the very beginners they’re meant to help.

To recap, compared with the familiar approach of defining and calling a function such as `function ConjugateVerb(verb, form)`, there are four main changes:

1. Function parameters → generic type parameters
2. `if / else` statements → conditional types
3. String concatenation → template literal types
4. Function calls → type declarations or instantiations

Put those four changes together and you get this: **the different conjugated forms of each verb** aren’t just values of type `string`. **Each is a distinct template literal type in TypeScript’s type system**.

Now let’s use those same four ideas to define a Japanese sentence.

## From “One Word, One Type” to “One Sentence, One Type”

Let’s take “いいよ、来いよ,” the line behind the magic number 114514, as a quick example of how to describe and annotate Japanese sentences using TypeScript’s type system.

We can start by defining `PhraseWithParticle`, a **type for a simple sentence**, and `ConnectedPhrases`, a **type for a compound sentence** that joins multiple clauses:

```ts
// https://github.com/typedgrammar/typed-japanese/blob/main/blog.md#compound-sentence-type-gymnastics-good-times-come-on 

// Phrase with particle
type PhraseWithParticle<
  Phrase extends string,
  P extends Particle
> = `${Phrase}${P}`;

// Phrases connected by Japanese comma
type ConnectedPhrases<P1 extends string, P2 extends string> = `${P1}、${P2}`;
```

Then we define the types for the adjective “いい” and the verb “来る”:

```ts
// Define the i-adjective "いい" (good), note that it has irregular conjugation
type いい = IAdjective & { stem: "い"; ending: "い"; irregular: true };
type いいよ = PhraseWithParticle<ConjugateAdjective<いい, "基本形">, "よ">;

// Define the irregular verb "来る" (to come)
type 来る = IrregularVerb & { dictionary: "来る" };
type 来いよ = PhraseWithParticle<ConjugateVerb<来る, "命令形">, "よ">;
```

This lets us use TypeScript’s type system to represent a compound sentence made up of independent clauses:

```ts
// Connect the two short sentences -> "いいよ、来いよ"
type いいよ来いよ = ConnectedPhrases<いいよ, 来いよ>;
```

Come to think of it, isn’t the first よ actually the noun 世 (“world”)? It’s the second よ that’s a sentence-final particle (`Particle`), right?

---

Typed Japanese is built entirely on TypeScript’s type system. It uses **generic type aliases + conditional types + template literal types** to describe Japanese grammar, turning a programming language’s type checker into a natural language grammar checker.

Despite mistakes like “行いて,” Typed Japanese shows just how expressive a type system can be. It also suggests a new approach to AI-assisted language learning: give large language models a new intermediate representation for their Japanese grammar analyses, so they can describe sentence structure with types instead of JSON and have their output checked more rigorously.

In the aesthetics of Japanese tea master Sen no Rikyū, 「一期一会」 means that every encounter happens only once, and every tea gathering is one of a kind.

Likewise, in the world of TypeScript type programming, we’re moving from “one word, one type” (where each form of each word gets its own type) up a level to “one sentence, one type.”

🔚

![](img1.png)