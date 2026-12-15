---
title: "NemesIIS and ARTEX: 81 US Government Servers in 13 Hours"
short_title: "NemesIIS ARTEX Gov Hack"
description: "Infrawatch says an ARTEX-driven actor used the NemesIIS IIS flaw to plant web shells on 81 US government servers in under 13 hours. What is proven, what is not."
date: 2026-12-15
order: 409
image: /assets/images/experimental/nemesiis-artex-us-government-servers-infrawatch.png
image_alt: "NemesIIS and ARTEX campaign against 81 US government servers reported by Infrawatch"
tags: [NemesIIS, ARTEX, CVE-2026-142748, Microsoft IIS, offensive AI, government breach, Infrawatch]
tldr:
  - "Infrawatch reported on 11 December 2026 that a Chinese-speaking actor used the NemesIIS flaw (CVE-2026-142748) in Microsoft IIS and ASP.NET to get working web shells on 81 US government servers across 65 entities."
  - "The activity ran from 9 to 10 December, starting roughly a day after Microsoft's 8 December patch. 31 of the servers were taken to full SYSTEM control."
  - "Infrawatch judges it highly likely the actor ran ARTEX, the open-source AI pentest framework, or a fork, based on task numbering, 'intent' records and ARTEX's container paths. Sophos separately says ARTEX is being used to exploit NemesIIS."
  - "Hudson Rock's review of an exposed workspace counts 43 identity-bearing .gov hostnames and declines to attribute it to any nationality, so the exact numbers and the actor remain contested."
faq:
  - q: "What is NemesIIS?"
    a: "NemesIIS is the name for CVE-2026-142748, a CVSS 9.8 remote code execution flaw in Microsoft IIS running classic ASP.NET Framework. Microsoft patched it on 8 December 2026 and CISA added it to its Known Exploited Vulnerabilities catalog on 9 December."
  - q: "How many US government websites were hacked with ARTEX?"
    a: "Infrawatch counts 81 US government servers at 65 entities with at least one working web shell: 11 federal servers, 16 state servers and 54 local government servers. Its introduction rounds this to at least 80. No government body has confirmed the number."
  - q: "Which US government agencies were breached in the NemesIIS attacks?"
    a: "Infrawatch has not named them. It describes seven federal agencies, three federal courts, ten state agencies in ten states and 45 cities, counties, towns and other local bodies in 24 states."
  - q: "Was ARTEX really used in the NemesIIS attacks?"
    a: "Infrawatch says it is highly likely the actor used ARTEX or a fork, citing task counters, 'intent' records and ARTEX's container directory. Sophos separately says it confirmed ARTEX being used to exploit NemesIIS. Hudson Rock's review of an exposed workspace says the material it saw does not establish ARTEX."
  - q: "Who was behind the attack on US government servers?"
    a: "Infrawatch describes a Chinese-speaking actor and gives no name or state link. Hudson Rock saw Chinese-language notes but says language alone does not establish nationality. Sophos and Unit 42 say they have not attributed NemesIIS activity to a known group."
  - q: "How fast did attackers exploit NemesIIS after the patch?"
    a: "Infrawatch's sensors saw the first exploit attempt at 07:28 UTC on 9 December, and the actor's first working web shell at 13:24 UTC the same day, roughly 23 hours after the patch by Infrawatch's count."
  - q: "How do I check if my IIS server was compromised by NemesIIS?"
    a: "Hunt for w3wp.exe spawning cmd.exe, PowerShell or MSBuild, unexpected or hidden .aspx files and unfamiliar .q7x files in web folders since 8 December, and the user agent nemesiis-cve-2026-142748-poc in IIS logs. Then rotate ASP.NET machine keys even if you find nothing."
  - q: "Does patching NemesIIS remove the web shells?"
    a: "No. Hudson Rock, Sophos and Infrawatch all stress that the .NET Framework update closes the hole but leaves any installed web shell and stolen machine key working, so you must hunt and rotate keys as well."
---

