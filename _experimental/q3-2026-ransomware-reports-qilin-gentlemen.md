---
title: "Q3 2026 Ransomware: Who Led, Qilin or The Gentlemen?"
short_title: "Q3 2026 Ransomware"
description: "Q3 2026 ransomware set a record of 2,830 leak-site victims, says Check Point. Five reports disagree on who led: Qilin or The Gentlemen. Here is why."
date: 2026-11-29
order: 90
image: /assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen.png
image_alt: "Q3 2026 ransomware reports compared, with Qilin and The Gentlemen tied at the top"
tags: [Q3 2026 ransomware, Qilin, The Gentlemen, ransomware statistics, Check Point, Dragos, threat intelligence]
tldr:
  - "Check Point counted a record 2,830 ransomware leak-site victims in Q3 2026, claimed by 117 brands, up from 91 in Q2. For the first time, groups outside the top ten held most of the victims."
  - "The top spot depends on the report: Check Point puts Qilin first with 366 victims, Rapid7 puts The Gentlemen first with 342 against Qilin's 339, and BlackFog gives both 347."
  - "ReliaQuest found that 43 brand-new groups drove 93% of the quarter's increase in named victims and warned that some claims are probably false."
  - "Check Point reports the average payment fell 45% to just over $1 million while the median rose 167% to $400,000. The playbook behind the brands is shared: edge exploits, EDR killers and data theft."
faq:
  - q: "How many ransomware attacks were there in Q3 2026?"
    a: "Check Point counted 2,830 victims posted on ransomware leak sites in Q3 2026, its highest quarterly total. BlackFog counted 353 publicly disclosed attacks and 2,668 undisclosed leak-site claims. The totals differ because each vendor counts different things."
  - q: "Which ransomware group was most active in Q3 2026?"
    a: "Qilin and The Gentlemen were effectively tied. Check Point ranks Qilin first with 366 victims to 339, Rapid7 ranks The Gentlemen first with 342 to 339, and BlackFog gives each group 347 leak-site claims."
  - q: "What is The Gentlemen ransomware?"
    a: "The Gentlemen is a ransomware-as-a-service brand whose leak-site victims grew 58% from Q2 to Q3 2026, according to BlackFog. BlackFog says it pays affiliates 90% of ransoms and supplies its own GentleKiller tool to disable security software."
  - q: "Did ransom payments go up or down in Q3 2026?"
    a: "Check Point reports the average payment fell 45% quarter on quarter to just over $1 million, while the median payment rose 167% to $400,000. That pattern means fewer very large payments and more mid-sized ones."
  - q: "Why do ransomware reports give different numbers?"
    a: "Vendors count different things: all leak-site posts, only publicly disclosed attacks, or only one sector such as industrial firms. They also scrape at different times and handle duplicate or false claims differently, so totals and rankings drift."
  - q: "Are ransomware leak-site claims reliable?"
    a: "Not entirely. ReliaQuest says it is a realistic possibility that some Q3 2026 claims are false, and that the rise in named victims is unlikely to reflect a real increase in attacks. A listing is a claim, not a confirmed breach."
  - q: "Which sectors did ransomware hit most in Q3 2026?"
    a: "Business and professional services led in Check Point's and ReliaQuest's data, with manufacturing close behind. Dragos counted 1,266 industrial incidents, 69% in manufacturing. BlackFog's disclosed attacks were led by healthcare, at 28%."
  - q: "How can organisations defend against Qilin and The Gentlemen?"
    a: "Patch and monitor VPNs and other edge devices, enforce MFA on remote access, block known vulnerable drivers, alert on unexpected Group Policy changes, and watch for large outbound data transfers. ReliaQuest advises building detections around shared behaviours, not group names."
---

Five security vendors measured the same three months of ransomware and could not agree on which gang came first. Check Point says Qilin led Q3 2026, Rapid7 says The Gentlemen did by three victims, and BlackFog calls it an exact tie.

In short: Q3 2026 ransomware hit a record, with 2,830 leak-site victims claimed by 117 brands according to Check Point, and Qilin and The Gentlemen shared the top spot so closely that the "winner" depends on whose count you read. The more useful story is underneath the ranking: the market split into many small brands, and the groups at the top worked from the same playbook.

