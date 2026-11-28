---
title: "GT13 Check Point Campaign: 24 Firewall Managers Hijacked"
short_title: "GT13 Check Point"
description: "GT13 hijacked 24 Check Point management servers at 22+ organisations using CVE-2026-16232, a patched bug. What GreyNoise found and how to check your own."
date: 2026-11-28
order: 25
image: /assets/images/experimental/gt13-check-point-management-servers-campaign.png
image_alt: "GT13 Check Point campaign: GreyNoise tracked intrusions into 24 Check Point Security Management Servers across 22 organisations"
tags: [GT13, Check Point, CVE-2026-16232, GreyNoise, threat intelligence, firewall security, incident response]
tldr:
  - "GreyNoise reported on 23 November 2026 that an unattributed actor it calls GT13 compromised Check Point Security Management Servers at no fewer than 22 organisations, with confirmed activity from 17 October to 2 November 2026."
  - "Over a Chisel tunnel, GT13 used a CVE-2026-16232 script to run more than 100 management tasks, copying firewall databases and the internal CA and unloading security policies."
  - "CVE-2026-16232 is a SmartConsole authentication bypass that Check Point patched in July 2026 and CISA added to its KEV catalog on 22 July 2026."
  - "GreyNoise believes GT13 used LLMs and agentic systems, but that is its assessment, not a confirmed finding. It expects the campaign is still ongoing."
faq:
  - q: "What is GT13?"
    a: "GT13, short for GreyNoise Threat 13, is GreyNoise's name for an actor that compromised Check Point Security Management Servers at no fewer than 22 organisations in October and November 2026. GreyNoise does not attribute it to any known group or country."
  - q: "What is CVE-2026-16232?"
    a: "CVE-2026-16232 is an authentication bypass in Check Point Security Management and Multi-Domain Management. CISA describes it as letting an unauthenticated remote attacker obtain a login token and sign in through SmartConsole with full administrator rights."
  - q: "Is there a patch for CVE-2026-16232?"
    a: "Yes. Check Point released fixes, mitigations and indicators in July 2026, according to SecurityWeek, and CISA added the flaw to its Known Exploited Vulnerabilities catalog on 22 July 2026."
  - q: "Did GT13 use AI?"
    a: "GreyNoise believes so. It says the actor likely used LLMs and agentic systems for scanning, exploitation and tool development, and suspects a mature AI-enabled offensive apparatus. It has not published proof, and it also saw hands-on-keyboard activity."
  - q: "How do I know if my Check Point management server was compromised?"
    a: "Review management audit logs for unexpected Run Script and bulk certificate tasks, policy unloads and new certificates, check for an unexpected /etc/ld.so.preload entry, and sweep for the IPs and domains GreyNoise published. Check Point's own advisory lists its indicators."
---

The server that manages your firewalls is supposed to be the safest box on the network. For at least 22 organisations this autumn, it was the attacker's base: an actor GreyNoise calls GT13 used Check Point management servers to copy firewall databases, steal internal certificate authorities and unload security policies.

In short: the GT13 Check Point campaign abused CVE-2026-16232, a SmartConsole authentication bypass that was patched and listed by CISA in July 2026, to take control of 24 Check Point Security Management Servers between October and early November. GreyNoise expects it is still running.

## What is GT13?

GT13, or GreyNoise Threat 13, is an unattributed intrusion set that GreyNoise described on 23 November 2026 in a post by Steve Miller. GreyNoise says it has "confirmed attack activity between October 17th and November 2nd, 2026" affecting at least 22 organisations worldwide.

GreyNoise is clear on what it does not know. It writes that it does not attribute GT13 "to any known or publicly tracked threat group at this time" and has no assessment of motive or nation of origin. A domain registration record pointing to Vietnam and working hours that fit UTC+7 are noted, and GreyNoise explicitly treats them as possible coincidence.

## The GT13 Check Point campaign by the numbers

| Item | What GreyNoise reported |
|---|---|
| Organisations affected | At least 22 |
| Check Point management servers involved | 24 |
| Attacker IP addresses | 99, ExpressVPN egress or compromised Check Point devices |
| Evidence collected | 1,400+ sessions, 800+ command lines, 1,200+ files (per SecurityWeek and Security Affairs) |
| Management tasks launched | More than 100 |
| Countries | 17, including the US, UK, Germany, France, India, Australia and China |
| Sectors | Finance, energy, government, transport, mining, engineering, manufacturing |

<figure>
  <img src="/assets/images/experimental/gt13-check-point-management-servers-campaign-by-the-numbers.svg" alt="Four headline figures: at least 22 organisations, 24 management servers, 99 attacker IPs, 17 countries" width="1200" height="675" loading="lazy">
  <figcaption>GT13 reached at least 22 organisations in 17 countries through 24 management servers. Data: GreyNoise.</figcaption>
</figure>

GreyNoise says the campaign does not appear focused on any one region or industry. The 22 versus 24 gap is not explained in the post, and the published IP table is shorter than the 99 in the summary, so treat the counts as approximate.

## How did the attack unfold?

GreyNoise watched the actor through a relay box the actor itself controlled, which is why the timeline is so detailed. As reported by GreyNoise and repeated by Security Affairs:

- **2 October:** the actor took over a Rejetto HFS file server through CVE-2026-61500, rebuilding the server's random-number state to forge an admin session cookie.
- **5 October:** it added an SSH key to the root account on that host.
- **20 October:** it uploaded Nmap and Chisel and turned the box into a reverse proxy, the "hop".
- **20 to 26 October:** a victim machine connected back as a Chisel client. Through the tunnel, a CVE-2026-16232 script ran more than 100 management tasks on several Check Point servers.
- **26 October:** a bulk certificate task hit 24 compromised management servers, with output saved to the hop. One error message showed a `/usr/lib/.libproc.so` entry in `/etc/ld.so.preload`, which GreyNoise says may indicate an implant.
- **2 November:** GreyNoise's visibility ended.