A single actor, one public exploit and an AI agent framework counting up 928 tasks: that is how Infrawatch describes the compromise of 81 US government servers between 9 and 10 December 2026. Seven federal agencies and three federal courts are on its list.

In short: according to UK internet intelligence firm Infrawatch, a Chinese-speaking actor used NemesIIS (CVE-2026-142748), the critical flaw in Microsoft IIS and classic ASP.NET Framework that Microsoft patched on 8 December, to plant web shells on 81 US government servers in under 13 hours, very likely driving the attack with the ARTEX AI framework. Infrawatch first published the findings on 11 December 2026; SecurityWeek and TechRadar carried them on 14 December.

The headline number spread quickly; the evidence behind it, and where other researchers disagree, did not. This article covers both.

* TOC
{:toc}

## What happened: the NemesIIS ARTEX campaign in one paragraph

Infrawatch researchers Lloyd Davies and Christy Quinn found an operator working folder left publicly readable. Its logs show a harness firing the public NemesIIS exploit at US government IIS servers, dropping keyed web shells and escalating to SYSTEM on 31 of them. Infrawatch says it disclosed the findings to CISA before publishing.

<figure>
  <img src="/assets/images/experimental/nemesiis-artex-us-government-servers-infrawatch-by-the-numbers.svg" alt="Headline figures from Infrawatch: 81 servers, 65 entities, 31 at SYSTEM level, 928 agent tasks" width="1200" height="675" loading="lazy">
  <figcaption>Infrawatch's count: 81 servers at 65 government entities, 31 fully taken over, in under 13 hours (data: Infrawatch).</figcaption>
</figure>

## What is NemesIIS (CVE-2026-142748)?

NemesIIS is a pre-authentication remote code execution flaw in Microsoft Internet Information Services (IIS) when it runs classic ASP.NET Framework, rated CVSS 9.8. Sophos describes it as a chain of three logic flaws, involving an overlong path, a desync in cookieless session handling and unescaped VB.NET code generation, that can be triggered with a single HTTP GET request.

Affected builds, per TechRadar, span Windows Server 2012 to 2025 with .NET Framework 3.5 and 4.6.2 to 4.8.1; ASP.NET Core is not affected. Microsoft patched on 8 December and CISA added the bug to its Known Exploited Vulnerabilities (KEV) catalog on 9 December.

Infrawatch estimates about 510,000 internet-facing IIS servers running classic ASP.NET on 11 December, 110,000 of them in the US.

We covered the bug itself in [NemesIIS CVE-2026-142748 explained](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) and the first wave of attacks in [NemesIIS exploitation: 3,247 IIS servers hit in 2 days](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/).

## What is ARTEX, and why does it matter here?

ARTEX is an open-source, AGPL-3.0 AI penetration testing framework in which language model agents plan and run attacks. On 15 December the GitHub API shows BaaRai/ARTEX, a self-described community continuation of Autumn-27/ARTEX, at 41,759 stars, and RuoJi6/ARTEX, which says it is maintained by the original developer, at 3,921. Background: [what the ARTEX framework is and why it spread](/experimental/artex-framework-why-so-popular/).

ARTEX matters here because it explains the speed: an agent loop does the repetitive work, so one operator can hit many targets in parallel.

## Which US government servers were hit?

Infrawatch has not named any victim. It breaks the 81 servers down by level of government, and the local tier dominates.

| Level | Entities | Servers with a working shell | Servers at SYSTEM |
|---|---|---|---|
| Federal agencies and courts | 10 | 11 | 7 |
| State agencies | 10 | 16 | 5 |
| Cities, counties, towns | 45 | 54 | 19 |
| **Total** | **65** | **81** | **31** |

<figure>
  <img src="/assets/images/experimental/nemesiis-artex-us-government-servers-infrawatch-by-level.svg" alt="Bar chart of compromised US government servers by level: 54 local, 16 state, 11 federal" width="1200" height="675" loading="lazy">
  <figcaption>Two thirds of the compromised servers belong to local government, not federal agencies (data: Infrawatch).</figcaption>
