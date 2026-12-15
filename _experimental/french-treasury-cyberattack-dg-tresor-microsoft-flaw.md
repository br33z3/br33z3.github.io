---
title: "French Treasury Cyberattack: One Night, One Microsoft Flaw"
short_title: "French Treasury Hack"
description: "The French Treasury cyberattack hit DG Trésor overnight on 9-10 December 2026 via an unnamed Microsoft flaw. What is known, the suspect IIS bugs, what to check."
date: 2026-12-15
order: 405
image: /assets/images/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw.png
image_alt: "French Treasury cyberattack timeline showing the DG Trésor intrusion of 9 to 10 December 2026"
tags: [French Treasury, DG Trésor, Bercy, cyberattack, Microsoft IIS, NemesIIS, government breach]
tldr:
  - "France's Economy Ministry says an attacker got into the IT system of the Direction générale du Trésor (DG Trésor, the French Treasury) during the night of 9 to 10 December 2026 by exploiting a recent critical flaw in a Microsoft application."
  - "The ministry has not named the product or the CVE. Some services were taken offline as a precaution, no data theft has been confirmed, and no group has claimed the attack."
  - "The intrusion landed in the same 48 hours as mass exploitation of the Microsoft IIS and ASP.NET flaw NemesIIS (CVE-2026-142748) and an emergency IIS patch for CVE-2026-105519, but no source has confirmed which bug was used."
  - "Anyone running internet-facing IIS should confirm the 8 and 10 December patches are installed, rotate ASP.NET machineKey values and hunt for w3wp.exe spawning compilers or shells."
faq:
  - q: "What happened in the French Treasury cyberattack?"
    a: "France's Ministry of the Economy and Finance said a malicious actor accessed the information system of the Direction générale du Trésor during the night of 9 to 10 December 2026. The attacker exploited a recent critical flaw linked to a Microsoft application, and some services were taken offline as a precaution."
  - q: "Which Microsoft vulnerability was used against the French Treasury?"
    a: "The ministry has not said. Press release no. 1323 names neither the product nor a CVE. Coverage points to the IIS and ASP.NET flaws exploited that week, especially NemesIIS (CVE-2026-142748) and CVE-2026-105519, but this is a lead, not a confirmed fact."
  - q: "Was data stolen from the DG Trésor?"
    a: "As of 15 December 2026 no data theft has been confirmed. French outlets report that the ministry has not said whether data was viewed or copied, and that exfiltration cannot be formally ruled out while the investigation continues."
  - q: "Who is behind the Bercy cyberattack?"
    a: "Nobody knows publicly. The ministry has not attributed the attack, and French outlets report that no group has claimed it on the usual forums."
  - q: "Is the DG Trésor attack linked to the DGFiP breach?"
    a: "The ministry establishes no technical link. The DGFiP, the tax administration, suffered two separate intrusions in summer 2026 that CNIL says exposed tax and cadastral data of more than one million people and businesses. The DG Trésor is a different directorate that does not manage personal taxes."
  - q: "Were other French ministries hacked in December 2026?"
    a: "Yes. The Health and Labour ministries reported an incident detected on 6 December 2026 on a hosting platform used by several social-ministry applications. Sources differ on whether it is connected to the Treasury intrusion."
  - q: "What should IIS administrators do after the French Treasury hack?"
    a: "Install the 8 December 2026 .NET Framework and Windows updates and the 10 December out-of-band IIS update, reboot, rotate ASP.NET machineKey values, and review web and endpoint logs for exploitation since 8 December."
  - q: "Do French taxpayers need to do anything?"
    a: "The ministry has given no public advice. Because the DG Trésor does not handle personal taxes, French outlets warn mainly against fake texts and emails that use the attack as a lure to ask for tax or bank details."
---

France's Treasury was breached in a single night, and the government has still not said through which door. On 11 December 2026 the Ministry of the Economy and Finance (Bercy) confirmed that an attacker had entered the information system of the Direction générale du Trésor (DG Trésor) during the night of 9 to 10 December by exploiting "a recent critical flaw" in a Microsoft application.

