---
title: "JANET#LEDGER: VIP Keylogger Hidden in a Lisp Interpreter"
short_title: "JANET#LEDGER"
description: "JANET#LEDGER phishing sends fake Halkbank statements that run VIP Keylogger in memory through a Janet interpreter and LuaJIT. How it works and how to detect it."
date: 2026-12-14
order: 399
image: /assets/images/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements.png
image_alt: "JANET#LEDGER phishing campaign delivering VIP Keylogger through fake Halkbank bank statements"
tags: [JANET#LEDGER, VIP Keylogger, Halkbank, phishing, infostealer, Securonix, threat intelligence]
tldr:
  - "JANET#LEDGER is a Turkish-language phishing campaign, reported by Securonix on 9 December 2026, that poses as Halkbank account statements and installs VIP Keylogger."
  - "The loader chain runs through a clean Janet 1.40.1 interpreter, a LuaJIT DLL renamed chrome_elf.dll and Donut shellcode, so the final keylogger only ever exists in memory."
  - "VIP Keylogger records keystrokes, clipboard and screenshots and steals saved passwords and cookies from about 40 Chromium browser profiles, Firefox-family browsers, mail, FTP and Discord."
  - "The best detection points are the HKCU\\Environment UserInitMprLogonScript value, certutil decoding into user folders, and chrome_elf.dll or a Janet interpreter running from %TEMP%."
faq:
  - q: "What is JANET#LEDGER?"
    a: "JANET#LEDGER is the name Securonix Threat Research gave to a phishing campaign that sends fake Halkbank account statements in Turkish. The attachment runs a multi-stage loader that ends with VIP Keylogger running in memory on Windows."
  - q: "What is VIP Keylogger?"
    a: "VIP Keylogger is a commodity Windows information stealer sold with a builder. It logs keystrokes, captures the clipboard and screen, and steals saved browser passwords, cookies, email, FTP and Discord credentials."
  - q: "Was Halkbank hacked in the JANET#LEDGER campaign?"
    a: "No. Securonix found no sign that Halkbank or any software update channel was compromised. The emails only impersonate the bank and were sent from an unrelated IP address without passing SPF, DKIM or DMARC."
  - q: "What is the Janet programming language and why did attackers use it?"
    a: "Janet is a small, embeddable Lisp-style language that ships as a single interpreter binary with a foreign function interface. The attackers used a clean copy of it to load a LuaJIT library and run their code, because security tools rarely have rules for such an unusual interpreter."
  - q: "How do I know if my PC ran the fake Halkbank statement?"
    a: "Check for the file %APPDATA%\\SystemUpdate\\SystemUpdate.bat and for a UserInitMprLogonScript value under HKCU\\Environment. Randomly named 20-letter EXE and INI files in %TEMP% and a chrome_elf.dll outside a Chrome folder are further signs."
  - q: "What should I do if I opened the JANET#LEDGER attachment?"
    a: "Securonix advises disconnecting the computer from the network but leaving it powered on so memory can be captured. Then change passwords and end active sessions from a different, clean device, because the keylogger targets saved credentials and session cookies."
  - q: "Who is behind JANET#LEDGER?"
    a: "Securonix does not attribute the campaign. It assesses with moderate to high confidence that it is opportunistic phishing aimed at Turkish banking customers, and notes that the sending IP shows only where the email came from."
  - q: "How does VIP Keylogger send stolen data?"
    a: "The code supports Telegram, Discord webhooks, SMTP, FTP and an HTTP panel. Securonix could not decrypt the configuration, so it calls Telegram the most likely channel but says this is not confirmed."
---

A batch file 31,756 lines long, a Lisp interpreter almost nobody runs on Windows, and a copy of LuaJIT pretending to be part of Chrome: that is what a fake bank statement from "Halkbank" drops on a PC before the real malware ever appears. The last stage, VIP Keylogger, never touches the disk at all.

JANET#LEDGER is a phishing campaign that impersonates Halkbank, the Turkish state-owned bank, and installs the VIP Keylogger infostealer through a chain of legitimate tools: a clean Janet interpreter, a renamed LuaJIT library and Donut shellcode. Securonix Threat Research (Akshay Gaikwad and Sina Chehreghani) named and first reported it on 9 December 2026, and HackRead and SC Media covered it the same day. Securonix assesses the campaign as opportunistic phishing aimed at Turkish banking customers, with no attribution to a known group.

This article explains how the chain works, why the odd choice of interpreter matters to defenders, and where to look for it in your own telemetry.

* TOC
{:toc}

## What is JANET#LEDGER?

JANET#LEDGER is Securonix's name for one phishing wave, not for a malware family. The name combines the Janet interpreter that sits at the heart of the loader with the ledger theme of the lure, a fake account statement.

The email subject reads "T.HALK BANKASI A.Ş. 02.12.2026 Hesap Ekstresi", which is Turkish for an account statement dated 2 December 2026. The body is a single Turkish sentence pointing to the attachment, with a masked Turkish IBAN and a bank signature. Securonix noticed that the body quotes 2 November while the subject says 2 December, the kind of small mismatch that careful readers can catch.

### Was Halkbank itself compromised?

No. Securonix found no sign that the bank or any software update channel was involved. The From address, Message-ID and links all used the halkbank.com.tr domain, but the message arrived from a raw IP address with no reverse DNS, and it passed none of SPF, DKIM or DMARC. In other words, the sender simply typed the bank's name into the headers.

### Who was targeted?

Securonix assesses with "moderate to high confidence" that this is opportunistic, region-themed phishing. The evidence is the Turkish language, the TR IBAN prefix, the Turkish date format and a recipient address made of random characters, with no personal name or reference. Securonix also states plainly that it is "not a supply chain attack" and that one sample cannot show how many people received the campaign.

## What is VIP Keylogger?

VIP Keylogger is a commodity information stealer for Windows that is sold with a builder, so each buyer configures where stolen data goes. An infostealer is malware built to copy saved passwords, cookies and session tokens from a computer and send them to the attacker.

In this campaign the final payload is a .NET Framework 4.8 assembly written in VB.NET with the internal name Nobrella. Its PE timestamp is 27 September 2026. Securonix's behavioural analysis flagged code shared with both the VIP Keylogger and Snake Keylogger families, and strings such as "VIP Recovery" mark the family.

<figure>
  <img src="/assets/images/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements-key-figures.svg" alt="Four headline figures from the JANET#LEDGER analysis, including 40 browser profiles and 28 ATT&amp;CK techniques" width="1200" height="675" loading="lazy">
  <figcaption>A 2.2 MB batch file leads to a stealer that targets about 40 browser profiles and can send data five ways. Data: Securonix Threat Research.</figcaption>
</figure>

### What does VIP Keylogger steal?

According to Securonix, the code can:

- log keystrokes with the title of the active window, read the clipboard and take screenshots;
- decrypt saved passwords, cookies, autofill, cards and history from about 40 Chromium-based browser profiles, including Chrome, Edge, Brave, Opera, Vivaldi and CocCoc;
- read credentials from Firefox-family browsers such as Firefox, Waterfox, Thunderbird and Pale Moon;
- take Outlook, Foxmail, FileZilla and Pidgin credentials, Discord tokens, the Windows product key and saved Wi-Fi keys;
- kill selected processes, check the victim's public IP and location, and delete itself.

Securonix found strings for a UAC bypass and a clipboard replacer, which can swap a copied value such as a wallet address. It did not see either run in its lab, and it could not tell whether this build had the clipboard replacer turned on.

## How does the JANET#LEDGER attack chain work?

The chain has eight stages. Each one uses a tool that is legitimate on its own, which is why Securonix stresses that none of the Janet or LuaJIT components is malicious by itself.

<figure>
  <img src="/assets/images/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements-infection-chain.svg" alt="Eight-stage JANET#LEDGER infection chain from fake Halkbank email to in-memory VIP Keylogger" width="1200" height="675" loading="lazy">
  <figcaption>Every stage between the email and the keylogger uses a legitimate binary or interpreter. Data: Securonix Threat Research.</figcaption>
</figure>

### Stage 1 and 2: the attachment and the batch file

The attachment, DOTHK054334567890000LP.z, is about 1.1 MB. The .z extension suggests an old Unix compression format, but the file is an ordinary ZIP. Inside is one batch file of 2,211,827 bytes and 31,756 lines.

The batch file is heavily obfuscated. Commands are assembled one character at a time from a 64-character substitution alphabet, junk variables with Unicode names expand to nothing, and the three payloads sit as Base64 text dressed up as certificate blocks.

### Stage 3: logon persistence

The script copies itself to %APPDATA%\SystemUpdate\SystemUpdate.bat and writes that path into the UserInitMprLogonScript value under HKCU\Environment. That value is a little-known Windows logon script setting that runs a file at every sign-in, and setting it needs no admin rights. Because the copy contains all three payloads, the whole chain re-runs offline at each logon.

### Stage 4 and 5: hidden relaunch and payload carving

On first run the script writes a one-line VBScript to %TEMP% that relaunches the batch file with a hidden window, runs it with cscript and deletes it. The hidden copy then decodes its three Base64 blocks with certutil (falling back to PowerShell) into files with a random 20-letter uppercase name:

| File | What it is | Size |
|---|---|---|
| .EXE | Clean Janet 1.40.1 interpreter | 1,012,224 bytes |
| .ini | Janet script with embedded Lua | 137,316 bytes |
| .zip | chrome_elf.dll (LuaJIT) and vcruntime140.dll | 368,012 bytes |

tar.exe unpacks the ZIP. The renamed Janet interpreter then runs with the .ini file as its script.

<figure>
  <img src="/assets/images/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements-payload-sizes.svg" alt="Bar chart comparing the size of each JANET#LEDGER loader stage in kilobytes" width="1200" height="675" loading="lazy">
  <figcaption>Most of the bulk is obfuscation and clean tooling; the shellcode that matters is only 91 KB. Data: Securonix Threat Research.</figcaption>
</figure>

### Stage 6: why a Janet interpreter?

Janet is, in Securonix's words, a "small embeddable Lisp-style language". It ships as one binary and has a foreign function interface (FFI), a feature that lets a script call functions in native Windows libraries directly.

The Janet script uses that FFI to open chrome_elf.dll. Despite the name, which belongs to a genuine Chrome component, this DLL is a LuaJIT 2.1.0-beta3 build. The script binds Lua C API functions such as luaL_loadstring and lua_pcall and hands an embedded Lua program to LuaJIT. Securonix also notes that identifiers in the Janet script use Korean words, likely to break keyword-based detection; it cautions that this says nothing reliable about the author.

The point for defenders is simple: most security products have rules for PowerShell, wscript and mshta, but very few have rules for Janet. A clean, unusual interpreter is a quiet place to run code.

### Stage 7: the Lua loader and the AMSI trick

AMSI, the Antimalware Scan Interface, is the Windows feature that lets antivirus inspect scripts and .NET code just before they run. The usual bypass patches amsi.dll. This loader does something different: it loads clr.dll, the .NET runtime, and overwrites the strings AmsiScanBuffer and AmsiInitialize inside it with zeros, using native ntdll memory functions. With those names blanked, the runtime cannot look up the AMSI functions when it loads the keylogger.

The Lua code then decodes a 123,712-character Base64 blob, XORs it with a three-byte key, copies it into executable memory and calls it.

### Stage 8: Donut and the in-memory keylogger

The decoded blob is 92,784 bytes of Donut shellcode. Donut shellcode is a loader format for running .NET code from memory. Here it starts the .NET runtime, decompresses the Nobrella assembly and runs VIP Keylogger without writing it to disk. Finally, the script deletes its temporary files and the original batch file, leaving only the persistence copy. A small bug deletes one temp file twice and leaves another behind, which is a useful forensic leftover.

## Timeline of JANET#LEDGER

The build artefacts are recent. The Janet and LuaJIT files were compiled in mid-November, about two weeks before the lure was sent.

<figure>
  <img src="/assets/images/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements-timeline.svg" alt="Timeline from the VIP Keylogger build in September to the Securonix report on 9 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The loader components were built two to three weeks before the lure email landed. Data: Securonix, from file metadata.</figcaption>
</figure>

## Where does the stolen data go?

Because VIP Keylogger is built per buyer, the code contains templates for several channels: Telegram bots, Discord webhooks, SMTP email, FTP uploads and an HTTP panel. Securonix could not decrypt the configuration in this sample, so it could not confirm which one the operators chose. It calls Telegram "the strongest candidate" but adds that it is likely, not confirmed.

## Who is affected and how to check exposure

Anyone who opened the batch file is affected, and the targeting points at Turkish-speaking banking customers. Corporate users are at risk too, because a stealer on a work laptop collects mail, VPN and SaaS sessions as easily as bank logins.

On a suspect Windows host, check for:

1. a file at %APPDATA%\SystemUpdate\SystemUpdate.bat;
2. a UserInitMprLogonScript value under HKCU\Environment;
3. randomly named 20-letter uppercase EXE and INI pairs, or temp1/2/3.txt files, in %TEMP%;
4. chrome_elf.dll or vcruntime140.dll in %TEMP% rather than in a browser folder;
5. mail logs showing the subject line above, the attachment name, or the sending IP 36.255.97.185.

Securonix publishes the full hash and network indicator list in its report; use that list rather than copies, and note that it rates four of the hard-coded IPs as low confidence.

## How to detect JANET#LEDGER

Detection works best on behaviour, because every binary in the chain except the final payload is legitimate.

### Log sources to use

- **Email gateway logs:** archives with uncommon extensions such as .z, and archives that contain .bat, .cmd or .vbs files.
- **Process creation (Sysmon event 1 or EDR):** cmd.exe spawning cscript.exe with a .vbs from %TEMP%; certutil -decode writing .exe, .ini or .zip files to user folders; tar.exe -xf in %TEMP% followed by execution.
- **Registry (Sysmon event 13):** any write to HKCU\Environment\UserInitMprLogonScript.
- **Image loads (Sysmon event 7):** chrome_elf.dll loaded from anywhere other than a Chrome or Chromium install folder.
- **Network:** IP lookups to checkip.dyndns.org or reallyfreegeoip.org from processes that are not browsers, and Telegram API traffic from unusual processes.

### MITRE ATT&CK techniques published by Securonix

Securonix maps 28 techniques. The most useful for hunting are:

| Technique | ID | Where it shows up |
|---|---|---|
| Spearphishing Attachment | T1566.001 | Fake statement with .z archive |
| Windows Command Shell | T1059.003 | Obfuscated batch file |
| Logon Script (Windows) | T1037.001 | UserInitMprLogonScript value |
| Deobfuscate/Decode Files | T1140 | certutil -decode |
| Hijack Execution Flow: DLL | T1574 | LuaJIT renamed chrome_elf.dll |
| Disable or Modify Tools | T1562.001 | AMSI strings zeroed in clr.dll |
| Reflective Code Loading | T1620 | Donut and in-memory .NET |
| Credentials from Web Browsers | T1555.003 | Chromium and Firefox theft |
| Keylogging | T1056.001 | SetWindowsHookEx hook |

Securonix also publishes ten hunting queries and notes that field names must be checked against each environment before use.

## How to mitigate it

Ranked by how much each step breaks this specific chain:

1. **Block risky archives at the gateway.** Quarantine .z, .zz and .r00 attachments and any archive containing scripts, and enforce DMARC reject so forged bank domains fail.
2. **Stop unknown interpreters in user folders.** Application control (WDAC or AppLocker) that blocks unsigned executables in %TEMP%, %APPDATA% and Downloads stops the Janet stage cold.
3. **Alert on the logon script value.** Monitor and, where possible, block writes to HKCU\Environment\UserInitMprLogonScript.
4. **Change how scripts open.** Securonix suggests making .bat, .cmd and .vbs open in a viewer rather than running for standard users.
5. **Keep AMSI on and watch clr.dll tampering.** Memory writes into clr.dll by a non-.NET process are a strong signal.
6. **If infected, preserve then reset.** Isolate the machine but keep it powered on for a memory capture, then reset passwords, revoke sessions and rotate Wi-Fi keys from a clean device.

## How does JANET#LEDGER compare with PhantomScan?

A week earlier, on 3 December 2026, LevelBlue's Maor Gabay described PhantomScan, another loader chain built around trusted binaries. Comparing the two shows the same idea, borrowing legitimacy, done two ways.

| | JANET#LEDGER | PhantomScan |
|---|---|---|
| Reported by | Securonix, 9 Dec 2026 | LevelBlue SpiderLabs, 3 Dec 2026 |
| Lure | Fake Halkbank statement | Password-protected RAR in a real email thread |
| First script | Obfuscated BAT | Shortcut running a VBScript |
| Trusted component | Clean Janet interpreter, LuaJIT | Signed Canon MF Network Scan Utility |
| Loading method | Interpreter FFI calling a renamed DLL | DLL sideloading of an unsigned DLL |
| Final stage | VIP Keylogger in memory | Injection into wmplayer.exe |
| Persistence | Logon script registry value | None found by the researchers |
| Attribution | None | None |

Both reports reach the same advice: alert on legitimate programs running from user-writable folders and loading unexpected DLLs. If you track other stealer loaders, our breakdowns of [StormStealer hiding its payload in an MP4](/experimental/stormstealer-mp4-steganography-infostealer/) and [the Mops Stealer GitHub flood](/experimental/mops-stealer-github/) show how varied the first stage has become, and [new ClickFix variants](/experimental/clickfix-attacks-2026-new-variants-detection/) cover the other big route to a user running a script by hand.

## What it is not: the limits of what we know

This campaign is clever in its loader, not in its payload. VIP Keylogger is a commodity stealer, and the lure is a basic spoofed email that a working DMARC check should catch.

It is also a picture built from one email and one sample. Securonix could not decrypt the exfiltration settings, did not capture any Telegram traffic, and did not see the UAC bypass, process killer or clipboard replacer run. It does not know how many people received the email, and it does not know whether this build defeats Chrome's app-bound encryption.

## Open questions

- **Who sent it?** The sending IP geolocates to Pakistan, but Securonix stresses that this shows only where the message left from.
- **Which channel is live?** Telegram is likely; a memory dump or network capture from a real victim would settle it.
- **Is Janet a one-off?** Nothing in the sources says other campaigns use Janet yet. If the trick works, defenders should expect copies.
- **How wide is the campaign?** No source gives a victim count.

## The bottom line

JANET#LEDGER turns a plain bank-statement phish into a hard-to-spot infection by routing it through tools nobody writes rules for: a Lisp interpreter, LuaJIT disguised as Chrome and Donut shellcode. The fix is not a new signature but old discipline: block script archives at the gateway, stop unknown executables in user folders, and alert on the UserInitMprLogonScript value.

## Sources

- [Securonix Threat Research: JANET#LEDGER, fake bank statements deliver VIP Keylogger via Janet interpreter](https://www.securonix.com/blog/janet-ledger-turkish-phishing-vip-keylogger/)
- [HackRead: Scammers send fake Halkbank statements to infect Windows PCs with VIP Keylogger](https://hackread.com/fake-halkbank-statements-vip-keylogger-windows-pcs/)
- [SC Media: Turkish banking customers targeted by JANET#LEDGER phishing campaign](https://www.scworld.com/brief/turkish-banking-customers-targeted-by-janetledger-phishing-campaign)
- [LevelBlue SpiderLabs: PhantomScan, a multi-stage malware loader abusing Canon's signed scan utility](https://www.levelblue.com/blogs/spiderlabs-blog/phantomscan-a-multi-stage-malware-loader-abusing-canons-signed-scan-utility)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
