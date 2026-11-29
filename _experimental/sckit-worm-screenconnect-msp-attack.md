---
title: "SCKit Worm: 288 PCs in 90 Minutes via ScreenConnect"
short_title: "SCKit Worm"
description: "The SCKit worm used ScreenConnect to plant rogue clients on 288 endpoints at 48 organisations in 90 minutes. How it worked and how MSPs can detect it."
date: 2026-11-29
order: 64
image: /assets/images/experimental/sckit-worm-screenconnect-msp-attack.png
image_alt: "SCKit worm spreading rogue ScreenConnect clients from an MSP console to managed endpoints"
tags: [SCKit worm, ConnectWise ScreenConnect, MSP security, RMM security, CVE-2026-84869, incident response, threat detection]
tldr:
  - "On 11 November 2026, attackers used ConnectWise ScreenConnect to run the SCKit toolkit on at least 288 managed endpoints across 48 organisations in about 90 minutes, according to Huntress. A second wave on 13 November hit 205 hosts at 41 organisations."
  - "Huntress believes access came through RMM+, a third-party ScreenConnect extension whose versions 1.0.31 and 1.0.32 accepted a blank access key. ConnectWise disabled five extensions in more than 400 partner environments and says its own infrastructure was not compromised."
  - "SCKit installs a second, attacker-controlled ScreenConnect client, steals console session cookies and plants a trap meant to infect the next technician who connects. Huntress saw that technician spread fail in every log it checked."
  - "MSPs should keep the extensions disabled, update every technician client to ScreenConnect 26.6.5 or later, investigate through a channel other than ScreenConnect, and invalidate console sessions from a clean device."
faq:
  - q: "What is the SCKit worm?"
    a: "SCKit is a toolkit of 16 files, mostly PowerShell and batch scripts, that abuses ConnectWise ScreenConnect. It installs a rogue ScreenConnect client for persistent access, steals console session cookies and tries to spread to the technicians who connect to infected machines."
  - q: "How many organisations did SCKit hit?"
    a: "Huntress counted at least 288 endpoints across 48 organisations in the 11 November 2026 wave and 205 hosts across 41 organisations in a second wave on 13 November. Huntress does not give a combined total, and the waves may overlap."
  - q: "Was ScreenConnect itself hacked?"
    a: "ConnectWise says it found no compromise of its own infrastructure. Its initial assessment pointed to abuse of independently developed third-party extensions, and Huntress believes the RMM+ extension was the entry point. Microsoft says the entry method is still under investigation."
  - q: "What is CVE-2026-84869?"
    a: "CVE-2026-84869 is a CVSS 9.9 client-side file-transfer flaw in ScreenConnect support and access sessions that could let a file be sent to and run on the technician's machine without the technician's approval. ConnectWise fixed it in ScreenConnect 26.6.5 on 8 September 2026."
  - q: "Did SCKit spread to technician workstations?"
    a: "Not in what the researchers saw. Huntress says the console takeover attempt failed in every recovered host log it checked, and Blackpoint Cyber said it had no evidence of successful exploitation. ConnectWise states the CVE-2026-84869 fix blocks the attempted spread."
  - q: "Which ScreenConnect extensions were disabled?"
    a: "Field Effect lists Labtech Plus, RMM Plus, RMM+, RMM Plus Password Link and RMM+ Password Link. ConnectWise disabled them across more than 400 partner environments and says having one installed does not mean an environment was compromised."
  - q: "How do I detect SCKit?"
    a: "Look for a second ScreenConnect client on endpoints, a scheduled task named TrapWatch, the folder ProgramData RelayTrap, a Run value called RelayTrapLiteAlert, new Defender path exclusions and mass Run Command or Shared Toolbox activity in ScreenConnect logs. Microsoft publishes hunting queries and indicators."
  - q: "Should I use ScreenConnect to clean infected machines?"
    a: "No. Huntress, Field Effect and Microsoft all advise investigating through another channel such as EDR live response or WinRM, because SCKit is designed to attack the technician who connects. Microsoft also warns not to use the kit's own cleanup script, since it can redeploy the toolkit."
---

