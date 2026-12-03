---
title: "Lunex Stealer: Fake Google Translate Gives Hackers a Shell"
short_title: "Lunex Stealer"
description: "Lunex Stealer now arrives as a 22.3 MB JScript file and plants a fake Google Translate extension with a PowerShell backdoor in European hotels. Detection tips."
date: 2026-12-04
order: 264
image: /assets/images/experimental/lunex-stealer-fake-google-translate-extension.png
image_alt: "Lunex Stealer fake Google Translate extension infection chain aimed at European hospitality firms"
tags: [Lunex Stealer, infostealer, malicious browser extensions, EtherHiding, hospitality, ThreatDown, threat intelligence]
tldr:
  - "ThreatDown reported on 3 December 2026 that Lunex Stealer, a malware-as-a-service infostealer also called LunexStealer and Psychedelic Stealer, has a new delivery chain aimed mainly at European hospitality firms."
  - "The chain starts with a 22.3 MB obfuscated JScript file, hosted on Dropbox, that has about 50 lines of real logic. It runs a hidden PowerShell stager, a small loader and an injector that hollows out InstallUtil.exe before the stealer runs."
  - "The stealer installs a fake Google Translate extension (version 2.0.15) that strips Content Security Policy headers on every page and talks to a PowerShell native messaging host, com.lunex.explorer, which can read and write files and run commands."
  - "The C2 address is read from an Ethereum smart contract, so blocking one domain is not enough. Hunt for the native host registry keys, unapproved extensions and script hosts that start hidden PowerShell."
faq:
  - q: "What is Lunex Stealer?"
    a: "Lunex Stealer, also tracked as LunexStealer and Psychedelic Stealer, is a Windows infostealer sold as malware-as-a-service. It steals browser passwords, cookies, cards, crypto wallets and Telegram data, and installs a malicious browser extension that gives operators remote access."
  - q: "What is the fake Google Translate extension used by Lunex Stealer?"
    a: "It is a Manifest V3 Chrome and Edge extension named Google Translate, version 2.0.15, that Lunex installs silently. ThreatDown says it removes Content Security Policy headers on every page, captures typed credentials, cookies and screenshots, and passes commands to a PowerShell native messaging host."
  - q: "Who is Lunex Stealer targeting?"
    a: "ThreatDown observed the new chain primarily against the European hospitality sector. It does not give countries or victim counts. Earlier 2026 campaigns reported by CERT-UA, Arctic Wolf and Ontinue hit visitors of compromised Ukrainian websites."
  - q: "How does Lunex Stealer get onto a computer?"
    a: "In the new chain, a 22.3 MB obfuscated JScript file hosted on Dropbox starts the infection. ThreatDown considers spear phishing a plausible delivery vector, but the exact initial access method is not confirmed. Earlier campaigns used fake Cloudflare checks that tricked users into installing an MSI."
  - q: "What is com.lunex.explorer?"
    a: "com.lunex.explorer is the name of the native messaging host Lunex registers for Chrome and Edge. It points to a batch file that launches PowerShell and supports eight actions, including reading and writing files, running commands and downloading URLs."
  - q: "How do I remove Lunex Stealer?"
    a: "Isolate the machine, then remove the fake Google Translate extension, the com.lunex.explorer keys under HKCU Software Google Chrome and Microsoft Edge NativeMessagingHosts, and files under the user's LocalAppData. Because browser data was stolen, reset passwords, revoke sessions and move any crypto funds from a clean device."
  - q: "Is Lunex Stealer the same as Psychedelic Stealer?"
    a: "Yes. According to Ontinue, as reported by The Hacker News, Psychedelic is the file name the malware uses on victim machines, while Lunex is the platform behind it that is sold to several criminal groups."
  - q: "Why does Lunex Stealer use the Ethereum blockchain?"
    a: "The malware reads its C2 server address from an Ethereum smart contract through public RPC services, a technique known as EtherHiding. Operators can change the server by updating the contract, without rebuilding the malware, so blocking one domain does not stop it."
---

A hotel employee opens what looks like an ordinary file, and minutes later their browser has a new Google Translate extension they never installed. That extension strips the browser's script protections from every page and hands the attackers a PowerShell backdoor that can run commands and copy files.

