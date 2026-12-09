---
title: "Cobalt Strike License Revoked: Fortra Ships 4.13.1"
short_title: "Cobalt Strike Keys Revoked"
description: "Fortra revoked every Cobalt Strike license key after an 'AI-driven' attack and is moving customers to 4.13.1. What changed, who is affected and what to do."
date: 2026-12-09
order: 348
image: /assets/images/experimental/cobalt-strike-license-revoked-fortra-4-13-1.png
image_alt: "Social card about Fortra revoking every Cobalt Strike license key and releasing version 4.13.1"
tags: [Cobalt Strike, Fortra, license revocation, Cobalt Strike 4.13.1, red team, incident response, supply chain]
tldr:
  - "Fortra revoked every current Cobalt Strike license key in an update published on Monday 7 December 2026, after what it calls an 'AI-driven cybersecurity event'. BleepingComputer first reported it on 8 December."
  - "Fortra took the Cobalt Strike download server offline on 30 November 2026 at 15:38 UTC and disabled external services for Cobalt Strike, Brand Protection, Suspicious Email Analysis and Cloud Email Protection."
  - "Customers must move to Cobalt Strike 4.13.1, which works like 4.13 but only accepts newly issued licenses. Running 4.13 installs keep working until their license expires."
  - "Fortra says it has no evidence that customer information or download packages were affected, but it has not said how the attackers got in, what they touched or what role AI played."
faq:
  - q: "Why did Fortra revoke all Cobalt Strike license keys?"
    a: "Fortra revoked every current key after detecting what it called an AI-driven cybersecurity event that led it to take the Cobalt Strike download server offline on 30 November 2026. It has not explained why a full revocation was needed while also saying customer information was not compromised."
  - q: "What is Cobalt Strike 4.13.1?"
    a: "Cobalt Strike 4.13.1 is an emergency release that Fortra says is functionally the same as 4.13, except that it rejects any 4.13 license and accepts only the new 4.13.1 licenses Fortra is reissuing to customers."
  - q: "Will my Cobalt Strike 4.13 installation stop working?"
    a: "Not immediately. Fortra says a 4.13 installation used for a running engagement keeps working until its 4.13 license expires. Fortra still asks customers to migrate to 4.13.1 as soon as possible."
  - q: "When will customers get new Cobalt Strike license keys?"
    a: "Fortra said its Customer Operations team had started reissuing keys and aimed for all customers to have new 4.13.1 license keys by the end of the week of 7 December 2026."
  - q: "Was Cobalt Strike customer data stolen in the Fortra breach?"
    a: "Fortra says that at this time there is no evidence customer information was compromised and that download packages were not affected. The investigation, supported by an external incident response firm, was still ongoing as of 8 December 2026."
  - q: "Which other Fortra products were affected?"
    a: "Fortra temporarily disabled externally facing services for Brand Protection, Suspicious Email Analysis (SEA) and Cloud Email Protection (CEP) alongside Cobalt Strike. Help Net Security reports that customers of those products will be contacted with guidance."
  - q: "Is the Cobalt Strike download server back online?"
    a: "Yes. Help Net Security updated its report on 8 December 2026 to say Fortra confirmed on its incident status page that the download server was back online, so customers with a new key can download 4.13.1."
  - q: "What did the attackers use AI for in the Fortra attack?"
    a: "Fortra has not said. It describes the incident only as AI-driven, and no outlet has reported how AI was used, how access was gained or who was behind it."
---

Fortra, the company that sells Cobalt Strike to red teams, has invalidated every customer's license key after an attack on its own systems. The vendor behind the best-known attack simulation tool on the market is now the incident.

In an update published on Monday 7 December 2026, Fortra said it had revoked all current Cobalt Strike license keys and is moving every customer to Cobalt Strike 4.13.1, a release that rejects 4.13 licenses, after what it called an "AI-driven cybersecurity event". The incident itself began earlier: Fortra says it took the Cobalt Strike download server offline on 30 November 2026 at 15:38 UTC. The license revocation was first reported on 8 December 2026 by BleepingComputer and then by The Hacker News, Help Net Security and SC Media. Fortra says it has no evidence that customer information or download packages were affected.