This article compares the Check Point, Rapid7, BlackFog, ReliaQuest and Dragos Q3 2026 reports side by side, explains why their numbers differ, and turns what they agree on into a defence checklist.

* TOC
{:toc}

## What happened to ransomware in Q3 2026?

Ransomware leak-site activity reached a new high. A leak site is a website run by an extortion group where it names victims and publishes stolen data from those who refuse to pay. Check Point Research counted 2,830 victims posted on these sites between July and September 2026, the most it has recorded in a single quarter.

The monthly split was 964 in July, 1,042 in August and 824 in September. BlackFog, counting differently, also called August a record month, with 999 undisclosed leak-site claims.

<figure>
  <img src="/assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen-headline-numbers.svg" alt="Four headline Q3 2026 ransomware figures from Check Point: victims, brands, top-ten share, median payment." width="1200" height="675" loading="lazy">
  <figcaption>Record volume, more brands and a smaller share for the leaders defined the quarter (data: Check Point Research).</figcaption>
</figure>

### Why the quarter matters

The number of active brands jumped from 91 in Q2 to 117 in Q3, according to Check Point. Of those 117, 51 had not posted a victim in Q2 and 42 made their first observed claims in Q3. A ransomware brand is the name a group uses on its leak site; one crew can run several brands, and one brand can serve many affiliates.

This continues a trend through 2026. Check Point counted 2,122 victims in Q1 and 2,139 in Q2, so Q3 was roughly a third higher than either.

## Who led Q3 2026: Qilin or The Gentlemen?

Neither, clearly. The two groups finished within a handful of victims of each other in every all-sector report, and the order flips between vendors.

| Report | Qilin | The Gentlemen | Leader |
|---|---|---|---|
| Check Point (leak sites, all sectors) | 366 (13%) | 339 (12%) | Qilin |
| Rapid7 (leak-site listings) | 339 | 342 | The Gentlemen |
| BlackFog (undisclosed leak-site claims) | 347 (13%) | 347 (13%) | Tie |
| Dragos (industrial victims only) | 195 | 167 | Qilin |

Dragos says Qilin was the top group against industrial organisations for the sixth quarter in a row, and that the two groups together accounted for 362 industrial incidents, or 29% of its total.

### What is Qilin?

Qilin is a ransomware-as-a-service operation. Ransomware-as-a-service (RaaS) means a core team builds the malware and leak site and rents it to affiliates who carry out the intrusions in return for a share of the ransom. Dragos reports that German authorities, under an investigation called Operation ALBUS, had a 28-year-old Russian national alleged to be a Qilin developer extradited from Japan in early October 2026. Dragos adds that it has seen no effect on the Qilin network.

### What is The Gentlemen ransomware?

The Gentlemen is a newer RaaS brand that grew fast. BlackFog says its leak-site victims rose 58% from Q2, and that it claimed 28 publicly disclosed attacks, more than any other named group. Dragos notes the brand had 18 industrial victims in Q4 2025 and 167 in Q3 2026.

BlackFog reports two reasons affiliates may prefer it: it offers them 90% of each ransom, against the 70 to 80% common elsewhere, and it supplies its own tool, GentleKiller, to disable security software before encryption. Dragos, citing Unit 42, lists exploitation of FortiOS (CVE-2024-55591), Erlang/OTP SSH (CVE-2025-32433) and the Windows SMB client (CVE-2025-33073), plus abuse of the vulnerable ThrottleStop.sys driver (CVE-2025-7771).

## Why do the reports disagree?

Because they are not counting the same thing. Each vendor answers a slightly different question, and the totals follow from that choice.

| Report | Published | What it counts | Headline number |
|---|---|---|---|
| ReliaQuest | 3 Nov 2026 | Organisations named on leak sites | +30% named victims |
| Dragos | 16 Nov 2026 | Industrial victims only | 1,266 incidents |
| Check Point | 18 Nov 2026 | All leak-site victims | 2,830 victims |
| BlackFog | 19 Nov 2026 | Disclosed attacks plus undisclosed claims | 353 disclosed, 2,668 undisclosed |
| Rapid7 | Q3 2026 report | Leak-site listings | The Gentlemen 342 |

### Different scrapers, different totals

