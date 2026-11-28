---
title: "Danfoss AK-SM 800A Flaws: 3 in KEV, 1 Still Unpatched"
short_title: "Danfoss AK-SM 800A"
description: "Danfoss AK-SM 800A vulnerabilities sit behind Europe's supermarket fridge attacks. CISA added 3 to KEV, and a 9.8 CVSS flaw still has no patch. What to do now."
date: 2026-11-28
order: 45
image: /assets/images/experimental/danfoss-ak-sm-800a-vulnerabilities-kev.png
image_alt: "Danfoss AK-SM 800A vulnerabilities in supermarket refrigeration controllers, three now in CISA KEV"
tags: [Danfoss AK-SM 800A, CVE-2026-129713, CISA KEV, ICS security, refrigeration controllers, vulnerability management, Shahid Kaveh]
tldr:
  - "On 25 November 2026 CISA added three Danfoss AK-SM 800A flaws (CVE-2023-25914, CVE-2023-25915, CVE-2025-41450) to its Known Exploited Vulnerabilities catalog."
  - "A day earlier CISA published ICSA-26-328-03 for CVE-2026-129713, a pre-auth stack overflow rated CVSS 9.8 in firmware 5.4.0 and earlier. Danfoss says the fix will come in 5.5.x, with no date."
  - "The controllers were the target of the October attacks on French supermarkets, which France attributes to the IRGC-linked Shahid Kaveh unit, but no source ties a specific CVE to those attacks."
  - "Sekoia counted more than 2,700 internet-exposed Danfoss systems, about 1,700 of them in France. Taking them off the internet is the fix that works today."
faq:
  - q: "What is the Danfoss AK-SM 800A?"
    a: "The AK-SM 800A series (models such as the 820A, 850A and 880A) are Danfoss system managers that monitor and control refrigeration, typically in supermarkets. They expose a web interface for remote administration, which is what attackers reached in the 2026 attacks."
  - q: "Which Danfoss AK-SM 800A vulnerabilities are in CISA KEV?"
    a: "CISA added three on 25 November 2026: CVE-2023-25914 (path traversal), CVE-2023-25915 (improper input validation) and CVE-2025-41450 (improper authentication). CISA lists them based on evidence of active exploitation."
  - q: "Is there a patch for CVE-2026-129713?"
    a: "Not yet. CISA's advisory ICSA-26-328-03 says the fix will ship in AK-SM 800A software version 5.5.x, and no release date has been given. Until then Danfoss and CISA advise removing devices from the internet, using a VPN for remote access, running Strict Mode and setting strong unique passwords."
  - q: "Were Danfoss controllers used in the French supermarket attacks?"
    a: "Yes. Sekoia and BleepingComputer report that Danfoss refrigeration controllers were tampered with on 11 to 12 October 2026, and France attributed that wave to the IRGC-linked Shahid Kaveh unit. Sekoia could not confirm which vulnerability, if any, was used, and found exposed controllers with outdated firmware and weak passwords were the main problem."
  - q: "How do I check if my Danfoss controller is exposed?"
    a: "Check whether the controller's web interface answers from the public internet, review firewall rules for inbound access to it, and look in its logs and configuration for unexpected changes to setpoints, defrost cycles, alarm thresholds or user accounts."
---

Someone turned supermarket freezers into ovens across France in one October night, and a month later the US government confirmed attackers are exploiting the controllers that run them. On 25 November 2026 CISA added three Danfoss AK-SM 800A vulnerabilities to its Known Exploited Vulnerabilities (KEV) catalog, one day after warning of a fourth, rated 9.8, that has no patch.

In short: the Danfoss AK-SM 800A vulnerabilities let remote attackers reach refrigeration controllers that should never have been on the internet, and the only complete fix available today is to take them off it.

## What are the Danfoss AK-SM 800A vulnerabilities?

The AK-SM 800A is a family of Danfoss system managers (the 820A, 850A and 880A, per BleepingComputer) that supervise refrigeration in supermarkets and cold stores. Four CVEs now matter for defenders:

