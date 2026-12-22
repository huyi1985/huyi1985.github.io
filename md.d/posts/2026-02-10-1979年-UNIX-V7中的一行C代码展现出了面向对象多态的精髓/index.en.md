# One Line of C in 1979’s UNIX V7 Captured the Essence of Object-Oriented Polymorphism

In January 1979, Bell Labs released UNIX V7.

Back then, object-oriented programming (OOP) was still a hazy academic concept. Smalltalk-76 was just beginning to make a name for itself at Xerox PARC, and C++ wouldn’t arrive until 1985. Its creator, Bjarne Stroustrup, had already started working on its predecessor, though: “C with Classes.”

And yet, in the UNIX V7 kernel, **a single line of C captured the essence of object-oriented polymorphism**:

```c
(*cdevsw[major(dev)].d_ioctl)(dev, uap->cmd, uap->cmarg, fp->f_flag);
```

```c
// usr/sys/dev/tty.c:161

(*cdevsw[major(dev)].d_ioctl)(dev, uap->cmd, uap->cmarg, fp->f_flag);
 ^        ^          ^         ^
 |        |          |         |
 |        |          |         +-- 实际调用，传递参数
 |        |          +-- 取出函数指针
 |        +-- 提取主设备号作为数组`cdevsw`的索引
 +-- 函数指针解引用
```

![One line of C captures the essence of object-oriented polymorphism](img1.png)

This line is the heart of the dispatch logic for `ioctl()`, a system call introduced in UNIX V7. `ioctl()` performs device-specific control operations on device files, such as setting terminal modes, checking hardware status, or changing how hardware behaves. In an era with **no `class`, no inheritance, and no virtual functions**, plain C was enough to build an elegant polymorphic system.

The “contract”—what we’d call an interface or an abstract base class today—is defined in `struct cdevsw`:

```c
// usr/sys/h/conf.h:18

/*
 * Character device switch.
 */
extern struct cdevsw
{
	int	(*d_open)();
	int	(*d_close)();
	int	(*d_read)();
	int	(*d_write)();
	int	(*d_ioctl)();
	int	(*d_stop)();
	struct tty *d_ttys;
} cdevsw[];
```

![The `cdevsw` “interface”](img2.png)

The device drivers, which play the role of concrete classes, supply implementations of these functions. UNIX V7 assembles them into a global driver table, `cdevsw[]`:

![A two-dimensional table of function pointers](img3.png)

```c
// usr/sys/conf/c.c:40

struct cdevsw cdevsw[] = {
    /* major 0 */ { cnopen, cnclose, cnread, cnwrite, cnioctl, nulldev, 0 },
    /* major 1 */ { dzopen, dzclose, dzread, dzwrite, dzioctl, dzstop, dz_tty },
    /* major 2 */ { syopen, nulldev, syread, sywrite, syioctl, nulldev, 0 },
    /* major 3 */ { nulldev, nulldev, mmread, mmwrite, nodev, nulldev, 0 },
    // ...
};
```

This is a **two-dimensional table of function pointers**: the first dimension is the major device number, and the second is the operation (open/close/read/write/ioctl/stop). When a user calls `ioctl(fd, cmd, arg)`, here’s what happens:

1. Identify the device: Get the device number `dev` from the file descriptor `fd`.
2. Compute the index: Extract the major device number with `major(dev)` (for example, `1` identifies the `DZ11`).
3. Look up the function: `cdevsw[1].d_ioctl` points to the `dzioctl` implementation.
4. Dispatch dynamically: Call the function through the pointer and pass it the arguments.

The essence of polymorphism is that **the same operation can mean different things and be implemented differently for different objects**. In the `ioctl()` system call, that looks like this:

- Common interface: Every device driver provides an implementation for `d_ioctl()` (the equivalent of overriding an abstract method).
- Different implementations: `dzioctl()`, `cnioctl()`, and `syioctl()` each implement the operation differently.
- Dynamic binding: The right implementation is selected at runtime based on the device type.
- Encapsulation: The caller doesn’t need to know the specific device type.

Here in 2026, we’re used to `abstract class`, `interface`, and `trait`. But in 1979, making polymorphism work in plain C took more than technical skill. It took good design judgment.

This one line of C shows us:

1. **Polymorphism doesn’t depend on language features**: It’s about the idea, not the syntactic sugar.
2. **Constraints spark creativity**: C’s limitations led to a clearer design.
3. **Simplicity is the ultimate sophistication**: An entire architecture stands behind that seemingly simple line.
4. **Good design outlives its era**: Forty-seven years later, countless systems still use this pattern.