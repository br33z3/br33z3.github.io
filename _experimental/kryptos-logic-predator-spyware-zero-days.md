---
title: "Kryptos Logic: US Firm Named as Predator Zero-Day Source"
short_title: "Kryptos Logic"
description: "Kryptos Logic, a US security firm, supplied iOS and Android zero-days used by Predator spyware from 2021 to at least 2024, Amnesty and Lighthouse Reports say."
date: 2026-12-15
order: 410
image: /assets/images/experimental/kryptos-logic-predator-spyware-zero-days.png
image_alt: "Kryptos Logic named by Amnesty as a supplier of Predator spyware zero-day exploits"
tags: [Kryptos Logic, Predator spyware, Intellexa, zero-day, iOS exploits, mercenary spyware, threat intelligence]
tldr:
  - "On 14 December 2026, Amnesty International's Security Lab and Lighthouse Reports named Kryptos Logic, a small US security company near Los Angeles, as a key supplier of iOS and Android zero-day exploits to Intellexa, the maker of Predator spyware."
  - "Amnesty says it holds the supply link with a high degree of certainty and that Kryptos Logic appears to have kept supplying Intellexa until at least 2024, after US sanctions began in July 2023."
  - "The evidence combines a 2020 Israeli shareholder lawsuit describing a Los Angeles supply deal with code analysis: drug-slang exploit names such as Smack, Crank and Molly, a Safari framework called JSKit, and build strings left in Predator's code."
  - "Kryptos Logic confirms a past business relationship, says it stopped after a Treasury designation and disputes the findings. Every named flaw is patched, so updating devices and using Lockdown Mode remain the main defences."
faq:
  - q: "What is Kryptos Logic?"
    a: "Kryptos Logic is a small US cybersecurity company south of Los Angeles, founded in 2008 by Salim Neino, that publicly markets threat intelligence services. It became widely known in 2017 when researcher Marcus Hutchins, then working for it, helped find the WannaCry kill switch."
  - q: "Did Kryptos Logic make Predator spyware?"
    a: "No. Amnesty International says it does not allege that Kryptos Logic developed or sold spyware or malware. The claim is that Kryptos Logic supplied zero-day exploits that Intellexa built into its Predator infection chains."
  - q: "Who found that Kryptos Logic supplied Intellexa?"
    a: "Amnesty International's Security Lab and Lighthouse Reports, in a joint investigation called Hidden Exploits published on 14 December 2026 with Mother Jones, Inside Story, Haaretz and FIND."
  - q: "What are the Smack, Crank and Molly exploits?"
    a: "They are internal code names for iOS exploit chains used by Intellexa. Amnesty says sources describe these drug-slang names as Kryptos Logic's naming scheme. Smack, for example, covered iOS 16.0 to 17.0 and was patched in iOS 17.0.1 in September 2023."
  - q: "What did Kryptos Logic say about the Intellexa report?"
    a: "It confirmed a past business relationship, said it stopped working with Intellexa after learning about a US Treasury designation, and disputed the findings. It did not say which designation or when, and said it did not sell malware."
  - q: "Is my iPhone at risk from the Kryptos Logic exploits?"
    a: "Not if it is up to date. Every flaw named in the reports has been patched, the most recent in iOS 26.3 in February 2026. People at high risk should also consider Apple's Lockdown Mode."
  - q: "How can I check a phone for Predator spyware?"
    a: "Amnesty's Mobile Verification Toolkit (MVT) checks iOS backups and Android devices against published indicators. It is a tool for investigators, and a clean result cannot prove a phone is safe, so high-risk users should contact a helpline such as Access Now's."
  - q: "Is Kryptos Logic sanctioned?"
    a: "No sanctions or legal findings against Kryptos Logic have been reported. US sanctions apply to Intellexa, its founder Tal Dilian and related companies, starting with the Entity List in July 2023."
---

