---
title: "SUOMIRAT Backdoor: ClickFix Malware With a Worm Module"
short_title: "SUOMIRAT Backdoor"
description: "SUOMIRAT is a new Rust backdoor spread by KongTuke ClickFix lures. Elastic sinkholed its DGA and saw 170 infected IPs in 10 countries, 79% in the US."
date: 2026-12-18
order: 503
image: /assets/images/experimental/suomirat-backdoor-clickfix-kongtuke.png
image_alt: "SUOMIRAT backdoor card: a Rust RAT delivered by KongTuke ClickFix lures, with a worm module"
tags: [SUOMIRAT, KongTuke, ClickFix, REF1732, Elastic Security Labs, Rust malware, Interlock]
tldr:
  - "SUOMIRAT is a Rust backdoor that Elastic Security Labs disclosed on 18 December 2026 under the campaign name REF1732. It is an evolved version of a Rust DLL that Unit 42 first posted indicators for on 12 August 2026."
  - "Victims get it from ClickFix lures on hacked WordPress sites served through the KongTuke traffic distribution system. A pasted command downloads a renamed, legitimately signed Embarcadero program that loads the malicious DLL."
  - "New features include an operator-triggered worm module that spreads over SMB shares and edits existing scripts, a persistence framework, and a Node.js monitor aimed at NodeSnake and InterlockRAT implants."
  - "Elastic registered three domains from the malware's domain generation algorithm and saw 170 infected IP addresses in 10 countries, 79% in the US. Because delivery and C2 share one domain scheme, the sinkholes also stopped new infections."
faq:
  - q: "What is SUOMIRAT?"
    a: "SUOMIRAT is a Windows backdoor written in Rust, named by Elastic Security Labs after the SUOMI_ environment variables and build paths inside it. A loader DLL decrypts and maps a Rust agent into memory, which then takes commands from its operator over encrypted HTTPS."
  - q: "How is SUOMIRAT delivered?"
    a: "Through ClickFix lures on compromised websites, mostly WordPress, served by the KongTuke traffic distribution system. The page tells the visitor to paste a command into the Windows Run dialog; the command downloads a batch script, a signed Embarcadero host program and the SUOMIRAT DLL."
  - q: "What is KongTuke?"
    a: "KongTuke is a traffic distribution system: injected JavaScript on hacked websites that fingerprints each visitor and shows selected ones a lure. It moved from fake browser updates to ClickFix prompts. Unit 42 used the name KongTuke for the malware itself in August 2026, while Elastic uses it only for the delivery layer."
  - q: "Can SUOMIRAT spread on its own?"
    a: "Not automatically. Its worm module runs only when the operator sends a worm task. It then scans the local network for SMB hosts, stages its files on writable shares, adds Startup launchers and inserts a launch block into existing scripts. Elastic has not seen the worm used in its telemetry."
  - q: "Is SUOMIRAT linked to Interlock ransomware?"
    a: "Elastic assesses with high confidence that SUOMIRAT's Node.js monitor targets implants related to NodeSnake and InterlockRAT, which IBM X-Force ties to the Interlock ransomware ecosystem. Elastic does not say SUOMIRAT installs those families or that the same group runs both."
  - q: "How do I detect SUOMIRAT?"
    a: "Look for vclreg.exe, vclx370.dat or vclx370.bpl and a file named t in %APPDATA%\\Microsoft\\Windows\\Themes, a vclreg.exe process making network connections, a v.txt debug log, a ThemeCache Run key or ThemeCache.cmd in Startup, and scripts containing vclimg370 marker comments."
  - q: "How do I stop ClickFix attacks like this one?"
    a: "Restrict or monitor the Windows Run dialog for non-admin users, alert on curl, bitsadmin or cmd launched from explorer.exe after a Run dialog entry, block unsigned DLL loading from user profile folders with application control, and train users that no real CAPTCHA asks them to paste a command."
---

A fake CAPTCHA on a hacked WordPress site asks you to paste one command. A few seconds later a signed Embarcadero program is loading a Rust backdoor that can, on its operator's order, copy itself across every writable share on your network.

