# Then the Woman Typed Another Command: “2 100\^p”

The woman typed a command into a terminal with green text on a black screen: `talkcalc`.

The cursor blinked quietly.

Then she typed another command: `2 100^p`.

Almost the instant she pressed Enter, a mechanical male voice came from the old speaker in the corner. “He” seemed to be struggling through a string of numbers, with a few unfamiliar syllables thrown in.

The woman lifted her coffee and took a sip. Then another. The only sound in the room was the voice squeezed out of a metal throat—the speech synthesizer. It was stiff and muffled, yet strangely alive.

This wasn’t a scene bringing the ubiquitous “telescreen” from ***1984*** to life. It came from a film AT&T made in the early 1980s to introduce Unix. The woman on camera was Bell Labs researcher **Lorinda Cherry**, who worked alongside Unix creators **Ken Thompson** and **Dennis Ritchie**. Among her best-known projects were the **bc** calculator and **eqn**, a tool for typesetting mathematical formulas.

----

As Lorinda explains in the demo, the **talkcalc** “command” is just a shell script containing `dc | number | speak`: three commands strung together with pipes.

The **dc** command is an arbitrary-precision calculator that waits for you to enter an expression. Because dc uses **postfix notation** (also called reverse Polish notation, in which the operator goes after its operands), you write `1 + 2`, `8 − 3`, and `2^100` (2 to the 100th power) as `1 2+`, `8 3-`, and `2 100^`, respectively. The final `p` prints the result. (Since dc stores numbers on a stack, `p` strictly speaking prints whatever is currently on top of the stack.)

The **number** command takes the result from dc and spells it out in English. For example, the result of 1 + 2, 3, becomes `"three"`. Finally, **speak** reads the English words from number and gets the speech synthesizer to say the result: four. That was Ken Thompson’s joke in an interview, poking fun at his own math skills.

The expression Lorinda enters in the demo, `2 100^p`, prints 2 to the 100th power: `2^100 = 1267650600228229401496703205376`. The **number** command turns that enormous number into a long string of English words:

> one **nonillion**, two hundred and sixty-seven **octillion**, six hundred and fifty **septillion**, six hundred **sextillion**, two hundred and twenty-eight **quintillion**, two hundred and twenty-nine **quadrillion**, four hundred and one **trillion**, four hundred and ninety-six **billion**, seven hundred and three **million**, two hundred and five **thousand**, three hundred and seventy-six”

And **speak** “asks the man hiding in the speaker to read those words aloud.”

In just over a minute, the clip shows off two powerful ideas built into Unix: **pipes** and **shell scripts**.

A pipe sends the output of one program straight into the next, like a water pipe carrying water from one container to another. With a single line, you can do a job that would otherwise take temporary files and several steps. Save a pipeline you use often as an executable shell script, and you’ve cobbled together a custom program you can run right away, without writing and compiling a program from scratch.

Pipes let you snap programs together like building blocks: each one may do only one thing, but together they can handle surprisingly complex tasks. Shell scripts, meanwhile, automate the repetitive stuff, so you don’t have to type the same commands over and over.

🔚 Now let’s unwind with a little game!