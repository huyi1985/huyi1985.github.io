# Even “No” Can Be a Service: The Magic API That Says It for You

In the world of programmers, almost anything can become **a service**—or at least it’s already heading that way.

First came **Infrastructure as a Service (IaaS)**, which moved computing power and storage to the cloud. Then came **Platform as a Service (PaaS)**, which let you forget about the environment and focus on development and deployment. Finally, the software itself became a service with **Software as a Service (SaaS)**. There’s **Storage as a Service** for storage, **Compute as a Service** for computing, and now even AI has become **Prompt as a Service**.

Every so often, **\* as a Service** makes an appearance outside IT, too, as with the **Battery as a Service** model pitched by electric vehicle makers. With AI getting so good at generating images and videos so quickly, I took one look at a friend’s “creations” and couldn’t resist: “So, you’re doing HaaS now, huh?”

Finally, someone realized that one long-overlooked need deserved the same treatment: turning people down. That deceptively simple little word, “no,” ought to have an API of its own.

Ever found yourself in one of these situations?

* A coworker asks, “Could you take a quick look at this requirement while you’re at it?”  
* The product manager says, “It’s just a tiny change. It won’t affect the schedule.”  
* A friend texts you at midnight: “You up? There’s something I want to run by you.”

In your head, you’ve already done the full risk assessment and calculated what it’ll cost you in time. Your conclusion boils down to one word: “No!” But how do you say it gracefully? It’s always awkward.

And so **No-as-a-Service** was born.

> Project URL: https://github.com/hotheadhacker/no-as-a-service

![Bugs Bunny says NO above no-as-a-service, an API that returns random rejection reasons](img1.png)

Now a single GET request takes all the stress out of saying “no.” Just send

```
GET /no
```

and you’ll get a random excuse:

![Five curl calls to No-as-a-Service return different excuses in JSON](img2.png)

* "I accidentally glued myself to the couch."
* "My goldfish is getting married that day, I have to attend."
* "I have to return the One Ring to Mordor that day."
* …

🔚