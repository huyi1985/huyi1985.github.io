# A Quick Look at Go’s `time.Duration`: Elegant or Just Extra Baggage?

In everyday code, we deal with **time intervals** (durations) all the time. We set timeouts and expiration periods, wait a few seconds before retrying a failed API call, measure how long a piece of code took to run, and so on. In short, we’re either deciding how long to wait or figuring out how long something took.

**Using plain integers to represent durations** works just fine, right? Why did Go have to go and invent `time.Duration`? Isn’t that a bit much? Hold that thought—let’s talk it through.