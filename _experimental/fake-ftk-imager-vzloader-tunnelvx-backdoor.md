---
title: "Fake FTK Imager: One Swapped DLL, a Streaming Backdoor"
short_title: "Fake FTK Imager"
description: "A fake FTK Imager from ftkcore.com hides the VZLoader (TunnelVX) backdoor in one swapped DLL. It streams custom bytecode and hunts Kerberos and Entra tokens."
date: 2026-12-21
order: 519
image: /assets/images/experimental/fake-ftk-imager-vzloader-tunnelvx-backdoor.png
image_alt: "Fake FTK Imager download from ftkcore.com hiding the VZLoader TunnelVX backdoor in a swapped DLL"
tags: [VZLoader, TunnelVX, FTK Imager, backdoor, DLL sideloading, threat intelligence, DFIR]
tldr:
  - "A lookalike site, ftkcore.com, serves a working copy of Exterro's FTK Imager in which one file, libbfio.dll, is replaced with a backdoor. Exterro's own signed download is not affected."
  - "Marcus Hutchins (MalwareTech) first documented the malware on 14 December 2026 as TunnelVX; Expel, for whom he contracted, published it as VZLoader on 15 December. Both names describe the same family."
  - "The backdoor finds its command server through a DNS-over-HTTPS TXT lookup, then runs modules written in a custom bytecode inside its own small virtual machine, which keeps them out of reach of memory scanners."
  - "Hunt for C:\\ProgramData\\AccessData\\FTK Imager\\ADEncryptService and odd scheduled tasks running adencrypt_gui.exe. Any match means rebuilding the host and rotating the user's passwords, sessions and tokens."
faq:
  - q: "Is FTK Imager malware?"
    a: "No. Exterro's FTK Imager is a legitimate forensic imaging tool and its official, digitally signed installer is not affected. The malware is in a copy served by the lookalike site ftkcore.com, where one library file was replaced."
  - q: "What is VZLoader?"
    a: "VZLoader is a Windows backdoor hidden in a trojanised libbfio.dll inside a fake FTK Imager download. It installs a hidden copy of itself, finds its command server through a DNS-over-HTTPS lookup and runs modules written in a custom bytecode. Expel published the name on 15 December 2026."
  - q: "What is the difference between VZLoader and TunnelVX?"
    a: "They are the same malware family under two names. Marcus Hutchins describes TunnelVX as a later version of VZLoader and renamed it after finding that the operators stream bytecode to it in real time. Expel's report uses the name VZLoader."
  - q: "Is VZLoader related to ZLoader?"
    a: "Expel says it found no evidence of any link. ZLoader is a long-running banking trojan derived from Zeus code, while VZLoader is a separate backdoor that runs custom bytecode modules."
  - q: "How do I know if my FTK Imager download was fake?"
    a: "The real download contains a digitally signed, self-extracting installer. The fake one is a ZIP holding an ISO with a pre-extracted portable copy of FTK Imager. A folder named ADEncryptService under C:\\ProgramData\\AccessData\\FTK Imager is a strong sign of infection."
  - q: "What does the fake FTK Imager backdoor steal?"
    a: "Expel cataloged modules that harvest NTLM challenge data, export Kerberos ticket-granting tickets and use the ROADtoken technique, plus an unfinished module matching the askWAM tool for Entra ID tokens. Hutchins also observed network tunnelling modules."
  - q: "Where is the safe place to download FTK Imager?"
    a: "Only from Exterro's own website. Both Expel and Hutchins advise checking the installer's digital signature before running it, because the fake copy is unsigned and arrives as a portable folder."
  - q: "Who is behind VZLoader?"
    a: "Nobody knows. Expel says the behaviour fits both sophisticated ransomware operators and state-backed groups, and it does not attribute the activity. A leaked shortcut path shows the internal project name PipeC2 and a developer username."
---

Incident responders download FTK Imager when something has already gone wrong. Someone noticed, and since at least September 2026 a lookalike site has been handing them a perfectly working copy with a backdoor built in.