In short: the French Treasury cyberattack is a confirmed intrusion into one of France's most senior economic directorates, carried out through an unnamed Microsoft vulnerability, with services taken offline and no confirmed data theft so far. It was first made public in the ministry's press release no. 1323, dated 11 December 2026 and published on 12 December, and it landed in the middle of the worst week for Microsoft IIS servers this year.

* TOC
{:toc}

## What is the French Treasury cyberattack?

The French Treasury cyberattack is an intrusion into the IT system of the DG Trésor, the directorate of the Economy Ministry that steers the state's economic and financial policy. The ministry calls it an "accès illégitime", an illegitimate access, to the directorate's information system.

The official facts are short: the night of 9 to 10 December, a recent critical Microsoft flaw, some services taken offline preventively, and IT teams working with ministerial and interministerial security services. Everything else, including the product, the CVE, the data touched and the attacker, is unknown or comes from the press rather than the ministry.

### Who is the DG Trésor?

The Direction générale du Trésor advises the government on economic policy, public finance, international finance and trade. French outlets stress that it does not manage personal income tax, which belongs to a different directorate, the DGFiP (Direction générale des Finances publiques). That distinction matters for who might be affected, and it is covered further down.

### When was it first reported?

The ministry's press release is dated "Paris, le 11 décembre 2026", but the press site shows it as published on 12 December, a Saturday. Linformatique.org reported it on the evening of 12 December, and Economie Matin noted that AFP asked the ministry for comment that Saturday without an immediate reply. We found no coverage before 12 December.

## Timeline: six days in December

The Treasury intrusion did not happen in isolation. It sits inside a dense week of French government incidents and Microsoft patches.

<figure>
  <img src="/assets/images/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw-timeline.svg" alt="Timeline of French ministry cyber incidents and Microsoft IIS patches from 6 to 12 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The DG Trésor intrusion fell between two rounds of Microsoft IIS patches. Data: French Economy Ministry, Unit 42, CNIL, Le Brief.</figcaption>
</figure>

In order: the Health and Labour platform incident was detected on 6 December, Microsoft patched NemesIIS and IIS2Bleed on 8 December, exploitation surged on 9 December, the Treasury intruder came in that night, and on 10 December Microsoft shipped an emergency IIS patch while CNIL published its formal notice to the DGFiP.

## What do we actually know about the intrusion?

Very little beyond the press release, and it is worth being precise about the gaps.

### The entry point

The ministry says the attacker exploited a recent critical flaw linked to a Microsoft application. It does not say which application, whether it was internet-facing, or whether a patch existed at the time. iPhonote, Linformatique and Business Times all point out that no product or CVE is named.

### The response

Linformatique reports that several services were disconnected to stop lateral communication while the diagnosis runs, and that they will only come back once server integrity has been checked. Lateral movement means an attacker hopping from the first compromised machine to others on the same network. The ministry has not listed the affected services or given a restoration date.

### The data

Here the sources differ slightly. Le Brief says the ministry has identified no data theft. Economie Matin says the ministry has not said whether data was viewed or copied. Linformatique says exfiltration is not confirmed but cannot be formally excluded. All three agree on one point: there is no confirmed leak as of their publication.

### The attacker

No group has claimed the attack on the usual forums, according to iPhonote and Linformatique. The ministry has made no attribution, and we will not speculate.

<figure>
  <img src="/assets/images/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw-key-numbers.svg" alt="Key figures of the French Treasury cyberattack: one night, no CVE named, three ministries" width="1200" height="675" loading="lazy">
  <figcaption>One night of access, three ministries reporting incidents, and no CVE named. Data: French Economy Ministry, CNIL, Unit 42.</figcaption>
</figure>

## Which Microsoft flaw could it be?

Nobody official has said, so treat this section as context, not attribution. The timing, however, narrows the field. Three Microsoft web server flaws were patched or exploited in the 48 hours around the intrusion.

<figure>
  <img src="/assets/images/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw-candidate-flaws.svg" alt="Bar chart of CVSS scores for three Microsoft IIS flaws exploited in December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Three IIS-related flaws were in play the week of the intrusion; none is confirmed as the DG Trésor entry point. Data: Unit 42.</figcaption>
</figure>

