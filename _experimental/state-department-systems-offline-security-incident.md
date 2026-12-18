---
title: "State Department Systems Offline: 2nd Incident in 2 Weeks"
short_title: "State Dept Systems Offline"
description: "State Department systems went offline on 17 December 2026 after a 'potential security incident', its second in two weeks, amid the NemesIIS IIS hacking wave."
date: 2026-12-18
order: 504
image: /assets/images/experimental/state-department-systems-offline-security-incident.png
image_alt: "State Department systems offline after a potential security incident during the NemesIIS wave"
tags: [State Department systems offline, State Department hack, NemesIIS, CVE-2026-142748, Microsoft IIS, government breaches, incident response]
tldr:
  - "An internal memo seen by Reuters on 17 December 2026 says some US State Department systems in Washington were taken offline after a 'potential security incident'. The Cyber Incident Response Team is investigating."
  - "The department has not confirmed a hack. An official told ABC News that operations were not majorly disrupted and that no data appears to have been inappropriately accessed."
  - "It is the second State Department incident reported in two weeks, after NBC News reported on 7 December that an embassy payment tool had been breached and shut down."
  - "The department tied its response to NemesIIS (CVE-2026-142748), the Microsoft IIS and .NET Framework flaw patched on 8 December and used against NASA, the Energy Department, the Justice Department and dozens of other government bodies."
faq:
  - q: "Why are State Department systems offline?"
    a: "An internal memo seen by Reuters on 17 December 2026 says some systems were deactivated after a potential security incident and will stay offline while investigation and remediation continue. The department has not said which systems are affected."
  - q: "Was the State Department hacked?"
    a: "Not confirmed. The department told AFP that potentially inappropriate activity was identified, and an official told ABC News that no data appears to have been inappropriately accessed. Reuters could not establish the severity, impact or cause."
  - q: "Is the State Department incident linked to NemesIIS?"
    a: "The department has not said so directly. In its response it pointed to its aggressive patching after the disclosure of the Microsoft IIS flaw known as NemesIIS (CVE-2026-142748), which has been exploited against many US government servers since 9 December 2026."
  - q: "What was the earlier State Department breach?"
    a: "NBC News reported on 7 December 2026 that a State Department payment tool used by US embassies worldwide had been breached about two weeks earlier and shut down. Other outlets identify it as SHIFTS. It is not known whether the two incidents are connected."
  - q: "Which other US agencies were hit in the IIS hacking wave?"
    a: "Reuters reported NASA, the Department of Energy and the US Patent and Trademark Office, plus the National Park Service, Oak Ridge National Laboratory, the Nevada National Security Site, federal courts and state and local agencies. The Justice Department confirmed on 16 December that it was hit."
  - q: "What is NemesIIS?"
    a: "NemesIIS is the name for CVE-2026-142748, a CVSS 9.8 pre-authentication remote code execution flaw in Microsoft IIS with classic ASP.NET on .NET Framework 3.5 and 4.6.2 to 4.8.1. A single crafted HTTP request can run code with the web application's permissions."
  - q: "What should organisations running IIS do now?"
    a: "Install the 8 December .NET Framework update and the 10 December Windows updates, restart, hunt for unknown ASPX web shells, review HTTPERR logs, and rotate ASP.NET machine keys even if nothing suspicious is found, as CISA and Infrawatch advise."
---

The US State Department has switched off part of its own network and will not say why in plain words. An internal memo seen by Reuters on Thursday 17 December 2026 says some systems in Washington were taken offline after a "potential security incident", and they will stay dark while investigators work.

The short answer: State Department systems are offline because the department's Cyber Incident Response Team is investigating possible unauthorised activity, but the department has not confirmed a hack, named the systems, or said whether data was taken. Reuters first reported the memo on 17 December in an exclusive by Raphael Satter and Humeyra Pamuk, and ABC News, AFP and others followed the same day.

The timing matters. This is the second State Department incident reported in two weeks, and it lands in the middle of the NemesIIS hacking wave, in which attackers exploited a Microsoft IIS flaw against NASA, the Energy Department, the Justice Department and dozens of state and local bodies. This article sets out what is confirmed, what is not, and what anyone running IIS should do now.

* TOC
{:toc}

## Why are State Department systems offline?