* TOC
{:toc}

## What happened to Cobalt Strike?

Fortra detected an intrusion it describes as AI-driven, took the Cobalt Strike download server offline and disabled externally facing services for four products. It then revoked every Cobalt Strike license key and started reissuing new ones tied to a new release, 4.13.1.

Cobalt Strike is a commercial adversary simulation framework. Red teams and penetration testers use it to imitate real attackers inside a client's network. Its main component is Beacon, an implant that runs on a compromised machine and takes instructions from a team server, the operator's command and control (C2) server.

The new development this week is the license revocation. The intrusion and the shutdown of the download server came to light the previous week, according to Help Net Security and The Hacker News, but Fortra's Monday update is what turned a quiet service outage into a story that touches every Cobalt Strike customer.

### Fortra Cobalt Strike incident: key facts

| Item | Detail |
|---|---|
| Vendor | Fortra (owner of Cobalt Strike since 2020) |
| Fortra's description | "AI-driven cybersecurity event" |
| Download server offline | 30 November 2026, 15:38 UTC |
| Services disabled | Cobalt Strike, Brand Protection, Suspicious Email Analysis, Cloud Email Protection |
| License action | All current Cobalt Strike keys revoked |
| New release | Cobalt Strike 4.13.1, rejects 4.13 licenses |
| Customer data | No evidence of compromise, according to Fortra |
| Download packages | Not affected, according to Fortra |
| Investigation | Ongoing, with an external incident response firm |
| First press report | BleepingComputer, 8 December 2026 |

<figure>
  <img src="/assets/images/experimental/cobalt-strike-license-revoked-fortra-4-13-1-timeline.svg" alt="Timeline of the Fortra Cobalt Strike incident from the 30 November server shutdown to license reissue" width="1200" height="675" loading="lazy">
  <figcaption>Ten days passed between the download server going dark and the revocation of every license key. Data: Fortra via BleepingComputer and Help Net Security.</figcaption>
</figure>

## Why did Fortra revoke every Cobalt Strike license key?

Fortra has not given a reason beyond calling the step a precaution. Its statement, as quoted by BleepingComputer, says it is "taking proactive measures out of an abundance of caution."

That leaves an obvious tension. A vendor does not usually force every customer to swap keys and upgrade mid-engagement if nothing sensitive was touched. Fortra says there is no evidence that customer information was compromised. Help Net Security pointed out that Fortra has not explained what part AI played, and the coverage so far does not answer why a full revocation was needed.

### What a Cobalt Strike license key actually controls

To see why revoking keys matters, it helps to know how Cobalt Strike licensing works. Fortra's documentation explains it plainly.

- An authorization file is an encrypted blob that tells Cobalt Strike about your license. The licensed product will not start without a valid one.
- Since version 4.9, authorization files are tied to a specific release. Since 4.10 there are separate files for the client (`cobaltstrike.auth.client`) and the team server (`cobaltstrike.auth.server`).
- The built-in update program requests a fresh authorization file from Fortra's update server. An Auth File Generator site produces files for older versions from a license key.
- The team server checks its license at startup and every day at 10 AM. If the file expires while it runs, it keeps working for a 14-day grace period, then shuts down.

Each license key is also tied to a Customer ID, a 4-byte number that Cobalt Strike embeds in the payload stagers and stages it generates. Fortra's documentation says the last 4 bytes of a stager hold this value, and that the trial version uses 0. Defenders and threat intelligence teams often call this value the watermark.

So a license key is more than a sales record. It is what lets someone pull authorization files and current builds from Fortra, and it ties the payloads they generate to an identity. Revoking every key and tying new ones to a new release cuts off any key that may have been exposed, whether or not Fortra has proof that one was.

## Cobalt Strike 4.13.1: what changes for customers