Ninety minutes. That is how long it took attackers on 11 November 2026 to push the SCKit toolkit through ConnectWise ScreenConnect onto at least 288 managed endpoints at 48 organisations, according to Huntress. About a third of them were hit in the first ten minutes.

In short: the SCKit worm is a 16-file toolkit that used a managed service provider's own remote support tool to install a second, attacker-controlled ScreenConnect client, steal console session cookies and set a trap for the next technician who connected. The trap never worked in any log Huntress checked, but the rogue access did, and a second wave two days later reached 205 more hosts.

This article covers what SCKit is, how the attack unfolded, who is exposed, how it compares with earlier ScreenConnect abuse, and what MSPs and their customers should do now.

* TOC
{:toc}

## What is the SCKit worm?

SCKit is a toolkit that abuses ConnectWise ScreenConnect, a remote monitoring and management (RMM) tool. RMM software lets IT staff control many machines from one console, which makes it a single point of failure when an attacker gets into that console.

Huntress describes SCKit as a package of 16 files: PowerShell scripts, batch and .cmd files, and configuration data. Microsoft, which says its threat intelligence team confirmed the activity ConnectWise reported, breaks the kit into a decoder, an encrypted bundle, a cookie stealer, a persistence watcher and a component that tries to infect technicians.

Researchers call it worm-like because it was built to jump from an infected endpoint back to the technician who connects to it, and from that technician's console to more endpoints. That design is the scary part. The good news, so far, is that the jump did not work.

### Who found it?

Huntress first observed the activity at about 17:47 UTC on 11 November, according to Huntress and Field Effect. Blackpoint Cyber recovered the loader from attacker infrastructure and decrypted the later stages. Microsoft published its own analysis on 13 November. No source names a threat actor: Huntress refers to "an operator" and Microsoft to "a threat actor".

## How did the SCKit attack unfold?

The campaign ran in two waves, with an earlier wave of rogue ScreenConnect installs in August that Huntress calls similar but does not formally link.

| Date (2026) | Event | Source |
|---|---|---|
| 20-24 Aug | Rogue ScreenConnect clients appear on three unrelated hosts after scam and phishing lures | Huntress |
| 3 Sep | ConnectWise advisory on file-transfer behaviour; suggests disabling the TransferFiles permission | Huntress |
| 8 Sep | CVE-2026-84869 fixed in ScreenConnect 26.6.5 | Huntress |
| 11 Nov, ~17:47 UTC | SCKit hits at least 288 endpoints at 48 organisations in about 90 minutes | Huntress |
| 11 Nov, 22:45 UTC | ConnectWise advisory; five third-party extensions disabled in 400+ partner environments | Huntress, Field Effect |
| 13 Nov, 16:12 UTC | Second wave from new infrastructure: 205 hosts at 41 organisations | Huntress |
| 13 Nov | Microsoft publishes its analysis | Microsoft |

<figure>
  <img src="/assets/images/experimental/sckit-worm-screenconnect-msp-attack-timeline.svg" alt="Timeline of the SCKit worm from the August rogue clients to the second November wave" width="1200" height="675" loading="lazy">
  <figcaption>The November waves came two months after ConnectWise fixed the flaw SCKit tried to use. Data: Huntress, Microsoft.</figcaption>
</figure>

Huntress noticed something odd in the installer it recovered: a marker of the form `c=Exploited<N>`. It saw values of 529 and 809 and says the rising number suggests a counter of successful compromises across the campaign. That is Huntress's interpretation, not a confirmed victim count.

## How did attackers get into ScreenConnect?

Huntress believes the entry point was RMM+, an independently developed ScreenConnect extension. Extensions are add-ons that partners install on their ScreenConnect server to add features.

According to Huntress, RMM+ versions 1.0.31 and 1.0.32 used a shared access key, and if an administrator never set one, the key was blank. An attacker could then pass the check with an empty key. Huntress says RMM+ bypasses ScreenConnect's user accounts, roles and MFA, and that commands in the logs it reviewed had no matching login activity.

ConnectWise's own position, as reported by Field Effect, is that it found no compromise of its infrastructure and no vulnerability in ScreenConnect itself, and that the initial access method was still under investigation. Microsoft repeats that the entry method remains under investigation. So treat RMM+ as the leading theory, not a settled fact.

