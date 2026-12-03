---
title: "EAGERBEE Backdoor: 50+ Commands and a New PhantomNet"
short_title: "EAGERBEE and PhantomNet"
description: "Kaspersky ties the EAGERBEE backdoor, ShadowRelay and a new PhantomNet 2026 to spying on Russian and Belarusian targets. What changed and how to detect it."
date: 2026-12-03
order: 247
image: /assets/images/experimental/eagerbee-backdoor-phantomnet-2026-hivemind.png
image_alt: "EAGERBEE backdoor, ShadowRelay and PhantomNet 2026 linked in a single espionage toolkit"
tags: [EAGERBEE backdoor, PhantomNet, ShadowRelay, CoughingDown, HelloNet, cyber espionage, threat intelligence]
tldr:
  - "On 3 December 2026 Kaspersky published research linking three espionage implants, EAGERBEE, ShadowRelay and a new 2026 version of PhantomNet, to each other and to the HelloNet campaign against Russian organisations."
  - "A new EAGERBEE plugin, HiveMind, supports 49 main commands plus three control commands and has been used against Russian organisations since at least July 2024."
  - "Kaspersky found EAGERBEE and ShadowRelay together on dozens of hosts in Russia and Belarus, while PhantomNet 2026 hit fewer than ten Russian government, science and education organisations."
  - "Kaspersky attributes the use of the three implants to the Chinese-speaking group CoughingDown, but says this does not extend to the whole HelloNet campaign and other Chinese-speaking groups may be involved."
faq:
  - q: "What is the EAGERBEE backdoor?"
    a: "EAGERBEE is a modular Windows backdoor used for cyber espionage. Elastic Security Labs first described it in October 2023, and Kaspersky says several Chinese-speaking groups use it, including CoughingDown, Worok and Obstinate Mogwai. It is also known as Donnect, Thumtais and HDMan."
  - q: "What is the EAGERBEE HiveMind plugin?"
    a: "HiveMind is a previously undocumented EAGERBEE plugin disclosed by Kaspersky on 3 December 2026. It is a single DLL with 49 main commands and three control commands, covering lateral movement, file theft, a hidden shell, a SOCKS proxy and loading more code into memory."
  - q: "What is PhantomNet?"
    a: "PhantomNet is a modular backdoor that Chinese-speaking groups have used since 2017. It is also called SManager, DOWNTOWN and Core Module, and Kaspersky calls it one of the main tools of the CoughingDown group."
  - q: "What is new in PhantomNet 2026?"
    a: "Kaspersky reports a WebAssembly-based loader called WasmLoader, a Cascade mode that turns an infected host into a relay for other infected hosts, a HideNet mode that injects shellcode into cmd.exe and PowerShell, C2 address updates from a web page, and renamed plugin exports."
  - q: "What is the HelloNet campaign?"
    a: "HelloNet is an espionage campaign Kaspersky disclosed in July 2026 in which implants were launched through the update system of ViPNet, a Russian secure networking suite. Targets included government, energy, transport, education and logistics organisations in Russia."
  - q: "Who is behind EAGERBEE and PhantomNet?"
    a: "Kaspersky attributes the use of ShadowRelay, EAGERBEE and PhantomNet in these attacks to the Chinese-speaking group CoughingDown. Positive Technologies has linked similar ViPNet attacks to Obstinate Mogwai, and Kaspersky says it cannot rule out several groups working together."
  - q: "How do I detect EAGERBEE or PhantomNet?"
    a: "Look for unfamiliar svchost-hosted services such as Ntmssvc or ScNetSvc, files under the Public Libraries folder named data.dat or mscoree.dll, AutoIt3.exe running from unusual paths, and renamed plink.exe making outbound SSH connections. Check the Kaspersky report for hashes and C2 addresses."
  - q: "Is my organisation at risk if it is not in Russia?"
    a: "The new findings cover Russia and Belarus, but EAGERBEE has previously been reported in the Middle East and Southeast Asia, and PhantomNet in dozens of countries. Anyone running Windows servers in government, telecoms or research should treat the published behaviours as worth hunting for."
---

A backdoor that security vendors have tracked since 2023 had been running inside Russian networks a year before anyone first wrote about it. On 3 December 2026 Kaspersky showed that it is part of a larger toolkit, with a brand new plugin and a rebuilt companion backdoor.

