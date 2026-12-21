# Myth Busted: Figure 1 Isn’t the 732-Byte Copy Fail Exploit

Copy Fail (CVE-2026-31431) is a high-severity Linux kernel vulnerability that lets an attacker gain root privileges with just a 732-byte Python script. It affects nearly every major Linux distribution released since 2017.

To be clear, the full 732-byte exploit is shown in Figure 2, not in Figure 1, which contains less than 300 bytes of code.

Figure 3 shows what happens when the exploit actually runs: it gains root privileges. Figure 4 shows the first tweet to publish the code’s SHA256 hash.

Figure 5 shows what happens when you run the pseudocode from Figure 1.

```python
#!/usr/bin/env python3
import os
```