Lunex Stealer is a Windows infostealer sold as malware-as-a-service. Security researchers also call it LunexStealer and Psychedelic Stealer. On 3 December 2026, ThreatDown researcher Marco Tagliaferri reported a new Lunex Stealer delivery chain aimed mainly at European hospitality firms. It starts with a 22.3 MB JScript file and ends with a fake Google Translate browser extension plus a native messaging host called com.lunex.explorer. The Hacker News covered the report the same day.

Lunex itself is not new. Researchers have tracked it since at least June 2026. What was first made public on 3 December is this delivery route, which drops the MSI installers that earlier defences were built around. This article covers how the new chain works, how it compares with earlier Lunex campaigns, and how to detect and remove it.

* TOC
{:toc}

## What is Lunex Stealer?

Lunex Stealer is a credential and crypto-wallet stealer with a built-in remote access channel. It is rented to criminals rather than run by one group. An infostealer is malware that collects saved passwords, session cookies and other secrets from a computer and sends them to the attacker.

According to Ontinue research summarised by The Hacker News in September 2026, "Psychedelic" is the file name the malware uses on victim machines. "Lunex" is the platform behind it, which is sold to several criminal groups. Ontinue said its analysis of the operator panels points to a Russian-speaking developer or team. ThreatDown makes no attribution of its own.

### What does it steal?

ThreatDown lists what the final payload takes:

| Data | Details from ThreatDown |
|---|---|
| Saved passwords | 7 Chromium browsers: Chrome, Edge, Brave, Opera, Opera GX, Vivaldi, Yandex |
| Session data | Cookies, autofill entries and stored payment cards |
| Crypto wallets | 15 wallet extension IDs covering 13 wallets, plus Exodus, Atomic, Electrum, Bitcoin Core and Litecoin Core desktop wallets |
| Messaging | Telegram tdata folder |
| File transfer | FileZilla and WinSCP configuration |
| System profile | User name, domain, computer name, country and a hardware ID |

The browser extension then adds typed credentials, history, bookmarks and screenshots. Stolen session cookies matter most for businesses: they can let an attacker skip the password and the multi-factor prompt entirely.

## Lunex Stealer before December: background and earlier campaigns

The new chain is the latest step in a year of public reporting. Each round showed a larger operation.

<figure>
  <img src="/assets/images/experimental/lunex-stealer-fake-google-translate-extension-timeline.svg" alt="Timeline of public Lunex Stealer reporting from June to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Lunex grew from six known C2 panels in June to a multi-channel operation by December. Data: The Hacker News, ThreatDown, CERT-UA, Ontinue.</figcaption>
</figure>

### June to September 2026: panels, Ukrainian sites and an AMD driver

The earliest reference The Hacker News found was a June 2026 post by BlueTeamCoolTeam that identified six active Lunex C2 panels in the US, Finland, Germany, the Netherlands and Ukraine. By late September, Ontinue counted 28 unique panels across 13 countries.

In September, Arctic Wolf documented compromised Ukrainian websites serving a ClickFix lure, and Ontinue published a technical analysis. ClickFix is a social engineering trick in which a fake verification page tells the visitor to paste and run a command themselves. In that chain, a bogus MSI installer ran a loader that abused PDFWKRNL.sys, a vulnerable AMD driver (CVE-2023-20598), to blind security tools while leaving them running. This is called bring your own vulnerable driver (BYOVD): attackers load a legitimately signed but flawed driver to get kernel access. Our article on the [GodDamn EDR killer and its 61 vulnerable drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) explains why the technique keeps working.

### October 2026: CERT-UA and 100+ hacked websites

On 7 October, The Hacker News reported a CERT-UA advisory on more than 100 compromised websites injecting a fake Cloudflare check that delivered LunexStealer. CERT-UA tracks the activity as UAC-0277. That campaign already read its configuration from a smart contract and installed a malicious extension, which CERT-UA named LUNARAXE, disguised as "Microsoft Office Word Editor". CERT-UA called the PowerShell native host NAIVEMESS.

## How the new Lunex Stealer chain works

The December chain has five stages and never touches an MSI file. ThreatDown says this matters because controls built around msiexec will not see it.