<figure>
  <img src="/assets/images/experimental/gt13-check-point-management-servers-campaign-timeline.svg" alt="Timeline of GT13 activity from the 2 October file server takeover to 2 November" width="1200" height="675" loading="lazy">
  <figcaption>GreyNoise followed the actor from a file server foothold to bulk tasks on 24 management servers. Data: GreyNoise.</figcaption>
</figure>

The management tasks are the alarming part. GreyNoise lists copying the firewall database and internal CA, minting a new certificate named pivot.p12, and unloading security policies, which it says would disable the firewall. With a firewall's CA and configuration, an attacker can map the whole network and potentially impersonate trusted components.

The two news reports differ on one point. SecurityWeek says GT13 issued the 26 October bulk task. Security Affairs, quoting GreyNoise, says GreyNoise never saw the actor send it, suggesting other infrastructure was involved.

## What is CVE-2026-16232?

CVE-2026-16232 is an improper authentication flaw in Check Point Security Management and Multi-Domain Management. CISA's KEV entry says an unauthenticated remote attacker can obtain a login token and sign in through SmartConsole with full administrator privileges.

This is not a new bug. CISA added it to the KEV catalog on 22 July 2026. SecurityWeek reported at the time that Check Point had seen it exploited against "a handful of customers" whose management servers were exposed to the internet without IP restrictions, and had released patches, mitigations and indicators.

GreyNoise says the GT13 script appears to be an adaptation of the public Metasploit module for the same flaw. What GreyNoise has not established is how the 24 servers were first compromised, or whether CVE-2026-16232 was the entry point or only the tool used once inside. Security Affairs, citing The Hacker News, reports that Check Point's Sergey Shykevich said the activity does not represent a new vulnerability and urged customers to patch and restrict management access.

## Did GT13 really use AI?

GreyNoise thinks so, but the claim is an assessment. It writes that it believes "like most modern attacks" the actor used LLMs and agentic systems for scanning, exploitation, tool development and interaction with compromised hosts, and suspects "a mature AI-enabled offensive apparatus". It points to timeline gaps that may reflect a multi-agent setup.

It also saw human operators at the keyboard, and the toolkit is conventional: Nmap, Chisel, Impacket, Paramiko and at least 30 Python scripts for spraying, scanning and exploitation. Headlines calling this an "AI-assisted campaign" go further than the evidence shown. The defensive lesson is the same either way, and our guide to [detecting AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers the behavioural signals that matter in both cases.

## What should Check Point customers do?

1. **Patch CVE-2026-16232 and its July siblings.** Follow Check Point's advisory (sk185169) and confirm every Security Management and Multi-Domain server is on a fixed build.
2. **Take management off the internet.** Restrict SmartConsole and management ports to a small admin network or VPN with IP allow-lists. Check Point said earlier victims were exposed without such restrictions.
3. **Review management audit logs.** Look for Run Script jobs, bulk certificate operations, policy unloads and new certificates you did not create, especially from 2 October onward.
4. **Check the host.** Inspect `/etc/ld.so.preload` and `/root/.ssh/authorized_keys` on management servers, and look for Chisel binaries or unexpected outbound tunnels.
5. **Assume the CA is burned if compromised.** If your server shows signs of GT13, rotate the internal CA, certificates and every credential stored on it, not just the admin password.
6. **Sweep the indicators.** GreyNoise publishes IPs, domains, a HASSH value and user agents. Expect them to age quickly, since most IPs are VPN exits.

Edge devices keep paying off for attackers. Our breakdown of the [Drupal Fail2Install bug](/experimental/drupal-fail2install-cve-2026-132165-explained/) shows the same pattern: a patch exists, and exposed systems still get hit.

## What the report does not tell us

GreyNoise saw the campaign through one relay, so it knows a slice of it. It does not name victims, does not know the initial access route to the Check Point servers, and links to a longer GreyNoise Labs report that was not available when this was written. Check Point has not published a statement on GT13 that we could read directly.

## The bottom line

GT13 did not need a zero-day. It used a four-month-old, KEV-listed bug against firewall management servers that should never have been reachable, and walked away with firewall configs and CAs. If your Check Point management plane is patched and fenced off, GT13 has little to work with; if not, check it today.

## Sources

- GreyNoise, [99 IPs but a C2 ain't one: An Active Intrusion Campaign Against Check Point Security Management Servers](https://www.greynoise.io/blog/check-point-security-management-servers-intrusion-campaign), 23 November 2026
- SecurityWeek, [Check Point Security Management Servers Hacked in AI-Assisted Campaign](https://www.securityweek.com/check-point-security-management-servers-hacked-in-ai-assisted-campaign/), 24 November 2026
- Security Affairs, [GT13: AI-Assisted Hackers Target 22 Organizations Through Check Point Servers](https://securityaffairs.com/203946/hacking/gt13-ai-assisted-hackers-target-22-organizations-through-check-point-servers.html), 25 November 2026
- SecurityWeek, [New Check Point Zero-Day Vulnerability Exploited in the Wild](https://www.securityweek.com/new-check-point-zero-day-vulnerability-exploited-in-the-wild/), July 2026
- CISA, [Known Exploited Vulnerabilities Catalog (Check Point entries)](https://www.cisa.gov/known-exploited-vulnerabilities-catalog?f%5B0%5D=vendor_project%3A1147)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