In short: a fake FTK Imager hosted on ftkcore.com carries a Windows backdoor that Expel calls VZLoader and researcher Marcus Hutchins (MalwareTech) calls TunnelVX. Only one file, libbfio.dll, differs from Exterro's real software. The backdoor runs attacker modules written in a custom bytecode and goes after Kerberos tickets, NTLM data and Entra ID tokens. Hutchins first reported it on 14 December 2026, and Expel followed on 15 December.

* TOC
{:toc}

## What is the fake FTK Imager backdoor?

The fake FTK Imager backdoor is a trojanised build of Exterro's forensic imaging tool, offered as a free "official" FTK Imager 8.3.0 download on ftkcore.com. Every file matches the genuine program except libbfio.dll, an open source library that FTK Imager depends on.

The attacker embedded their code in the real libbfio source and left its functions intact, so FTK Imager works as normal. Hutchins calls this DLL substitution, a variant of sideloading. DLL sideloading means getting a legitimate program to load a malicious library in place of the one it expects.

FTK Imager is a free tool used in digital forensics and incident response (DFIR) to take forensic copies of drives and memory. Exterro, which makes it, is not compromised: the official installer is digitally signed and clean, according to both reports.

### VZLoader and TunnelVX are the same family

The two names cause confusion, so here is the short version. Hutchins did the reverse engineering while contracting for Expel. His own blog post, published on 14 December 2026, uses the name TunnelVX and describes it as a later version of VZLoader. Expel's post on 15 December uses VZLoader for the backdoor it analysed.

Hutchins says he renamed it once he realised the operators stream bytecode to it in real time.

## How was it discovered, and when?

Hutchins found that ftkcore.com's download link alternated between the real installer and the backdoored build, with no pattern he could identify.

The table below lists the dates the two reports give.

| Date | Event | Source |
|---|---|---|
| 18 May 2026 | ftkcore.com registered, per WHOIS | MalwareTech |
| 15 Sep 2026 | Earliest known sample timestamp | MalwareTech |
| 28 Sep 2026 | Oldest DLL variant found by a VirusTotal retrohunt | Expel |
| 14 Dec 2026 | TunnelVX write-up published | MalwareTech |
| 15 Dec 2026 | VZLoader report published | Expel |

<figure>
  <img src="/assets/images/experimental/fake-ftk-imager-vzloader-tunnelvx-backdoor-timeline.svg" alt="Timeline from the May 2026 lure domain registration to the December 2026 VZLoader reports." width="1200" height="675" loading="lazy">
  <figcaption>The lure domain existed for seven months before the backdoor was publicly documented. Data: MalwareTech, Expel.</figcaption>
</figure>

The two reports give slightly different earliest dates: 15 September for the oldest sample timestamp and 28 September for the oldest DLL found by Expel's retrohunt. They measure different things, so both can be true.

## How do victims end up on ftkcore.com?

Nobody knows for sure, and the two researchers lean in different directions.

Expel says no other websites link to the domain and that it ranks very low in search. Its best guess is malvertising, meaning paid search ads that place a lookalike site above the real one. Expel labels that a guess, and notes that ad campaigns often screen visitors, which could explain the site flipping between clean and backdoored files.

Hutchins, writing a day earlier, says he found no evidence of either malvertising or SEO poisoning. Google's Ads Transparency Center showed no ads ever bought for ftkcore.com, and Microsoft's ad library (EU and EEA only) showed none either. He did find the site ranked third on Bing for "download FTK Imager", and that Bing's AI search cited it as an alternative verified download mirror.

If traffic comes from organic search or AI answers rather than ads, ad blocking alone will not protect your responders.

## How does the fake FTK Imager infect a machine?

The download is a ZIP that contains an ISO disk image. Exterro's real ISO holds a signed, self-extracting installer. The fake one holds a pre-extracted, portable FTK Imager folder.

<figure>
  <img src="/assets/images/experimental/fake-ftk-imager-vzloader-tunnelvx-backdoor-attack-chain.svg" alt="Eight-stage attack chain of the fake FTK Imager, from lookalike site to credential theft." width="1200" height="675" loading="lazy">
  <figcaption>Each step is designed to look like normal software or normal encrypted web traffic. Data: Expel, MalwareTech (Marcus Hutchins).</figcaption>
</figure>

### Step 1: a context check