According to Reuters, the memo says the systems were deactivated following a potential security incident and will remain so "while investigation and remediation activities are underway". The Cyber Incident Response Team, the department's in-house unit for handling cyber events, is leading the investigation.

What the memo does not say is just as important. Reuters could not establish the severity, impact or cause of the intrusion. ABC News reported that it is not clear which systems are affected or when they will be fully restored. Gulf News, drawing on AFP and Reuters, lists further unknowns: whether an attack actually succeeded, whether sensitive information was exposed, and whether the incident is linked to the earlier payment system breach.

### What the State Department has said

The department's public lines are careful and do not confirm a breach:

- **To AFP:** a statement said "potentially inappropriate activity was identified" and that the department had proactively protected sensitive information.
- **To ABC News:** an official familiar with the matter said the incident had not majorly disrupted the department's functioning and that no data appears to have been inappropriately accessed.
- **On Fox News:** spokesman Tommy Pigott did not confirm an incident on "America Reports". He said actors around the world try to breach the department's systems and that it is constantly adapting to new threats.
- **On patching:** the department told Reuters that after the disclosure of the Microsoft IIS vulnerability it was "extremely aggressive in patching" and added security measures. ABC quotes a spokesperson naming the flaw as NemesIIS.

Read together, these statements describe a precautionary shutdown after suspicious activity, with the department stressing its patching record. They do not rule out a compromise, and they do not confirm one.

## Is this the second State Department hack in December?

It is the second reported incident, though the first is the only one described as a breach. NBC News reported on 7 December 2026, in a story by Abigail Williams citing two people familiar with the incident, that a State Department payment tool used to send money worldwide had been breached about two weeks earlier and shut down.

BeInCrypto, in a piece syndicated by Yahoo, identifies that tool as SHIFTS, a platform embassies use for payroll, housing and other expenses for diplomats and some staff from other agencies. It says officials patched the flaw and kept payments moving through a workaround. AFP was told by a State official that alternative arrangements let processing continue at the required speed.

No source links the payment tool breach to the 17 December shutdown. For a fuller account of the payment tool story and the Pentagon incidents reported alongside it, see our article on [Cyber Command hacked and Pentagon development taken offline](/experimental/cyber-command-hacked-pentagon-software-offline/).

## What is NemesIIS, the flaw behind the wave?

NemesIIS is the name researchers gave to CVE-2026-142748, a pre-authentication remote code execution flaw in Microsoft Internet Information Services (IIS) with classic ASP.NET. Remote code execution means an attacker can run their own commands on the server; pre-authentication means they do not need to log in first.

Microsoft's record lists it as a .NET Framework remote code execution vulnerability with a CVSS 3.1 score of 9.8 (critical), released on 8 December 2026. On 9 December Microsoft updated the record to say it had reliable evidence of attacks. CISA says it affects .NET Framework 3.5, 4.6.2, 4.7, 4.7.1, 4.7.2, 4.8 and 4.8.1, depending on the Windows release. Searchlight Cyber, which found the bug with OpenAI and reported it to Microsoft on 2 December, says it works against a default IIS install from Windows Server 2012 to Windows Server 2025 with a single HTTP request.

This explains why outlets describe the same flaw two ways. ABC calls it a .NET framework flaw and Reuters calls it an IIS flaw; both are correct, because the bug lives in the ASP.NET runtime that IIS hosts. Reuters dates the disclosure to 9 December, while Microsoft's record shows publication on 8 December US time. For the technical background, read our explainer on [NemesIIS CVE-2026-142748 and default IIS remote code execution](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/).

### A second IIS flaw in the same week

CISA's alert, last revised on 14 December, also covers CVE-2026-105519, an IIS path-equivalence bypass leading to remote code execution that CISA added to its Known Exploited Vulnerabilities (KEV) catalog on 10 December. The KEV catalog is CISA's list of flaws with confirmed exploitation, which US federal agencies must fix by set deadlines. Defenders patching for NemesIIS need the 10 December Windows updates as well.

## How the government hacking wave unfolded

The State Department memo is the latest entry in a fast timeline. Exploitation began within a day of the patch, and confirmed government victims have followed almost daily.

<figure>
  <img src="/assets/images/experimental/state-department-systems-offline-security-incident-timeline.svg" alt="Timeline from the NemesIIS patch on 8 December to the State Department memo on 17 December." width="1200" height="675" loading="lazy">
  <figcaption>Nine days separate Microsoft's patch from the State Department shutdown. Data: Microsoft, CISA, Infrawatch, Reuters.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 8 Dec | Microsoft releases the NemesIIS fix | MSRC |