Leak sites go offline, repost old victims and sometimes list the same company twice. Vendors decide differently what to drop, which is why Check Point's 2,830 and BlackFog's 2,668 leak-site claims are close but not equal. None of the public pages we read spelled out a full victim definition.

### Different denominators

Rapid7's country chart implies about 1,840 listings, with the US at 60.4% (1,112 listings). Check Point puts the US at 42%. ReliaQuest says the US share of listed victims fell from 55% in Q1 to 49% in Q2 and 41% in Q3. BlackFog, counting only attacks that were publicly reported, has the US at 53%.

<figure>
  <img src="/assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen-us-share-by-report.svg" alt="Bar chart comparing the US share of Q3 2026 ransomware victims across five vendor reports." width="1200" height="675" loading="lazy">
  <figcaption>The same quarter gives a US share anywhere from 37% to 60% depending on what each vendor counts (data: Check Point, ReliaQuest, Rapid7, BlackFog, Dragos).</figcaption>
</figure>

The lesson is not that one vendor is wrong. It is that a single ransomware statistic means little without its method, and that trends inside one vendor's series are more reliable than comparisons across vendors.

## Why did the number of ransomware groups grow?

The market fragmented. Check Point says the top ten groups held 71% of victims in Q1 2026, 58% in Q2 and 49% in Q3, the first time groups outside the top ten held the majority.

<figure>
  <img src="/assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen-top-ten-share.svg" alt="Bar chart showing the top ten ransomware groups' share falling from 71% to 49% in 2026." width="1200" height="675" loading="lazy">
  <figcaption>The ten biggest brands lost their majority share over three quarters (data: Check Point Research).</figcaption>
</figure>

ReliaQuest's numbers explain where the growth came from. It found that 43 groups that had never posted before Q3 drove 93% of the increase in named organisations, while groups active in both Q2 and Q3 grew by only 1%. BlackFog counted 21 new groups and 116 distinct groups across all its data.

### New names worth knowing

ReliaQuest highlights several newcomers with unusual posting patterns:

- **Storm** posted 71 victims over 20 days in August and September, more than DragonForce (69) or LockBit (62). It appeared about five weeks after the older Stormous brand went quiet; ReliaQuest says a rebrand is possible but unconfirmed.
- **Global Secret Group** listed 48 victims, 28 of them on one day.
- **crpx0** listed 47 victims, 41 on a single day, and has not posted since August.
- **Orova** listed 47 victims in 10 days.
- **ExfilSquad**, first seen in July, posted data that looked like exposed credentials rather than a network breach.

Bulk postings like these can inflate a quarter's totals. ReliaQuest says it is a realistic possibility that some Q3 claims are false, and that the overall growth is unlikely to reflect a real increase in ransomware activity.

### Pressure on established brands

Check Point reports that LockBit published fewer victims every quarter of 2026 and dropped out of the top ten in Q3. In September, ShinyHunters breached and defaced the Clop leak site and claimed to have taken source code, logs and onion-service keys. Check Point also cites the dismantling of KillSec in an operation called KillSwitch.

<figure>
  <img src="/assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen-quarter-timeline.svg" alt="Timeline of Q3 2026 ransomware milestones from July victims to November vendor reports." width="1200" height="675" loading="lazy">
  <figcaption>August was the busiest month, and law enforcement pressure on Qilin came after the quarter closed (data: Check Point, BlackFog, Dragos, ReliaQuest).</figcaption>
</figure>

## Who was targeted in Q3 2026?

Mostly mid-sized and small organisations in services and manufacturing. BlackFog says more than seven in ten undisclosed leak-site victims with a known headcount had fewer than 500 employees, and the median victim had 150.

| Report | Top sector | Next sectors |
|---|---|---|
| Check Point | Business services 34% | Industrial manufacturing 13%, consumer goods 13% |
| Rapid7 | Business services 17% | Manufacturing 16.1%, healthcare 14.9% |
| ReliaQuest | Professional, scientific and technical services | Manufacturing, up 70% |
| BlackFog (disclosed) | Healthcare 28% (100 attacks) | Government 12% (41 attacks) |
| Dragos (industrial) | Manufacturing 69% (876) | Transport and logistics 105 |

