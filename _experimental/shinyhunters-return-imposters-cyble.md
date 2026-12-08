---
title: "ShinyHunters Return: Cyble Unmasks 2 Imposter Groups"
short_title: "ShinyHunters Return"
description: "ShinyHunters return explained: Cyble says the new leak site is the real group, while SHINYCORP 2 and Espeon are imposters sharing one XMPP address."
date: 2026-12-08
order: 336
image: /assets/images/experimental/shinyhunters-return-imposters-cyble.png
image_alt: "ShinyHunters return analysis separating the real leak site from the SHINYCORP 2 and Espeon imposters"
tags: [ShinyHunters, SHINYCORP 2, Espeon, data extortion, PGP keys, Cyble, threat intelligence]
tldr:
  - "After arrests in September and October 2026, several personas claimed to be ShinyHunters. A new ShinyHunters onion leak site appeared on 23 November and disowned most of them."
  - "On 3 December 2026 Cyble Research and Intelligence Labs (CRIL) assessed the returning leak site as the real ShinyHunters and named two imposter clusters: SHINYCORP 2 and Espeon."
  - "The two 'rival' imposter clusters share an XMPP address and a Telegram handle, and none of their PGP keys match the keys of the returning operation."
  - "For victims, the practical rule is simple: a message signed in the ShinyHunters name proves who holds a key, not who holds your data. Demand proof of the data itself."
faq:
  - q: "Is ShinyHunters back?"
    a: "A new ShinyHunters onion leak site went live on 23 November 2026. Cyble assessed on 3 December that it is the genuine group, but BleepingComputer notes the PGP keys used to prove it had circulated widely, so imposters cannot be ruled out."
  - q: "Who are the ShinyHunters imposters?"
    a: "Cyble names two clusters: SHINYCORP 2, a Telegram channel run by the @reyswap persona with Aegis and Yukari, plus a matching ShinyHunters account on PwnForums; and Espeon, who ran the banned Scattered Lapsus Hunters channel."
  - q: "What is SHINYCORP 2?"
    a: "SHINYCORP 2 is a Telegram channel with 947 subscribers that claimed to be ShinyHunters, sold alleged breach data and advertised a ransomware affiliate program. Cyble assesses it as an imposter that mostly relisted old leaks without proof."
  - q: "Who is Rey from ShinyHunters?"
    a: "Rey is a ShinyHunters member based in Amman who, per Cyble, was in custody by 28 September 2026, was arrested by Jordanian authorities on 3 October and is cooperating with the FBI. The returning group says he had started running Telegram channels without its consent."
  - q: "How was the ShinyHunters return verified?"
    a: "The new site posted messages signed with two ShinyHunters PGP keys from 2020, which BleepingComputer confirmed. Those keys had been revoked in March 2026 and were rumoured to be held by several people, so the signatures prove key access, not identity."
  - q: "Were ShinyHunters members arrested in 2026?"
    a: "Yes, according to Cyble and BleepingComputer: a 24-year-old man in Amsterdam on 15 September, the member known as Rey in Jordan on 3 October, and Canadian security executive Edward Dubrovsky in Pennsylvania on 8 October on extortion conspiracy charges."
  - q: "What should a company do if it gets a ShinyHunters extortion email?"
    a: "Treat it as an incident until proven otherwise: check identity and SaaS logs for vishing, new MFA devices and bulk exports, ask for a verifiable sample of your own data, and involve law enforcement. A brand name or PGP signature alone proves nothing."
---

Two Telegram personas spent October and November calling each other fake ShinyHunters, yet they share the same XMPP address. That detail is one of the clearest findings in a 3 December 2026 report that tries to answer a question every extortion victim now asks: is the email in my inbox really from ShinyHunters?

In short: the ShinyHunters return is real according to Cyble Research and Intelligence Labs (CRIL), which assesses that the new onion leak site that appeared on 23 November 2026 is run by the genuine data-theft group, while two clusters using the name, SHINYCORP 2 and Espeon, are imposters. The return itself was first reported by BleepingComputer on 24 November 2026; Cyble's attribution analysis, published 3 December, is the new development this article covers.

