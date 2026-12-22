# [Book Giveaway at the End] Writing a Program to Add Two Integers in Assembly Language (Part 1)

> This article is excerpted from a **draft** of Chapter 3, “Getting a Feel for Assembly Language,” from *How Computers Work (2nd Edition)*. While translating this chapter, we found that the software used in the original book had a Japanese-only interface and that the chapter taught **CASLⅡ assembly language**, which is used mainly in computer-related exams in Japan and has relatively limited use elsewhere. To make the material more broadly applicable and easier for readers to try out for themselves, we consulted with the author and editor and decided to rewrite the chapter using the more widely used **NASM assembly language**.

----

> The three readers whose comments receive the most likes will each get a print copy of *How Computers Work (2nd Edition)*, with free shipping to your door!
> 
> Deadline: noon on March 10, 2025. Come join the conversation in the comments!

![](img1.webp)

How do you write a program to add two integers? In just about any mainstream programming language—even one you've never seen before—it's a piece of cake, right? What else could it possibly look like besides `num1 + num2`?

But to get a better understanding of how computers work, we're going to make life difficult for ourselves on purpose. We'll write the program in NASM assembly language and use a tool called SASM to see what happens when it runs.

## Assembly Language Is a Low-Level Language

Programming languages can be divided roughly into two broad categories: **low-level languages** and **high-level languages**. Low-level languages include **machine language** and **assembly language**. Programs written in low-level languages can work directly with computer hardware.

In machine language, every instruction and every piece of data is represented in binary. Programming that way is cumbersome, so people invented assembly language. Assembly uses abbreviations of English words to represent instructions, so programmers no longer have to memorize the corresponding binary numbers.

However, **a program written in assembly language must first be translated into machine language** before the CPU can execute it. **Assembly-language instructions correspond one-to-one with machine-language instructions**.
## The Hardware Basics You'll Need

To program in assembly, you need to know a little about the hardware. For a program that adds two integers, all we need to know about are CPU registers and memory locations. The program does eventually display the result on the screen, but it does so by invoking a predefined instruction (called a **macro**), rather than handling I/O directly.

### Registers

A CPU contains several registers, each with a unique name. On Intel CPUs, for example, you'll find registers named eax, ecx, edx, ebx, and so on. We can think of these registers as variables and use them to perform calculations.

One particularly important register is eip. It holds the address of the instruction being executed (that is, the address of the memory location containing the instruction). After each instruction executes, eip is automatically updated to point to the next instruction.
### Memory

Every location in memory has a unique address that distinguishes it from all the others. Memory addresses are usually written in hexadecimal.

## Assembly Language Has Just One Syntax Rule

Here's a program written in assembly language (NASM, in this case) that adds two integers. We'll use it to calculate 1+2.

> Assembly language is really an umbrella term for a family of computer languages that includes NASM, MASM, and FASM. We're using NASM here because its syntax is relatively simple.

```asm
%include "io.inc"

section .data
    A   dd 1
    B   dd 2
    ANS dd 0

section .text
global main
main:
    mov eax, [A]
    add eax, [B]
    mov [ANS], eax
    PRINT_DEC 4, ANS
    xor eax, eax
    ret
```

![](img2.png)

Assembly code looks pretty cryptic at first glance, but it isn't really. That's because it basically follows just one pattern: `instruction operands`. An instruction can have no operands, one operand, or two operands. If it has two, they're separated by a comma. The instruction is also called the opcode (short for “operation code”), which specifies the operation to perform. The values or locations it acts on are called operands.

For example, in `mov eax, [A]`, `mov` is the instruction, `eax` is its first operand, and `[A]` is its second. The instruction on the last line, `ret`, has no operands at all.

In assembly language, operands are usually CPU registers or memory locations. That's because assembly is designed to describe operations like these:

* Perform calculations on data held in CPU registers
* Read data from memory locations into registers
* Store calculation results in memory locations
* Store data transferred between the computer and its peripherals in I/O locations

Besides the instruction itself (the opcode) and its operands, a line of assembly code (a statement) can also contain a label and a comment.

**Labels** are names programmers give to instructions or data, mainly to make their purpose clear. In the code above, the `main` label marks where the program starts executing. `A`, `B`, and `ANS` are labels too: they stand for the first number to add, the second number to add, and the result (the answer), respectively. As we'll see shortly, **a label is essentially an address in memory**. Rather than dealing with a jumble of digits, programmers usually use labels to refer to memory locations.

**Comments** are notes programmers add to explain their code. In NASM, the assembly language we're using here, comments go after a semicolon `;`.