<figure>
  <img src="/assets/images/experimental/lunex-stealer-fake-google-translate-extension-infection-chain.svg" alt="Six-step Lunex Stealer infection chain from a JScript dropper to a fake browser extension" width="1200" height="675" loading="lazy">
  <figcaption>Most stages run only in memory or delete themselves within seconds, so the extension is the most durable trace. Data: ThreatDown.</figcaption>
</figure>

### Stage 0: a 22.3 MB JScript file that is mostly noise

The dropper is a JScript file of 276,368 lines. ThreatDown counted 269,506 comment lines of junk and about 50 lines of real logic. The size alone defeats some scanners and sandboxes that skip large files. The script decodes and decrypts an embedded PowerShell stager with the ChaCha20 cipher, then starts PowerShell hidden through WMI and passes the code over a named pipe, so the stager is never written to disk.

The script also contains code to copy itself to the AppData folder and register a scheduled task named user1Utils. ThreatDown found this code is dead in the analysed build, so this sample does not persist that way.

### Stage 1 and 2: PowerShell stager and a tiny loader

The 318 KB PowerShell stager unpacks a 9.7 KB loader named printspoolngv.exe and an encrypted container, printspoolngv.db, into the user's LocalAppData folder. It runs the loader hidden, waits, then tries ten times to delete both files. The name imitates the Windows print spooler, a common trick to blend into process lists.

The loader opens the container, decrypts a small DLL with RC4, loads it from a temporary file and calls its only export, RefreshProfile, with the second, still-encrypted chunk.

### Stage 3: hollowing out InstallUtil.exe

The injector DLL decrypts the final stealer with a custom cipher and injects it into a suspended copy of InstallUtil.exe, a legitimate .NET Framework utility. ThreatDown calls this process-hollowing-style injection: the real program starts paused, its memory is replaced with the malware, and it resumes running attacker code under a trusted name. The DLL uses direct system calls to avoid hooks that endpoint tools place on Windows APIs.

### Stage 4: the stealer and its anti-analysis checks

The final payload is a 362 KB program with an embedded JSON configuration and a ZIP file holding the browser extension. It checks for debuggers, computes a hardware ID, collects the data in the table above, closes the browsers and installs the extension. It writes a debug log to a lunex folder in LocalAppData, which is how ThreatDown tied the sample to the Lunex family.

## The fake Google Translate extension and com.lunex.explorer

The extension is the part that turns a one-time theft into ongoing access. It is a Manifest V3 extension named "Google Translate", version 2.0.15, installed into a folder under LocalAppData and registered by editing the browser profile's Secure Preferences file, so the user never sees an install prompt.

### What permissions does it request?

ThreatDown lists cookies, history, tabs, webNavigation, management, bookmarks, scripting, proxy, declarativeNetRequest and nativeMessaging, plus access to every URL. A real translation extension has no reason to manage other extensions or change proxy settings.

A content script named csp-strip runs on every page and frame, and a network rule removes four Content Security Policy headers from responses. Content Security Policy (CSP) is a header that tells the browser which scripts a page may run. Removing it lets injected code run freely on banking, email and admin sites.

### What can the native host do?

A native messaging host is a local program that a browser extension is allowed to talk to. Lunex registers com.lunex.explorer, described as "Lunex Explorer Native Host", for both Chrome and Edge under the current user's registry hive. It points to host.bat, which starts PowerShell with an embedded script.

ThreatDown documents eight actions: drives, list, read, write, finalize_write, run, exec and download_url. Together they allow browsing the disk, moving files of up to about 500 MB in chunks, running cmd or PowerShell commands and fetching new files. ThreatDown calls the pair a full remote access channel, not just a stealer.

<figure>
  <img src="/assets/images/experimental/lunex-stealer-fake-google-translate-extension-key-numbers.svg" alt="Key figures from the Lunex Stealer dropper and native messaging host analysis" width="1200" height="675" loading="lazy">
  <figcaption>A huge, mostly empty dropper hides a small amount of real code, while the extension adds eight remote actions. Data: ThreatDown.</figcaption>
</figure>

Earlier reporting by Ontinue said the native host survives reboots and deletion of the stealer binary. ThreatDown repeats this but notes it did not test it independently. The extension also carries its own copy of the C2 resolver, so it can keep receiving instructions if the main executable is removed.

## How Lunex Stealer hides its C2 on Ethereum