| CVE | Weakness | Status | Source |
|---|---|---|---|
| CVE-2023-25914 | Path traversal | In CISA KEV since 25 Nov 2026 | CISA |
| CVE-2023-25915 | Improper input validation | In CISA KEV since 25 Nov 2026 | CISA |
| CVE-2025-41450 | Improper authentication ("code of the day" bypass, per Sekoia) | In CISA KEV since 25 Nov 2026 | CISA, Sekoia |
| CVE-2026-129713 | Stack-based buffer overflow (CWE-121), CVSS 3.1 9.8, CVSS 4.0 9.3 | No patch; not in KEV | CISA ICSA-26-328-03 |

CISA added the first three "based on evidence of active exploitation", but its alert does not say where or by whom. The KEV batch also included the Mitel and Xen Orchestra flaws we covered in [Mitel MiCollab CVE-2026-133323](/experimental/mitel-micollab-cve-2026-133323-awv-exploited/) and [Xen Orchestra CVE-2026-133469](/experimental/xen-orchestra-cve-2026-133469-auth-bypass-detection/).

## What is CVE-2026-129713?

It is a pre-authentication stack overflow in a CGI handler of the AK-SM 8xxA web server, affecting firmware 5.4.0 and earlier. CISA says crafted HTTP or HTTPS POST requests corrupt memory and restart the web server, and that code execution with web server privileges is hypothetically possible. No login is needed.

Carlo Meijer of Midnight Blue reported it. According to Hive Security's summary of Midnight Blue's 11 November write-up, the researchers actually found six pre-auth overflows in firmware 5.3.2, and described a device with no stack canaries, no PIE, services running as root and no secure boot. CISA has not said which of the six CVE-2026-129713 covers.

Danfoss says a fix will arrive in software 5.5.x and that future releases will remove the option to disable Strict Mode. No date has been given. CISA states that no public exploitation of this specific CVE has been reported to it.

## What happened to the supermarkets?

On the night of 11 to 12 October 2026, attackers changed settings on refrigeration controllers in French stores. BleepingComputer reports that French authorities counted more than 700 retail locations targeted and at least 15 fires, with victims named by CERT-FR including Carrefour, Leclerc, Intermarché and Coopérative U. Sekoia says attackers automatically changed temperature setpoints, defrost cycles and alarm thresholds, which delayed detection by staff for hours.

A second wave followed on 1 to 2 November. BleepingComputer counts at least 115 stores in seven countries; Sekoia says around a dozen countries were hit. That same night, Sekoia reports, cold rooms at three French Blood Establishment sites were set to 110°C before staff stepped in.

<figure>
  <img src="/assets/images/experimental/danfoss-ak-sm-800a-vulnerabilities-kev-timeline.svg" alt="Timeline of the Danfoss controller attacks from 11 October 2026 to the CISA KEV listing on 25 November" width="1200" height="675" loading="lazy">
  <figcaption>Six weeks separated the first supermarket attacks from CISA's KEV listing, and the newest flaw still has no fix.</figcaption>
</figure>

## Who is behind the attacks?

On 9 November France's foreign ministry attributed the October wave to Shahid Kaveh, a unit it links to the IRGC's electronic and cyber centre, according to BleepingComputer. France has not attributed the November wave. Sekoia says the French attribution is consistent with its own private hypothesis and that both waves may have been run by the same actor, but it found no technical indicators linking the November wave to the Iranian cluster. Hive Security cites SentinelOne saying attribution across the waves is unresolved.

## Were these CVEs used in the attacks?

Nobody has shown that. This is the part most headlines blur.

Sekoia could not confirm that CVE-2025-41450 was used in October. It found exposed controllers running outdated firmware, plus password spraying against admin accounts with the password "12345" on its honeypots. On 1 November its honeypots caught an attempt to rename the full-admin user account, which Sekoia says abused a non-public flaw, not a known CVE. BleepingComputer also says Copeland/Dixell XWEB controllers were hit in France; Sekoia left those out of its scope.

