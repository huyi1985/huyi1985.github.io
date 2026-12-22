# “Simulating” Linux’s touch Command with One Line of DOS

On Windows, put this one-line DOS command in a batch file called touch.bat, and you’ve got yourself a pretend touch command:

```bat
type nul > .\"%*"
```

![touch.bat window labeled Powershell showing type nul > .\"%*](img1.png)

Just type C:\> touch file.txt to create an empty file called file.txt. But this pretend touch differs from Linux’s touch in two important ways.

The first gotcha: it can only create one file at a time. “`%*`” grabs all the arguments. When you run `touch a.txt b.txt`, `%*` expands to `a.txt b.txt`, and the whole thing is treated as a single filename. So instead of two empty files, you get one file called “`a.txt b.txt`”.

The second gotcha is more dangerous: this pretend touch will wipe the contents of an existing file. Linux’s touch, by contrast, updates the file’s modification time without touching its contents.  

So at best, this is a neat little trick for creating an empty file—not a real touch command. And did you know? Creating new files was only ever a side effect of touch.