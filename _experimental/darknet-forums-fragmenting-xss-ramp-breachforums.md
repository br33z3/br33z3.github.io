---
title: "Darknet Forums After XSS: Fewer Ads, 15% More Breaches"
short_title: "Darknet Forums"
description: "Darknet forums are splitting, not dying: Check Point counts 15.3% more breaches a month and 28.1% fewer access broker ads since XSS and BreachForums fell."
date: 2026-11-30
order: 143
image: /assets/images/experimental/darknet-forums-fragmenting-xss-ramp-breachforums.png
image_alt: "Darknet forums fragmenting after the XSS, RAMP and BreachForums takedowns, with breach counts rising"
tags: [darknet forums, XSS forum, BreachForums, RAMP, initial access brokers, Check Point, threat intelligence]
tldr:
  - "Check Point analysed two years of darknet forum activity and found the underground fragmenting, not shrinking, after seizures of XSS, RAMP and several BreachForums versions."
  - "Observed breach and data-leak incidents rose 15.3%, from 273 a month before April 2025 to 315 a month after, while forums kept getting knocked offline."
  - "Public initial access broker ads fell 28.1% after the XSS seizure, from 471 to 339 a week, yet ransomware incidents did not fall, which points to access sales moving out of sight."
  - "For defenders, fewer forum listings is not less risk: watch your own identity, VPN and infostealer signals instead of waiting for an advertisement."
faq:
  - q: "Are darknet forums declining in 2026?"
    a: "No. Check Point's November 2026 report finds forum activity is fragmenting rather than declining. Activity has spread across more competing forums, clones and successors after repeated law-enforcement takedowns."
  - q: "What happened to the XSS forum?"
    a: "The suspected administrator of XSS was arrested in Kyiv on 22 July 2025 at the request of French prosecutors, with Europol assisting, and the domain was seized. A version of the forum later reappeared on a new Tor address."
  - q: "What is an initial access broker?"
    a: "An initial access broker is a criminal who breaks into organisations or collects working logins and then sells that foothold to other attackers, often ransomware affiliates. Forums such as XSS and RAMP were major marketplaces for these listings."
  - q: "Why did access broker ads drop after the XSS seizure?"
    a: "Check Point counted a 28.1% drop in weekly public access broker posts after the seizure. Because ransomware incidents did not fall, Check Point suggests more access is being sold privately to known buyers rather than advertised."
  - q: "Is BreachForums still online in 2026?"
    a: "Several sites have used the BreachForums name since the October 2025 seizure, and none is verified as the original. Check Point describes revivals and clones competing with alternatives such as DarkForums, PwnForums, Spear and BHF."
  - q: "When was the RAMP ransomware forum seized?"
    a: "The FBI seized RAMP's clearnet and Tor domains on 28 January 2026, working with the US Attorney's Office for the Southern District of Florida and the Justice Department's computer crime section. No arrests were reported at the time."
  - q: "Do darknet forum takedowns work?"
    a: "Partly. Check Point finds that each takedown forces criminals to rebuild trust and identities, which adds friction, but the demand for stolen data and access persists and moves to other venues."
  - q: "How can companies tell if their access is being sold?"
    a: "Monitoring forums helps but is no longer enough. Check Point advises investigating exposed credentials, infostealer infections and suspicious logins directly, and checking whether any leaked access still works and what it could reach."
---

Police have seized XSS, RAMP and BreachForums several times over in two years, yet the volume of stolen data showing up for sale went up. Check Point counted 15.3% more breach and leak incidents a month after April 2025 than before it, while public ads for network access fell by more than a quarter.

In short: darknet forums are fragmenting, not dying. Takedowns broke up the big trusted hubs, but the trade in stolen data and corporate access spread across many smaller, shorter-lived venues and, for access sales in particular, appears to be moving into private channels that defenders cannot see.

This article walks through Check Point's November 2026 report, the takedowns behind it, what the numbers do and do not show, and what security teams should change in how they watch for their own exposure.

* TOC
{:toc}

## What did Check Point find about darknet forums?

Check Point Exposure Management researchers studied two years of activity across breach, data-leak and ransomware forums. Their report, titled "The Status of Darknet Forums: Fragmentation, Not Decline", was published in November 2026, with a summary blog post by researcher Uriel Sigal on 24 November.

A darknet forum is a members-only discussion and trading site, usually reachable over Tor and sometimes also on the normal web, where criminals buy and sell stolen data, malware, logins and services. The report's core finding is that these communities no longer gather in a few stable places.