## How does the SCKit toolkit work?

This is a conceptual walk-through for defenders, drawn from Huntress and Microsoft. It leaves out anything that would help reproduce the attack.

<figure>
  <img src="/assets/images/experimental/sckit-worm-screenconnect-msp-attack-chain.svg" alt="Six-stage SCKit attack chain from ScreenConnect console access to the technician trap" width="1200" height="675" loading="lazy">
  <figcaption>Stages one to five worked; the final technician trap failed in every log Huntress checked. Data: Huntress, Microsoft.</figcaption>
</figure>

### Stage 1 and 2: commands as SYSTEM

With console access, the operator used ScreenConnect's Run Command feature, which executes commands on managed machines with SYSTEM rights. The command checked for an existing ScreenConnect client, silently installed an attacker-supplied installer, and wrote a dropper batch file to the Windows Temp folder.

### Stage 3: a second ScreenConnect client

The installed client looked like the legitimate one but reported to attacker servers. Because it is a separate client, it survives the MSP ending its own session. Field Effect says the commands also stopped the legitimate ScreenConnect client so the rogue one could take its place.

The decoder that fetched the rest of the kit tied each download to the victim machine. Microsoft says it sent the machine's unique Windows ID to the server and used it to derive the decryption key, so an analyst who grabs the bundle on one machine cannot simply replay it elsewhere.

### Stage 4: persistence and defence evasion

Microsoft lists the persistence pieces:

- a folder at `C:\ProgramData\RelayTrap` holding the scripts;
- a machine-wide Run registry value named `RelayTrapLiteAlert`;
- a scheduled task running a watcher called TrapWatch, which polls every 10 seconds as SYSTEM;
- ScreenConnect services set to start automatically;
- Microsoft Defender Antivirus path exclusions for the staged installer files.

One detail matters for responders. Microsoft says the kit's cleanup script re-runs the dropper by default, so "cleaning up" with the attacker's own tool can reinstall it. Field Effect also reports hosts that were reinfected after isolation was lifted.

### Stage 5: stealing console sessions

A cookie is a small token a browser stores to keep you logged in. SCKit searches Chrome, Edge, Opera and Opera GX profiles for `.ASPXAUTH` cookies, the session cookies for ScreenConnect's web console, and can also scan browser memory for them, according to Microsoft. With a valid cookie plus the console's anti-forgery tokens, the operator can act as a logged-in technician without a password or MFA prompt.

### Stage 6: the technician trap

This is the worm part. A component called RelayTrap replaces the ScreenConnect guest process on the endpoint and waits for a technician to connect. When one does, it tries to send a file back through the session and run it on the technician's machine, which is the behaviour CVE-2026-84869 described. Another component, Panel-Lateral, was built to use a stolen console session to push the kit to every endpoint that technician can reach, via ScreenConnect's Shared Toolbox.

## Did SCKit actually spread like a worm?

No, not in anything the researchers could see. Huntress wrote that it had not observed the spread method work and that the console takeover attempt failed in every recovered host log it checked. In the 13 November wave, Huntress saw repeated attempts to run the decoder but no follow-on executions.

Blackpoint Cyber reproduced the attempt against a current client and, as quoted by BleepingComputer, said the client "never requested or ran the payload". Microsoft is careful too: its diagram of the propagation path describes the design, not a confirmed chain of infections. ConnectWise states that the CVE-2026-84869 fix blocks the attempted endpoint-to-technician spread.

That is the honest picture. SCKit was not a self-spreading catastrophe. It was a fast, scripted mass deployment of rogue remote access through an MSP channel, with a worm module that failed against patched clients.

### Was it written with AI?

Huntress said the RelayTrap C# source appears to have been generated by a large language model, as reported by BleepingComputer, and Field Effect says portions of the code appear LLM-assisted. Neither claims the attack itself was run by an AI agent. For campaigns where agents did the work, see our piece on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/).

## Who is affected, and how do you check exposure?

<figure>
  <img src="/assets/images/experimental/sckit-worm-screenconnect-msp-attack-stats.svg" alt="Four headline figures for the SCKit worm campaign including 288 endpoints and 48 organisations" width="1200" height="675" loading="lazy">
  <figcaption>One compromised console path reached dozens of organisations within minutes. Data: Huntress, ConnectWise via Huntress and Microsoft.</figcaption>