* TOC
{:toc}

## What is ShinyHunters?

ShinyHunters is a financially motivated data-theft and extortion group active since 2020. Cyble describes it as specialising in large-scale breaches and supply chain attacks, and lists past incidents linked to it at Tokopedia, AT&T and Ticketmaster, the 2024 Snowflake customer data thefts, and a 2025 voice phishing campaign against Salesforce customers.

In 2026 the group was linked to attacks on Oracle PeopleSoft and on the FBI. One of those campaigns, a one-letter trick that slipped past a web application firewall, is covered in [how the PeopleSoft WAF bypass let ShinyHunters in](/experimental/shinyhunters-peoplesoft-waf-bypass-cve-2026-35273/).

A data leak site (DLS) is a website where an extortion group names victims and publishes their data when they do not pay. Whoever controls the DLS and its signing keys effectively controls the brand, which is why this dispute is about keys and sites rather than malware.

### How has the group operated?

Cyble's table of the group's methods shows a steady shift from code repositories to people:

| Period | Initial access | After access |
|---|---|---|
| 2019 to 2022 | Credential stuffing on GitHub, GitLab and Bitbucket; exposed .git folders and .env files | Searching code for AWS keys, copying cloud data |
| 2024 | Snowflake logins stolen by infostealers, on accounts without MFA | Bulk staging and download of data |
| 2025 | Vishing staff into authorising a modified Salesforce Data Loader app; abused OAuth tokens | Bulk Salesforce exports and extortion |
| 2025 to 2026 | Phone calls plus lookalike SSO pages; exploits in SAP NetWeaver, Oracle E-Business Suite and PeopleSoft | Enrolling attacker MFA devices, data theft, defacement |

## Why did ShinyHunters disappear?

Arrests. Cyble and BleepingComputer describe a run of law enforcement actions between September and October 2026:

- **15 September:** Dutch police arrested a 24-year-old Amsterdam man in an FBI-supported investigation. Media reports named him as Pepijn van der Stap, known as Umbreon, and the FBI described the detainee as one of the group's alleged leaders, per Cyble.
- **28 September to 3 October:** a member known as Rey, based in Amman, was in custody by 28 September, with law enforcement operating his access. Jordanian authorities arrested him on 3 October, and Cyble says he was cooperating with the FBI. BleepingComputer adds that he is also known as Dedale or Saif.
- **8 October:** the FBI arrested Canadian cybersecurity executive Edward Dubrovsky in Pennsylvania on extortion conspiracy charges, in a case media reports link to the ShinyHunters investigation.

After the arrests, BleepingComputer says the group's usual media contact stopped answering and its Telegram account was deleted. Cyble says the old onion DLS, which had listed 161 victims between 3 October 2025 and mid-October 2026, went offline.

<figure>
  <img src="/assets/images/experimental/shinyhunters-return-imposters-cyble-timeline.svg" alt="Timeline from the September 2026 arrests to the ShinyHunters return and Cyble's December report." width="1200" height="675" loading="lazy">
  <figcaption>The imposter channels filled the five-week gap between the old leak site going dark and the new one appearing. Data: Cyble CRIL, BleepingComputer.</figcaption>
</figure>

## What happened with the ShinyHunters return?

On 23 November 2026 a new ShinyHunters onion DLS appeared on Tor, with announcements in English and Russian. BleepingComputer reported it the next day and SecurityWeek on 25 November. According to Cyble and BleepingComputer, the site said:

- The group will speak only through its Exploit forum account, which it says it has held since 2020, and the new Tor site. It will stay off BreachForums-style forums.
- It disowned a list of names: HasanBroker, Aegis, Lapsus, Dengisan, Espeon/Kizaru, and anyone using labels such as Shiny, LulzSec, Anonymous or various APT and UNC names.
- Rey had worked with the group but later created Telegram channels without its consent. The group believes he is cooperating with authorities and rotated the DLS key he had used.
- It plans a new CDN for stolen data and will stop using its old backup servers, per BleepingComputer.

