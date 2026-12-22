# Writing an Assembly Program to Add Two Integers (Part 2)

> This article is an excerpt from a **draft** of Chapter 3, “Getting a Feel for Assembly Language,” from *How Computers Work (2nd Edition)*. While translating the chapter, we found that the software used in the original book had a Japanese-only interface. It also taught **CASLⅡ assembly language**, which is used mainly in Japanese computing exams and has relatively little use elsewhere. To make the material more widely applicable and easier for readers to try out, we consulted with the author and editor and decided to rewrite the chapter using the more widely used **NASM assembly language**.

![](img1.webp)

----

In the previous article (Writing an Assembly Program to Add Two Integers (Part 1)), we learned that although assembly language and machine language are both low-level languages, an assembly program has to be converted to machine language before the CPU can execute it. So what does the machine code for “calculate 1+2” look like?

## Viewing the Machine Code Behind Assembly Instructions

In SASM, an assembly development and debugging tool, you can use GDB commands to see the machine code behind your assembly instructions.

Click the “Debug” button on the toolbar (the green triangle with a blue beetle in its lower-right corner) to enter debug mode. A green line reading “Debugging...” will appear in the pane at the bottom of the SASM window. An input field labeled “GDB command:” will also appear at the very bottom.

When you enter debug mode, SASM also inserts the instruction `mov ebp, esp`. The comment after it, `;for correct debugging`, tells you that it’s only there to help with debugging. It doesn’t affect how the program runs, so you can ignore it, as shown below.

![](img2.png)

Enter these two GDB commands in order:
*  `set disassembly-flavor intel`
*  `disassemble /r`

After you press Enter, a whole lot of output appears in the bottom pane:

```
> set disassembly-flavor intel

> disassemble /r
 Dump of assembler code for function main:
=> 0x00401390 <+0>:		89 e5				mov    ebp,esp
   0x00401392 <+2>:		a1 00 20 40 00		mov    eax,ds:0x402000
   0x00401397 <+7>:		03 05 04 20 40 00	add    eax,DWORD PTR ds:0x402004
   0x0040139d <+13>:	a3 08 20 40 00		mov    ds:0x402008,eax
   0x004013a2 <+18>:	e8 02 00 00 00		call   0x4013a9 <main+25>
   （略）
```

![](img3.png)

**The hexadecimal numbers in the middle column are the machine code.** For example, the `89 e5` in the first line is the machine code for `mov ebp,esp`. So does `mov` translate to `89`? And why does this `mov` instruction have two operands but only one hex number, `e5`, to represent them? To answer those questions, we’ll have to look at the CPU’s instruction reference.

## The Machine Code for mov ebp,esp

Open the [X86 Opcode and Instruction Reference](http://ref.x86asm.net/coder32.html) (http://ref.x86asm.net/coder32.html) and search for `mov`.

![](img4.png)

As you can see, the same `mov` mnemonic has several hexadecimal values, including `88` through `8C`. Each of these is called a *Primary Opcode*. So which value does `mov` in `mov ebp, esp` use? That depends on the types of its operands. Both `ebp` and `esp` are 32-bit registers, so they match the pattern `r/m16/32 r16/32` (the first operand is a 16- or 32-bit register or memory operand, and the second is a 16- or 32-bit register). That gives us `89` for the `mov` in this line. [TODO: Why isn’t it 8B?]

So how does `e5` represent both `ebp` and `esp`? That’s where an instruction encoding called the **ModR/M** byte (https://en.wikipedia.org/wiki/ModR/M) comes in.

```
+-------+---+---+---+---+---+---+---+---+
|  Bit  | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
+-------+---+---+---+---+---+---+---+---+
| Usage |  MOD  |    REG    |    R/M    |
+-------+---+---+---+---+---+---+---+---+
|   e5  | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
+-------+---+---+---+---+---+---+---+---+
```

`0xe5 = 1110 0101`. Reading from left to right in the diagram, the first two bits, `11`, make up the MOD field. MOD = 11 means both operands are registers. The next three bits, `100`, identify `esp`, and the last three bits, `101`, identify `ebp` (see http://ref.x86asm.net/coder32.html#modrm_byte_32). And that’s how one hex number can represent two operands.

## The Machine Code for mov eax, [A]

Let’s look at the hex bytes for the next line of assembly, `mov eax, [A]`:

```
a1 00 20 40 00		mov    eax,ds:0x402000
```

Search for `a1` in the X86 Opcode and Instruction Reference (http://ref.x86asm.net/coder32.html), and you’ll find:

```
A1    MOV	eAX	moffs16/32
```

The two operands of `mov` (encoded as `a1` this time) are the `eax` register and a 16- or 32-bit memory offset. In `ds:0x402000`, the offset is `0x402000`, which is encoded in little-endian order as `00 20 40 00`. The `ds` stands for *data segment*. This is also the memory address associated with the label `A`, which you can verify with the GDB command `p &A`.

## The Machine Code for add eax, [B]

Finally, let’s look at the machine code for the `add` instruction.

```
03 05 04 20 40 00	add    eax,DWORD PTR ds:0x402004
```

Back in the same reference, we find:

```
03   ADD	r16/32	r/m16/32
```

The opcode for `add` is `03`, and the `05` that follows is another **ModR/M** byte. It tells us that the first operand is the `eax` register (REG=000) and the second is a memory address (R/M=101).

```
+-------+---+---+---+---+---+---+---+---+
|  Bit  | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
+-------+---+---+---+---+---+---+---+---+
| Usage |  MOD  |    REG    |    R/M    |
+-------+---+---+---+---+---+---+---+---+
|   05  | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 |
+-------+---+---+---+---+---+---+---+---+
```

The four bytes after `05`, `04 20 40 00`, give the memory address associated with the label `B`.

By now, you can probably see exactly why assembly language was invented. Having to memorize all those seemingly arbitrary numbers just to write a program in machine code would be a real pain.

The previous article ended with a question:

> In a high-level language, you can add two integers with just two variables: `a += b`. So why can’t you write `add [A], [B]` in assembly?

The answer is simple: **there’s no `add` instruction that takes two memory operands**. Assembly instructions correspond directly to machine instructions. If a machine instruction doesn’t exist, there’s no corresponding assembly instruction. Put another way, if there’s no machine instruction to encode it, the assembly instruction is invalid.

----

In the next article, we’ll see how to inspect the contents of registers and memory and how to step through a program one line at a time.

![](img5.png)