Both FTK Imager.exe and adencrypt_gui.exe load libbfio.dll through another library, so the backdoor runs whenever either starts. It first checks how it was launched. Only when FTK Imager.exe was started by explorer.exe, as a user double-clicking it would do, does it begin installing. Hutchins reads this as a way to stay quiet in sandboxes and debuggers, where the parent process is different.

### Step 2: a hidden copy and a logon task

The install routine creates C:\ProgramData\AccessData\FTK Imager\ADEncryptService and copies adencrypt_gui.exe plus its 13 dependencies, the backdoored DLL included, into it. Deleting the original FTK Imager folder does not remove the copy.

It then creates a scheduled task that runs adencrypt_gui.exe at every logon with the highest privileges the user has. Because FTK Imager itself needs administrator rights through User Account Control, Hutchins expects this to give the backdoor elevated rights each time.

### Step 3: start now, without a window

After 30 seconds the backdoor runs the task itself, so it does not wait for the next logon. Started with a special argument, it freezes the main thread of adencrypt_gui.exe, so no second FTK Imager window ever appears.

The details vary by build. Expel saw task names ADForensic, ADServiceUpdateChecker and ADForensicsValidator with the arguments --check, --update or --validate. The sample Hutchins describes created a task named ADEncryptService with --update.

## How does VZLoader find its command server?

VZLoader never contains its real command-and-control (C2) address. A C2 server is the machine attackers use to send instructions to infected hosts.

Instead, each sample carries a hard-coded bootstrap domain that never carries C2 traffic. The backdoor asks Cloudflare's DNS-over-HTTPS (DoH) resolver for that domain's TXT record. DoH sends DNS lookups inside ordinary encrypted HTTPS, so DNS logs and DNS filters never see them. The TXT record holds the real C2 domain, and the backdoor opens a WebSocket connection to it.

Expel says this hides the lookup unless you inspect TLS, and lets the operators move the C2 by editing one TXT record, so blocking a domain is a short-term fix. Hutchins adds that the C2 servers sit behind Cloudflare too, so an infected host only ever talks to Cloudflare IP space.

Both researchers count four bootstrap and C2 pairs. All the domains have health-themed names, which Expel notes are easy to skim past in proxy logs.

## Why is the custom bytecode VM unusual?

Most modular malware downloads extra code and runs it as native machine code in memory. TunnelVX does something different: its modules are data files, starting with the header CRIP, written in a bytecode the authors invented. A small virtual machine inside the DLL reads and executes them.

Bytecode is an instruction format designed for a software interpreter rather than a real CPU; Java bytecode running on the Java Virtual Machine is the familiar example, and Hutchins uses the same comparison.

### What the VM gives the attacker

Hutchins found the VM has 26 instructions, 256 registers per subroutine, and can load DLLs and call any Windows API function by name. That is enough to do almost anything, while the DLL itself only needs code for C2, the VM and persistence. He lists three benefits for the attacker:

- No executable memory needs to be allocated, because the VM only interprets data.
- The modules have very low entropy, so they look like neither code nor encrypted data to memory scanners. Expel thinks this is accidental: every operand takes at least a full byte, leaving long runs of zeros.
- Analysts must first reverse engineer a brand new instruction set. Hutchins built a disassembler and a decompiler to do so.

### Real-time call tracing

Every time a module calls a Windows API, the VM reports the function name, its DLL, the return value and the error code to the C2, live. Hutchins first took this for leftover debugging code, then concluded the operators need it because they generate modules on the fly.

<figure>
  <img src="/assets/images/experimental/fake-ftk-imager-vzloader-tunnelvx-backdoor-key-numbers.svg" alt="Four headline numbers for VZLoader: modules, VM opcodes, honeypot hit rate and domain pairs." width="1200" height="675" loading="lazy">
  <figcaption>The operators were selective: only one of seven honeypots ever received follow-on modules. Data: Expel, MalwareTech.</figcaption>
</figure>

## What does the backdoor do after it connects?

To find out, Hutchins built an emulator that pretended to be an infected machine, spoke the C2 protocol and collected modules without running them.

### Profiling and victim screening