A US security company best known for helping stop WannaCry is now named as a key source of the zero-day exploits behind Predator, one of the most notorious mercenary spyware products. Amnesty International says the supply ran from at least 2021 until at least 2024, well after Washington began sanctioning Predator's maker.

Kryptos Logic, a small firm south of Los Angeles, supplied iOS and Android zero-day exploits to Intellexa, the company behind Predator spyware, according to an investigation first published on 14 December 2026 by Amnesty International's Security Lab and Lighthouse Reports. Amnesty holds the link with a high degree of certainty. Kryptos Logic confirms a past business relationship but disputes the findings.

* TOC
{:toc}

## What is Kryptos Logic?

Kryptos Logic is a US cybersecurity company that publicly sells itself as a threat intelligence service. Lighthouse Reports says it was founded in 2008 by Salim Neino with 120,000 dollars from friends and family, and that it also sold zero-day exploits, which it never advertised.

A zero-day exploit is code that abuses a software flaw the vendor does not yet know about, so no patch exists when it is used. On phones, several exploits are usually chained: one to get code running in the browser or a messaging app, others to escape the sandbox and take over the operating system.

### The WannaCry connection

Kryptos Logic's public profile came from May 2017. Marcus Hutchins, then 22 and working for the firm from England, helped find the kill switch that slowed the WannaCry ransomware. Lighthouse notes that Neino later testified to a US House committee and warned how low the entry barrier to exploiting vulnerabilities had become.

## What is Predator spyware and who is Intellexa?

Predator is commercial spyware sold by the Intellexa consortium, which Tal Dilian founded in 2019. Mercenary spyware is the term researchers use for hacking tools that private companies build and sell to governments to target specific people.

Google's Threat Intelligence Group reported in December 2025 that of about 70 zero-days its researchers documented since 2021, 15 were tied to Intellexa. Google described Intellexa as one of the most prolific buyers and users of mobile-browser zero-days, and said it increasingly buys chain components from outside parties. The new investigation names one of those parties.

<figure>
  <img src="/assets/images/experimental/kryptos-logic-predator-spyware-zero-days-key-numbers.svg" alt="Four figures summarising Intellexa's zero-day use and the Kryptos Logic supply period" width="1200" height="675" loading="lazy">
  <figcaption>Intellexa accounted for about one in five zero-days Google documented since 2021. Data: Google Threat Intelligence Group, Amnesty Security Lab.</figcaption>
</figure>

### Predator's known victims

Predator has been linked to the surveillance of Egyptian opposition politician Ayman Nour, Greek journalist Thanasis Koukakis and US-Greek former Meta employee Artemis Seaford. Lighthouse lists Armenia, Oman, Colombia, Côte d'Ivoire, the Philippines, Germany and Greece among the countries in earlier reporting, and Google warned several hundred accounts linked to Intellexa customer targeting since 2023.

## How the Kryptos Logic link was found

The attribution rests on two independent strands: a court document that describes a business deal, and code analysis that ties specific exploits to that deal.

### The 2020 lawsuit and the Los Angeles meeting

In 2020, Avraham Rubinstein, a shareholder in the Aliada Group, part of the Intellexa consortium, sued former partners in Israel. His role had been buying new exploits for Intellexa. The complaint was heavily redacted, but the reporters say they recovered the full filing. The case was later settled out of court, so its allegations were never tested.

According to that filing, in February 2020 Rubinstein and two partners spent three days at a Marriott in Los Angeles with Salim Neino and Israeli exploit broker Maor Shwartz. They agreed a long-term collaboration on iOS and Android vulnerabilities with revenue sharing. Intellexa had just lost its exploit supply after Google patched three of its zero-days. Shwartz did not respond to requests for comment.

### Code names, frameworks and leftover strings

Amnesty's Security Lab then matched exploit code to the deal. Sources told the researchers that Kryptos Logic named its iOS exploits after drug slang, and those names recur across Intellexa chains: Smack, Crank, Molly, Yaba, Shabu and NexusFlip.