| 9 Dec | Microsoft confirms attacks; CISA adds CVE-2026-142748 to KEV | MSRC, CISA |
| 9-10 Dec | One actor plants web shells on 81 US government servers in under 13 hours | Infrawatch |
| 10 Dec | CISA adds second IIS flaw CVE-2026-105519 to KEV | CISA |
| 14 Dec | Reuters reports NASA, Energy Department and USPTO were hit | Reuters |
| 16 Dec | Justice Department confirms a legacy alert system was breached | Reuters, TechTimes |
| 17 Dec | State Department memo: systems offline after potential incident | Reuters |

### What Infrawatch saw in 13 hours

London-based Infrawatch published the most detailed account of one actor's campaign on 11 December. It says the actor's first working web shell, on a city server, appeared at 13:24 UTC on 9 December, and that by 02:09 UTC on 10 December working web shells sat on 81 US government servers. A web shell is a small script uploaded to a web server that lets an attacker run commands on it through ordinary web requests.

<figure>
  <img src="/assets/images/experimental/state-department-systems-offline-security-incident-infrawatch-stats.svg" alt="Infrawatch figures: 81 government servers, 65 entities, 31 under full control, 1,386 military servers tried." width="1200" height="675" loading="lazy">
  <figcaption>Most of the actor's attempts on military servers failed, but civilian government servers fell fast. Data: Infrawatch.</figcaption>
</figure>

Infrawatch counted 65 government entities across those 81 servers, with full system control on 31 of them, reached through public privilege escalation tools it names as EfsPotato and PrintSpoofer. Attempts on at least 1,386 US military servers all failed. Infrawatch assesses that the actor, described as Chinese-speaking, almost certainly used ARTEX or a fork of it. ARTEX is an open-source framework that uses AI models to automate penetration testing. Infrawatch does not name any US victim agency, and nothing it published connects this actor to the State Department.

<figure>
  <img src="/assets/images/experimental/state-department-systems-offline-security-incident-servers-by-level.svg" alt="Bar chart of compromised servers: 54 local, 16 state and 11 federal government servers." width="1200" height="675" loading="lazy">
  <figcaption>Local government took two thirds of the compromised servers in Infrawatch's data. Data: Infrawatch Table 1.</figcaption>
</figure>

We covered that report in depth in [NemesIIS and ARTEX: 81 US government servers in 13 hours](/experimental/nemesiis-artex-us-government-servers-infrawatch/).

## Who else has been hit?

Reuters, in a story syndicated by Korea JoongAng Daily on 15 December, said data it reviewed showed about 80 victims. It named NASA, the Department of Energy, the US Patent and Trademark Office, the National Park Service, Oak Ridge National Laboratory and the Nevada National Security Site, along with federal courts, a Mississippi health department, a New Mexico environment department and the Kentucky state government. Reuters said SOCRadar, Hudson Rock and Infrawatch found the activity because two hackers accidentally exposed their own data online, and that Hudson Rock and SOCRadar put potential victims from those two above 300.

The agency responses vary:

- **USPTO** said it detected a "deliberate intrusion", with very limited impact and no evidence sensitive data was compromised.
- **Energy Department** said it was aware of the vulnerability, was assessing the activity and had secured its systems.
- **NASA** said it does not generally comment on specific vulnerability reports. Reuters said the hackers' data indicated stolen credentials and mailbox files.
- **Kentucky** said it detected malicious activity and isolated the server.
- **Justice Department** confirmed on 16 December that a legacy system already scheduled for decommissioning was breached. See [our Justice Department hack breakdown](/experimental/justice-department-hack-emergency-alert-system-nemesiis/).

Reuters also cited a Wall Street Journal report that close to 40 state unemployment insurance systems were affected, according to a federal official, after the Labor Department's inspector general said sites went offline in at least eight states. Our earlier [unemployment cyberattack coverage](/experimental/unemployment-cyberattack-17-states-ai-attacks/) tracks that thread. Wiz, in a 15 December blog post cited by Reuters, called the IIS flaw one of the most widely exploited in recent memory.

## How does this compare with earlier State Department incidents?

