# Clever Syntax in Niche Languages: How F# Adds Units to Primitive Types

In F#, units of measure are a language feature that lets you annotate types with physical units, making your code considerably safer and easier to read.

The feature is designed to solve a common real-world problem: mixing up units.

In most programming languages, keeping physical units consistent comes down to variable names, comments, or coding conventions. The compiler can’t check whether the units match. Some languages can model units using more elaborate patterns, but those approaches are rarely concise or intuitive.

F# handles this right out of the box. Once you annotate primitive types like integers and floating-point numbers with units, the compiler will reject calculations that don’t make sense (like “1 meter + 1 foot”), catching the bug before the code ever runs.

To see what makes F#’s units of measure so handy, let’s look at a simple example: converting Fahrenheit to Celsius.