Check Point says its data does not show groups deliberately prioritising these sectors; they are simply where weak external systems are found. Outside the US, Check Point lists Germany (5%), Canada (4%) and Italy (4%). Dragos notes India rose from 15 to 38 industrial victims, the largest increase in Asia. For one regional example, see our breakdown of the [Keio ransomware data breach in Japan](/experimental/keio-ransomware-data-breach/).

### Did ransomware reach industrial control systems?

No, according to Dragos. It saw no Q3 2026 case where a ransomware operator reached Stage 2 of the ICS Cyber Kill Chain, meaning the stage where attackers develop and deliver attacks against control systems themselves. Disruption still happened through IT, ERP and virtualisation systems that production depends on. Dragos cites Fairlife, whose US production was halted, and Boston Scientific, which faced about two weeks of manufacturing and shipping disruption. Our report on the [Booba ransomware attack on a water plant](/experimental/booba-ransomware-water-plant/) shows the same IT-to-operations pattern.

## How much did victims pay?

Fewer giant payments, more mid-sized ones. Check Point reports the average payment fell 45% quarter on quarter to just over $1 million, while the median rose 167% to $400,000.

Check Point cites Chainalysis estimating a 28% payment rate in 2025, and Coveware saying fewer than one in four 2026 incidents ended without payment. Those two framings are not the same measure, and Check Point presents both as context rather than as Q3 data.

Several large victims refused publicly. Check Point lists a major European transport company that rejected a $12.3 million demand and the Berlin state government, which refused a 30 BTC demand. BlackFog says the highest Q3 demand it saw was $13 million, in the CyrusOne attack it attributes to ShinyHunters, and that the average demand in undisclosed attacks rose 54% to $763,253.

## How do these groups get in?

The brands differ; the methods mostly do not. ReliaQuest describes a common chain across Q3 groups: exploiting internet-facing systems, using vulnerable drivers to disable endpoint detection and response (EDR), and changing Group Policy to push ransomware across the network.

<figure>
  <img src="/assets/images/experimental/q3-2026-ransomware-reports-qilin-gentlemen-common-playbook.svg" alt="Four-stage Q3 2026 ransomware playbook from edge exploit to EDR kill, Group Policy push and leak." width="1200" height="675" loading="lazy">
  <figcaption>New brands, same four steps: detections built on these behaviours outlast any group name (data: ReliaQuest).</figcaption>
</figure>

A vulnerable driver attack, often called bring your own vulnerable driver (BYOVD), loads a legitimately signed but flawed kernel driver and uses it to terminate security tools. Our analysis of the [GodDamn EDR killer and its 61 drivers](/experimental/goddamn-edr-killer-61-vulnerable-drivers/) covers this technique in depth.

### Group-specific examples from Dragos

- **Qilin**: Dragos, citing Arctic Wolf, says affiliates exploited CVE-2026-0257, an authentication bypass in Palo Alto GlobalProtect, then used remote access tools and moved laterally before exfiltrating data. It also reports a kernel-level EDR killer sold for about $2,000.
- **Akira**: Dragos describes a password spray against a SonicWall SSL VPN account without multi-factor authentication (MFA), followed by exfiltration to cloud storage. In that case the encryptor failed, but the data was already gone.
- **Data theft over encryption**: Dragos says the extortion model kept shifting toward data-theft-only operations, with affiliates exfiltrating data before, or instead of, running an encryptor.

## How do you detect this activity?

Detect the shared behaviours, not the brand. ReliaQuest makes this its first recommendation, and the five reports support it: the names change every quarter, the techniques do not.

| Behaviour | Where to look | ATT&CK technique (our mapping) |
|---|---|---|
| Exploitation of VPN or firewall | Edge device logs, new admin sessions, odd VPN logins | T1190 Exploit Public-Facing Application |
| Password spray against VPN | Authentication logs, many failures across accounts | T1110.003 Password Spraying |
| Vulnerable driver loaded | Sysmon Event ID 6, EDR driver-load telemetry | T1562.001 Disable or Modify Tools |
| Unexpected Group Policy change | Windows Security Event ID 5136 on GPOs, SYSVOL changes | T1484.001 Group Policy Modification |
| Bulk data upload | Proxy, firewall and cloud egress volumes, tools such as Rclone | T1567 Exfiltration Over Web Service |