<figure>
  <img src="/assets/images/experimental/darknet-forums-fragmenting-xss-ramp-breachforums-key-numbers.svg" alt="Three headline figures: breaches up 15.3 percent, access broker ads down 28.1 percent, two years tracked." width="1200" height="675" loading="lazy">
  <figcaption>Breach volume grew while public access advertising shrank over the two-year study window (data: Check Point Exposure Management).</figcaption>
</figure>

### The two headline numbers

- **Breaches up 15.3%.** Average monthly observed breach and data-leak incidents rose from 273 before April 2025 to 315 from April 2025 onward.
- **Access ads down 28.1%.** Average weekly initial access broker posts across the monitored forums fell from 471 before the XSS seizure to 339 afterwards.

Check Point says the two measures describe different activities and should not be merged. It also notes that its November 2026 data point covers only part of the month.

## Why are darknet forums fragmenting?

For years, the underground ran on network effects. Reputation scores, long-standing user names, escrow services and known administrators drew criminals to a handful of trusted forums, and that trust was hard to copy.

Repeated law-enforcement action has broken that model. Check Point lists arrests of administrators, domain seizures, internal disputes and repeated shutdowns as the forces that weakened the old hubs. When a big forum disappears, its users must decide which successor, if any, to trust.

### Three traits of the new underground

The report sums up the late-2026 forum landscape with three words:

1. **Fragmentation.** A seized forum now gives way to several destinations rather than one clear successor.
2. **Volatility.** A venue can grow fast after a rival falls, but its prominence may be brief, so a spike needs checking before it is treated as real growth.
3. **Reduced continuity.** A successor can copy a brand without inheriting its administrators, reputation history, user identities or trust relationships.

Check Point's own phrasing captures the point: technical replacement is far easier than community replacement. A new forum can launch in days; rebuilding trust takes much longer.

<figure>
  <img src="/assets/images/experimental/darknet-forums-fragmenting-xss-ramp-breachforums-after-a-seizure.svg" alt="Five-step flow from a darknet forum seizure through broken trust to private access deals." width="1200" height="675" loading="lazy">
  <figcaption>A seizure now tends to scatter a community across several short-lived venues rather than hand it to one successor (based on Check Point findings).</figcaption>
</figure>

## Which forums were taken down, and when?

Check Point's report does not list dates or agencies for each action, so the timeline below comes from news and research coverage of each takedown.

<figure>
  <img src="/assets/images/experimental/darknet-forums-fragmenting-xss-ramp-breachforums-takedown-timeline.svg" alt="Timeline of darknet forum takedowns from the May 2024 BreachForums seizure to the 2026 RAMP seizure." width="1200" height="675" loading="lazy">
  <figcaption>Six major disruptions in under two years removed the main English and Russian-speaking hubs (sources: TechCrunch, BleepingComputer, Brandefense, The Register).</figcaption>
</figure>

| Date | Action | Who acted |
|---|---|---|
| 15 May 2024 | BreachForums domains and its official Telegram channels seized | FBI with international partners (TechCrunch) |
| Mid-April 2025 | BreachForums goes offline | Not attributed (Brandefense) |
| 22 July 2025 | Suspected XSS administrator arrested, XSS domain seized | Ukrainian police at the request of Paris prosecutors, Europol assisting (BleepingComputer) |
| 9-10 October 2025 | Seizure banner on the 2025 BreachForums domain | FBI, DOJ and French agencies, per Brandefense citing The Record |
| 28 January 2026 | RAMP clearnet and Tor domains seized | FBI with the US Attorney's Office for the Southern District of Florida and DOJ CCIPS (The Register) |
| 4 March 2026 | LeakBase taken down | DOJ and Europol across 14 countries, per Brandefense citing SecureWorld |

### What was XSS?

XSS was a Russian-language forum active since 2013 with more than 50,000 registered users, according to BleepingComputer. It sold malware, access to compromised networks and advertising for ransomware-as-a-service platforms, even after banning ransomware topics in May 2021.

French investigators opened their case on 2 July 2021 and wiretapped thesecure.biz, a Jabber chat server tied to the forum's administrator. The sources disagree on the money: BleepingComputer reports at least 7 million dollars in profit, while Security Affairs reports more than 7 million euros. Security Affairs adds that XSS resurfaced on a new Tor address within days, with moderators dismissed and member balances zeroed.

### What was RAMP?

RAMP, short for Russian Anonymous Marketplace, was one of the few forums that openly allowed ransomware recruiting. The Register reports that a user called "Stallman", who claimed to be an operator, confirmed the seizure on XSS and said he would not start a new forum but would keep buying network access. A Flare analyst told The Register that the Nova and DragonForce ransomware groups were reportedly moving to a forum called Rehub.