Lunex does not hard-code its server. The configuration holds an Ethereum contract address, three public RPC endpoints and an API key. The malware sends a read-only eth_call to the contract, which returns the API base URL. This technique is called EtherHiding: a smart contract is a small program stored on a blockchain, and reading it costs nothing and leaves no transaction.

<figure>
  <img src="/assets/images/experimental/lunex-stealer-fake-google-translate-extension-ethereum-c2.svg" alt="Four-step flow showing Lunex Stealer reading its C2 address from an Ethereum contract" width="1200" height="675" loading="lazy">
  <figcaption>Updating one contract moves every infected machine to a new server, so domain blocking alone falls behind. Data: ThreatDown.</figcaption>
</figure>

In ThreatDown's test run, the contract returned the domain rlxms[.]com and data was uploaded to 194.165.16[.]55. After check-in at /api/v1/checkin, the agent polls a task queue, which lets operators push new commands at any time. Stolen data goes to collection endpoints such as /api/v1/ext/passwords, /cookies, /wallets and /telegram. ThreatDown notes that the public RPC services the malware uses are not good blocking targets on their own, because legitimate software uses them too.

The same idea appears in other 2026 campaigns. We covered an [Ethereum-based C2 lookup in fake game cheats on Hugging Face](/experimental/hugging-face-fake-game-cheats-malware/) and a [Solana memo variant behind Overlord RAT](/experimental/overlord-rat-solana-blockchain-c2-uat-12643/).

## Who is affected and how to check exposure

ThreatDown observed the chain primarily against the European hospitality sector. It explains the choice by the customer data hotels and travel firms hold, which can fuel targeted fraud or be sold. It gives no country list, victim count or named victims.

Because Lunex is a rented service, any customer can point it at any sector. Organisations outside hospitality should still check for it, especially those using Chrome or Edge on Windows without an extension allowlist.

### Quick exposure checks

- Look in HKCU\Software\Google\Chrome\NativeMessagingHosts and HKCU\Software\Microsoft\Edge\NativeMessagingHosts for com.lunex.explorer or any host you do not recognise.
- List installed extensions across your fleet and look for "Google Translate" version 2.0.15, or any Google Translate copy not installed from the Chrome Web Store. ThreatDown observed the extension ID cljmheeefjdjblpmbpldfmkhggeacghd in its sandbox but did not check whether it is the same across infections.
- Search LocalAppData for a lunex folder with logs.txt, printspoolngv.exe or printspoolngv.db, and a Packages\Extensions folder.

## How to detect Lunex Stealer

ThreatDown argues that the extension, the native host name, the API paths and the on-chain resolver are steadier detection anchors than any single dropper, since the delivery layer keeps changing.

### Endpoint behaviours to alert on

- wscript.exe or cscript.exe running a very large .js file, then WMI starting powershell.exe with -WindowStyle Hidden and -ExecutionPolicy Bypass.
- Executables that appear in LocalAppData, run for seconds and are deleted.
- InstallUtil.exe started from the .NET Framework64 folder with no installer context, especially making network connections.
- Browsers killed by a non-browser process, followed by changes to Secure Preferences.
- A browser process spawning cmd.exe, which then runs host.bat and PowerShell.

### Network signals

- HTTP requests to paths beginning /api/v1/agent/ or /api/v1/ext/ with a static X-API-Key header.
- Workstations calling Ethereum RPC services such as eth.drpc.org, ethereum-rpc.publicnode.com or 1rpc.io when no crypto software is approved.
- Downloads of large .js files from dl.dropboxusercontent.com.

