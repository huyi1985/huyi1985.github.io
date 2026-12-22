# BSD Unix’s Rude Function Name: Die, You Gravy-Sucking Pig Dog!

Around 1987, while the Computer Systems Research Group at UC Berkeley was developing BSD Unix, one programmer gave a function a decidedly impolite name: `die_you_gravy_sucking_pig_dog()`. In plain English: “Die, you gravy-sucking pig dog!”

![Syntax-highlighted BSD shutdown function named die_you_gravy_sucking_pig_dog, with reboot and halt branches](img1.png)

The name sounds like an insult, but the function has a perfectly respectable job: shutting down or rebooting the system. Once the shutdown countdown hits zero, it writes to the system log, recording who initiated the shutdown or reboot. Then it rings the terminal bell twice with two ASCII bell characters (`\007`) to announce that the system’s time is up. Finally, it carries out the shutdown or reboot.

If the user passes the `-k` flag (`killflg`), enabling the so-called “just kidding” mode, the system doesn’t actually shut down. After the two bells, the screen reads: “but you'll have to do it yourself”.

The function name makes no secret of what its author thought of anyone who’d shut down their machine without so much as a heads-up. Oh, you want to shut it down? Fine. Die, you gravy-sucking pig dog!

🔚

```c
die_you_gravy_sucking_pig_dog()
{
	syslog(LOG_NOTICE, "%s by %s: %s",
	    doreboot ? "reboot" : dohalt ? "halt" : "shutdown", whom, mbuf);
	(void)sleep(2);

	printf("\r\nSystem shutdown time has arrived\007\007\r\n");
	if (killflg) {
		printf("\rbut you'll have to do it yourself\r\n");
		finish();
	}
	if (dofast)
		doitfast();
	if (doreboot) {
		execle(REBOOT, "reboot", "-l", nosync, 0);
		syslog(LOG_ERR, "shutdown: can't exec %s: %m.", REBOOT);
		perror("shutdown");
	}
	else if (dohalt) {
		execle(HALT, "halt", "-l", nosync, 0);
		syslog(LOG_ERR, "shutdown: can't exec %s: %m.", HALT);
		perror("shutdown");
	}
	(void)kill(1, SIGTERM);		/* to single user */
	finish();
}
```