The EAGERBEE backdoor is a modular espionage implant, also known as Donnect, Thumtais and HDMan, that Kaspersky says is used by several Chinese-speaking groups. In research first published on 3 December 2026 on Kaspersky's Securelist blog by Anton Kargin and Konstantin Isakov, Kaspersky disclosed a new EAGERBEE plugin called HiveMind with more than 50 commands, two undocumented plugins for the ShadowRelay implant, and a 2026 version of the PhantomNet backdoor. It links all three to the HelloNet campaign against Russian organisations and to a group it tracks as CoughingDown.

* TOC
{:toc}

As of 3 December 2026 we found no independent news coverage of the new report. This article relies on Kaspersky's research, with background from Kaspersky's earlier HelloNet and EAGERBEE reports and Elastic Security Labs' original EAGERBEE disclosure.

## What is the EAGERBEE backdoor?

EAGERBEE is a Windows backdoor that loads extra capabilities as plugins downloaded from its command-and-control (C2) server. A C2 server is the attacker's machine that sends instructions to infected hosts and receives stolen data.

Elastic Security Labs disclosed it on 4 October 2023, alongside two other families, after finding it in the network of a foreign affairs ministry of an ASEAN member state. Elastic called the author's coding practices basic and linked string formatting to LuckyMouse (APT27). In January 2025 Kaspersky reported EAGERBEE at internet service providers and government bodies in the Middle East, and said with medium confidence that it was related to CoughingDown.

<figure>
  <img src="/assets/images/experimental/eagerbee-backdoor-phantomnet-2026-hivemind-key-numbers.svg" alt="Four headline figures from Kaspersky's EAGERBEE and PhantomNet 2026 research on Russian and Belarusian victims" width="1200" height="675" loading="lazy">
  <figcaption>The EAGERBEE and ShadowRelay pair was widespread, while the new PhantomNet stayed rare and targeted. Data: Kaspersky (Securelist).</figcaption>
</figure>

The new report changes the timeline. Kaspersky says the earliest known EAGERBEE sample was deployed in Russia as early as April 2022, months before Elastic's earliest evidence of activity in September 2022.

## What did Kaspersky find?

Kaspersky's report follows its investigation in four phases, and each phase uncovered something new.

| Phase | Tool | What was new |
|---|---|---|
| 1 | EAGERBEE | HiveMind plugin with 49 main commands, used since at least July 2024 |
| 2 | ShadowRelay | A loader plus two undocumented plugins: a shell plugin and a file plugin |
| 3 | Links | ShadowRelay installed EAGERBEE and shared a C2 server with HelloNet |
| 4 | PhantomNet 2026 | WasmLoader, Cascade relay mode, HideNet mode, updated plugins |

Kaspersky also found a new loader it named Typhoon Loader and a small tool that adds programs to the exclusion list of ViPNet's application control component.

## How does the HiveMind plugin work?

HiveMind is a single, monolithic DLL plugin that runs inside the EAGERBEE process. Kaspersky found it in the memory of a `svchost.exe` process hosting a service named Irmon, with a build timestamp of April 2022.

EAGERBEE receives the plugin over TLS, with the plugin body encrypted again and compressed. It then loads it reflectively, meaning straight into memory without writing a DLL to disk, using the open-source MemoryModule project.

### What can HiveMind do?

Kaspersky counts 49 main commands, or 52 with three control commands. The notable ones are:

- **Lateral movement** through WMI, Task Scheduler, the legacy AT mechanism and one-time services created over direct RPC calls.
- **A hidden interactive shell** launched with the token of `explorer.exe`.
- **Slow, covert exfiltration**, including reading raw disk clusters into a temp file when normal file access is denied.
- **A SOCKS proxy** that relays traffic between the C2 and other internal hosts.
- **Certificate collection** from the local certificate stores.
- **Code injection** of further DLLs into another `svchost.exe` process.

### How is it different from the Middle East version?

In the January 2025 Middle East attacks, EAGERBEE used a small orchestrator plugin that loaded several specialised plugins. The Russian version uses one large plugin instead. Kaspersky concludes the two branches were developed in parallel.

## What is ShadowRelay?

ShadowRelay is a modular implant that can work as a client or server, inject into processes, reuse network ports and relay traffic between infected hosts that have no direct internet access. Solar 4RAYS researchers described it in January 2026 but could not link it to a known group, according to Kaspersky.

