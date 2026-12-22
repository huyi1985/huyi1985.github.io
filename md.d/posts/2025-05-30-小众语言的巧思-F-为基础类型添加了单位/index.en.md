# A Clever Trick from a Niche Language: F# Adds Units to Primitive Types

In F#, **Units of Measure** are a language feature that lets you **attach physical units at the type level**, making code significantly **safer** and **easier to read**.

The main advantage is that they prevent errors caused by **mixing up physical units**, such as:

- Accidentally confusing kilograms with *jin* (Chinese "pounds")
- The disastrous loss of NASA’s **Mars Climate Orbiter**: imperial units (pounds-force) were confused with metric units (newtons), and after a journey of nearly 10 months, the spacecraft, which cost hundreds of millions of dollars, broke apart as it approached Mars
- Air Canada’s famous “**Gimli Glider**” incident: the aircraft’s systems measured fuel in **kilograms**, but the ground crew fueled it using **pounds**. The plane ended up with only about half the fuel it needed and had to glide to an emergency landing

In most programming languages, keeping physical units consistent comes down to **variable names, comments, or coding conventions**. **The compiler can’t automatically check whether the units match**. Some languages can approximate a unit system with more elaborate patterns, for example:

- Go uses type aliases
- Rust uses the newtype pattern and operator overloading
- C++ combines strongly typed definitions, user-defined literals, and operator overloading

But none of these approaches is particularly simple or intuitive.

F#’s Units of Measure offer a different way to avoid unit mix-ups: tag values of primitive types such as integers and floats with units, and **the compiler will reject nonsensical calculations (like “1 meter + 1 foot”)**, nipping the bug in the bud at compile time.

Let’s see what makes F#’s Units of Measure so handy with a simple example: **converting Fahrenheit to Celsius**.

```f#
[<Measure>]
type C // 定义一个“单位”：C 表示摄氏度（Celsius/Centigrade）

[<Measure>]
type F // 定义另一个“单位”：F 表示华氏度（Fahrenheit）

// FtoC 函数：把带单位的华氏温度 float<F> 转换为摄氏温度 float<C>
let FtoC (temp: float<F>) : float<C> =
    // 华氏转摄氏公式： (F - 32) × 5/9
    // 注意：我们使用 32.0<F> 表示数值 32，单位是华氏度
    // 1.0<C / F> 是转换结果的单位：从 F 到 C
    5.0 / 9.0 * (temp - 32.0<F>) * 1.0<C / F>

// toF 函数：将一个普通的 float 数值转为带单位的 float<F>
let toF (temp: float) : float<F> = temp * 1.0<F>

// 示例变量 x 是一个普通浮点数，代表华氏温度 100°F
let x = 100.0

// 把 x 转为带单位的 float<F>  → 调用 FtoC 转为摄氏度 → 除以 1.0<C> 去掉单位用于显示
printfn "%.2f°F = %.2f°C" x (FtoC(toF x) / 1.0<C>)
```

Output

```
100.00°F = 37.78°C
```