# Writing an Assembly Program to Add Two Integers (Part 2)

In [Writing an Assembly Program to Add Two Integers (Part 1)](https://juejin.cn/post/7277830857423437836), we learned that although assembly language and machine language are both low-level languages, an assembly program has to be translated into machine code before the CPU can execute it. So what does the machine code for “calculate 1 + 2” actually look like?

## Viewing the Machine Code Behind the Assembly

In SASM, a tool for writing and debugging assembly programs, you can use GDB commands to see the machine code that corresponds to your assembly instructions.

Click the “Debug” button in the toolbar (the green triangle with a little blue beetle in its lower-right corner) to enter debug mode. A green line reading “Debugging...” will appear in the pane at the bottom of the SASM window. Below that, you’ll see an input field labeled “GDB command:”.

When you enter debug mode, SASM also inserts a line of code: `mov ebp, esp`. As the comment `;for correct debugging` suggests, this line is there to help the debugger. It doesn’t affect the flow of our program, so we can ignore it, as shown below.

![image-20230913130205869](nasm-two-num-sum-3.png)

Enter these two GDB commands in order:
*  `set disassembly-flavor intel`
*  `disassemble /r`

After you press Enter, a whole chunk of output appears in the bottom pane:

```
> set disassembly-flavor intel

> disassemble /r
 Dump of assembler code for function main:
=> 0x00401390 <+0>:		89 e5							mov    ebp,esp
   0x00401392 <+2>:		a1 00 20 40 00		mov    eax,ds:0x402000
   0x00401397 <+7>:		03 05 04 20 40 00	add    eax,DWORD PTR ds:0x402004
   0x0040139d <+13>:	a3 08 20 40 00		mov    ds:0x402008,eax
   0x004013a2 <+18>:	e8 02 00 00 00		call   0x4013a9 <main+25>
   （略）
```

**The hexadecimal numbers in the middle of the output are the machine code.** For example:

```
0x00401390 <+0>:		89 e5							mov    ebp,esp
```

The `89 e5` in the middle of this line is the machine code for `mov ebp,esp`. Why does `89` *seem* to stand for `mov`? And since this `mov` instruction has two operands, wouldn’t you expect two hex numbers for them? Why is there only one, `e5`? To answer those questions, we’ll need to consult the CPU’s instruction reference.



### The Machine Code for `mov ebp,esp`

Open the [X86 Opcode and Instruction Reference](http://ref.x86asm.net/coder32.html) and search for `mov`.

![image-20230913153812034](nasm-two-num-sum-4.png)

The same `mov` mnemonic corresponds to several hexadecimal values, including `88` through `8C`. Each of these values is called a *primary opcode*. So which one does `mov` in `mov ebp, esp` use? That depends on the operand types. Both `ebp` and `esp` are 32-bit registers, so they fit the `r/m16/32 r16/32` pattern: the first operand is a 16- or 32-bit register or memory operand, and the second is a 16- or 32-bit register. That’s why the `mov` on this line is encoded as `89`. 【TODO: Why not 8B? We still need to take the instruction format into account.】

So how does `e5` encode `ebp, esp`? This is where the **ModR/M** byte comes in ([Wiki: ModR/M](https://en.wikipedia.org/wiki/ModR/M)).

```
+-------+---+---+---+---+---+---+---+---+
|  Bit  | 7 | 6 | 5 | 4 | 3 | 2 | 1 | 0 |
+-------+---+---+---+---+---+---+---+---+
| Usage |  MOD  |    REG    |    R/M    |
+-------+---+---+---+---+---+---+---+---+
|   e5  | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 1 |
+-------+---+---+---+---+---+---+---+---+
```

As the diagram shows, `0xe5 = 1110 0101`. Reading from left to right, the first two bits, `11`, make up the MOD field. MOD=11 means both operands are registers. The next three bits, `100`, identify the `esp` register, and the last three, `101`, identify the `ebp` register (see [modrm_byte_32](http://ref.x86asm.net/coder32.html#modrm_byte_32)). And that’s how one hex value can encode two operands.

### The Machine Code for mov eax, [A]

Now let’s look at the next line of assembly, `mov eax, [A]`, and the corresponding machine code in hexadecimal:

```
a1 00 20 40 00		mov    eax,ds:0x402000
```

Search for `a1` in the [X86 Opcode and Instruction Reference](http://ref.x86asm.net/coder32.html), and you’ll find:

```
A1								MOV	eAX	moffs16/32
```

The two operands of the `mov` instruction encoded by `a1` are the `eax` register and a 16- or 32-bit memory offset. Looking at `ds:0x402000`, we can see that `00 20 40 00` is that offset, encoded in little-endian order. The `ds` stands for “data segment.” This is also the memory address associated with the label `A`, which you can verify with the GDB command `p &A`.


### The Machine Code for add eax, [B]

Finally, let’s look at the machine code for `add`.

```
03 05 04 20 40 00	add    eax,DWORD PTR ds:0x402004
```

The instruction reference gives us:

```
03								ADD	r16/32	r/m16/32
```

The opcode for this `add` is `03`. The next byte, `05`, is another **ModR/M** byte. It tells us that the first operand is the `eax` register (REG=000) and the second is a memory operand (R/M=101).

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

By now you can probably see why someone had to invent assembly language. Imagine having to memorize all those seemingly arbitrary numbers just to write a program in machine code!

At the end of the previous article, I asked:

> In a high-level language, you can add two integers using just two variables with `a += b`. So why can’t you write `add [A], [B]` in assembly?

The answer is simple: **there’s no machine-code instruction for addition that takes two memory operands**. Assembly instructions map directly to machine instructions, so if a machine instruction doesn’t exist, there’s no assembly instruction for it. Put another way, if the assembler can’t find a machine-code encoding for an instruction, that assembly instruction is invalid.

## Viewing Register and Memory Contents in SASM

SASM’s “Registers” and “Memory” panes let you inspect the contents of registers and memory locations, respectively. Both panes are available only in debug mode. First click “Debug” in the toolbar, then select “Show Registers” and “Show Memory” from the “Debug” menu to open the two panes.

As shown below, the “Registers” pane appears on the right and lists the contents of each register. The “Memory” pane appears at the top of the window.

![3.19](nasm-two-num-sum-5.png)

Click “Add Variable...” in the “Memory” pane, type `A`, and press Enter. You’ll see `1` in the “Value” column. That’s the integer we defined in the data segment and stored at the location labeled `A`. The “Memory” pane can show more than just the values at labels defined in the data segment: it can also show the address of the `main` label. Click “Add Variable...” again, type `main`, and press Enter to see its address.


## Stepping Through the Code in SASM

Let’s step through the program in SASM. As you go, keep an eye on two things:

* The contents of the eax register and the relevant memory locations
* The value of the eip register

After you click “Debug” in the toolbar, a green arrow appears to the left of the code editor. It’s currently pointing at `mov ebp, esp`. Keep an eye on the arrow as you debug: whichever instruction it points to is the one that’s about to execute.

SASM inserts `mov ebp, esp` automatically to help with debugging. It doesn’t affect the flow of our program, so we can click the “Step Over” button in the toolbar and move on.

> For readers who don’t have SASM running, I’ve put the assembly instructions and their corresponding machine code in the table below.

| Assembly instruction | Instruction address | Offset from the<br/>entry instruction | Machine code | Disassembled instruction |
| ---------------- | -------------- | ------------------ | ------------------- | ------------------------------- |
| `mov eax, [A]`   | 0x401392       | +2                 | `a1 00 20 40 00`    | `mov eax,ds:0x402000`           |
| `add eax, [B]`   | 0x401397       | +7                 | `03 05 04 20 40 00` | `add eax,DWORD PTR ds:0x402004` |
| `mov [ANS], eax` | 0x40139d       | +13                | `a3 08 20 40 00`    | `mov ds:0x402008, eax`          |



### Executing mov eax, [A]

The green arrow should now have skipped past the comment `;write your code here` and be pointing at `mov eax, [A]`. When this instruction executes, it copies the integer `1` (`0x1`) stored at `A` into the CPU’s eax register. So what’s in eax right now?

There are a couple of ways to check:

* Look in SASM’s “Registers” pane
* Run the GDB command `info registers eax`

The address of this instruction is `0x401392`, and the eip register also holds `0x401392`. This *seems* to suggest that **the eip register holds the address of the instruction that’s about to execute**.

One more question: how does `mov eax, [A]` relate to `mov eax,ds:0x402000`? They’re actually the same instruction. As we saw earlier, `A` is just a label attached to a memory location. Underneath, it’s a numeric address, and that’s what the CPU uses when it executes the instruction. Here, `0x402000` is the address associated with `A`, and `ds` stands for “data segment” (the `.data` section), indicating that the address is in the data segment.

### Executing add eax, [B]

Click “Step Over” again, and eip changes to `0x401397`. Comparing it with GDB’s output, we can see that this is exactly the address of `add eax, [B]`, while `0x402004` is the memory address associated with `B`. Notice that this click changed `eip` from `0x401392` to `0x401397`, an increase of 5. That means the `mov` instruction we just executed must take up 5 bytes, and sure enough, `a1 00 20 40 00` is exactly 5 bytes long.

The `add` instruction adds the integer 2 stored at `B` to the value in the CPU’s eax register. So eax should go from `0x1` to `0x3`. Click “Step Over” again, and sure enough, eax now holds `0x3`.

### Executing mov [ANS], eax

The green arrow is now pointing at `mov [ANS], eax`. The eip register has changed to `0x40139d`, which is exactly the address of this instruction.

This instruction stores the sum, `0x3`, from eax at the memory location labeled `ANS`. To see it happen, first add `ANS` to the “Memory” pane. Its current value is 0 (`0x0`). Click “Step Over,” and sure enough, it changes to 3 (`0x3`).

### Clearing eax and Exiting the Program

Click “Step Over” again, and the green arrow now points to `xor eax, eax`. This instruction clears eax to zero, since a return value of 0 indicates that the program exited successfully. Click “Step Over” and you’ll see that eax is indeed zero.

The green arrow has finally reached the last instruction. Once `ret` executes, the program exits. Click “Step Over” one last time. As the program exits, a green line appears at the bottom of the window: “Debugging finished.”

By comparing the addresses in eip at each step, we can conclude that the eip register holds the address of the instruction that’s about to execute. Each time an instruction finishes, eip is automatically updated to the address of the next instruction. That’s how the program’s instructions execute in sequence.

By now you should have a pretty good idea of what goes on inside the computer when it “calculates 1 + 2.”

## References
* http://www.c-jump.com/CIS77/CPU/x86/X77_0060_mod_reg_r_m_byte.htm
* http://ref.x86asm.net/coder32.html
* https://en.wikipedia.org/wiki/ModR/M