| CVE | Name | CVSS | What it does | Patched |
|---|---|---|---|---|
| CVE-2026-142748 | NemesIIS | 9.8 | Pre-authentication code execution in classic ASP.NET on .NET Framework | 8 December |
| CVE-2026-105519 | IIS Forms authentication flaw | 8.1 | Unauthenticated code execution in IIS apps using Forms authentication with config-based access rules | 10 December (out of band) |
| CVE-2026-145705 | IIS2Bleed | 7.5 | http.sys over-read on HTTP/2 or HTTP/3 that can leak machineKey and web.config | 8 December |

### Why NemesIIS is the lead most outlets mention

NemesIIS (CVE-2026-142748) affects .NET Framework 3.5 and 4.6.2 to 4.8.1 on supported Windows 10, Windows 11 and Windows Server 2016 to 2025, and Unit 42 says a default IIS install with classic ASP.NET enabled is vulnerable. Unit 42 saw exploitation attempts within hours of the 8 December patch, and a sharp rise on 9 December, the evening the Treasury intruder came in. Mallory, which tracks the story, calls NemesIIS a credible lead but stresses it is unconfirmed. We explained the bug itself in [NemesIIS CVE-2026-142748: One Request, Default IIS RCE](/experimental/nemesiis-cve-2026-142748-iis-asp-net-rce/) and the attack wave in [NemesIIS Exploitation: 3,247 IIS Servers Hit in 2 Days](/experimental/nemesiis-exploitation-cve-2026-142748-attacks/).

### Why CVE-2026-105519 cannot be ruled out

iPhonote, citing the French site ZATAZ, notes that IIS had two actively exploited flaws that week: the ASP.NET one patched on 8 December and a second that bypasses some access restrictions and received an emergency patch on 10 December. The second one is CVE-2026-105519, covered in [IIS CVE-2026-105519: Second IIS Zero-Day in Two Days](/experimental/iis-cve-2026-105519-forms-authentication-bypass/). An intrusion on the night of 9 to 10 December would have come before that patch existed.

### Why it might be neither

"A Microsoft application" could also mean Exchange, SharePoint or another server product. CISA also added a Microsoft Exchange flaw to its Known Exploited Vulnerabilities catalogue on 7 December. Until the ministry or ANSSI publishes details, any CVE attached to this incident is a guess.

## How did similar IIS intrusions unfold elsewhere?

Unit 42's NemesIIS report, updated on 12 December, describes what attackers did after exploiting unpatched IIS servers at other victims. It is not evidence about the DG Trésor, but it shows defenders what an intrusion through this class of bug looks like.

<figure>
  <img src="/assets/images/experimental/french-treasury-cyberattack-dg-tresor-microsoft-flaw-iis-post-exploitation.svg" alt="Six-stage flow of post-exploitation activity Unit 42 saw after NemesIIS intrusions" width="1200" height="675" loading="lazy">
  <figcaption>At other victims, a single IIS request led to key theft, second-stage tools and sometimes ransomware within minutes. Data: Unit 42, not DG Trésor.</figcaption>
</figure>

### From one request to code execution

Unit 42 describes NemesIIS as three chained weaknesses in path checks, cookieless session handling and the ASP.NET runtime compiler. The result is code running inside w3wp.exe, the IIS worker process, under the application pool account. Unit 42 notes exploitation still works when IIS logs an HTTP 500 error, so error codes are not a sign the attempt failed.

### What came next

Unit 42 reports reconnaissance and internal subnet sweeps, searches of configuration files for machineKey values, second-stage downloads with PowerShell and certutil, and implants including the TDGate remote access tool and FinalNimAgent. A machineKey is the secret ASP.NET uses to sign and encrypt ViewState and cookies; whoever holds it can forge data the server will trust, even after patching.

### How fast it can go

In its 12 December update, Unit 42 describes Sorry ransomware on an Exchange server where one NemesIIS request led to encryption within seconds, and automated tooling on a honeypot that created a hidden admin account and enabled RDP in about 75 seconds. That speed explains why pulling services offline first is a reasonable choice.

## Who is affected and how do you check exposure?

### French citizens and businesses