Kaspersky found ShadowRelay alongside EAGERBEE in about a third of the EAGERBEE infections it examined. Its two newly documented plugins are simple but useful: a shell plugin that keeps cmd, PowerShell, Python, SSH, FTP or Telnet sessions open through pipes, and a file plugin that lists, uploads, downloads, renames, deletes and runs files.

The operators disguised ShadowRelay under names such as `SblUpdate64.exe`, `EventMg.exe` and `CryptoAxw.exe`, and placed it in folders named after legitimate Russian software.

## How are EAGERBEE, ShadowRelay and PhantomNet linked?

The link rests on two observations. First, in May 2026 the attackers used a ShadowRelay session to install EAGERBEE as a service named Ntmssvc. Second, a ShadowRelay sample used from January to May 2026 talked to a C2 server, `5.39.253[.]206`, that Kaspersky had already seen in the HelloNet campaign as the end of a reverse SSH tunnel.

Kaspersky then found that HelloNet intrusions used a new PhantomNet build, which in turn was used to deploy EAGERBEE and ShadowRelay.

<figure>
  <img src="/assets/images/experimental/eagerbee-backdoor-phantomnet-2026-hivemind-attack-chain.svg" alt="Eight-step attack chain from ViPNet sideloading through PhantomNet and ShadowRelay to EAGERBEE and theft" width="1200" height="675" loading="lazy">
  <figcaption>In one intrusion the attackers stacked five implants over about two months, each launching the next. Data: Kaspersky (Securelist).</figcaption>
</figure>

### What is the HelloNet campaign?

HelloNet is a campaign Kaspersky disclosed on 16 July 2026. Its implants were launched through the update system of ViPNet, a secure networking suite from the Russian vendor InfoTeCS, by placing a malicious `wtsapi32.dll` in the update folder. That is DLL sideloading: a legitimate program loads a malicious library because it sits where the program expects to find a real one.

In July Kaspersky said the campaign started at least in May 2026 and targeted large Russian organisations in government, energy, transport, education, logistics and industry. At that time it linked HelloNet to an unknown Chinese-speaking group with low confidence.

## What happened inside the networks?

Kaspersky reconstructed the operators' hands-on activity from telemetry. The pattern is classic espionage tradecraft, done with built-in Windows tools and a few renamed utilities.

### Reconnaissance and tunnelling

The attackers ran standard `net`, `ping`, `tasklist` and `netstat` commands, plus `iplircmd.exe`, an internal ViPNet tool for querying network nodes. To reach the network from outside, they opened reverse SSH tunnels with a renamed copy of PuTTY's plink, using names such as `chromeupdate.exe`, `mozproxy.exe` and `pagent.exe`, mostly over ports 3389, 8291, 443 and 80.

### Lateral movement and credentials

They pushed ShadowRelay to other machines with `schtasks` and `wmic`, using a scheduled task named `docker`. For credentials they enabled WDigest plain-text logon caching in the registry, saved the SAM hive and used a renamed ProcDump to dump process memory.

### Theft

On one system they tried to steal documentation for specialised Russian software, packing Word, Excel, Visio and PDF files into password-protected RAR archives.

## What is new in PhantomNet 2026?

PhantomNet is a modular backdoor that Kaspersky says Chinese-speaking groups have used since 2017. Different vendors have called it SManager, DOWNTOWN and Core Module, and debug strings in the new build show the developers' own names, SManager and LZ RAT.

<figure>
  <img src="/assets/images/experimental/eagerbee-backdoor-phantomnet-2026-hivemind-timeline.svg" alt="Timeline from the first PhantomNet samples in 2017 to Kaspersky linking the tools in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>EAGERBEE was in Russian networks before its first public description. Data: Kaspersky, Elastic Security Labs.</figcaption>
</figure>

### WasmLoader

The 2026 version leaves a much larger footprint on disk, mostly under `%PUBLIC%\Libraries`. On first run an AutoIt script decrypts and starts the backdoor. After that it persists through a new loader, `mscoree.dll`, which Kaspersky named WasmLoader. WasmLoader runs shellcode that contains WebAssembly bytecode through the open-source Wasm3 interpreter. WebAssembly is a portable bytecode format normally used in browsers, and wrapping logic in it adds a layer that analysts and some tools must unpack.

### Cascade and HideNet