SecurityWeek noted that the comeback message came from the Exploit account linked to the group since 2020, and that DataBreaches had pointed out the original PGP key was reportedly leaked.

## Why are PGP keys the heart of the dispute?

PGP signatures are how extortion groups prove a message is theirs. A valid signature shows the sender holds the matching private key; it says nothing about who that person is. Each key is identified by a fingerprint, and Cyble refers to them by their last four characters.

BleepingComputer confirmed that the two November verification messages were signed with ShinyHunters keys created in January and August 2020, one of which had authenticated the group's messages to BleepingComputer in August 2025. The catch: both keys had been revoked in March 2026, when the group introduced a replacement key. None of the November messages BleepingComputer examined were signed with that March replacement.

Research by Sébastien Raoult, an alleged former member known as Sezyo, which Cyble cites, adds a further twist. It says the group's signing key was sold at some point and that an outside operator took over the DLS before being arrested after the September 2026 FBIJobs breach.

<figure>
  <img src="/assets/images/experimental/shinyhunters-return-imposters-cyble-pgp-keys.svg" alt="Four PGP key groups and the ShinyHunters personas that used each one." width="1200" height="675" loading="lazy">
  <figcaption>None of the imposter keys match the three keys used by the returning leak site. Data: Cyble CRIL, BleepingComputer.</figcaption>
</figure>

| Key (last 4) | Date | What Cyble observed |
|---|---|---|
| 89B3, CE51 | 2020 | Revoked 17 March 2026; named as signers of the two 23 November verification messages |
| 978A | March 2026 | Earlier DLS key, since replaced; recirculated by SHINYCORP 2 |
| AA78 | October 2026 | Posted by the forum ShinyHunters persona with the fingerprint of 978A, which does not match |
| 23D5 | October 2026 | Introduced on SHINYCORP 2 as Rey's key |
| 822E | October 2026 | New key that signed the 23 November announcement |

On 25 November, SHINYCORP 2 replied that federal agencies were misusing the older keys and called anyone showing access to them an FBI trap. Neither side's claim about who holds the keys has been independently verified.

## Who are the ShinyHunters imposters?

Cyble groups the most active pretenders into two clusters and assesses both as imposters.

### Imposter cluster 1: SHINYCORP 2 and @reyswap

SHINYCORP 2 is a Telegram channel with 947 subscribers, set up after an earlier channel was blocked. It lists @reyswap as founder and leader, Aegis (@egisasa) as partner and Yukari (@yukarri_blonde) as support. Cyble links it to an account calling itself ShinyHunters on PwnForums, a new English-language crime forum; Cyble's report spells the forum both PwnForums and PwsForums. The two share the @reyswap contact, the same Session messenger ID, the same backup Telegram links and the same affiliate program.

The inconsistencies Cyble lists are what give it away:

- The channel posed as Rey, while its own 26 October post reported Rey's detention in Jordan.
- It named Rey as founder on 21 October, then named Aegis as the real leader on 25 November.
- It repeatedly relisted previously publicised breaches without proof and quoted high prices.
- On 17 November it offered a BreachForums clone and its infrastructure for USD 3,000.

The affiliate offer, posted on 14 October and reposted on 28 October, was a ransomware-as-a-service deal: 80% to affiliates, 20% to the operator, a USD 1,000 joining fee described as refundable, and a one-month evaluation.

<figure>
  <img src="/assets/images/experimental/shinyhunters-return-imposters-cyble-claimed-records.svg" alt="Bar chart of record counts SHINYCORP 2 claimed to sell, from 560 million down to 50 million." width="1200" height="675" loading="lazy">
  <figcaption>Huge round numbers on household names are the signature of a relisting operation, not proof of new breaches. Data: Cyble CRIL.</figcaption>