The DG Trésor does not manage personal taxes, and no data theft has been confirmed. The ministry has issued no public advice. The real short-term risk is fraud riding on the headlines: iPhonote and other French outlets warn about fake texts or emails claiming a tax hack and asking for bank details.

### Organisations running Microsoft web servers

Anyone with internet-facing IIS is in the same exposure window the Treasury was. Unit 42 counted more than 1.2 million internet-exposed ASP.NET instances, on about 869,000 IP addresses, in the week of 2 to 8 December, and over 90 per cent of them were IIS.

To check your exposure:

1. List every server with IIS and ASP.NET on .NET Framework, internal and external.
2. Confirm the 8 December 2026 .NET Framework and Windows cumulative updates are installed and the server has been rebooted.
3. Confirm the 10 December out-of-band IIS update for CVE-2026-105519 is installed.
4. Check whether HTTP/2 or HTTP/3 is enabled on IIS, which matters for IIS2Bleed.
5. Do not assume a server is safe because it stopped answering exploit probes; Unit 42 warns that this does not prove it is patched.

## How do you detect an intrusion like this?

The detection advice below comes from Unit 42's public guidance for the IIS flaws. It applies whether or not those flaws turn out to be the Treasury's entry point.

### Web server logs

- Look for overlong URIs containing multi-dot segments such as `/.../`.
- Look for cookieless session tokens in the form `/(X(...))/` in request paths.
- Look for encoded Unicode quote or line-separator characters, especially in requests that reference WinSxS paths.
- Review requests that returned HTTP 500, since successful exploitation can still log an error.

### Endpoint telemetry

- Alert on w3wp.exe launching vbc.exe, csc.exe, cmd.exe or powershell.exe.
- Treat w3wp.exe starting MSBuild.exe as high fidelity; Unit 42 calls it a strong sign of compromise.
- Watch for certutil downloading files, new local administrator accounts, and RDP or WinRM suddenly being enabled.

### MITRE ATT&CK techniques to map

MITRE ATT&CK is a public catalogue of attacker techniques. The behaviours Unit 42 describes map most closely to:

| Technique | ID |
|---|---|
| Exploit Public-Facing Application | T1190 |
| Command and Scripting Interpreter: PowerShell | T1059.001 |
| Ingress Tool Transfer | T1105 |
| Unsecured Credentials: Credentials in Files | T1552.001 |
| Create Account: Local Account | T1136.001 |
| Data Encrypted for Impact | T1486 |

This mapping is ours, based on Unit 42's description. For the full indicator list, including payload hosts and file paths, use the Unit 42 report linked below rather than a copy.

## What should defenders do now?

1. **Patch and reboot.** Apply the 8 December .NET Framework and Windows updates and the 10 December out-of-band IIS update on every IIS server, starting with internet-facing ones.
2. **Rotate machineKey values.** Do it on all servers and keep them in sync across load-balanced applications. A key stolen before patching stays valid until rotated.
3. **Hunt back to 8 December.** Search web logs and endpoint telemetry for the patterns above across the whole period since the patches shipped, not just today.
4. **Check for persistence.** Review local admin accounts, scheduled tasks, services, and IIS modules or DLLs loaded at application pool start.
5. **Isolate first when in doubt.** Taking services offline while checking server integrity, as the ministry did, is the right model for an intrusion of unknown scope.
6. **Enforce MFA on remote access and warn users about lures.** CNIL's DGFiP findings show the cost of missing MFA, and phishing will reuse this story.

## How does it compare with France's other 2026 government breaches?

France's public sector has had a difficult year. The Treasury case looks different from the earlier DGFiP breach in method, and it is unclear how it relates to the Health and Labour incident.

| Incident | When | Entry point (as reported) | Data impact | Source |
|---|---|---|---|---|
| DG Trésor | Night of 9-10 Dec 2026 | Recent critical Microsoft flaw | None confirmed | Economy Ministry |
| Health and Labour ministries | Detected 6 Dec 2026 | Hosting platform for social-ministry apps | Not disclosed | Le Brief, Mallory |
| DGFiP (two intrusions) | Summer 2026 | Stolen agent credentials via spyware on personal PCs, no MFA on two portals | Tax and cadastral data of 1M+ people and businesses | CNIL |