SUOMIRAT is a new Rust-based Windows backdoor that Elastic Security Labs disclosed in a report by Daniel Stepanic and Jia Yu Chan, first published through The Hacker News on 18 December 2026 (Elastic's own page is dated 19 December). Elastic tracks the activity as REF1732. The SUOMIRAT backdoor is delivered by ClickFix lures served through KongTuke, a traffic distribution system on compromised websites, and it adds a worm module, a persistence framework and a Node.js spying component to an earlier Rust DLL that Palo Alto Networks Unit 42 first described on 12 August 2026.

The most useful detail for defenders: SUOMIRAT and its delivery chain share one domain-generation scheme, so when Elastic registered three of those domains it saw 170 infected IP addresses and the lures stopped.

* TOC
{:toc}

## What is SUOMIRAT?

SUOMIRAT is a two-stage Windows backdoor: a loader DLL that rebuilds an encrypted Rust agent in memory, and the agent itself, which takes tasks from a command-and-control (C2) server. A C2 server is the attacker's machine that sends commands to infected computers and receives their results.

Elastic named the family after strings the developer left in it. The configuration uses environment variables starting with SUOMI_, the single-instance mutex is built from the string suomi_com_guard_, and a Rust build path in the binary contains a folder called suomimania. A mutex is a named lock that a program creates so a second copy of itself can tell it is already running.

### Who found it and when?

Elastic says the investigation began when its endpoint telemetry showed a sandbox detonation of an unknown sample with a worm component and no public name. The report was shared with The Hacker News, which published on 18 December 2026; Elastic's Threat Command page carries a 19 December date. Elastic began sinkholing on 1 December, so it had been watching the family for at least two weeks before publishing.

### Is SUOMIRAT new or a renamed known threat?

Both, in a sense. Unit 42 posted indicators on 12 August 2026 for a ClickFix campaign that sideloaded Rust DLLs through a signed Mozilla Firefox binary. Unit 42 called that malware KongTuke. Elastic treats KongTuke as the delivery layer only, and calls the backdoor SUOMIRAT. Elastic links the two because they share the SUOMI_ environment variables, the suomi_com_guard_ mutex prefix and the same /agent/v2/handshake C2 endpoint.

<figure>
  <img src="/assets/images/experimental/suomirat-backdoor-clickfix-kongtuke-timeline.svg" alt="Timeline from Unit 42's August 2026 Rust DLL report to Elastic naming SUOMIRAT in December" width="1200" height="675" loading="lazy">
  <figcaption>The family went from an unnamed Rust DLL to a worm-capable backdoor in about four months. Data: Unit 42, Elastic Security Labs, The Hacker News.</figcaption>
</figure>

## How the SUOMIRAT infection chain works

The chain has three layers that Elastic keeps separate: KongTuke delivers, SUOMIRAT persists, and MintsLoader is an optional next stage. Here is how a single infection unfolds, described at the level a defender needs to spot it.

### Step 1: a compromised website and KongTuke

KongTuke is a traffic distribution system (TDS): injected JavaScript that decides which visitors of a hacked site see a malicious page. Elastic cites research by K.K. Bourdakos on WordPress implants that ask a controller endpoint for the current loader URL, Base64-encoded, so the operators can change what visitors get without touching each hacked site. The Hacker News reports that this research, published in October 2026, found the WordPress sites were infected through tampered JavaScript from a widget provider, and that a malicious plugin named wmedia-optimizer was installed when a site administrator visited.

Some implants load the KongTuke script straight from an outside host. Others proxy it through a path on the hacked site itself, such as /asset-cache/fjs, so the malicious script appears to come from the legitimate domain.

### Step 2: the ClickFix prompt

ClickFix is a social engineering trick in which a web page shows a fake error or CAPTCHA and tells the visitor to press Win+R, paste a command and press Enter. The "fix" is the infection. Elastic found that KongTuke checks a browser fingerprint before handing out the command.

The commands Elastic recovered use curl or bitsadmin to fetch a batch script from a path shaped like /ue/c/ plus an identifier.

### Step 3: the bootstrap script and the signed host

The batch script works in %APPDATA%\Microsoft\Windows\Themes. It downloads two files with curl: a legitimate, signed Embarcadero program renamed vclreg.exe, and the SUOMIRAT module saved as vclx370.dat or vclx370.bpl. It deletes the Mark-of-the-Web stream from both files, which removes the "downloaded from the internet" flag that SmartScreen relies on, writes a small config file called t containing the campaign token and C2 host, and starts vclreg.exe minimised with the module as an argument.

Elastic notes that the -q switch looks like quiet COM registration, but it ends up calling the module's DllRegisterServer export, which is how the malicious code runs inside a signed process.

<figure>
  <img src="/assets/images/experimental/suomirat-backdoor-clickfix-kongtuke-infection-chain.svg" alt="Six-stage SUOMIRAT infection chain from a hacked WordPress site to a Rust agent in memory" width="1200" height="675" loading="lazy">
  <figcaption>Every stage before the last runs through tools a Windows PC already trusts: a browser, the Run dialog, curl and a signed program. Data: Elastic Security Labs.</figcaption>
</figure>

### Step 4: unpacking in memory

The loader rebuilds a 625 KB encrypted buffer from 303 small routines, decrypts it with the Speck128/128 cipher in counter mode, decompresses it with a custom LZSS-style routine and maps the resulting Rust DLL into its own memory with NtCreateSection and NtMapViewOfSection, skipping the normal Windows loader. Elastic also found PowerShell launchers that inject the loader into a suspended headless browser.

## What can SUOMIRAT do once it is running?

Before contacting its server, SUOMIRAT collects processes, network details, the stored Microsoft account email, domain membership and privilege level, and flags virtual machines such as VMware, VirtualBox or Hyper-V from firmware data.

### Encrypted C2 over HTTPS

C2 traffic runs over HTTPS through WinHTTP. The agent performs an X25519 key exchange with an embedded server key, derives separate keys for each direction, and wraps protobuf-encoded tasks in ChaCha20-Poly1305. Endpoints sit under /agent/v2/, and proxies and SOCKS are supported.

### The task list

| Task | What it does |
|---|---|
| cmd, shell, powershell, exec | Runs commands or starts processes |
| file | Reads, writes, lists and deletes files |
| screenshot | Captures the desktop |
| bof | Loads and runs a Beacon Object File (a small COFF module) |
| worm | Network and share discovery, staging, script injection |
| sleep | Sleeps with memory obfuscation similar to the Ekko and Foliage techniques |
| persist_scan, persist, persist_remove | Inventories, installs or removes persistence |

The persistence scanner checks Run keys, Winlogon, scheduled tasks, Startup and Office folders, Group Policy scripts and even NETLOGON and SYSVOL. Its fallback is a Run key value named ThemeCache.

## The SUOMIRAT worm module explained

The worm is what makes this backdoor unusual. Elastic calls it a capability not often seen in commodity malware. It is operator-driven: nothing spreads until the operator sends a worm task, and Elastic says it has not observed the worm being used in its telemetry.

When triggered, it works in four phases:

1. **Network reconnaissance.** It reads local adapters and the ARP cache to build a list of nearby hosts, then probes TCP port 445 on up to 13 at a time.
2. **Share and Active Directory discovery.** For SMB hosts it lists shares, skipping IPC$, ADMIN$, PRINT$, FAX$ and SMS-style shares, and records domain trusts and the number of domain computers.
3. **Host binary.** It uses a cached copy of the signed host program or downloads one from a DGA domain.
4. **Staging and injection.** On writable roots it drops vclreg.exe and vclx370.dat, puts a ThemeCache.cmd launcher in users' Startup folders when it reaches C$, and inserts a launch block between vclimg370 marker comments into existing .bat, .cmd, .ps1, .vbs, .vbe, .js and .jse files under about 1 MB.

That last step matters most: a tampered logon script on a share runs the backdoor on every machine that executes it.

<figure>
  <img src="/assets/images/experimental/suomirat-backdoor-clickfix-kongtuke-worm-phases.svg" alt="Four phases of the SUOMIRAT worm module from network recon to script injection" width="1200" height="675" loading="lazy">
  <figcaption>One operator command can turn a single ClickFix victim into a foothold on every host that runs a tampered shared script. Data: Elastic Security Labs.</figcaption>
</figure>

## Why does SUOMIRAT watch for Interlock malware?

SUOMIRAT polls for node.exe processes. If one holds a connection to any of six hard-coded IP addresses, or if the computer name matches one specific hard-coded value, it starts scanning JavaScript files in temp and Node folders. Files containing strings such as websocket, encryptdata or socks5 get a monitoring hook prepended that logs child processes, file paths, network connections and message buffers, and the results are sent back to the C2 server.

Elastic compared a sample it calls JS-B59 with samples IBM X-Force identified as NodeSnake and InterlockRAT. Three of the C2 addresses in JS-B59 exactly match SUOMIRAT's watchlist, and the hook reads buffer offsets that match InterlockRAT's nine-byte message header. Elastic assesses with high confidence that the monitor targets NodeSnake and InterlockRAT-related implants.

What that means is not settled. Elastic says current evidence does not show SUOMIRAT installing those families. It describes SUOMIRAT's profiling, command execution and worm features as able to support an initial access broker's workflow. The Hacker News notes that IBM X-Force tracks the extortion actor behind NodeSnake and InterlockRAT as Hive0163, and that the group uses ClickFix, SocGholish and KongTuke for initial access.

## How big is the SUOMIRAT campaign?

SUOMIRAT finds its servers with a domain generation algorithm (DGA): code that turns the current date into a list of domain names, so the operator only needs to register one of them in time. SUOMIRAT's DGA divides time into two-day windows and generates two domains per window for the previous, current and next window, six candidates in all. The names join cloud-themed words such as sync, cdn and auth with words like update, box or token, a four-digit number and .com or .net.

Elastic registered three of these domains from 1 December. Over the next two weeks it saw beacons from 170 unique IP addresses in 10 countries: Canada, China, Colombia, France, Germany, Indonesia, Sweden, Switzerland, the UK and the US. The US accounted for 79% and Canada for 14%.

<figure>
  <img src="/assets/images/experimental/suomirat-backdoor-clickfix-kongtuke-sinkhole-numbers.svg" alt="Key figures from Elastic's SUOMIRAT sinkholes: 170 IPs, 10 countries, 79 percent in the US" width="1200" height="675" loading="lazy">
  <figcaption>A sinkhole only sees the slice of victims whose DGA window it owns, so 170 is a floor, not a total. Data: Elastic Security Labs.</figcaption>
</figure>

### Who is affected?

The sectors Elastic saw include education, government, telecommunications, cloud services and residential broadband. Elastic reads that spread as opportunistic delivery through KongTuke rather than deliberate targeting. In practice, anyone on Windows who browses to a compromised site and follows the prompt is a candidate, and home users on consumer ISPs made up part of the count.

### The sinkhole side effect

Because KongTuke's payload domains and SUOMIRAT's C2 domains come from the same generation scheme, Elastic's registrations did two things at once. During the windows Elastic held, the ClickFix prompts disappeared from the compromised sites it was monitoring and the KongTuke controller stopped returning a loader URL. Stepanic told The Hacker News this suggests one operator controls both delivery and the backdoor. Elastic published the predicted domains for the next 365 days.

## SUOMIRAT compared with the earlier variant and other ClickFix malware

| | Unit 42 variant (Aug 2026) | SUOMIRAT (Dec 2026) | RandApp (Dec 2026) |
|---|---|---|---|
| Delivery | ClickFix lure sites | KongTuke ClickFix on hacked sites | Fake think-tank and news pages |
| Host binary | Signed Firefox plugin-container.exe | Signed Embarcadero program (vclreg.exe) | curl-downloaded native binary |
| Load method | DLL sideloading via .local redirection | DllRegisterServer call, manual mapping | Direct execution |
| Language | Rust | Rust | .NET NativeAOT (macOS) |
| C2 discovery | DGA, .com/.net/.lol | DGA, .com/.net, two-day windows | Fixed domains |
| Spreading | None reported | Operator-triggered SMB worm | None reported |
| Goal | Backdoor | Backdoor, possible access broker | Espionage |

The jump from the Unit 42 sample to SUOMIRAT is mostly about staying power and reach: the worm, the persistence framework and the Node.js monitor are new. The ClickFix front end barely changed. For a broader view of how ClickFix itself has evolved, see our [ClickFix attacks in 2026 guide](/experimental/clickfix-attacks-2026-new-variants-detection/), and for a state-backed use of the same trick, our write-up of the [RandApp campaign with fake Atlantic Council invites](/experimental/randapp-iranian-espionage-fake-atlantic-council/).

## How to detect SUOMIRAT

Elastic ships endpoint rules including Potential ClickFix Command via Windows Run Dialog, Download Activity via a Headless Browser, Unbacked Shellcode from Unsigned Module and a YARA signature named Windows.Trojan.SuomiRAT. If you use other tooling, these are the behaviours to hunt for.

### Host artefacts

- vclreg.exe, vclx370.dat, vclx370.bpl or vclimg370.bpl, plus a one-line file named t, in %APPDATA%\Microsoft\Windows\Themes.
- A debug log named v.txt next to them, and possibly success.txt. Elastic expects the debug log to disappear from later builds.
- A Run key value named ThemeCache, or ThemeCache.cmd in a Startup folder.
- Scripts on file shares containing the comment markers vclimg370 and vclimg370-end.
- A headless browser using the profile folder %LOCALAPPDATA%\Microsoft\Windows\Explorer\b0, and a file named thumbcache_idx.db in that folder.

### Process and network behaviour

- explorer.exe launching cmd.exe that runs curl.exe or bitsadmin right after a Run dialog entry.
- vclreg.exe started with -q and a .dat or .bpl argument, or making outbound network connections.
- HTTPS requests to paths under /agent/v2/ and downloads from paths under /ue/c/, /ue/x/ and /ue/b/.
- DNS lookups of cloud-themed word pairs with four digits, for example syncjob4080[.]com or cdnbox7258[.]com. Check against Elastic's published 365-day DGA list.
- A workstation suddenly probing many hosts on TCP 445 and writing to other users' Themes folders over C$.

### MITRE ATT&CK techniques Elastic lists

Elastic maps REF1732 to techniques including User Execution: Malicious Copy and Paste, Dynamic Resolution: Domain Generation Algorithms, Reflective Code Loading, Subvert Trust Controls: Mark-of-the-Web Bypass, System Binary Proxy Execution, Network Share Discovery, Domain Trust Discovery, Remote Services: SMB/Windows Admin Shares, Lateral Tool Transfer and Exfiltration Over C2 Channel. Unit 42 mapped the August variant's loading to T1574.002, DLL Side-Loading. The full hash and domain list is in Elastic's report; we link to it rather than copy it.

## How to protect against SUOMIRAT

1. **Hunt now.** Search endpoints for the Themes folder files and the vclimg370 markers, and check DNS logs against Elastic's DGA list. A hit on a file share means more than one machine is at risk.
2. **Block the DGA domains.** Load the predicted domains into DNS filtering or a response policy zone. Because delivery and C2 share the scheme, this cuts both.
3. **Close the ClickFix door.** Where users do not need it, disable the Run dialog through Group Policy, and alert on explorer.exe spawning cmd, powershell, curl or bitsadmin.
4. **Control what loads from user folders.** Use application control to block executables and DLLs from %APPDATA% and %LOCALAPPDATA%. A signed host still needs to run from a user-writable folder here.
5. **Lock down shared scripts.** Make logon and deployment scripts on shares, NETLOGON and SYSVOL read-only for ordinary users and monitor them for changes. The worm can only inject into scripts it can write.
6. **Limit SMB reach.** Block workstation-to-workstation SMB with host firewalls so one infected PC cannot reach peers' C$ shares.
7. **Patch and watch WordPress.** If you run WordPress, look for a plugin named wmedia-optimizer, unexpected must-use plugins and an /asset-cache/fjs path, and review third-party widget scripts.
8. **Train for one rule.** No real CAPTCHA, update or support page asks you to paste a command into Windows.

## What we still do not know about SUOMIRAT

- **Who runs it.** Elastic attributes the activity to no named group. The infrastructure overlap points to one operator for delivery and backdoor; the Interlock link is about what the malware watches, not who built it.
- **Whether the worm has been used.** Elastic has not seen it fire. Its presence shows intent, not confirmed spread.
- **The real victim count.** 170 IPs come from three domains held for limited windows. The true number is likely higher.
- **What the Node.js monitor is for.** Watching another crew's implants could mean competition, collaboration or a shared operator. The sources do not say which.
- **What follows SUOMIRAT.** A public sandbox run shows it launching MintsLoader, a loader for further malware, but Elastic did not recover the task that triggered it.

## The bottom line

SUOMIRAT shows how fast a ClickFix payload can grow up: in four months an unnamed Rust DLL gained a worm, a persistence toolkit and a module that spies on Interlock-linked malware. Its weak point is the shared domain-generation scheme, which let Elastic see victims and briefly cut off new infections. Block those domains, lock down the Run dialog and shared scripts, and this chain loses most of its reach.

## Sources

- [Elastic Security Labs: SUOMIRAT: Meet the Rust backdoor distributed via KongTuke with worm capabilities](https://www.elastic.co/security-labs/threat-command/suomirat-rust-backdoor-clickfix-kongtuke)
- [The Hacker News: New Rust-Based SUOMIRAT Backdoor With Worming Capabilities Deployed via ClickFix Attacks (18 December 2026)](https://thehackernews.com/2026/12/new-rust-based-suomirat-backdoor-with.html)
- [Palo Alto Networks Unit 42: ClickFix campaign abuses Mozilla Firefox binary for DLL sideloading (12 August 2026)](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-08-12-ClickFix-Campaign-Abuses-Mozilla-Firefox-Binary.txt)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