The 17 December shutdown is not yet a confirmed breach, which sets it apart from the payment tool incident and from the confirmed victims in the same wave.

| Incident | First reported | Confirmed breach? | Known impact |
|---|---|---|---|
| Embassy payment tool (SHIFTS) | 7 Dec 2026, NBC News | Reported by sources; department says it patched | Tool shut down, workaround in place |
| Systems offline in Washington | 17 Dec 2026, Reuters | No; "potential security incident" | Unnamed systems offline; official says no data accessed |
| Justice Department alert system | 16 Dec 2026, Forbes and Reuters | Yes | Legacy system offline; data theft claimed by researchers, not confirmed |
| USPTO | 14-15 Dec 2026, Reuters | Yes, "deliberate intrusion" | Very limited, per USPTO |

The pattern is consistent across the wave: agencies take systems offline quickly, confirm little, and point to patching. That is reasonable incident handling, but it leaves the public relying on researchers' data for scope.

## Who is affected and how do you check exposure?

Anyone running internet-facing IIS servers with classic ASP.NET on .NET Framework is in scope for NemesIIS, not only government. Infrawatch estimated on 11 December about 510,000 internet-facing IIS servers running classic ASP.NET, about 110,000 of them in the US, and noted that version numbers alone cannot confirm whether a server is vulnerable.

To check exposure:

1. List every IIS host, including old and forgotten ones; several victims in this wave were legacy systems.
2. Confirm the installed .NET Framework version and whether the 8 December update and the 10 December Windows updates are applied and the host restarted.
3. Identify third-party applications built on ASP.NET; Microsoft says they can be affected through the same runtime compilation path.
4. Treat any server that was unpatched and internet-facing on 9 or 10 December as potentially compromised until checked.

## How do you detect NemesIIS exploitation?

CISA and Infrawatch publish concrete detection guidance. Patching does not remove a web shell installed before the update, so hunting is required even on patched hosts.

<figure>
  <img src="/assets/images/experimental/state-department-systems-offline-security-incident-response-checklist.svg" alt="Five-step checklist for IIS owners: patch, hunt web shells, watch w3wp.exe, read HTTPERR logs, rotate keys." width="1200" height="675" loading="lazy">
  <figcaption>Patching closes the door; the other four steps find anyone already inside. Based on CISA and Infrawatch guidance.</figcaption>
</figure>

### Log sources and behaviours

- **HTTPERR logs:** CISA advises reviewing WAF, reverse proxy, IIS and HTTP.sys error logs for encoded quotation marks, Unicode punctuation variants or line separators in URL paths. Infrawatch notes that requests rejected by patched servers appear in HTTPERR, not the site log.
- **w3wp.exe behaviour:** Infrawatch advises investigating the IIS worker process for unexpected file writes, outbound connections or child processes such as command shells.
- **Web folders:** look for ASPX files that are not part of the application, including hidden ones, and for unfamiliar extensions such as .q7x registered in the application config.

### Indicators Infrawatch published