So the honest summary is: exploitation of AK-SM 800A flaws is confirmed by CISA, the supermarket attacks are confirmed by France, and the link between a specific CVE and a specific store has not been published.

## How exposed are these controllers?

Sekoia, using Censys data, counted more than 2,700 Danfoss systems reachable from the internet on 11 October, about 1,700 of them in France. By the afternoon of 12 October roughly half of the French ones had disappeared from the internet, which Sekoia reads as victims pulling them offline. Hive Security reports that Germany's BSI found a low three-digit number still directly reachable in Germany alone.

<figure>
  <img src="/assets/images/experimental/danfoss-ak-sm-800a-vulnerabilities-kev-numbers.svg" alt="Four figures: three Danfoss CVEs in KEV, CVSS 9.8, over 2,700 exposed systems, about 1,700 in France" width="1200" height="675" loading="lazy">
  <figcaption>Most of the risk comes from exposure: thousands of controllers answered on the open internet when the attacks began.</figcaption>
</figure>

Internet-facing management planes keep failing the same way, as the [GT13 Check Point campaign](/experimental/gt13-check-point-management-servers-campaign/) showed for firewall managers.

## What should defenders do about Danfoss AK-SM 800A vulnerabilities?

1. **Take controllers off the internet.** This is the first item in Danfoss's and CISA's mitigations and the only one that covers the unpatched CVE-2026-129713.
2. **Use a VPN or protected remote-access path** for service contractors instead of a public IP or port forward.
3. **Run Strict Mode** on every device. Hive Security notes it has been the default since firmware 4.0, so check nobody turned it off.
4. **Replace default and weak passwords**, especially on admin and Supervisor accounts, which Sekoia saw being sprayed.
5. **Update firmware** to the latest available release now, and plan for 5.5.x when Danfoss ships it.
6. **Monitor configuration changes.** Alert on changes to setpoints, defrost cycles, alarm thresholds and user accounts, because those were the attackers' levers.
7. **Hunt in web logs** for unauthenticated requests to /xml.cgi, the endpoint Sekoia's honeypots saw probed, and for login attempts from unfamiliar addresses.

Federal agencies are bound by BOD 26-04 to prioritise KEV entries on public-facing assets. Everyone else running these controllers should treat the KEV listing as the same deadline.

## The bottom line

Three Danfoss AK-SM 800A vulnerabilities are now officially exploited, a fourth rated 9.8 has no patch, and the controllers were the target of attacks that started fires in French supermarkets. Which bug opened which door is still unknown, but every source agrees on the door itself: a refrigeration controller reachable from the internet. Close that first.

## Sources

- CISA, [CISA Adds 10 Known Exploited Vulnerabilities to Catalog](https://www.cisa.gov/news-events/alerts/2026/11/25/cisa-adds-10-known-exploited-vulnerabilities-catalog), 25 November 2026
- CISA, [ICSA-26-328-03: Danfoss AK-SM 8xxA Series](https://www.cisa.gov/news-events/ics-advisories/icsa-26-328-03), 24 November 2026
- Sekoia TDR, [The cold chain on fire: unpatched Danfoss controllers exploited](https://www.sekoia.com/blog/the-cold-chain-on-fire-unpatched-danfoss-controllers-exploited), 10 November 2026
- BleepingComputer, [CISA warns of critical unpatched flaw in Danfoss refrigeration controllers](https://www.bleepingcomputer.com/news/security/cisa-warns-of-critical-unpatched-flaw-in-danfoss-refrigeration-controllers/), 25 November 2026
- BleepingComputer, [France blames Iranian hackers for supermarket attacks that sparked fires](https://www.bleepingcomputer.com/news/security/france-blames-iranian-hackers-for-supermarket-attacks-that-sparked-fires/), 9 November 2026
- Hive Security, [Six Danfoss zero-days, one CVE, and a fix that has not shipped](https://hivesecurity.gitlab.io/blog/danfoss-ak-sm-8xxa-cve-2026-129713-unpatched-response/), 25 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