The Safari exploits were built on a framework called JSKit, whose debug strings number exploits from 4 to 11. Intellexa's 2023 chain against Egypt left a build label reading "ios16.5-smackjs8-production" in compiled code. Amnesty says it attributes the Smack chain with high confidence, and Chrome flaw CVE-2023-4762 as highly likely, because it shares a V8 framework.

<figure>
  <img src="/assets/images/experimental/kryptos-logic-predator-spyware-zero-days-evidence-chain.svg" alt="Five-step evidence chain linking a 2020 lawsuit and exploit code to Kryptos Logic" width="1200" height="675" loading="lazy">
  <figcaption>No single clue proves the link; the court filing and four kinds of code evidence point the same way. Data: Amnesty Security Lab, Lighthouse Reports.</figcaption>
</figure>

## Which exploits and iOS versions were involved?

Amnesty's technical briefing lists Intellexa's iOS chains by the versions they targeted. Several never received a public CVE, which means Apple fixed the bug without a separate advisory or the flaw was closed by a wider change.

| Chain | iOS versions | Public CVEs |
|---|---|---|
| NexusFlip | 14.0 to 14.8.1 | None |
| Shabu | 15.0 to 15.1.1 | CVE-2022-32793, CVE-2021-30983 |
| Crank | 15.2 to 15.6.1 | CVE-2022-32894, CVE-2022-32917, CVE-2022-42827 |
| Molly | 15.3 to 15.4 | CVE-2022-26771 |
| Yaba | 16.0 to 16.3 | None |
| Smack | 16.0 to 17.0 | CVE-2023-41991, CVE-2023-41992, CVE-2023-41993 |
| Primus | 17.0.1 to 17.2.1 | None (fixed in iOS 17.3 and 17.4) |

Apple patched the Smack chain on 21 September 2023 in iOS 17.0.1 and 16.7. That chain is the one Google and Citizen Lab captured in Egypt in 2023, with a payload Google tracks as PREYHUNTER that can record calls, log keystrokes and take camera images.

<figure>
  <img src="/assets/images/experimental/kryptos-logic-predator-spyware-zero-days-ios-chains.svg" alt="Bar chart of public CVE counts for the Shabu, Crank, Molly and Smack iOS exploit chains" width="1200" height="675" loading="lazy">
  <figcaption>Three of the four chains with public CVEs relied on two or three separate bugs. Data: Amnesty Security Lab.</figcaption>
</figure>

### Primus and Gruber: the 2024 evidence

The Primus chain matters most for the timeline. Its latest build targeted iOS 17.2.1, released in December 2023, and still used Smack file paths. One of its privilege-escalation exploits, called Gruber, stayed a zero-day until iOS 17.3 in January 2024. That is why Amnesty's lead researcher Donncha Ó Cearbhaill says Kryptos Logic appears to have kept supplying Intellexa until at least 2024.

## Who was targeted with Kryptos Logic exploits?

Amnesty's briefing ties Kryptos-linked chains to five people infected in 2021:

| Target | Country | When | Delivery |
|---|---|---|---|
| Ayman Nour | Egypt | June 2021 | Not stated (also hit by Pegasus) |
| Exiled journalist (unnamed) | Egypt | June 2021 | Not stated |
| Thanasis Koukakis | Greece | 12 July to 24 Sept 2021 | SMS link |
| Ahmed Eltantawy | Egypt | 15 Sept 2021 | SMS link |
| Artemis Seaford | Greece | Sept to at least 16 Nov 2021 | COVID vaccine lure |

The same exploit lineage then travelled further. Google attributed 2023 and 2024 watering-hole attacks on Mongolian government sites to Russia's APT29 with moderate confidence, and Amnesty says those chains match Kryptos frameworks, including a variant of CVE-2023-41993. For a different APT29 watering-hole operation this year, see our breakdown of the [APT29 watering hole that poisoned one analytics script](/experimental/apt29-watering-hole-plerdy-poisoned-source/).