Infrawatch lists a user agent string from the public proof-of-concept harness, an X-NemesIIS response header set on successful injection, web shell names in the form g followed by ten hex characters with an .aspx extension, and small log files left in the temp folder. It also publishes SHA-256 hashes for the loader, payload and PrintSpoofer copies. Use the [full indicator list on Infrawatch's blog](https://infrawatch.com/blog/artex-us-government-servers-nemesiis) rather than a copy.

### Related ATT&CK techniques

The sources do not publish an ATT&CK mapping. Based on the behaviour they describe, the closest MITRE ATT&CK techniques are Exploit Public-Facing Application (T1190), Server Software Component: Web Shell (T1505.003) and Exploitation for Privilege Escalation (T1068). Treat this mapping as our interpretation, not the vendors'.

## What should defenders do now?

In priority order, drawn from CISA's alert and Infrawatch's guidance:

1. **Patch every IIS host.** Install the 8 December .NET Framework update and the 10 December Windows and Windows Server updates, restart, and verify the version. Start with internet-facing servers, including default configurations.
2. **Hunt before you trust.** Search web roots for unknown ASPX and .q7x files and review w3wp.exe process and network activity back to 9 December.
3. **Rotate ASP.NET machine keys** after patching, then restart IIS. Infrawatch advises doing this whether or not a web shell was found, because its web shell could extract those keys.
4. **Review HTTPERR and WAF logs** for the encoded characters CISA describes.
5. **Use WAF rules only as a stopgap.** CISA calls them a temporary compensating control, not a fix, and Infrawatch saw 23 harness variants built to get past WAFs and load balancers.
6. **Decommission what you do not need.** Several confirmed victims, including the Justice Department system, were legacy services. Disable unused IIS features and retire old hosts.
7. **Plan for precautionary shutdowns.** The State Department and SHIFTS cases show the value of a tested workaround for critical services before you need to pull them offline.

## Open questions

- **Which State Department systems are offline?** No source names them, and there is no restoration date.
- **Was there a breach at all?** The department speaks of potentially inappropriate activity; an official says no data appears to have been accessed. Reuters could not establish the cause.
- **Is NemesIIS the entry point?** The department raised its IIS patching in response to questions, but has not said the incident involved that flaw.
- **Is it linked to the payment tool breach?** Gulf News notes that this is unknown, and nobody has claimed a link.
- **How many victims overall?** Counts range from about 80 in Reuters' data and 81 servers in Infrawatch's to more than 300 potential victims per Hudson Rock and SOCRadar, and close to 40 unemployment systems per the WSJ's source.
- **Who is behind it?** Infrawatch describes a Chinese-speaking actor using ARTEX for its part of the wave. No government body has attributed any of these incidents, including the State Department one.

## The bottom line

The State Department took systems offline on 17 December 2026 after a potential security incident, its second reported problem in two weeks, and it has confirmed nothing beyond suspicious activity and aggressive patching. The incident sits inside a wave in which a single IIS flaw reached NASA, the Energy Department and the Justice Department within days of its patch. If you run IIS, patching is only step one: hunt for web shells and rotate machine keys now.

## Sources

- [Reuters via Yahoo News: US State Department takes some systems offline following 'potential security incident,' internal memo shows (17 December 2026)](https://www.yahoo.com/news/articles/exclusive-us-state-department-takes-173215575.html)
- [The Korea Times (Reuters): US State Department takes some systems offline (18 December 2026)](https://www.koreatimes.co.kr/world/20261218/us-state-department-takes-some-systems-offline-following-potential-security-incident-internal-memo-shows)
- [ABC News: Multiple systems offline at State Department amid cybersecurity concerns (17 December 2026)](https://abcnews.com/Politics/multiple-systems-offline-state-department-amid-cybersecurity-concerns/story?id=139020113)
- [Gulf News: US State Department takes systems offline after security incident (17 December 2026)](https://gulfnews.com/world/americas/us-state-department-takes-systems-offline-after-security-incident-1.500787931)
- [BeInCrypto via Yahoo News: US State Department takes systems offline after possible breach (18 December 2026)](https://www.yahoo.com/news/us/articles/us-state-department-takes-systems-000840321.html)
- [NBC News: State Department payment tool shuts down after hack, sources say (7 December 2026)](https://www.nbcnews.com/politics/national-security/state-department-payment-tool-shuts-hack-sources-say-rcna613305)
- [Korea JoongAng Daily (Reuters): NASA, Energy Department hit in AI-powered Microsoft IIS hacking wave (15 December 2026)](https://www.koreajoongangdaily.com/world/ai-hacking-wave-hits-nasa-energy-department-us-patent-office/13023836)
- [TechTimes: Microsoft IIS vulnerability linked to cyberattacks on US government agencies (17 December 2026)](https://techtimes.com/articles/332712/20261217/microsoft-iis-vulnerability-linked-cyberattacks-us-government-agencies.htm)
- [Microsoft Security Response Center: CVE-2026-142748](https://msrc.microsoft.com/update-guide/vulnerability/CVE-2026-142748)
- [CISA: Critical vulnerabilities impacting ASP.NET and .NET Framework require immediate patching (10 December 2026)](https://www.cisa.gov/news-events/alerts/2026/12/10/critical-vulnerability-impacting-aspnet-and-net-framework-requires-immediate-patching)
- [Infrawatch: Chinese-speaking ARTEX actor gains access to over 80 US government servers (11 December 2026)](https://infrawatch.com/blog/artex-us-government-servers-nemesiis)
- [Searchlight Cyber: NemesIIS, pre-authentication RCE in Microsoft IIS and ASP.NET Framework (8 December 2026)](https://www.slcyber.io/research/nemesiis)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
