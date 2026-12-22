# You Can Fake Being Busy: One Command and You’re Hard at Work

Sometimes at the office, you’re not actually all that busy, but you have to **look** like you are.

Your fingers clatter away at the keyboard; text flies by in the terminal; you keep switching between your IDE, your browser, and your chat app…

But have you ever thought about how **cheap and easy it is to fake** those signs of “getting things done”? You don’t even have to do the acting yourself. **One command** and suddenly you’re the busiest person in the room.

That’s what `genact` is for: **it conjures up work in your terminal even when you have none**, making you look busy and professional.

Run a single command and a huge project with hundreds of source files starts compiling, a package manager starts installing dependencies, or a web server starts churning out logs…

![Pretending to compile a large project with gcc](img1.webp)

![Simulating Cargo dependency management in a Rust project](img2.webp)

Under the hood, though, genact does nothing but print strings to the screen.

You can now try it right in your browser without installing a thing. Change the `module` parameter to switch up whatever you’re supposedly working on, for example: 🔗 https://svenstaro.github.io/genact/?module=uv.

The available `module` options are: `ansible, bootlog, botnet, bruteforce, cargo, cc, composer, cryptomining, docker_build, docker_image_rm, download, julia, kernel_compile, memdump, mkinitcpio, rkhunter, simcity, terraform, uv, weblog, wpt`.

It may all be fake, but genact takes its fakery pretty seriously. When **making up package version numbers**, for example, it doesn’t just pick random integers. It uses probability distributions:

![Rust code generating package version numbers using exponential and chi-squared distributions](img3.png)

```rust
pub fn gen_package_version(rng: &mut ThreadRng) -> String {
    let chi = ChiSquared::new(1.0).unwrap();   // 卡方分布
    let exp = Exp::new(2.0).unwrap();           // 指数分布

    format!("{major:.0}.{minor:.0}.{patch:.0}",
        major = exp.sample(rng),               // 主版本：指数分布
        minor = 10.0 * chi.sample(rng),        // 次版本：长尾分布
        patch = 10.0 * chi.sample(rng))        // 补丁：长尾分布
}
```

Most values drawn from the exponential distribution are small, which fits our intuition that software’s `major` version number creeps up slowly. The chi-squared distribution, on the other hand, has a pronounced long tail, making it a good fit for the more irregular progression of `minor` and `patch` numbers.

![Characteristics of the chi-squared and exponential distributions](img4.png)

`genact` doesn’t just fake the numbers. It also varies the pace of its output.

Real web server logs don’t trickle out at a steady rate. They speed up and slow down because traffic itself is uneven: things can be quiet one moment, then a flurry of retries after failures or a visit from a web crawler can set off a sudden burst.

![Rust code with Chinese comments simulating random delays and bursts in log output](img5.png)

```rust
// 正常：10–1000ms 间隔
let mut line_sleep_length = rng.random_range(10..1000);
// 每次突发：10–50 条
let burst_lines = rng.random_range(10..50);

if burst_mode && count_burst_lines < burst_lines {
    // 突发模式：减少延迟时间，快速输出
    line_sleep_length = 30;
} else if count_burst_lines == burst_lines {
    // 突发模式结束，退出 burst
    burst_mode = false;
    count_burst_lines = 0;
} else if !burst_mode {
    // 正常阶段：5% 概率进入突发模式
    burst_mode = rng.random_bool(1.0 / 20.0);
}

print(line.to_string()).await;   // 输出日志
newline().await;                  // 换行
if burst_mode {
  count_burst_lines += 1;       // 只在突发模式时计数
}
csleep(line_sleep_length).await;  // 按模式延迟
```