</figure>

You are in scope if any of these apply:

- **You run a ScreenConnect server with one of the five extensions.** Field Effect names them as Labtech Plus, RMM Plus, RMM+, RMM Plus Password Link and RMM+ Password Link. ConnectWise disabled them on hosted instances; on-premises partners must disable them manually.
- **Your technicians run clients older than 26.6.5.** Microsoft notes that technician clients must be updated separately from the cloud console, so check each one.
- **You are a customer of an MSP that uses ScreenConnect.** The 288 endpoints were customer machines, not MSP machines. Ask your provider whether it had the extensions installed and what it has checked.

ConnectWise stresses that having an extension installed does not mean you were compromised. About 400 partner environments had at least one installed; Huntress counted 48 affected organisations in the first wave.

## How do you detect SCKit?

Hashes will not carry you far. Microsoft notes that embedded configuration changes the script hashes and that RelayTrap.exe is compiled separately on each host. Hunt on behaviour and artefacts instead.

### ScreenConnect logs

- Run Command and Shared Toolbox activity that hits many endpoints at once, or that has no matching technician login.
- Extension install and configuration records for the five named extensions.
- Guest-side file runs. For the August wave, Huntress said entries for `1.vbs` to `4.vbs` run from the guest process should be treated as suspicious immediately.

### Endpoint artefacts

