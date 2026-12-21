# Want an empanada in San Francisco? Better `pip install` first

At the foot of San Francisco’s Salesforce Tower, there’s a little shop called CHALOS that sells Argentine empanadas.

Out front is a black sign. It doesn’t say “Welcome” or “Today’s Special.” It says “**FORK IT. EAT IT.**” And right below that is a command:

```bash
pip install chalos
```

![The black sign outside the shop](img1.webp)

A Python programmer walking by might do a double take: Since when do you have to install a Python package to eat an empanada? (And what would someone who *isn’t* a programmer make of it?)

Search PyPI and, sure enough, there’s a package called `chalos`. Its description is just one line:

> Real hackers order empanadas from the CLI.
> 
> In other words: real hackers order their empanadas at the command line.

The ordering tool was written by Willy, who’d been going to CHALOS for years and had gotten to know the owners. One day, he joked that he should build them a command-line ordering tool.

The owners didn’t turn him down with anything like **“Our servers already bring out the plates. What do we need a client for?”**

## Once it’s installed

After installing it with `pip install chalos`, type `chalos` in your terminal and hit Enter. First you’ll get a “Loading Delicious Data” progress bar, then a big ASCII-art logo.

![The progress bar and ASCII-art logo](img2.webp)

Here’s how ordering works:

1. Pick a location
2. Check whether it’s open
3. Fetch the live menu from AWS Lambda, automatically hiding anything that’s sold out
4. Pick empanadas, breakfast burritos, chicken sandwiches, or coffee right in your terminal
5. Generate a checkout link and open it in your browser so you can pay

Checkout is the best part. The terminal prints these messages one by one:

```
> Initializing empanada compiler ............ [OK]
> Establishing TCP handshake with the kitchen [OK]
> Serializing salsa preferences to JSON ..... [OK]
> Reticulating splines and preheating oven .. [OK]
> Deploying order to production chef ........ [OK]
> Invalidating hunger cache ................. [OK]
```

![Checkout is the best part](img3.webp)

In plain English, that’s:

> Fire up the empanada compiler  
> Shake hands with the kitchen over TCP  
> Turn your salsa preferences into JSON  
> Work on some spline curves while the oven preheats  
> Send the order to the chef in production  
> Clear the hunger cache

“Reticulating splines,” in the fourth line, comes from 1993’s *SimCity 2000*. It was one of the messages that flashed across the loading screen when you started a new city.

Of course, none of this is really happening in the `chalos` CLI. It’s just an animation strung together with `time.sleep()` calls. At the end, it prints:

```
Build succeeded. Your order is read to deploy to production
```

Look closely: `ready` is missing its `y`.

The whole command-line tool is a single file, `chalos.py`, weighing in at nearly 500 lines. A few more details are tucked away in there:

- The `--fast` flag skips the animation and gets you to the menu faster for when you’re *really* hungry.
- The source hardcodes the empanada quantities as `amounts = [1, 3, 6, 13]`, so you can only order 1, 3, 6, or 13 at a time. A dozen here is 13 rather than 12, presumably because it’s a baker’s dozen: one more than the usual dozen.
- To check whether the shop is open, the code hardcodes PST, or Pacific Standard Time, which is eight hours behind UTC. But California observes daylight saving time, when San Francisco switches to PDT (Pacific Daylight Time, UTC−7). With UTC−8 hardcoded, the shop might open at 8 a.m. in the summer, but you’ll have to wait until 9 to order through the script. On the other hand, the script will give you an extra hour to order after the shop closes.

***

Honestly, `pip install chalos` isn’t any faster than opening a web page to order. You need to know your way around a terminal, have Python and pip installed, and sit through an animation pretending to “compile empanadas.”

But it was never meant to make ordering faster. It’s a joke for people who spend all day in the terminal, and it might even give them a tiny sense of accomplishment: “Hey, I know how to order!”