</figure>

### Imposter cluster 2: Espeon and Scattered Lapsus Hunters

Espeon (espeonsh) ran a Telegram channel called Scattered Lapsus Hunters, with 895 subscribers before it was banned, presenting it as an alliance of ShinyHunters, Scattered Spider, Lapsus$ and UNC6783. Cyble says Espeon was an administrator on bf[.]st until being banned and on the now inactive breachforums[.]ai, and announced a BreachForums revival on breached[.]rs on 16 October.

Between October and November, Cyble says the cluster threatened Orange with a data leak unless it paid within 48 hours, offered alleged Telegram data for USD 100,000 under the UNC6783 name, offered Sea Lion Capital Management data for USD 15,000, and claimed a Stripe vulnerability and a Windows zero-day exploit. None of these claims is verified in the report. The fragmenting forum scene they move through is described in [darknet forums after XSS](/experimental/darknet-forums-fragmenting-xss-ramp-breachforums/) and the [BreachForums leak analysis](/experimental/breachforums-leak-august-handover-dump/).

### The link between the rivals

Espeon's supporters threatened Aegis and denied any tie to @reyswap. Yet Cyble found that @reyswap and Espeon share the XMPP address shinyc0rpsss@xmpp[.]jp and a matching Telegram handle. Public feuding while sharing contact infrastructure is a familiar pattern in brand-squatting: it creates noise that makes every claimant look equally credible.

## How does the real group compare with the imposters?

| | Returning ShinyHunters | SHINYCORP 2 cluster | Espeon cluster |
|---|---|---|---|
| Channel | Four onion DLS addresses, Exploit forum account | Telegram (947 subs), PwnForums | Telegram (895 subs, banned), IntelForums, DumpForums |
| Keys | 822E, plus 2020 keys 89B3 and CE51 | 23D5, AA78, recirculated 978A | None observed |
| Claims | Return, disowns others | Rey as leader, mass data sales, RaaS | Alliance with Scattered Spider, Lapsus$, UNC6783 |
| Cyble assessment | Genuine | Imposter | Imposter |

This is the second time in a month that the ShinyHunters label has split. Okta tied a former ShinyHunters vishing cluster to a separate site, covered in [INCEPTION leak site](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/), and INCEPTION denies any link to the name. Three different leak operations now orbit one brand.

<figure>
  <img src="/assets/images/experimental/shinyhunters-return-imposters-cyble-by-the-numbers.svg" alt="Four figures on the ShinyHunters dispute: old leak site victims, channel sizes and affiliate split." width="1200" height="675" loading="lazy">
  <figcaption>The imposter channels were small, under a thousand subscribers each, but loud enough to confuse victims and press. Data: Cyble CRIL.</figcaption>
</figure>

## Who is affected and how do you check exposure?

Two groups need to care. The first is any organisation that receives an extortion message under the ShinyHunters name: it must decide whether a breach happened, whatever the sender's real identity. The second is any company named in SHINYCORP 2's sale listings, which Cyble says included government bodies, banks, telecoms, airlines and healthcare providers.

To check exposure, focus on the access paths the real group has used rather than on the name in the email:

- **Identity provider logs:** password resets followed by new MFA device enrolments, especially after an inbound support call.
- **SaaS audit logs:** new connected apps or OAuth grants in Salesforce or similar CRMs, and bulk exports or API pulls.
- **Code platforms and cloud:** leaked tokens in repositories, and keys used from unfamiliar networks.
- **Internet-facing enterprise apps:** patch status of SAP NetWeaver, Oracle E-Business Suite and PeopleSoft, all listed by Cyble as past targets.

## How do you detect ShinyHunters-style intrusions?

Cyble maps the group's activity to a long list of MITRE ATT&CK techniques. The ones most useful for detection are:

| Technique | ID | What to watch |
|---|---|---|
| Phishing: Spearphishing Voice | T1566.004 | Help desk and user reports of unexpected IT support calls |
| Valid Accounts: Cloud Accounts | T1078.004 | Sign-ins from new ASNs right after a reset |
| Account Manipulation: Device Registration | T1098.005 | New MFA factors or devices added outside normal process |
| Steal Application Access Token | T1528 | New OAuth apps and token grants in SaaS tenants |
| Data from Information Repositories: CRM | T1213.004 | Large report exports or Data Loader activity |
| Exploit Public-Facing Application | T1190 | Exploit attempts on ERP and web apps |
| Exfiltration Over Web Service | T1567 | Large uploads to cloud storage after the above |

Cyble publishes onion addresses, server IPs, extortion email addresses and messenger IDs for both the real group and the imposters. Link to the [full Cyble indicator list](https://cyble.com/blog/shinyhunters-mposters-vs-returning-operators/) rather than copying it; the useful split is that some extortion email addresses were posted by both the real group and imposter cluster 1, so an address alone does not identify the sender.

## How should you handle a ShinyHunters extortion message?

In priority order:

1. **Assume a breach until your logs say otherwise.** Imposters relist old data, but the real group steals real data. Start the incident process before arguing about who sent the email.
2. **Ask for proof of your data, not proof of identity.** A PGP signature shows key access, and Cyble and BleepingComputer both show keys have circulated. A sample of records only you hold is better evidence.
3. **Check whether the data is old.** Compare any sample against previously published breaches; SHINYCORP 2 repeatedly relisted public leaks.
4. **Enforce phishing-resistant MFA.** The group's recent access came from vishing and lookalike SSO pages, which FIDO2 passkeys defeat.
5. **Lock down SaaS integrations.** Restrict who can approve connected apps and alert on bulk exports.
6. **Patch internet-facing ERP and middleware.** The 2025 and 2026 campaigns used SAP, Oracle EBS and PeopleSoft flaws.
7. **Bring in law enforcement early.** Several members are in custody and cooperating, and agencies are actively working the case.

## What is still unknown?

- **Cyble's confidence level.** The report says "we assess" but gives no confidence grade. Its sister outlet, The Cyber Express, is the main outlet repeating the finding, so independent confirmation is thin.
- **Who holds the keys.** BleepingComputer says the 2020 keys were rumoured to be held by many people, and the March 2026 replacement key was not used in November.
- **Whether the returning operators are the same people.** Signing keys and an old forum account show continuity of assets, not of personnel.
- **The forum's name.** Cyble's report alternates between PwnForums and PwsForums.
- **What the imposters actually stole.** None of the SHINYCORP 2 or Espeon claims is verified in the sources.
- **The key sale.** Raoult's claim that a signing key was sold and an outside operator ran the DLS is cited by Cyble but not independently confirmed.

## The bottom line

The ShinyHunters return is, on Cyble's reading, genuine, and the louder Telegram claimants are imposters who share infrastructure while pretending to feud. But the evidence on both sides rests on PGP keys that have changed hands before. For defenders the name on the ransom note matters less than the logs: verify the data, not the brand.

## Sources

- Cyble Research and Intelligence Labs, [Decoding ShinyHunters: Separating the Real Operators from the Imposters](https://cyble.com/blog/shinyhunters-mposters-vs-returning-operators/), 3 December 2026
- The Cyber Express, [CRIL Separates Real ShinyHunters From SHINYCORP 2](https://thecyberexpress.com/shinyhunters-dls-operation-shinycorp-2-espeon/), 3 December 2026
- BleepingComputer, [ShinyHunters claims to return after FBI arrests, uses old PGP keys as proof](https://www.bleepingcomputer.com/news/security/shinyhunters-resurfaces-after-fbi-arrests-uses-old-pgp-keys-as-proof/), 24 November 2026
- SecurityWeek, [ShinyHunters Claims Comeback as Inception Group Denies Ties](https://www.securityweek.com/shinyhunters-claims-comeback-new-inception-group-rejects-alleged-ties/), 25 November 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