## Calculating 1+2, Line by Line

Let's go through the code listing one line at a time.

```asm
%include "io.inc"

section .data
    A   dd 1
    B   dd 2
    ANS dd 0

section .text
global main
main:
    mov eax, [A]
    add eax, [B]
    mov [ANS], eax
    PRINT_DEC 4, ANS
    xor eax, eax
    ret
```

![](img2.png)

As you can see, two blank lines divide the code into three parts. The first part is just one line: `%include "io.inc"` includes a file named `io.inc`. That lets us use the predefined instruction `PRINT_DEC` from that file to display the result on the screen.

Assembly code is usually divided into several **sections**. The most common are the **code section (`.text`)** and the **data section (`.data`)**. The former contains the program's instructions, and the latter contains its data.

`section .data` marks the start of the data section, which contains three “instructions.” Here's what each one does:
* `A dd 1`: Stores the integer `1` in four consecutive memory locations (4 bytes) and gives that space the label `A` to identify it as the first number to add. This is equivalent to `A = 1` in a high-level language.
* `B dd 2`: Stores the integer `2` in four consecutive memory locations (4 bytes) and gives that space the label `B` to identify it as the second number to add. This is equivalent to `B = 2` in a high-level language.
* `ANS dd 0`: Stores the integer `0` (the initial value) in four consecutive memory locations (4 bytes) and gives that space the label `ANS` to identify it as the place for the result. This is equivalent to `ANS = 0` in a high-level language.

That's the end of the data section. After the blank line, `section .text` marks the start of the code section.

The first line in the code section is `global main`, where `main` is a label. The next line, `main:`, is where that label is defined. It's a special label that marks where the program begins executing. In other words, the CPU starts with the instruction labeled `main`, which is `mov eax, [A]` on the following line. `main` is a label just like `A`, `B`, and `ANS` in the data section, but because it sits on a line of its own, we conventionally add a colon to make it clear that it's a label, not an instruction called `main`.

Everything up to this point has been setting the stage for calculating 1+2. The actual calculation begins with `mov eax, [A]`.

```asm
    mov eax, [A]
    add eax, [B]
    mov [ANS], eax
    PRINT_DEC 4, ANS
```

![](img3.png)

The `mov` instruction (short for “move”) **copies** the data stored at the label `A` into the CPU's `eax` register. The `[]` mean “the data stored at this label.” Without them, the instruction would copy `A` itself—essentially a memory address—into `eax`, which isn't what we want. The `[]` are a bit like dereferencing in a high-level language (for example, `eax = *A` in C).

Next comes `add eax, [B]`. As the name suggests, `add` performs addition. The two operands are the data in the `eax` register and the data stored at the label `B`. The instruction writes the result back to `eax`, much like `eax = eax + *B` in a high-level language.

Then comes another `mov`. This one stores (or copies) the result from `eax` into the memory location labeled `ANS`, much like `*ANS = eax` in a high-level language.

“Store the result of A+B in ANS” sounds simple enough to do in one step, yet in assembly it takes three. To display our hard-won answer, the program calls the predefined instruction `PRINT_DEC` to print the value of `ANS`. Since `ANS` takes up 4 bytes, the first operand of `PRINT_DEC` is `4`.

## Installing SASM, an Assembly Programming Tool

Now that we know what each line does, let's use SASM to check how the program behaves and see whether it prints the right answer. SASM is a free assembly programming tool with a built-in debugger, making it a good choice for beginners. You can download SASM from the following page.

http://dman95.github.io/SASM/english.html

SASM works much like other IDEs. Once you've written the code, click the “Build and Run” button on the toolbar (the green triangle). If there are no errors, you'll see a green message reading `The program finished normally` in the pane at the bottom of the window. You'll also see the correct result, `3`, in the “Output” pane on the right, as shown below.

![](img4.png)
And there we have it: a NASM assembly program that “adds two integers.” Strictly speaking, though, it only calculates 1+2, not the sum of any two integers you give it.

An assembly program has to be translated into machine language before the CPU can execute it, and assembly instructions correspond one-to-one with machine instructions. So what does the machine code for our little 1+2 program look like?

Also, in a high-level language, you can add two integers using just two variables with `a += b`. So why can't we write `add [A], [B]` in assembly?

Next, we'll use SASM's debugger to explore those questions.


> The three readers whose comments receive the most likes will each get a print copy of *How Computers Work (2nd Edition)*, with free shipping to your door!
> 
> Deadline: noon on March 10, 2025. Come join the conversation in the comments!