Cobalt Strike 4.13.1 is the release that makes the revocation work. Fortra describes it as functionally the same as 4.13, except that it rejects any 4.13 license and accepts only new 4.13.1 licenses.

According to Fortra's update, as reported by The Hacker News and Help Net Security:

- Fortra's Customer Operations team has started sending out new license files.
- The goal is that every customer has a new 4.13.1 key by the end of the week of 7 December.
- Customers should migrate to 4.13.1 as early as possible.
- A 4.13 installation used for a running engagement keeps working until its 4.13 license expires.
- Customers of Brand Protection, Suspicious Email Analysis and Cloud Email Protection will be contacted with guidance.

The download server was the main loose end. Help Net Security first reported it was still offline, then added an update on the evening of 8 December 2026 saying Fortra had confirmed on its incident status page that the server was back online. Customers who already have the new key can download 4.13.1 and stop using the older version.

<figure>
  <img src="/assets/images/experimental/cobalt-strike-license-revoked-fortra-4-13-1-response.svg" alt="Four steps Fortra is taking to replace every Cobalt Strike license key with 4.13.1 licenses" width="1200" height="675" loading="lazy">
  <figcaption>Old keys stop working for new installs, but running 4.13 engagements are allowed to finish. Data: Fortra statements via BleepingComputer and The Hacker News.</figcaption>
</figure>

## Who is affected by the Fortra breach?

Three groups need to pay attention, for different reasons.

### Cobalt Strike customers

Every licensed customer is affected because every key was revoked. Red teams mid-engagement on 4.13 can finish their work, but any new install, rebuild or team server move needs a 4.13.1 key. Consultancies that run many team servers will need to plan the switch rather than wait for a license to lapse during a test.

### Customers of Fortra's email and brand products

Brand Protection, Suspicious Email Analysis (SEA) and Cloud Email Protection (CEP) had their externally facing services disabled. These are defensive products: brand monitoring, analysis of reported phishing, and email filtering. An outage there can mean slower phishing triage or gaps in brand takedown work. Fortra has not said whether data in those services was accessed.

### Everyone who defends against Cobalt Strike

Cobalt Strike is also one of the most abused tools in real intrusions, through cracked and leaked copies. Kaspersky's latest figures, covered in our [Q3 2026 exploits report breakdown](/experimental/q3-2026-exploits-report-kaspersky-cobalt-strike/), put it back on top as the C2 framework most used by APT groups. Any incident at the vendor raises the question of whether legitimate builds or keys could leak to criminals. Fortra says download packages were not affected, but defenders should still watch for changes in Cobalt Strike activity.

## How this compares with earlier Cobalt Strike and Fortra incidents

This is not the first time Cobalt Strike's security has made news, and not Fortra's first breach either. The table puts the new incident next to the closest earlier cases.

| Incident | Date | What happened | Impact |
|---|---|---|---|
| Cobalt Strike 4.0 source leak | November 2020 | Decompiled Cobalt Strike 4.0 code with the license check removed was posted on GitHub, as reported by BleepingComputer and Security Affairs | Researchers warned it lowered the barrier for criminals; others saw little short-term change |
| GoAnywhere MFT zero-day (CVE-2023-0669) | February 2023 | Pre-auth RCE in Fortra's file transfer product; Clop claimed data theft from more than 130 organisations | Fortra confirmed some of its MFTaaS instances were breached; CISA added the CVE to KEV |
| Operation Morpheus | June to July 2024 | NCA-led action against unlicensed Cobalt Strike servers | 690 instances targeted, 593 addresses taken down |
| Fortra AI-driven event | November to December 2026 | Download server offline, four product services disabled, all keys revoked | Every customer moved to 4.13.1; no confirmed data loss so far |

<figure>
  <img src="/assets/images/experimental/cobalt-strike-license-revoked-fortra-4-13-1-morpheus.svg" alt="Figures from the 2024 crackdown on cracked Cobalt Strike servers and the drop in unauthorised copies" width="1200" height="675" loading="lazy">
  <figcaption>Fortra spent years shrinking the pool of cracked Cobalt Strike copies, which is why any exposure of real keys would matter. Data: UK NCA (July 2024) and Fortra via The Record (March 2025).</figcaption>
