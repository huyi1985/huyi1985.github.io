# Java Ring: One Ring, One Cup of Coffee Made Just for You

At the 1998 JavaOne conference in San Francisco, the swag wasn’t a T-shirt or a mug. Every attendee got a metal ring—the Java Ring. Java was at the height of its popularity, and Sun Microsystems saw the ring as a bold statement: in the future, everyone would wear a tiny computer on their finger.

But what really got attendees talking wasn’t that grand vision. It was an unassuming “Coffee Factory” booth on the conference floor.

First, attendees would stop at a special terminal, touch their ring to the reader, and fill out a short form: name, company, and, most importantly, how they liked their coffee. Those preferences were then written to the Java Ring’s memory chip, where they could supposedly last for up to ten years.

Then it was off to the Coffee Factory’s coffee machine. A quick tap of the ring and the machine would read the saved preferences and whip up a cup of “java” just the way its wearer liked it. After all, “java” is slang for coffee.

Embedded in the Java Ring was an iButton, invented by Dallas Semiconductor. It looked like an ordinary button-cell battery, but beneath its metal shell was a chip packing a microprocessor, memory, and even a JVM. It communicated with external devices using Dallas Semiconductor’s own 1-Wire protocol. As the name suggests, all it took was a single signal wire and a ground connection to carry both data and power. That’s what made the whole “tap for coffee” trick work.