</figure>

### Federal

Seven federal agencies and three federal courts. Infrawatch says six of the agencies sit in three cabinet departments, three of which have national security roles, and one is an independent financial regulator. A district court server carried five backdoors.

### State and local

Ten state agencies in ten states, mostly health and environmental bodies. Locally: 21 cities, 18 counties, four towns, one village and one public authority across 24 states. Infrawatch records database secrets being taken from a county server.

### What failed

The actor also tried at least 1,386 US military servers, a defence contractor and two federal health agencies, all without success, according to Infrawatch. A Central Asian foreign ministry server was compromised with two SYSTEM-level shells.

## How did the attack work?

Step by step, at a conceptual level, the Infrawatch logs describe a short chain built entirely from public parts.

### 1. Exploit the public proof of concept

The harness started from the public NemesIIS proof of concept and produced 23 variants of it. One target alone received more than 363 HTTP requests.

### 2. Drop a keyed web shell

A web shell is a small script on a web server that lets an attacker run commands through ordinary web requests. Here they were hidden ASPX files named like `g` plus ten hex digits, and files with a `.q7x` extension, about 1.5 KB each. They only run a command when given the actor's key. Infrawatch counts 123 working shells on the 81 servers.

### 3. Escalate and harvest

On 31 servers the actor reached SYSTEM, the highest Windows privilege, with the public EfsPotato and PrintSpoofer tools. The shells read and write files and extract ASP.NET machine keys, the secrets IIS uses to protect session and authentication data.

Throughout, each step was logged as a numbered task: the counter rose from 3,726 to 4,654, 928 tasks in under 13 hours.

<figure>
  <img src="/assets/images/experimental/nemesiis-artex-us-government-servers-infrawatch-timeline.svg" alt="Timeline from the 8 December NemesIIS patch to the 81st compromised server and Infrawatch's report" width="1200" height="675" loading="lazy">
  <figcaption>The first working government shell appeared about a day after Microsoft's patch (data: Infrawatch, times UTC).</figcaption>
</figure>

## Why does Infrawatch think ARTEX was used?

Infrawatch rates the ARTEX link as highly likely in its summary and almost certain in one figure, and it hedges on whether it was ARTEX itself or a fork. Its evidence is circumstantial but specific:

- **Task numbering.** The rising counter of 928 tasks fits an agent framework issuing work items, not a human typing commands.
- **"Intent" records.** The logs call each task an intent, the term ARTEX uses.
- **LLM-written scripts.** Helper scripts were written by a model inside the framework and cite a numbered memory record.
- **Container paths.** Scripts ran from the task directory used in ARTEX's official container image.
- **Reused names.** The same helper script names appeared in ARTEX folders from unrelated intrusions.

The parallelism is inferred from the task count, not observed, and none of these clues identifies a model, a version or a person.

Sophos supplies the strongest independent support. In a 10 December update to its NemesIIS advisory, Sophos X-Ops says its researchers confirmed ARTEX being used to exploit NemesIIS, with telemetry showing ARTEX orchestrating multiple attack chains. It does not say those chains hit US government servers.

## Where the reports disagree

Most coverage skipped this. Other teams studied NemesIIS exploitation that week, and none repeats Infrawatch's full picture.

<figure>
  <img src="/assets/images/experimental/nemesiis-artex-us-government-servers-infrawatch-three-reports.svg" alt="Comparison of counts from Sophos, Infrawatch and Hudson Rock, which measure different things" width="1200" height="675" loading="lazy">
  <figcaption>The counts do not match because each team measured something different (data: Sophos, Infrawatch, Hudson Rock).</figcaption>
</figure>