| Artefact | Where to look | Source |
|---|---|---|
| Second ScreenConnect client | Installed programs, services | Huntress, Field Effect |
| `TrapWatch` scheduled task | Task Scheduler, EDR events | Microsoft, Field Effect |
| `C:\ProgramData\RelayTrap\` | File system | Microsoft, Field Effect |
| `RelayTrapLiteAlert` Run value | HKLM Run key | Microsoft |
| `k` plus 32 hex characters `.ps1` | User Temp folder | Microsoft |
| New Defender path exclusions | Defender exclusion registry key | Microsoft |
| Service named Windows Update Agent running `UpdateConnect.ClientService.exe` | Services | Huntress |

### Network indicators

Microsoft lists domains including `ns[.]mo7sen[.]dev`, `sc[.]payproofkit[.]com` and `cdn007-digitaldownloads[.]com`. Huntress adds `185[.]241[.]211[.]197` and `007[.]from-ak[.]com` from the 11 November activity. Use the Microsoft and Huntress posts for the full, current lists.

Microsoft also publishes Defender XDR hunting queries that search process command lines for strings such as `RelayTrap`, `Panel-Lateral`, `.ASPXAUTH` and `c=Exploited`. Its detection names include `Trojan:PowerShell/RelayPersist.FC!MTB` and `HackTool:Win32/ToolboxRelayUploader`.

### ATT&CK mapping

None of the sources publishes ATT&CK technique IDs. Microsoft maps the activity to tactics only: execution, persistence, defence evasion, credential access and command and control. Read in ATT&CK terms, the behaviour fits remote access software (T1219), scheduled tasks (T1053.005), Run keys (T1547.001), impairing defences (T1562.001) and stealing web session cookies (T1539). That mapping is ours, not the vendors'.

## What should MSPs and customers do now?

Microsoft, Huntress and Field Effect agree on the core steps. In priority order:

1. **Keep the five extensions disabled** and review their install and configuration history. On-premises servers need a manual check.
2. **Update every technician client to ScreenConnect 26.6.5 or later** and verify the version on each machine, not just the console.
3. **Do not investigate over ScreenConnect.** Use EDR live response, WinRM or another tool, and include the technician workstations that connected to affected hosts.
4. **Invalidate sessions and rotate credentials from a clean device.** That means ScreenConnect web sessions, identity provider sessions and API passphrases for any remaining extensions.
5. **Preserve evidence first:** extension records, authentication logs, Run Command and Toolbox history, and endpoint telemetry.
6. **Remove persistence with your own tooling.** Never run the kit's cleanup script. Microsoft warns that removing the rogue client alone does not remove persistence or invalidate stolen sessions.
7. **Verify before reconnecting.** Confirm the rogue client, task, Run value and exclusions are gone, and rebuild any host whose integrity you cannot establish.
8. **Keep an inventory of approved remote access tools** and use application control so an unexpected second ScreenConnect client is blocked or flagged.

## How does SCKit compare with earlier RMM attacks?

RMM tools are a favourite target because one console reaches many networks. We covered a similar pattern in [N-central 4EverAble2Shell](/experimental/n-central-4everable2shell-hotfix-2-exploited/), where hijacked N-able servers were used to push cryptominers, and remote tools also show up in the help-desk social engineering chains described in our [AdaptixC2 article](/experimental/adaptixc2-c2-framework-ransomware-detection/).

<figure>
  <img src="/assets/images/experimental/sckit-worm-screenconnect-msp-attack-waves.svg" alt="Bar chart comparing hosts and organisations hit in the two SCKit waves" width="1200" height="675" loading="lazy">
  <figcaption>The second wave came from new infrastructure two days after the extensions were disabled. Data: Huntress.</figcaption>
</figure>

| | August rogue ScreenConnect wave | SCKit (November) | N-central 4EverAble2Shell |
|---|---|---|---|
| Entry | Scam calls, phishing installer, fake refund form | Third-party extension, per Huntress | Vulnerability in the RMM server |
| Scale | Three incidents | 288 then 205 hosts | 21 hijacked servers |
| Payload | Rogue client, UAC bypass, tunnelling, XMRig | Rogue client, cookie theft, technician trap | Cryptominer |
| Worm behaviour | Pushed chain to connecting hosts, per Huntress | Designed, not observed working | None |
| Fix | Disable TransferFiles; 26.6.5 | Disable extensions; 26.6.5 | Vendor patch |

The thread between them: attackers stop needing a foothold in each victim once they control the tool that already has one.

## What is still unknown?

- **The confirmed entry point.** Huntress points to RMM+; ConnectWise and Microsoft say initial access is still under investigation.
- **Affected versions.** ConnectWise and Microsoft say clients at 26.6.5 or later are protected, but Huntress's key takeaways also list newer builds 26.6.6.9747 and 26.7.6.9783 as affected. The sources do not reconcile this, so check ConnectWise's current bulletin.
- **"No vulnerability" versus a CVE.** Field Effect reports ConnectWise saying no ScreenConnect vulnerability was involved, while the toolkit targeted CVE-2026-84869. These may refer to different parts of the chain, but no source says so.
- **Total victims.** Huntress gives per-wave counts only, and the `Exploited` counter is an inference.
- **Who did it.** No source names an actor or links SCKit firmly to the August activity.

## The bottom line

SCKit did not need its worm to work. A fast script, a trusted RMM channel and possibly one blank access key were enough to put rogue remote access on hundreds of customer machines in minutes. MSPs should treat every third-party extension as part of their attack surface, patch technician clients separately from the console, and never respond to a ScreenConnect incident through ScreenConnect.

## Sources

- Huntress, [SCKit Worm Installs Rogue ScreenConnect Clients and Session Cookie Relays Across Hundreds of Endpoints](https://www.huntress.com/blog/sckit-worm-rogue-screenconnect), 11-13 November 2026
- Microsoft Threat Intelligence, [SCKit abuses ScreenConnect to deploy remote access and target technician sessions](https://www.microsoft.com/en-us/security/blog/2026/11/13/sckit-abuses-screenconnect-deploy-remote-access-target-technician-sessions), 13 November 2026
- Huntress, [Rogue ScreenConnect Installations Across Unrelated Hosts Suggest Worm-Like Activity](https://huntress.com/blog/rogue-screenconnect-installations), September 2026
- BleepingComputer, [New worm-like SCKit malware targets MSPs in ScreenConnect attacks](https://bleepingcomputer.com/news/security/new-worm-like-sckit-malware-targets-msps-in-screenconnect-attacks), 12 November 2026
- Field Effect, [SCKit campaign targets MSP ScreenConnect environments](https://fieldeffect.com/blog/sckit-campaign-targets-msp-screenconnect-environments), 12 November 2026
- The Hacker News, [Rogue ScreenConnect clients spread four-stage malware](https://thehackernews.com/2026/09/rogue-screenconnect-clients-spread-four.html), 7 September 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