Two modules arrive at once. The first builds a victim ID from the command line, computer name and username. The second profiles the machine in unusual depth: domain or workgroup membership, whether it is joined to Microsoft Entra ID or registered through Workplace Join, whether Windows Hello for Business is enabled, whether the session is remote, and the full proxy configuration.

Then nothing happened. Hutchins says generic fake corporate networks got no response. Only after more convincing network ranges and Active Directory domain names, and several days of waiting, did one of seven honeypots receive more modules. He reads that as the operators hand-picking targets.

### Credential theft modules

Expel cataloged at least 18 modules, counting a dozen near-identical command modules once. The clearest credential-theft ones are:

| Module | What it is for | Why it matters |
|---|---|---|
| NTLM challenge harvester | Collects data that can be cracked offline | Can reveal user passwords |
| Kerberos TGT exporter | Exports ticket-granting tickets | Enables pass-the-ticket attacks |
| ROADtoken technique | Requests Entra ID tokens | Reaches cloud apps as the user |
| askWAM match (incomplete) | Silent Entra ID access tokens | Borrows a red team tool released in September 2026 |
| cmdkey /list and similar | Runs one command each | Lists saved credential metadata |

A Kerberos ticket-granting ticket (TGT) is the credential Windows domains use to request access to services; stealing one lets an attacker act as the user without the password. askWAM is a toolkit by researcher Dirk-jan Mollema that requests Entra ID tokens for the logged-in user without a prompt. Expel notes the module used Microsoft Teams' application ID, which is askWAM's default example, suggesting very fresh, possibly unfinished work.

### Tunnelling and the human at the keyboard

Hutchins also captured a pair of modules that together form a network tunnel, letting the attacker reach internal systems through the victim's machine. Because each data packet arrived as a freshly built module, he concludes the C2 server compiles bytecode in near real time from templates: the operator types a command, and the server turns it into a module.

One directory-listing module contained a path missing its final letter; a corrected module arrived less than 6 seconds later. Expel saw a similar typo in a command module. Both take this as a sign of a person at the keyboard. Hutchins thinks the design aims to avoid launching shells such as cmd.exe or PowerShell, which many EDR products watch closely, and he counted more than 100 module-like events in the early phase alone.

## Who is behind VZLoader?

Expel says it does not know who is behind VZLoader or what they want, and that the behaviour fits both sophisticated ransomware groups and state-backed actors. A hunt found no other trojanised software from the same operators, which Expel stresses does not rule out other campaigns.

The developers did leave one clue. The ISO includes a Windows shortcut to FTK Imager.exe, and shortcuts store full paths. That path reveals an internal project name, PipeC2, and the developer's Windows usernames. Hutchins reports a newer build with a different path, suggesting active development; he also says later samples are progressively more obfuscated.

## How does it compare with other trojanised downloads?