## Where did BreachForums users go?

BreachForums was the main English-language hub for trading breached databases. After each takedown, Check Point saw activity drop on the main site and then reappear across several rivals rather than one heir.

The report names DarkForums, PwnForums, "the new RaidForums", Spear and BHF as alternative destinations. DarkForums stands out: Brandefense cites a July 2025 report that it grew 600% between April and June 2025, right after BreachForums went offline.

### Revivals, clones and broken trust

The BreachForums brand itself has split. Brandefense records that a reopened version, with claims from December 2025, closed in late March 2026 after its moderation team resigned on 27 March. Since then, rival sites have used the name and none has been verified as the original.

The forums are also vulnerable themselves. One Check Point figure shows PwnForums announcing on 22 October 2026 that its sites were back online and that PHP2SHELL had been patched. That is the same PHP flaw family covered in our explainer on [the phpAfterShell session bug](/experimental/phpaftershell-cve-2026-126714-php-session-rce/).

## Why did access broker ads fall while breaches rose?

An initial access broker is a criminal who obtains a foothold in an organisation, such as a working VPN login or a remote desktop account, and sells it to others, often ransomware affiliates. XSS and RAMP were among the main places these listings appeared.

Check Point counted 471 such posts a week before the XSS seizure and 339 after. Yet ransomware incidents did not follow that downward trend, which is the report's most important finding.

<figure>
  <img src="/assets/images/experimental/darknet-forums-fragmenting-xss-ramp-breachforums-before-after.svg" alt="Bar chart comparing darknet forum breach counts per month and access broker ads per week before and after." width="1200" height="675" loading="lazy">
  <figcaption>Breach listings grew while public access ads fell, a gap Check Point reads as reduced visibility rather than reduced supply (data: Check Point Exposure Management).</figcaption>
</figure>

### A visibility gap, not a market decline

Check Point's explanation is that more access deals now happen privately. A broker who already has reliable ransomware buyers has little reason to post publicly on a forum that might be seized next month. The report is careful: its data cannot confirm where these transactions moved.

Earlier data supports why this matters. Security Affairs cites Intel 471 figures of 4,878 access and credential listings between June 2024 and May 2025, with 70 later-named ransomware victims linked to them and a median of about 19 days between a listing and the victim appearing on a leak site. When those listings go private, that early warning window shrinks or disappears.

Ransomware volume itself kept climbing through 2026, as our comparison of [Q3 2026 ransomware reports on Qilin and The Gentlemen](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/) shows.

## How does this compare with earlier takedowns?

The pattern is not new, but it is faster. The table below compares the main hubs by what the sources say about their role and what happened next.

| Forum | Main language | Main trade | What happened after disruption |
|---|---|---|---|
| XSS | Russian | Access, malware, ransomware ads | Reappeared on Tor within days; trust damaged (Security Affairs) |
| RAMP | Russian | Ransomware recruiting, access | Operator said no successor; some groups reportedly moved to Rehub (The Register) |
| BreachForums | English | Breached databases, leaks | Repeated revivals and unverified clones; users spread to rivals (Check Point, Brandefense) |
| Exploit | Russian | Ransomware-permitting forum | Comparatively steady activity over two years (Check Point) |
| DutyFree, T1erOn3 | Russian | Ransomware-related | Smaller, more volatile communities, not direct replacements (Check Point) |

The difference from the RaidForums-to-BreachForums handover of 2022 is that there is no longer one obvious heir. Check Point describes leadership rotating between platforms instead of settling.

## Who is affected?

Every organisation whose data or logins end up for sale is affected, and the fragmentation makes it harder for them to find out. Check Point does not break its figures down by sector or country.

The practical impact falls on three groups:

- **Threat intelligence teams**, whose collection was built around a few dominant forums and now needs to cover many changing ones.
- **Security operations teams**, who can no longer rely on a forum listing as their first warning that access to their network is on sale.
- **Organisations hit by breach-data leaks**, since rising breach volumes mean more exposed customer and employee data in circulation. Our analysis of [how to read Nvidia breach claims on leak sites](/experimental/nvidia-breach-claim-gentlemen-ransomware/) shows why each claim still needs checking.

## How do you detect your own exposure?

The honest answer from this report is that watching forums is necessary but no longer sufficient. Detection has to start inside your own environment.

### Log sources worth watching