| Source (date) | What it counts | ARTEX? | Attribution |
|---|---|---|---|
| Infrawatch (11 Dec) | 81 US government servers, 65 entities | Highly likely, ARTEX or fork | Chinese-speaking actor, unnamed |
| Hudson Rock, exposed workspace (11 Dec) | 91 hostnames, 90 .gov; 44 with a Windows identity, 43 .gov | Not established | Declines to infer nationality |
| Hudson Rock, second operation (12 Dec) | 527 hosts, 273 organisations, global | Not mentioned | No common operator |
| Sophos X-Ops (9 to 14 Dec) | 181+ hosts at 149 organisations, global | Confirmed in several campaigns | Not attributed |
| Unit 42 (11 Dec, updated) | Honeypot clusters, at least four operators | Not mentioned | Not attributed |

### The numbers

Hudson Rock's write-up on infostealers.com describes an operator ledger with 91 hostnames, 90 ending in .gov, of which 44 returned a Windows identity: 32 city or county, five state, four federal civilian, two federal court and one foreign ministry. It stresses these are hostnames, not confirmed organisations, while Infrawatch's 81 is a server count. Neither report says they examined the same server.

### The actor

Hudson Rock saw notes in English and Chinese and says that is not enough to infer nationality. Infrawatch says Chinese-speaking and nothing more. TechRadar's lede called the actors state-sponsored, but its own body says the researchers did not say so. Treat any 'Chinese state hackers' framing as the outlet's, not the researchers'.

### The ARTEX link

Hudson Rock says its material does not establish ARTEX or autonomous operation. Sophos confirms ARTEX in NemesIIS exploitation generally. For the government campaign specifically, the link rests on Infrawatch's reading of the logs.

## Who is affected and how to check exposure

Any organisation with internet-facing IIS on classic ASP.NET Framework that was unpatched on 9 December should assume it was probed. Many groups piled in: Unit 42 saw Sorry ransomware, and Sophos found Weaxor ransomware samples on 22 servers at 21 organisations.

To check exposure:

- List every IIS server on .NET Framework 3.5 or 4.6.2 to 4.8.1, including Windows Server 2012, which Sophos notes is no longer patched.
- Confirm the December update is installed and the server restarted.
- A server that stops answering NemesIIS probes is not proof of a patch: Unit 42 says some attackers closed the hole behind them.

## How to detect NemesIIS and ARTEX activity

None of the reports publishes MITRE ATT&CK technique IDs. Our own mapping of the behaviour they describe: T1190 (Exploit Public-Facing Application), T1505.003 (Web Shell), T1068 (Exploitation for Privilege Escalation) and T1552 (Unsecured Credentials) for machine key theft.

### Log sources and behaviours

- **IIS logs:** overlong URIs and cookieless session tokens in the form `/(X(...))/`, which Unit 42 flags, and the user agent `nemesiis-cve-2026-142748-poc` from Infrawatch's appendix.
- **HTTP.sys error logs:** Infrawatch recommends checking them for failed exploit attempts.
- **Process telemetry:** w3wp.exe spawning cmd.exe, PowerShell, vbc.exe or MSBuild.exe. Unit 42 treats w3wp.exe launching MSBuild.exe as a high-fidelity sign of compromise.
- **File system:** new or hidden .aspx, .ashx or .asmx files and any `.q7x` file in web roots since 8 December.
- **Temp files:** Infrawatch lists patterns such as `drv[0-9]{4}.log` and `mrsx[0-9]{4}.logs` under %TEMP%, and a response header named `X-NemesIIS`.

### Indicators

Infrawatch's Appendix A lists SHA-256 hashes for loaders and payloads, Sophos publishes a NemesIIS IOC file on GitHub, and Unit 42 lists IPs and hashes; use the source pages for full lists. For wider ARTEX hunting, see our [ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/).

## What should defenders do now?

In priority order, drawing on Infrawatch, Sophos, Unit 42 and Hudson Rock:

1. **Patch and restart** every classic ASP.NET IIS server, including the later fixes for CVE-2026-105519 and CVE-2026-145705 that Unit 42 lists.
2. **Hunt before you trust.** Patching does not remove a web shell. Search back to 8 December.
3. **Rotate ASP.NET machine keys** and invalidate sessions on every exposed server, even if nothing was found. Our [IIS2Bleed explainer](/experimental/iis2bleed-cve-2026-145705-http-sys-machinekey-leak/) covers another route to the same keys.
4. **Preserve IIS, Windows and EDR logs** for 8 to 12 December before they roll over.
5. **Rotate secrets** reachable from compromised servers: database credentials, connection strings, cloud keys.
6. **Add a WAF** and disable unused IIS features, as a supplement to patching.
7. **Report** suspected government compromise to CISA.

## How this compares with earlier ARTEX campaigns

This is not the first ARTEX campaign against governments, but it is the first tied to one fresh, mass-exploited bug.

| Campaign | Reported by | Scale | Entry point |
|---|---|---|---|
| NemesIIS government servers (Dec 2026) | Infrawatch | 81 US government servers in under 13 hours | One new IIS flaw |
| VAPOR PANDA update (Dec 2026) | CrowdStrike | About 290 organisations in nearly 60 countries | Mixed: apps, credentials, phishing |
| French Treasury (Dec 2026) | French ministry | One directorate, one night | An unnamed recent Microsoft flaw |

VAPOR PANDA figures are from our write-up of [CrowdStrike's 290-target update](/experimental/vapor-panda-artex-campaign-290-targets/). The [French Treasury cyberattack](/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw/) has not been officially linked to NemesIIS or ARTEX.

With a brand-new pre-auth flaw, an agent loop can turn a public proof of concept into dozens of footholds before most patch cycles start.

## Open questions

- **Which agencies?** Infrawatch has not named any, and no agency has confirmed a breach.
- **One actor?** Infrawatch describes one; Unit 42 sees at least four operators exploiting NemesIIS.
- **ARTEX or a fork?** Infrawatch cannot say.
- **How fast, really?** Infrawatch puts patch to access at about 23 hours, likely shorter; one figure reads 12 hours 45 minutes unexplained, and its intro says at least 80 servers while its table counts 81.
- **What was taken?** Beyond machine keys and a county server's database secrets, the reports do not say.
- **Government response:** none of the sources quotes CISA or the FBI on this campaign beyond the KEV listing.

## The bottom line

A public proof of concept, an agent framework and one unpatched day were enough, by Infrawatch's account, to put web shells on 81 US government servers, most of them local. The ARTEX link is credible and backed by Sophos, but the exact count and the actor remain one firm's reading, and other researchers measured something different. For defenders the answer is the same either way: patch, hunt for shells and rotate every machine key on an IIS server that was exposed after 8 December.

## Sources

- [Infrawatch: ARTEX NemesIIS campaign compromised 81 U.S. government servers](https://infrawatch.com/blog/artex-us-government-servers-nemesiis)
- [SecurityWeek: US government servers hacked via NemesIIS flaw in AI-driven attacks](https://www.securityweek.com/us-government-servers-hacked-via-nemesiis-flaw-in-ai-driven-attacks/)
- [TechRadar via Yahoo News: Attackers use ARTEX to crack Microsoft IIS zero day](https://www.yahoo.com/news/us/articles/attackers-artex-crack-microsoft-iis-154000441.html)
- [Hudson Rock on Infostealers.com: Inside an exposed NemesIIS workspace targeting government systems](https://www.infostealers.com/article/inside-an-exposed-nemesiis-workspace-targeting-government-systems/)
- [Hudson Rock: Inside a second NemesIIS attack operation](https://www.hudsonrock.com/blog/inside-a-second-nemesiis-attack-operation-527-compromised-hosts-across-273-organizations)
- [Sophos X-Ops: NemesIIS exploitation targets ASP.NET machine keys](https://www.sophos.com/en-us/blog/nemesiis-exploitation-targets-asp-net-machine-keys)
- [Unit 42: NemesIIS actively exploited](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)
- [GitHub: BaaRai/ARTEX](https://github.com/BaaRai/ARTEX) and [RuoJi6/ARTEX](https://github.com/RuoJi6/ARTEX) (GitHub API, 15 December 2026)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