ThreatDown publishes 8 file hashes, host artefacts, the contract address and network indicators on its [report page](https://www.threatdown.com/blog/lunex-stealer/). Use that list rather than a copy.

### MITRE ATT&CK mapping

ThreatDown's report does not list ATT&CK techniques. Based on the behaviour it describes, our own mapping is: JavaScript (T1059.007), PowerShell (T1059.001), Windows Management Instrumentation (T1047), Process Hollowing (T1055.012), Software Extensions (T1176), Credentials from Web Browsers (T1555.003), Steal Web Session Cookie (T1539) and Dead Drop Resolver (T1102.001). Treat this as a starting point for your rules, not as vendor-confirmed.

## How to mitigate Lunex Stealer

1. **Enforce a browser extension allowlist.** Use Chrome and Edge enterprise policy to block all extensions except approved IDs. CERT-UA also recommended allowing only approved extensions after its October findings.
2. **Restrict native messaging hosts.** Chrome and Edge policies can limit which native hosts extensions may use, and whether user-level hosts are allowed. Few business users need user-installed native hosts.
3. **Stop script files from running on double-click.** Change the default handler for .js, .jse and .vbs files to Notepad, or block wscript and cscript for standard users through application control.
4. **Do not rely on MSI controls alone.** Keep monitoring msiexec, but the new chain shows Lunex can skip it entirely.
5. **Treat any hit as a credential incident.** Isolate the device, remove the extension, native host keys and files, then reset passwords, revoke active sessions and tokens, and move crypto funds from a clean device.
6. **Train front-desk and booking staff.** Hospitality teams open attachments and links from guests all day. Show them what a fake invoice or booking file looks like and how to report it.

## Lunex Stealer compared with earlier campaigns

| | Lunex, Sept to Oct 2026 | Lunex, December 2026 |
|---|---|---|
| First reported by | Arctic Wolf, Ontinue, CERT-UA | ThreatDown |
| Main targets | Visitors of compromised Ukrainian websites | European hospitality firms |
| Entry point | Fake Cloudflare check (ClickFix) | 22.3 MB JScript file on Dropbox |
| Installer | MSI package | None, script-only chain |
| Defence evasion | AMD PDFWKRNL.sys driver to blind EDR | Process hollowing and direct system calls |
| Fake extension | LUNARAXE as "Microsoft Office Word Editor" | "Google Translate" 2.0.15 |
| Native host | NAIVEMESS (CERT-UA name) | com.lunex.explorer, 8 actions |
| C2 lookup | Smart contract on Polygon or Ethereum | Ethereum contract via 3 public RPCs |

The pattern resembles [XiSe RAT, which installed a rogue ManageEngine agent](/experimental/xise-rat-unit-42-manageengine/): the first payload is only the start, and the access that stays behind lives in a component defenders rarely inspect. Lunex does the same with a browser extension.

## What we do not know yet

- **How victims receive the JScript file.** ThreatDown assesses spear phishing as plausible but has not confirmed it, and The Hacker News says the initial access vector is unknown.
- **Scale.** No victim count, country list or named organisation has been published.
- **Who is running this campaign.** Lunex is sold to multiple customers. Ontinue pointed to a Russian-speaking developer; nobody has tied the hospitality campaign to a specific group, and CERT-UA's UAC-0277 label covers the Ukrainian activity only.
- **Persistence.** The scheduled task code is dead in this build, and ThreatDown did not independently test whether the native host survives removal of the stealer.
- **Whether the AMD driver trick returned.** ThreatDown does not report BYOVD in the December chain.

## The bottom line

Lunex Stealer has dropped the MSI installer and now arrives as a huge, mostly empty JScript file, which is enough to slip past defences tuned to its old route. The real risk is what it leaves behind: a fake Google Translate extension and a PowerShell native host that keep remote access open after the stealer is gone. Lock down extensions and native messaging hosts, and treat every infection as stolen sessions, not just stolen passwords.

## Sources

- [ThreatDown: Lunex Stealer adds a new delivery route: a multi-stage JavaScript and PowerShell chain (3 December 2026)](https://www.threatdown.com/blog/lunex-stealer/)
- [The Hacker News: Lunex Stealer Targets European Hospitality Firms With Fake Google Translate Extension (3 December 2026)](https://thehackernews.com/2026/12/lunex-stealer-targets-european.html)
- [The Hacker News: Lunex Stealer Abuses AMD Driver to Disable Security Monitoring and Steal Browser Credentials (26 September 2026)](https://thehackernews.com/2026/09/lunex-stealer-abuses-amd-driver-to.html)
- [The Hacker News: 100+ Compromised Websites Use Fake Cloudflare Checks to Deliver LunexStealer (7 October 2026)](https://thehackernews.com/2026/10/100-compromised-websites-use-fake.html)
- [The Hacker News: ThreatsDay roundup (3 December 2026)](https://thehackernews.com/2026/12/threatsday-ai-attacks-hit-100-firms-gpu.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