## Timeline: sanctions did not stop the supply

The investigation's sharpest point is timing. The US Commerce Department added Intellexa and affiliates to the Entity List in July 2023, which restricts US exports to them. Treasury sanctioned Dilian and several companies on 5 March 2024 and added more executives and entities, including Aliada Group, in September 2024.

<figure>
  <img src="/assets/images/experimental/kryptos-logic-predator-spyware-zero-days-timeline.svg" alt="Timeline from the 2020 Los Angeles meeting to the December 2026 Kryptos Logic investigation" width="1200" height="675" loading="lazy">
  <figcaption>Exploits linked to Kryptos Logic were still in Intellexa chains months after the July 2023 Entity List designation. Data: Amnesty Security Lab, Lighthouse Reports.</figcaption>
</figure>

Kryptos Logic says it stopped working with Intellexa after learning of the Treasury designation. Amnesty notes the company did not say which designation or when, and did not dispute continued dealings after July 2023.

### What Kryptos Logic and others said

Kryptos Logic told the reporters their questions did not establish a basis for attributing downstream use to it, called some information inaccurate, and objected to the terms "hacking tools" and "malware" being used interchangeably with exploits. Dilian said in a statement that technology providers only supply tools and governments make operational decisions. Snapchat, whose LensCore flaw CVE-2024-5436 appeared in a related exploit called ToughBrass, said no users were targeted.

Amnesty states that it does not allege Kryptos Logic developed or sold spyware. No sanctions, charges or legal findings against Kryptos Logic have been reported.

## How this compares with other spyware investigations

This report is unusual because it names a supplier, not a spyware vendor or customer.

| Case | Reported by | Date | What it named |
|---|---|---|---|
| Intellexa zero-days | Google Threat Intelligence Group | Dec 2025 | 15 Intellexa zero-days, PREYHUNTER payload |
| Coruna and DarkSword kits | Google | Mar 2026 | iOS exploit kits; Amnesty finds Primus and Smack overlaps |
| Paragon in Thailand | Citizen Lab | 10 Dec 2026 | Spyware vendor, one high-profile victim |
| Hidden Exploits | Amnesty, Lighthouse Reports | 14 Dec 2026 | The exploit supplier behind Predator |