Cascade mode makes an infected host listen on a chosen port and relay traffic for other infected hosts that cannot reach the C2 directly. HideNet mode starts a thread that injects shellcode into `cmd.exe` and `powershell.exe`. Kaspersky says it has seen neither mode used in the wild yet, and it has not obtained the HideNet shellcode.

### Other changes

The backdoor talks to up to five C2 servers over WebSocket with an extra AES-256 layer, can follow a working-hours schedule, and can fetch a new C2 address from an encrypted string on a web page. Plugin exports were renamed, ending a typo (`GetPluginInfomation`) that had survived since 2017. The RemoteShell plugin gained 22 built-in commands and uses the open-source winpty agent for an interactive shell.

<figure>
  <img src="/assets/images/experimental/eagerbee-backdoor-phantomnet-2026-hivemind-command-counts.svg" alt="Bar chart comparing command counts in HiveMind, RemoteShell, PhantomNet core and ShadowRelay" width="1200" height="675" loading="lazy">
  <figcaption>HiveMind packs far more functions into one plugin than any other component Kaspersky documented. Data: Kaspersky (Securelist).</figcaption>
</figure>

## Who is affected?

Kaspersky identified dozens of affected organisations in Russia and Belarus hit with the EAGERBEE and ShadowRelay pair, across government, education and science, large enterprises and small businesses. PhantomNet 2026 was limited to Russia and to fewer than ten organisations, all government bodies or science and education institutions.

Organisations that run ViPNet are the most obvious group to check, given how HelloNet started. Outside Russia, the exposure question is about the tools rather than the campaign: EAGERBEE has been reported in Southeast Asia and the Middle East, and Kaspersky says an earlier PhantomNet version reached dozens of countries, including Brazil and European states.

## Who is behind it?

Kaspersky attributes the use of ShadowRelay, EAGERBEE and PhantomNet to the Chinese-speaking group CoughingDown. It stresses that the overlap covers only certain HelloNet episodes and is not enough to attribute the whole campaign, and that it is unclear whether CoughingDown breached the networks itself or received access from another group.

The vendors do not agree on names. Kaspersky notes that Positive Technologies linked similar ViPNet attacks involving EAGERBEE and ShadowRelay to Obstinate Mogwai, that Solar 4RAYS attributed earlier ViPNet attacks to IronHusky and BlueTraveller, and that ESET in May 2025 re-attributed some EAGERBEE activity to Worok with medium confidence. Kaspersky says it cannot rule out several Chinese-speaking groups coordinating.

## How does this compare with other espionage toolkits?

Shared, plugin-based backdoors passed between groups are a recurring pattern in recent reporting. We covered Kaspersky's [Operation ShadowCloud backdoors that hide C2 in GitHub and SharePoint](/experimental/gitdoor-graphdoor-backdoors-github-sharepoint-c2/) and Check Point's work on the [CopperDragon Sparrow framework](/experimental/copperdragon-sparrow-framework-china-espionage/).

| Toolkit | Disclosed by | Targets | Notable trick |
|---|---|---|---|
| EAGERBEE, ShadowRelay, PhantomNet 2026 | Kaspersky, Dec 2026 | Russia, Belarus | Tools chained across a ViPNet supply path, WebAssembly loader |
| EAGERBEE Middle East variant | Kaspersky, Jan 2025 | Middle East ISPs and government | Service injector into the Themes service |
| REF5961 (EAGERBEE, DOWNTOWN) | Elastic, Oct 2023 | ASEAN foreign ministry | First public description of EAGERBEE |
| GitDoor and GraphDoor | Kaspersky, Nov 2026 | Government networks in Asia and Africa | C2 through cloud services |

The common thread is modularity. A small core stays on the host while capabilities arrive as in-memory plugins, which keeps disk artefacts small and lets operators swap tools between groups.

## How do you detect EAGERBEE and PhantomNet?

Kaspersky publishes hashes, file paths and network indicators in the report, and keeps further indicators and YARA rules for paying customers. It does not publish an ATT&CK mapping for this research. The behaviours below come from the report.

### Services and persistence

- New `svchost.exe -k netsvcs` services with odd names or descriptions, such as **Ntmssvc** ("Network Monitor Serial Service"), **Irmon** loading `imsman.dll`, **ScNetSvc** ("Network Services Manager"), **AppMgmt** used as a loader, or **svcsvc** described as a OneDrive client. Windows records new services as event 7045 in the System log.
- `ServiceDll` values pointing to unexpected files in `System32`, such as `zomnet.dll`, `imsman.dll` or `tsvipsrv.dll`. Our [PPLhost article](/experimental/pplhost-edr-tampering-ppl-bypass/) covers why changes to ServiceDll deserve alerts.