Fake or tampered installers are common, but this one differs in target and in tradecraft. We covered a similar official-download problem in [Q-Dir and DesktopOK hacked: official downloads hid a RAT](/experimental/q-dir-desktopok-supply-chain-attack-python-rat/), and a repository-scale lure in [TrojanPony's fake AI coding skills](/experimental/trojanpony-fake-ai-coding-skills-malware/).

| | Fake FTK Imager (VZLoader) | Q-Dir and DesktopOK | TrojanPony |
|---|---|---|---|
| Vendor compromised | No, lookalike site | Yes, official site | No, fake repos |
| Who is targeted | DFIR staff and admins | General Windows users | Developers using coding agents |
| Loading trick | Swapped libbfio.dll | Tampered official installer | Sideloaded libcurl.dll |
| Payload style | Custom bytecode VM | Python RAT | MopsStealer trojan |
| Main goal | Tokens, tickets, tunnelling | Remote access | Credential theft |

The target stands out. Hutchins notes DFIR staff are more likely than most to notice a backdoor; HOL adds that people downloading FTK Imager are usually already working an incident.

## How do you detect the fake FTK Imager backdoor?

The modules and C2 domains change, but the installation leaves fixed traces. Treat this list as a starting point, as both reports advise.

### On endpoints

- A folder named ADEncryptService under C:\ProgramData\AccessData\FTK Imager. A clean FTK Imager install does not create it.
- Scheduled tasks named ADForensic, ADServiceUpdateChecker, ADForensicsValidator or ADEncryptService that run adencrypt_gui.exe.
- adencrypt_gui.exe running with --check, --update or --validate, especially with svchost.exe as parent. The file is legitimate; its location and arguments are not.
- FTK Imager that arrived as a portable folder inside an ISO instead of Exterro's signed installer.
- adencrypt_gui.exe holding a long-lived WebSocket connection, or launching cmdkey.exe and other tools directly.

### On the network

- WebSocket connections to the C2 domains Expel lists, and normal DNS queries for them, since Windows resolves the C2 domain through the system resolver.
- DoH requests to cloudflare-dns.com from an unusual process, if you inspect TLS.
- Lookups of ftkcore.com in proxy and DNS history back to May 2026.

Use the full indicator list in [Expel's report](https://expel.com/blog/vzloader-backdoor-fake-ftk-imager/) rather than a copy.

### ATT&CK mapping

Neither report publishes an ATT&CK mapping. Based on the behaviour they describe, the closest techniques are: Hijack Execution Flow (T1574) for the swapped DLL, Scheduled Task (T1053.005), Masquerading (T1036), Application Layer Protocol over web and DNS (T1071.001, T1071.004), Protocol Tunneling (T1572), Steal or Forge Kerberos Tickets (T1558), Steal Application Access Token (T1528) and System Information Discovery (T1082). This mapping is ours, not the researchers'.

## What should defenders do now?

1. **Hunt for the folder and tasks today.** Search every Windows host for the ADEncryptService folder and the task names above, especially machines used by your DFIR, SOC and IT admin teams.
2. **Rebuild, do not clean.** Expel advises treating any match as a compromised host and rebuilding it.
3. **Rotate what the user could reach.** Reset passwords and revoke sessions and tokens, including Entra ID refresh tokens, for every affected user. The modules exist to steal exactly those.
4. **Alert on behaviour, not just domains.** The C2 moves with one TXT edit, so keep detections on the folder, task, arguments and DoH lookups.
5. **Control where tools come from.** Publish an internal, verified mirror of forensic and admin tools, and require a signature check on installers. The real FTK Imager installer is signed; the fake copy is not.
6. **Review DoH policy.** Decide whether endpoints may use public DoH resolvers directly, and log it if they can.

For a broader view of tooling that fights EDR rather than hiding from it, see our analysis of [Emperador ransomware's SystemKiller](/experimental/emperador-ransomware-systemkiller-edr-killer/).

## Limits: what VZLoader cannot do

This is a clever backdoor, but it is not magic. It needs a person to download the fake copy and run it with administrator rights. It does not exploit any flaw in FTK Imager, and there is no CVE to patch. Its stealthy modules still have to call Windows APIs, which Expel notes gives EDR products some visibility. And its persistence leaves an obvious, unusual folder and task on disk.

## Open questions

- **How are victims reaching the site?** Expel guesses malvertising; Hutchins found no ad records and points to Bing search and Bing's AI answers. Neither is proven.
- **How many victims are there?** Neither report gives a number.
- **Who runs it?** There is no attribution, only the PipeC2 project name and usernames from the shortcut.
- **What else does the C2 offer?** Hutchins says he still plans to document the remaining module templates, including Kerberoasting.
- **Are other tools trojanised?** Expel found none, but says that does not rule them out.

## The bottom line

The fake FTK Imager shows attackers aiming at the people who investigate breaches, with a backdoor that hides in one swapped DLL and speaks a programming language of its own. You cannot rely on scanners or domain blocklists to find it. Check for the ADEncryptService folder now, and make sure your responders only ever install tools from Exterro's signed installer or an internal verified mirror.

## Sources

- [Expel: VZLoader malware: How a fake FTK Imager download hides a backdoor, 15 December 2026](https://expel.com/blog/vzloader-backdoor-fake-ftk-imager/)
- [MalwareTech (Marcus Hutchins): TunnelVX, a sophisticated backdoor that streams its code in realtime, 14 December 2026](https://malwaretech.com/2026/12/tunnelvx-when-malware-brings-its-own-programming-language.html)
- [HOL: Fake FTK Imager download installs VZLoader backdoor, 15 December 2026](https://hol.org/blog/vzloader-fake-ftk-imager)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
