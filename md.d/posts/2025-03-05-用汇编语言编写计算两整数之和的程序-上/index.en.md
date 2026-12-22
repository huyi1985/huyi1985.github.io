# Writing a Program to Add Two Integers in Assembly Language (Part 1)

Let’s start with a LeetCode problem: [2235. Add Two Integers (add-two-integers)](https://leetcode.cn/problems/add-two-integers/). You could probably solve it without breaking a sweat in any mainstream programming language, even one you’ve never used before. You’d spend more time looking for tricks in the problem than learning how to add two integers in a new language. And is there really anything to learn? How else would you write it besides `num1 + num2`?

Still, to get a better understanding of how computers work, let’s make life difficult for ourselves on purpose: we’ll write the program in NASM assembly and use a tool called SASM to see what happens when it runs.

> #### Assembly language is a low-level language
> Programming languages can be broadly divided into two categories: **low-level languages** and **high-level languages**. Low-level languages include **machine language** and **assembly language**. Programs written in low-level languages can operate directly on computer hardware.
> 
> In machine language, all instructions and data are represented as binary numbers. Programming that way is inconvenient, so people invented assembly language. Assembly uses abbreviations of English words for instructions, so programmers no longer have to memorize the corresponding binary numbers.
> 
> However, **a program written in assembly language must first be translated into machine language** before the CPU can interpret and execute it. **Assembly instructions correspond one-to-one with machine-language instructions**.



## The Hardware Basics You’ll Need

To program in assembly, you need to know a little about the hardware. For a program that adds two integers, it’s enough to know a bit about CPU registers and memory locations. The program will eventually display the result on the screen, but it does so by invoking a predefined instruction sequence (called a **macro**), not by handling I/O directly.

### Registers

A CPU has several registers, each with a unique name. Intel CPUs, for example, have registers named eax, ecx, edx, ebx, and so on. We can think of these registers as variables and use them to perform calculations.

One particularly important register is eip. It holds the address of the instruction being executed (that is, the address of the memory location containing the instruction). Each time an instruction finishes executing, eip is automatically updated to the address of the next instruction.


### Memory
Every location in memory has a unique address that distinguishes it from all the others. Memory addresses are usually written in hexadecimal.



## Assembly Language Has Just One Syntax Rule

Here’s what a program that adds two integers (in this case, 1+2) looks like in assembly. We’ll be using NASM.

> Assembly language is actually a catch-all term for a family of computer languages, including NASM, MASM, and FASM. This article uses NASM because its syntax is relatively simple.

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

Assembly code may look cryptic at first glance, but it’s not as bad as it looks. The syntax basically boils down to one rule: `instruction operands`. An instruction can have no operands, one operand, or two. If it has two, they’re separated by a comma. The instruction itself is also called the opcode (short for *operation code*), because it specifies what operation to perform. The things it acts on are called operands.

For example, in `mov eax, [A]`, `mov` is the instruction, `eax` is its first operand, and `[A]` is its second. The instruction on the last line, `ret`, has no operands at all.

In assembly language, operands are usually CPU registers or memory locations. That’s because assembly is designed to describe operations like these:

* Perform calculations on data stored in CPU registers
* Read data from memory into registers
* Store calculation results in memory
* Store data transferred between the computer and external devices in I/O locations

Besides the instruction itself (the opcode) and its operands, a line of assembly code (a statement) can also include a label and a comment.

A **label** is a name the programmer gives to an instruction or a piece of data, mainly to make its purpose clear. In the code above, `main` marks where the program begins executing. `A`, `B`, and `ANS` are labels too: they stand for the first addend, the second addend, and the result (the answer), respectively. As we’ll see shortly, **a label is essentially the address of a location in memory**. Programmers use labels so they don’t have to refer to memory locations by a jumble of digits.

A **comment** is an explanatory note the programmer adds to the code. In NASM, the assembly language we’re using here, comments go after a semicolon `;`.



## Walking Through the Code for 1+2, Line by Line

Let’s go through the code listing one line at a time.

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

Two blank lines divide the code into three parts. The first part is just one line: `%include "io.inc"` includes a file named `io.inc`, giving us access to the predefined `PRINT_DEC` macro so we can display the result on the screen.

Assembly code is usually divided into several **sections**. The most common are the **code section (.text)** and the **data section (.data)**. The former contains the program’s instructions; the latter contains its data.

`section .data` marks the start of the data section. It contains three “instructions,” and here’s what each one does:
* `A dd 1`: Store the integer `1` in four consecutive memory locations (4 bytes) and label that space `A` to identify it as the first addend. This is equivalent to `A = 1` in a high-level language.
* `B dd 2`: Store the integer `2` in four consecutive memory locations (4 bytes) and label that space `B` to identify it as the second addend. This is equivalent to `B = 2` in a high-level language.
* `ANS dd 0`: Store the integer `0` (the initial value) in four consecutive memory locations (4 bytes) and label that space `ANS` to identify it as the place for the result. This is equivalent to `ANS = 0` in a high-level language.

That’s the end of the data section. After the blank line, `section .text` marks the start of the code section.

The first line in the code section is `global main`, where `main` is a label. The next line, `main:`, defines the label itself. It’s a special label that marks where the program begins executing. In other words, the CPU starts executing the program at the instruction labeled `main`: `mov eax, [A]` on the next line. `main` is a label just like `A`, `B`, and `ANS` in the data section, but because it sits on a line of its own, we conventionally put a colon after it to make clear that it’s a label, not an instruction named `main`.

Everything up to this point has been setup for calculating 1+2. The calculation itself starts at `mov eax, [A]`.

```asm
    mov eax, [A]
    add eax, [B]
    mov [ANS], eax
    PRINT_DEC 4, ANS
```

The `mov` instruction (short for *move*) **copies** the data stored at `A` into the CPU’s `eax` register. Here, the brackets `[]` mean “the data stored at this label.” Without them, the instruction would copy `A` itself (essentially a memory address) into `eax`, which isn’t what we want. The brackets work a bit like dereferencing in a high-level language, as in `eax = *A` in C.

The next instruction is `add eax, [B]`. As its name suggests, `add` performs addition. Its two operands are the value in the `eax` register and the value stored at `B`. The instruction writes the sum back into `eax`, much like `eax = eax + *B` in a high-level language.

Then comes another `mov` instruction. This one stores (copies) the result from `eax` into the memory location labeled `ANS`, much like `*ANS = eax` in a high-level language.

“Store the result of A+B in ANS” sounds simple enough to do in one step, yet in assembly it takes three. To show off the result we’ve worked so hard for, the program calls the predefined `PRINT_DEC` macro to print the value of `ANS`. Since `ANS` occupies 4 bytes, the first argument to `PRINT_DEC` is `4`.



## Installing SASM, an Assembly Programming Tool

Now that we know what each line does, let’s use SASM to check the program’s behavior and see whether it prints the right result. SASM is a free assembly programming tool with a built-in debugger, which makes it a good choice for beginners learning assembly. You can get SASM here:

http://dman95.github.io/SASM/english.html

SASM works much like any mainstream IDE. Once you’ve written the code, click the “Build and Run” button (the green triangle) on the toolbar. If there are no errors, you’ll see a green message saying `The program finished normally` in the pane at the bottom of the window, and the correct result, `3`, in the “Output” pane on the right, as shown below.

![Picture1](nasm-two-num-sum-1.png)

At last, we have a NASM assembly version of “Add Two Integers.” Strictly speaking, of course, it can only add 1 and 2, not any two integers.

An assembly program has to be translated into machine language before the CPU can interpret and execute it, and assembly instructions correspond one-to-one with machine-language instructions. So what does the machine code for our little 1+2 program look like?

And there’s another question: in a high-level language, we can add two integers using just two variables with `a += b`. So why can’t we write `add [A], [B]` in assembly?

Next time, we’ll use SASM’s debugger to explore both questions.



## References

http://www.c-jump.com/CIS77/CPU/x86/X77_0060_mod_reg_r_m_byte.htm