</figure>

### Why the crackdown history matters here

Fortra has invested heavily in shrinking criminal use of its tool. The UK National Crime Agency's Operation Morpheus targeted 690 malicious Cobalt Strike instances at 129 internet providers in 27 countries in 2024, and 593 addresses were taken down. In March 2025, Fortra told The Record that unauthorised copies seen in the wild had dropped 80% and that it had seized and sinkholed more than 200 malicious domains.

A leaked current license key would give an attacker something cracked copies cannot: access to current, legitimately signed builds and fresh authorization files. Revoking every key protects that work, even if Fortra never confirms that a key leaked.

## The AI angle: what is known and what is not

Fortra's own word for the incident is "AI-driven". That is all it has said on the subject.

The timing matters for context. BleepingComputer noted that the disclosure came a week after CISA warned that attackers are using agentic offensive frameworks such as ARTEX, Cairn, PentAGI, HexStrike and CyberStrikeAI against private sector and government networks. We covered that warning in [CISA's alert on agentic offensive frameworks](/experimental/agentic-offensive-frameworks-cisa-alert/), and the FBI's follow-up in our piece on the [FBI AI warning and ARTEX indicators](/experimental/fbi-ai-warning-i-120526-psa-artex-indicators/). The Hacker News also cited GreyNoise data showing about 2,238 attacks from AI offensive frameworks against its honeypots, from 207 IP addresses, over the last 90 days.

None of the sources links any of those frameworks to the Fortra attack. Fortra has not named a tool, an actor or a technique. Treat the "AI-driven" label as Fortra's description, not as evidence of how the intrusion worked.

## How to detect problems related to the Fortra incident

Fortra and the outlets covering the incident have published no indicators of compromise and no MITRE ATT&CK mapping. Detection work therefore splits into checking your own exposure and keeping general Cobalt Strike detection sharp.

### If you hold a Cobalt Strike license

- **License and authorization files.** Inventory every team server and client install, and record which ones still run 4.13 and when their authorization file expires (Help, then System Information, then the "valid to" value).
- **Downloads.** Fortra says packages were not affected. Download 4.13.1 only from Fortra's official download service, and avoid copies passed around between teams or found elsewhere.
- **Key handling.** Check where your old license key was stored: password managers, wiki pages, CI variables, shared drives. Remove it once you have moved to the new key.

### If you defend networks against Cobalt Strike

- **Watermark tracking.** Fortra's documentation says the Customer ID sits in the last 4 bytes of a stager, and the trial uses 0. If your sandbox or threat intelligence platform extracts Beacon configurations, track the watermark values you see. A new value, or a sudden shift in values across samples, is worth noting.
- **Network telemetry.** Proxy, DNS and firewall logs remain the main source for spotting Beacon check-ins: regular, small outbound requests to rare domains, especially from servers.
- **Endpoint telemetry.** EDR process and memory alerts for injected Beacon payloads, named pipes and suspicious child processes of common services still apply. Nothing in this incident changes how Beacon behaves on a host.

If you are comparing frameworks for detection coverage, our [AdaptixC2 detection guide](/experimental/adaptixc2-c2-framework-ransomware-detection/) covers a C2 that has moved from red team use into real intrusions.

## What should defenders and red teams do now?

A prioritised list, most urgent first:

1. **Cobalt Strike customers: get your new key.** Contact Fortra if you have not received a 4.13.1 license, and confirm the people who manage licenses are watching for it.
2. **Plan the move to 4.13.1.** Let running 4.13 engagements finish if you must, but schedule every team server rebuild on 4.13.1, and check expiry dates so no server enters its 14-day grace period mid-test.
3. **Retire the old key everywhere it was stored.** Treat it as invalid and remove it from scripts, notes and secret stores.
4. **Download only from the official service.** Expect phishing and fake "4.13.1" packages that use the incident as a lure, and do not accept builds from unofficial sources.
5. **Brand Protection, SEA and CEP customers: check coverage.** Confirm with Fortra what was paused, what backlog built up and whether any data held in those services is in scope of the investigation.
6. **Threat intelligence teams: watch Cobalt Strike activity.** Track Beacon watermarks and C2 infrastructure for unusual changes over the coming weeks.
7. **Everyone: follow Fortra's status page.** The investigation is open, and the facts above may change.

## Open questions

Several important points are still unanswered in the published sources.

- **What was the AI-driven event?** Fortra has not said whether AI was used for reconnaissance, exploitation, credential theft or something else.
- **How did the attackers get in?** BleepingComputer asked Fortra when the attack was detected, how access was gained and whether data was stolen. Fortra had not answered at the time of reporting.
- **Why revoke every key?** Fortra says there is no evidence customer information was compromised. A full revocation suggests it could not rule out exposure of something tied to licensing, but Fortra has not said so, and that remains an inference.
- **When did Fortra first tell customers?** The Hacker News and Help Net Security say the incident came to light the previous week, but the exact date of Fortra's first public notice is not given in the coverage.
- **What about the other three products?** Brand Protection, SEA and CEP were disabled, but there is no detail on what those services hold or whether any of it was accessed.
- **Who did it?** No source names an actor, and nothing published so far supports an attribution.

## The bottom line

Fortra revoked every Cobalt Strike license key and is moving all customers to 4.13.1 after an attack it calls AI-driven, while saying it has no evidence of customer data loss. Customers should get their new key, plan the upgrade and retire the old one. Everyone else should watch for incident-themed lures and any change in Cobalt Strike activity until Fortra explains what the attackers reached.

## Sources

- [BleepingComputer: Fortra revokes all Cobalt Strike license keys after cyberattack (8 December 2026)](https://www.bleepingcomputer.com/news/security/fortra-revokes-all-cobalt-strike-license-keys-after-cyberattack/)
- [The Hacker News: Fortra Revokes All Current Cobalt Strike License Keys After Reported AI-Driven Cyberattack (8 December 2026)](https://thehackernews.com/2026/12/fortra-revokes-all-current-cobalt.html)
- [Help Net Security: Cobalt Strike licenses revoked by Fortra after security incident (8 December 2026)](https://www.helpnetsecurity.com/2026/12/08/cobalt-strike-license-revoked-security-incident/)
- [SC Media: Fortra revokes Cobalt Strike licenses following AI-driven cyberattack (8 December 2026)](https://www.scworld.com/brief/fortra-revokes-cobalt-strike-licenses-following-ai-driven-cyberattack)
- [Fortra: Cobalt Strike License Authorization Files documentation](https://hstechdocs.helpsystems.com/manuals/cobaltstrike/current/userguide/content/topics/install_authorization-files.htm)
- [Fortra: Cobalt Strike 4.13 release blog](https://www.cobaltstrike.com/blog/cobalt-strike-413-lost-in-translation)
- [UK National Crime Agency: International operation to degrade illegal versions of Cobalt Strike (July 2024)](https://www.nationalcrimeagency.gov.uk/news/national-crime-agency-leads-international-operation-to-degrade-illegal-versions-of-cobalt-strike)
- [The Record: Malicious use of Cobalt Strike down 80% after crackdown, Fortra says (March 2025)](https://therecord.media/malicious-cobalt-strike-use-down)
- [BleepingComputer: Clop ransomware claims it breached 130 orgs using GoAnywhere zero-day (February 2023)](https://www.bleepingcomputer.com/news/security/clop-ransomware-claims-it-breached-130-orgs-using-goanywhere-zero-day/)
- [Security Affairs: The alleged decompiled source code of Cobalt Strike toolkit leaked online (November 2020)](https://securityaffairs.com/110782/hacking/cobalt-strike-source-code.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