The ATT&CK IDs in the table are our mapping of the behaviours the vendors describe; the vendor pages we read did not publish technique IDs for these ransomware findings. Rapid7's report separately lists command and scripting interpreters (T1059), obfuscated files (T1027) and masquerading (T1036) among observed techniques across its wider data.

### Watch the leak sites too

ReliaQuest advises monitoring leak sites for your own name and your vendors' names, then checking any claim against your own logs before reacting. Our article on the [n0n extortion group and the Visa and JPMorgan vendor claims](/experimental/n0n-extortion-group-visa-jpmorgan-vendor-breach/) shows how a third-party breach can surface as a claim against a brand that was never breached itself.

## What should defenders do now?

Prioritised by how often the vendors saw each entry point used:

1. **Patch and monitor edge devices first.** VPNs, firewalls and remote access gateways were the leading way in across Qilin, The Gentlemen and Akira cases. Track vendor advisories and the CISA KEV catalogue weekly.
2. **Enforce MFA on all remote access** and rotate VPN and administrator credentials after any edge-device patch for an exploited flaw, as Dragos recommends.
3. **Turn on Microsoft's vulnerable driver block list** and alert on new kernel driver loads on servers.
4. **Alert on unexpected Group Policy changes**, especially new scheduled tasks or startup scripts pushed domain-wide.
5. **Baseline outbound data volumes** and flag large uploads to cloud storage from servers.
6. **Audit code repositories for exposed secrets** and rotate any found, since ReliaQuest saw ExfilSquad use exposed GitHub credentials.
7. **Review CRM and customer portal logs** for bulk reads or exports, which ReliaQuest flags as a growing data-theft route.
8. **Rehearse a no-encryption incident.** With data-theft-only extortion rising, plan for a breach where nothing is locked but everything is published.

## What is still unclear?

Several things the reports do not settle:

- **Who really led.** A three-victim gap is within the noise of duplicate and false listings, so "Qilin vs The Gentlemen" is effectively a draw.
- **How many claims are real.** ReliaQuest suspects some are false; no vendor published a rate.
- **Whether attacks actually rose.** Leak-site posts rose, but ReliaQuest says that probably does not mean more real intrusions. BlackFog's disclosed attacks rose 15% from Q2, a smaller change.
- **Whether Storm is Stormous.** ReliaQuest raises the possibility of a rebrand without confirming it.
- **What the Qilin arrest changes.** Dragos sees no effect on the network so far.
- **Methodology.** None of the public pages we read gave a full definition of a "victim" or how duplicates are removed.

## The bottom line

Q3 2026 set a ransomware record, but the record is in leak-site claims spread across 117 brands, not a clear surge by one gang. Qilin and The Gentlemen tied for first in practice, and the reports differ mainly because they count different things. For defenders the ranking matters less than the shared playbook: edge exploits, driver-based EDR kills, Group Policy deployment and data theft, all of which can be detected regardless of the name on the leak site.

## Sources

- Check Point (Sergey Shykevich), [Ransomware Reaches Record Highs in Q3 2026 as the Threat Landscape Fragments](https://blog.checkpoint.com/security/ransomware-reaches-record-highs-in-q3-2026-as-the-threat-landscape-fragments/), 18 November 2026
- Check Point Research, [23rd November Threat Intelligence Report](https://research.checkpoint.com/2026/23rd-november-threat-intelligence-report/), 23 November 2026
- Rapid7 Intelligence, [Quarterly Threat Landscape Report, Q3 2026](https://www.rapid7.com/research/report/quarterly-threat-landscape-report/)
- BlackFog (Brenda Robb), [BlackFog Q3 2026 Ransomware Report](https://www.blackfog.com/blackfog-q3-2026-ransomware-report-press-release/), 19 November 2026
- ReliaQuest Threat Research, [Ransomware and Cyber Extortion in Q3 2026](https://reliaquest.com/blog/threat-spotlight-ransomware-and-cyber-extortion-in-q3-2026), 3 November 2026
- Dragos (Abdulrahman H. Alamri and Lexie Mooney), [Industrial Ransomware Analysis for Q3 2026](https://www.dragos.com/blog/dragos-industrial-ransomware-analysis-q3-2026), 16 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