### Files and processes

- Files in `%PUBLIC%\Libraries` named `data.dat`, `mscoree.dll`, `auto.au3`, `AutoIt3.exe`, `cache.dat` or `cf_*.dat`, and `SysConfig.dat` or a file named `path` in `C:\ProgramData`.
- `AutoIt3.exe` running a script from a user or public folder, and `winpty-agent.exe` appearing in `%ALLUSERSPROFILE%`.
- A file named `HOTTOWER.TTF` in the Fonts folder holding loader configuration.
- Executables with legitimate-looking names in `C:\ProgramData\Microsoft\Search`, `C:\ProgramData\Taxcom` or `C:\Program Files\Sobol`.

### Network and command line

- Outbound SSH from binaries that are not `plink.exe` by name but carry PuTTY metadata, especially with `-R` remote forwarding.
- `schtasks /Create /S` and `wmic /node:` against internal hosts, a scheduled task named `docker`, and the WDigest `UseLogonCredential` value being set to 1.
- Traffic to the C2 addresses in the report, including `45.89.229[.]19`, `5.39.253[.]206` and `107.148.37[.]48`.

### ATT&CK mapping

Our own mapping for hunting: Windows Service (T1543.003), Hijack Execution Flow (T1574), Reflective Code Loading (T1620), Protocol Tunneling (T1572), Proxy (T1090), Windows Management Instrumentation (T1047), Scheduled Task (T1053.005), Security Account Manager (T1003.002), Modify Registry (T1112), Archive via Utility (T1560.001) and Timestomp (T1070.006).

## How do you mitigate the risk?

In priority order:

1. **Hunt first.** Sweep endpoints for the services, file paths and hashes above, and search firewall and proxy logs for the published C2 addresses.
2. **Audit ViPNet hosts.** Check the ViPNet update folder for unexpected DLLs such as `wtsapi32.dll` and review the application control exclusion list for entries like `autoit3.exe`.
3. **Block outbound SSH from servers and workstations** unless there is a business need, and alert on reverse port forwarding.
4. **Restrict remote task and WMI execution** with firewall rules, and limit which accounts can administer other machines.
5. **Protect credentials.** Keep WDigest caching off, alert on changes to it, and enable LSA protection and Credential Guard where supported.
6. **Control script interpreters.** Use application control to stop AutoIt and similar interpreters from running outside approved paths.

## What is still unknown?

- **Initial access.** Kaspersky says the infection vector for the EAGERBEE wave is unknown.
- **HideNet.** Its core shellcode has not been recovered, so its full purpose is unclear.
- **Who did what.** Whether CoughingDown ran HelloNet or inherited access is unresolved, and vendors disagree on group names.
- **Scale outside Russia and Belarus.** The report does not say whether PhantomNet 2026 has appeared elsewhere.
- **Full indicators.** Some IOCs and the YARA rules are only available to Kaspersky customers.

## The bottom line

Kaspersky's report turns three separately known backdoors into one connected espionage toolkit, and shows that EAGERBEE was quietly active in Russia before the security community had a name for it. The new PhantomNet build is still rare, but its relay and WebAssembly features show active development. Defenders should hunt for the odd svchost services, the Public Libraries file set and renamed plink tunnels now, rather than wait for a wider rollout.

## Sources

- [Kaspersky Securelist: From EAGERBEE to PhantomNet 2026, tracing the links between backdoors and the HelloNet campaign (3 December 2026)](https://securelist.com/eagerbee-phantomnet-2026-backdoors-hellonet/122145/)
- [Kaspersky Securelist: HelloNet campaign, new malicious modules launched through the ViPNet update system (16 July 2026)](https://securelist.com/tr/hellonet-vipnet/120700/)
- [Kaspersky Securelist: EAGERBEE, with updated and novel components, targets the Middle East (6 January 2025)](https://securelist.com/eagerbee-backdoor/115175/)
- [Elastic Security Labs: Introducing the REF5961 intrusion set (4 October 2023)](https://www.elastic.co/security-labs/introducing-the-ref5961-intrusion-set)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
