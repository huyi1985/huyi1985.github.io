# Can Putting Virtual Memory on a RAM Disk Improve Performance?

Computers have a funny quirk: they’re made of hardware you can see and touch, they run software, and that software can conjure up all sorts of “hardware” that doesn’t actually exist. Then you can run more software on those **virtual devices**, stacking one layer on top of another.

Floppy disks may have long since gone the way of the dodo, but you can still “insert” a floppy disk image into a **virtual floppy drive**. Likewise, you can mount an optical disc image in a **virtual optical drive**. You can even wrap up an entire machine—especially a game console—as a virtual object and run it on another machine. That’s a **virtual machine**.

Among these virtual devices are two ideas that mirror each other:

- Virtual Memory
- RAM Disk

The first uses disk space as memory. The second does the reverse: it uses memory as disk space.

**Virtual memory** addresses the problem of not having enough physical memory: the operating system swaps out temporarily inactive portions of memory to disk, freeing up RAM for the programs that are running. A **RAM disk** takes the opposite approach, making a portion of RAM act like a disk so that reads and writes are much faster.

**What happens if you put virtual memory (essentially a file) on a RAM disk?**

At first glance, it sounds like a shortcut to better performance: a RAM disk offers near-RAM access speeds, while virtual memory lets you stretch your physical memory further. So if you put the two together, do you get **more usable memory that’s also faster**?

I decided to find out.

## Linux: Nice Try. I Saw That Coming.

On Linux, the disk space used for virtual memory is usually called **swap space**, or a swap partition if it has a partition of its own. “Virtual memory” more often refers to the private virtual address space each process gets. Thanks to address mapping, each process is under the illusion that it has all of memory to itself, even though that address space isn’t the same thing as physical RAM.

The most common kind of “RAM disk” on Linux is **tmpfs**, a temporary, memory-backed filesystem. Run `mount | grep tmpfs` to see which directories use it. The data in `/dev/shm/`, for example, is stored in memory.

So can you create swap space in `/dev/shm/`? Here’s what I tried:

```bash
# 在 /dev/shm(tmpfs) 中快速分配一个 1GB 的空文件
$ sudo fallocate -l 1G /dev/shm/swapfile

# 将权限限制为仅 root 可读写，满足 swap 安全要求
$ sudo chmod 600 /dev/shm/swapfile

# 将该文件初始化为 swap 格式（写入 swap header）
$ sudo mkswap /dev/shm/swapfile

# 关键步骤！尝试启用该文件作为交换空间
$ sudo swapon /dev/shm/swapfile           
```

Everything went smoothly until the last step, when Linux flat-out refused: `swapon: /dev/shm/swapfile: swapon failed: Invalid argument`.

The `swapon(2)` man page spells it out: `EINVAL ... resides on an in-memory filesystem such as tmpfs(5).`

In other words, if `swapfile` lives on **tmpfs**, the kernel returns `EINVAL` and refuses to enable it as swap.

It’s not hard to see why. Suppose the system is already running low on memory. If the kernel let this through, it could get caught in a vicious cycle: it needs swap to free up memory, but the swap itself takes up memory. **Trying to solve a shortage by using more of the very thing you’re short on** is like trying to put out a fire by throwing more logs on it.

## Windows: It Lets You Set It, but It Doesn’t Stick

Now let’s see what happens on Windows.

I used a tool called ImDisk to create a RAM disk, then opened the system settings to configure virtual memory. Unlike Linux, Windows didn’t complain: it let me put the paging file (`pagefile.sys`) on the RAM disk and disable the default paging file on `C:`.

![No pagefile.sys on the R: RAM disk](img1.png)

But after restarting as prompted, I ran `wmic pagefile list` and found that the setting hadn’t actually taken effect. The paging file was still on `C:`, not on the RAM disk.

One plausible explanation is that the paging file has to be ready early in the boot process, before the RAM disk is initialized. That critical part of startup can’t wait for components that load later, so Windows simply gives up on the configuration.

----

Writing this reminded me that the idea of making it *look* like you have more memory has been around for quite a while.

In 1995, the American company Syncronys released SoftRAM with an irresistible slogan: “**Double your RAM without buying RAM.**” Back when 8 or 16 MB of RAM still cost a pretty penny, that pitch struck a nerve with just about everyone. The software cost $49.95 and sold hundreds of thousands of copies in short order.

![An irresistible slogan: “Double your RAM without buying RAM.”](img2.webp)

According to the product description, SoftRAM used “memory compression” to increase available memory, letting users run more programs and suffer fewer crashes. But independent testing and teardown analysis later showed that these supposed optimizations didn’t live up to the claims.

The U.S. Federal Trade Commission (FTC) soon stepped in and found that the performance claims were unsubstantiated or even misleading. Syncronys settled with the FTC, stopped making those claims, and offered refunds to customers.

🔚