Days earlier, Citizen Lab tied [Paragon spyware to five hacks of Thailand's opposition leader](/experimental/paragon-spyware-thailand-opposition-leader/). Both cases show the iPhones of politicians and journalists remain the main target, and both vendors kept operating despite years of public exposure. Google also reported that Intellexa has used malicious ads since early 2025 to fingerprint and redirect targets, a technique close to the one in our article on [MoldyRoost, the ad domains that exploited iPhones on load](/experimental/moldyroost-iphone-malvertising-ios-exploits/).

## Who is affected and how to check exposure

Predator targets are chosen individually: journalists, opposition figures, lawyers, activists and officials. For most organisations the realistic exposure is a few high-risk staff, not the whole fleet.

1. **Check iOS versions.** Every flaw named in the reports is patched. Any device below current iOS should be treated as exposed to the whole class of chains, not just these.
2. **Look for Apple or Google threat notifications.** Both companies warn users they believe were targeted by state-backed attackers. Treat them as serious and get expert help.
3. **Identify high-risk users.** Staff who travel to, report on or work with governments named in Predator reporting deserve a separate device policy.

## How to detect Predator and similar spyware

Mobile spyware leaves few traces an enterprise SOC can see, and neither report publishes MITRE ATT&CK mappings or a new indicator list. Detection relies on device forensics and network signals.

### Device forensics with MVT

The Mobile Verification Toolkit (MVT), released by Amnesty's Security Lab in 2021, decrypts iOS backups, parses system databases and logs, extracts Android diagnostics and compares records against STIX2 indicator lists, including those in the mvt-indicators repository. Its documentation warns it is built for investigators, and that public indicators alone cannot show a device is clean.

### Network and delivery signals

- **One-time links.** Google says Intellexa mostly delivers exploits through single-use links in end-to-end encrypted messaging apps, so a link that fails on a second click is a warning sign.
- **DNS and proxy logs.** On managed devices, compare traffic against the domains Google added to Safe Browsing and the indicators in Google's Intellexa collection, and against Amnesty's published Predator indicators.
- **Malicious ads.** Since early 2025 Intellexa has used ad platforms to fingerprint targets and redirect them to exploit servers, according to Google.

## What defenders should do

1. **Patch fast.** Enforce the latest iOS, Android and Chrome versions through device management. The most recent flaw linked to this lineage, a DarkSword bug, closed in iOS 26.3 on 11 February 2026.
2. **Turn on Lockdown Mode for high-risk users.** Apple's Lockdown Mode blocks most message attachments and link previews, restricts complex web technologies and blocks unknown FaceTime callers. It runs on iOS 16 and later, but blocks MDM enrolment while on, so plan for that.
3. **Run MVT on suspected devices** with consent, and send results to specialists such as Amnesty's Security Lab or Access Now's Digital Security Helpline.
4. **Review exploit vendors in your supply chain.** If your organisation buys vulnerability research or threat intelligence, ask suppliers who else they sell exploits to. This case shows a threat intelligence brand and an exploit business can sit in the same company.

## Open questions

- **Who built DarkSword?** Leaked DarkSword code contains Smack comments and a Safari exploit resembling Kryptos exploit 6, but Amnesty says it is not making a determination about DarkSword's origin.
- **When did supply really end?** Kryptos Logic names no date. Amnesty's evidence stops at early 2024.
- **Who supplied Intellexa's 2025 zero-days?** Coverage notes it is unclear who provided the Chrome and Android zero-days Intellexa used in 2025, such as CVE-2025-6554, which Google saw exploited in June 2025.
- **Was Kryptos the only source?** Google says Intellexa buys from several parties, and the reports do not claim exclusivity.
- **Legal consequences.** The lawsuit was settled, and the evidence is code matching, not a court finding. Policy is also shifting: Lighthouse reports the US lifted sanctions on three Intellexa-linked people in late 2025, and the Pall Mall Process published a code of conduct in November 2026 that critics called a weak opening move.

## The bottom line

Kryptos Logic has now been publicly named, with documents and code, as a long-term zero-day supplier to Predator. Sanctions on Intellexa did not cut off its exploit pipeline quickly, which means buyers can keep working while suppliers stay out of view. For defenders the practical answer has not changed: patch phones fast, protect the few people who are real targets with Lockdown Mode, and treat threat notifications as incidents.

## Sources

- [Amnesty International Security Lab: The Spyware Supply Chain, behind Intellexa's zero-day arsenal](https://securitylab.amnesty.org/latest/2026/12/the-spyware-supply-chain-behind-intellexas-zero-day-arsenal/)
- [Lighthouse Reports: Hidden Exploits](https://www.lighthousereports.com/investigation/hidden-exploits/)
- [Google Threat Intelligence Group: Sanctioned but Still Spying, Intellexa's prolific zero-day exploits continue](https://cloud.google.com/blog/topics/threat-intelligence/intellexa-zero-day-exploits-continue)
- [The Hacker News: Researchers identify Kryptos Logic as supplier of zero-days used in Predator spyware attacks](https://thehackernews.com/2026/12/researchers-identify-kryptos-logic-as.html)
- [SC Media: Amnesty International links US firm to Intellexa spyware exploits](https://scworld.com/brief/amnesty-international-links-us-firm-to-intellexa-spyware-exploits)
- [Apple: About Lockdown Mode](https://support.apple.com/en-us/105120)
- [Mobile Verification Toolkit documentation](https://docs.mvt.re/en/latest/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