### What CNIL found at the DGFiP

On 10 December, the same day the Treasury was cleaning up, CNIL published its formal notice (decision MED-2026-199 of 26 November 2026) against the ministry responsible for the DGFiP. CNIL found no multi-factor authentication on remote access to two portals, agents allowed to use personal computers that the attacker infected with spyware, overly broad access rights, missing logging on the e-contacts application, and no alerting on abnormal behaviour. The ministry has six months to comply.

The ministry says there is no technical link between the DGFiP and Treasury cases. Still, the comparison is useful: one breach came through stolen identities, the other through a software flaw. Defenders need both controls.

For a different government case, see how Czechia handled its digital ID outage in [eDoklady Cyberattack: One Defaced Page, 1.1M IDs Offline](/experimental/edoklady-cyberattack-gothic-panda-defacement/).

## What this incident is not

It is not a confirmed data breach: no source reports stolen data, ransom demands or leak site posts. It is not confirmed as NemesIIS: trackers draw that line, the ministry and ANSSI have not. And it is not a tax system compromise. The DG Trésor is not the tax administration, and impots.gouv.fr has not been reported as interrupted, according to Economie Matin.

## Open questions

- **Which Microsoft product and CVE?** The single most important missing fact for defenders.
- **Was the flaw patched when it was used?** If it was NemesIIS, the patch was roughly a day old. If it was CVE-2026-105519, no patch existed yet.
- **What was accessed?** The ministry has not said whether data was viewed or copied.
- **Is it connected to the Health and Labour incident?** Particle presents them as related; Mallory and Le Brief describe a separate incident on a hosting platform detected on 6 December.
- **Was AI-driven tooling involved?** iPhonote, citing ZATAZ, mentions Microsoft reporting on campaigns using the ARTEX agent framework in the IIS wave, but says its role at Bercy is unclear. We have seen no evidence that it was used here.
- **When will services return?** No restoration date has been given.

## The bottom line

The French Treasury cyberattack shows how short the gap between a Microsoft patch and a government intrusion has become: a critical flaw, one night, and a senior directorate taking services offline. Until Bercy names the bug, every organisation running IIS should act as if it was theirs: patch, reboot, rotate machine keys and hunt back to 8 December.

## Sources

- [Ministry of the Economy and Finance: Accès illégitime au système d'information de la direction générale du Trésor, press release no. 1323](https://presse.economie.gouv.fr/acces-illegitime-au-systeme-dinformation-de-la-direction-generale-du-tresor/)
- [Linformatique.org: La direction générale du Trésor visée par une cyberattaque](https://www.linformatique.org/cyberattaque-direction-generale-tresor-faille-microsoft/)
- [iPhonote: Bercy, le Trésor visé par une cyberattaque via Microsoft](https://www.iphonote.com/actu/391308/bercy-tresor-cyberattaque-faille-microsoft)
- [Economie Matin: Cyberattaque au Trésor, Bercy met des services hors ligne par précaution](https://www.economiematin.fr/cyberattaque-direction-generale-tresor-services-hors-ligne-decembre-2026)
- [Business Times: Cyberattaque au Trésor, des services hors ligne](https://business-times.fr/cyberattaque-direction-generale-tresor-services-hors-ligne/)
- [Le Brief: France, trois ministères touchés par des cyberattaques en quelques jours](https://www.lebrief.ma/100176513-france-trois-ministeres-touches-par-des-cyberattaques-en-quelques-jours/)
- [Mallory: French Treasury hit in cyberattack via exploited Microsoft server flaw](https://mallory.ai/stories/01a26a92-1cac-7846-af55-675d75b53a56)
- [Particle: French Finance, Health and Labour ministries report cyber breaches](https://particle.news/story/french-finance-health-and-labour-ministries-report-cyber-breaches)
- [Unit 42: NemesIIS, critical unauthenticated vulnerabilities in Microsoft IIS and ASP.NET actively exploited](https://unit42.paloaltonetworks.com/nemesiis-cve-2026-142748/)
- [CNIL: Cybersécurité, la CNIL met en demeure la DGFiP](https://cnil.fr/fr/mise-en-demeure-dgfip)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