- **Identity provider sign-in logs** (Entra ID, Okta and similar): successful logins from new countries, hosting providers or anonymising networks, and MFA prompts the user did not start.
- **VPN and remote access logs**: logins outside working hours, from new devices, or using accounts that rarely connect remotely.
- **EDR alerts for infostealer malware**: an infostealer is malware that copies saved passwords, cookies and session tokens from a browser; a single infection can feed an access listing.
- **Credential leak monitoring**: matches for your domains in breach dumps and stealer logs, checked against whether the password or session is still valid.

### ATT&CK techniques to map

Check Point does not publish MITRE ATT&CK mappings for this report. The closest standard techniques for the activity it describes are T1650 (Acquire Access), where attackers buy a foothold from a broker, and T1078 (Valid Accounts), where that foothold is then used to log in. Detections built around valid-account misuse catch the access whether it was bought publicly or privately.

## What should defenders do now?

Check Point's recommendations, combined with what the takedown history shows, give a short priority list:

1. **Do not wait for an advertisement.** Investigate exposed credentials, infostealer detections and suspicious logins as soon as you see them, and confirm whether the access still works and what it could reach.
2. **Revoke sessions, not just passwords.** When a credential leaks, also revoke active sessions and tokens, because stolen cookies can bypass a password change.
3. **Enforce phishing-resistant MFA on remote access**, so a sold password alone is not a working foothold.
4. **Keep intelligence coverage current.** Review which forums and channels your provider monitors, because a fixed list of familiar venues will miss new ones.
5. **Validate spikes and question drops.** Treat a sudden burst on a new forum as unconfirmed, and treat a fall in listings as a reason to check coverage, not as proof of lower risk.
6. **Compare several sources.** Check Point advises against relying on any single platform's trend line.
7. **Connect outside findings to internal context.** For every leak, check whether the account still exists, whether the data is still sensitive and whether the service tied to the access is still in use.

## What is still unclear?

Several important questions remain open in the sources:

- **Methodology.** Check Point's public material does not list the exact forums monitored or the start and end dates of the two-year window.
- **Cause and effect.** Check Point states its figures do not show that fragmentation or the BreachForums shutdown caused the rise in breaches.
- **Where access moved.** The report suggests private channels but says its data cannot confirm this.
- **User movement.** Similar shifts in posting volume do not prove the same people moved between forums, Check Point notes.
- **Basic facts about XSS.** Sources disagree on whether the administrator made 7 million dollars or 7 million euros, and on the forum's exact lineage.

## The bottom line

Taking down darknet forums has made criminal trade messier and less trusting, but not smaller: Check Point saw breach listings rise 15.3% while the hubs fell. The more worrying number is the 28.1% drop in public access broker ads, because it most likely means access sales went quiet, not away. Defenders who relied on spotting their name in a forum listing need to find the stolen login in their own logs first.

## Sources

- Check Point Exposure Management (Uriel Sigal), [Darknet Forums Are Fragmenting as Observed Breach Activity Rises](https://blog.checkpoint.com/security/darknet-forums-are-fragmenting-as-observed-breach-activity-rises/), 24 November 2026
- Check Point Exposure Management, [The Status of Darknet Forums: Fragmentation, Not Decline](https://l.cyberint.com/hubfs/Status%20of%20Darknet%20Forums%20%E2%80%94%20Exposure%20Management%20Report.pdf) (PDF), November 2026
- Check Point Research, [30th November Threat Intelligence Report](https://research.checkpoint.com/2026/30th-november-threat-intelligence-report/), 30 November 2026
- BleepingComputer (Bill Toulas), [Ukraine arrests suspected admin of XSS Russian hacking forum](https://www.bleepingcomputer.com/news/security/ukraine-arrests-suspected-admin-of-xss-russian-hacking-forum/), 23 July 2025
- Security Affairs (Pierluigi Paganini), [XSS.is, The Forum That Ran the Ransomware Supply Chain Is Down. The Market Isn't](https://securityaffairs.com/194524/security/xss-is-the-forum-that-ran-the-ransomware-supply-chain-is-down-the-market-isnt.html), 30 June 2026
- The Register (Jessica Lyons), [Ransomware crims forced to take off-RAMP as FBI seizes forum](https://www.theregister.com/2026/01/28/fbi_seizes_ramp_forum/), 28 January 2026
- TechCrunch (Lorenzo Franceschi-Bicchierai), [FBI seizes hacking forum BreachForums again](https://techcrunch.com/2024/05/15/fbi-seizes-hacking-forum-breachforums-again), 15 May 2024
- Brandefense, [DarkForums and BreachForums: What Happened](https://brandefense.io/blog/breachforums-darkforums-succession-timeline/), updated 12 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
