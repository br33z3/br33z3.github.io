---
title: "Inception Extortion Group: Unit 42 Finds ARTEX in Its Kit"
short_title: "Inception and ARTEX"
description: "Unit 42 ties the Inception extortion group (CL-CRI-1331) to the ARTEX AI framework after its console leaked on port 8787. What changed and how to detect it."
date: 2026-12-17
order: 475
image: /assets/images/experimental/inception-extortion-group-artex-unit-42.png
image_alt: "Inception extortion group linked by Unit 42 to the ARTEX agentic offensive framework"
tags: [Inception extortion group, CL-CRI-1331, ARTEX, The Com, Unit 42, vishing, threat intelligence]
tldr:
  - "On 15 December 2026 Palo Alto Networks Unit 42 published a threat brief tying ARTEX, an agentic offensive framework, to Inception, a Com-affiliated data extortion brand it tracks as CL-CRI-1331."
  - "The link came from an attacker mistake: the source IP of an api-recon scan briefly exposed an ARTEX console on port 8787, alongside i#### folders, an artex-prefixed temporary email and task files."
  - "Unit 42's Matt Brady told CyberScoop it is the first time a Com-linked group has been tied to a tool like ARTEX, but Unit 42 cannot say whether Inception runs it or buys access from someone who does."
  - "Inception still gets in mainly through phone calls and fake SSO login pages, so help desk verification and phishing-resistant MFA remain the first fixes; Unit 42 also published four User-Agent strings to hunt for."
faq:
  - q: "What is the Inception extortion group?"
    a: "Inception is a data extortion brand that launched a Tor leak site on 17 November 2026 and named victims such as AMD, Cigna Healthcare, Paychex and Henry Schein. It steals data and demands payment without encrypting systems. Unit 42 tracks it as CL-CRI-1331 and calls it Com-affiliated."
  - q: "What is CL-CRI-1331?"
    a: "CL-CRI-1331 is Palo Alto Networks Unit 42's cluster name for the activity behind the Inception extortion brand."
  - q: "Is Inception using ARTEX?"
    a: "Unit 42 says ARTEX was used in an Inception extortion incident it investigated, and CyberScoop reports the finding at moderate to high confidence. Unit 42 cannot say whether Inception operates ARTEX itself or works with an access broker who does."
  - q: "What is ARTEX?"
    a: "ARTEX is an open-source multi-agent AI penetration testing framework first published in mid-2026 and widely forked. Unit 42 counted 609 internet-facing ARTEX hosts as of October 2026, and criminal and espionage groups have used it to automate intrusions."
  - q: "What is The Com?"
    a: "The Com is a loose global network of financially motivated criminal crews known for social engineering such as phone-based help desk scams. CyberScoop describes it as a collective whose members commit financially motivated, sexual and violent crimes."
  - q: "How does Inception break into companies?"
    a: "According to Unit 42, ReversingLabs and ZeroFox, Inception mainly uses vishing: callers pose as support staff and steer employees to fake single sign-on pages on legal-themed lookalike domains, then coach them through MFA. ARTEX adds a second, technical route alongside this."
  - q: "Which User-Agent strings did Unit 42 publish for ARTEX?"
    a: "Unit 42 listed Mozilla/5.0 (spa-api-recon), Mozilla/5.0 (spa-api-recon spider), Mozilla/5.0 (artex-recon) and python-requests/2.34.2. The last one is a common library string, so treat it as weak evidence on its own."
  - q: "Is Inception the same as ShinyHunters?"
    a: "Not confirmed. ZeroFox links Inception to a cluster it tracks as O-UNC-053, which earlier posted victims on the ShinyHunters leak site, and rates a ShinyHunters origin as a roughly even chance. Inception's own leak site denied any affiliation on 24 November."
---

For a month the Inception extortion group looked like a classic Com crew: phone calls, fake login pages, a leak site, a short deadline. Then one of its operators left an AI attack console open on the internet, and Palo Alto Networks Unit 42 saw it.

In short: Unit 42 says the Inception extortion group, a Com-affiliated data theft brand it tracks as CL-CRI-1331, has used ARTEX, the open-source agentic offensive framework, in at least one extortion incident. It is the first time a group tied to The Com has been linked to a tool like ARTEX, according to Unit 42 researcher Matt Brady.

The finding was first published on 15 December 2026 in a Unit 42 threat brief by Reese Lewis and Matt Brady on the company's timely threat intel GitHub repository, then reported by CyberScoop on 16 December and by The IT Nerd on 17 December. This article explains who Inception is, how Unit 42 found ARTEX, what it changes for defenders, and what is still unclear.

* TOC
{:toc}

<figure>
  <img src="/assets/images/experimental/inception-extortion-group-artex-unit-42-key-figures.svg" alt="Four figures from the Unit 42 Inception brief: port 8787, four User-Agents, four sectors, a first for the Com." width="1200" height="675" loading="lazy">
  <figcaption>A short brief with a big implication: a vishing crew now has an AI intrusion tool in the picture. Data: Unit 42, CyberScoop.</figcaption>
</figure>

## What is the Inception extortion group?

Inception is a data extortion brand: it steals data and threatens to publish it, but does not encrypt systems the way classic ransomware does. ZeroFox calls this encryption-less extortion and says the group very likely publishes data once a deadline passes.

Its Tor leak site became publicly visible on 17 November 2026, when ransomware.live indexed it, according to ReversingLabs. The first page named AMD, Cigna Healthcare, Henry Schein, Paychex and PepsiCo. AutoZone followed on 19 November and Lucid Motors on 21 November. ReversingLabs stresses that these are the attacker's claims and are not verified.

### One group, several names

Different vendors use different labels for the same activity:

| Name | Who uses it | What it refers to |
|---|---|---|
| Inception | The group itself, all vendors | The extortion brand and leak site |
| CL-CRI-1331 | Palo Alto Networks Unit 42 | The activity cluster behind the brand |
| O-UNC-053 | ZeroFox | A vishing cluster ZeroFox says is likely connected |
| The Com | Unit 42, CyberScoop | The wider criminal ecosystem Inception is affiliated with |

ZeroFox assesses there is a roughly even chance that Inception was set up by dispersed members of ShinyHunters, because O-UNC-053 posted victims to the ShinyHunters leak site between March and September 2026. Inception's leak site denied any ShinyHunters affiliation on 24 November. We covered that question in detail in [INCEPTION Leak Site: Is It ShinyHunters Under a New Name?](/experimental/inception-leak-site-o-unc-053-shinyhunters-vishing/).

### What is The Com?

The Com is a loose, global network of mostly financially motivated criminal crews that specialise in social engineering. CyberScoop describes it as a collective whose members also commit sexual and violent crimes. Unit 42 has previously split Com vishing activity into seven groups, which we explained in [Com Vishing Attacks: 7 Groups, One Fake IT Help Desk Call](/experimental/com-vishing-attacks-bling-libra-unit-42/).

## What did Unit 42 publish on 15 December?

The brief is short, and that matters: most of what is known comes from a few lines of notes. Its title says ARTEX agentic offensive framework (AOF) use is tied to CL-CRI-1331, which it calls the Inception extortion brand.

An agentic offensive framework, in one sentence, is software in which AI agents plan and run steps of an attack, such as reconnaissance and exploitation, with little human input.

The brief makes four claims:

1. Unit 42 investigated an Inception extortion incident in which the attacker enumerated the victim's infrastructure with the api-recon skill, a module that maps exposed APIs.
2. The source IP address of that activity briefly exposed an ARTEX console on port 8787.
3. The attackers accidentally exposed further ARTEX evidence: directories named with an i followed by four characters, a temporary email address with an artex prefix and a number, and task files.
4. Follow-up work showed wider targeting of organisations in healthcare, manufacturing, high technology and retail.

<figure>
  <img src="/assets/images/experimental/inception-extortion-group-artex-unit-42-how-unit-42-found-it.svg" alt="Four steps showing how Unit 42 linked an Inception incident to an exposed ARTEX console." width="1200" height="675" loading="lazy">
  <figcaption>The link rests on operator mistakes, not on malware analysis: an open console and leftover files. Data: Unit 42 threat brief.</figcaption>
</figure>

CyberScoop reports that Unit 42 holds the finding at moderate to high confidence. The brief itself says the change introduces a new possibility: defenders who see ARTEX in their environment may be dealing with a Com-affiliated extortion actor, not only the espionage or financially motivated clusters seen so far.

### Why is this a first?

Brady told CyberScoop that, to his knowledge, Com actors such as Inception usually rely on vishing rather than exploiting internet-facing systems, known vulnerabilities or misconfigurations. ARTEX is built for exactly that second kind of work. Unit 42's notes describe the adoption as a change in the standard playbook.

## How does Inception normally get in?

The phone call is still the main door. All three sources that describe its access methods agree on the basic pattern.

### The vishing pattern

Vishing, or voice phishing, is social engineering by phone. ZeroFox describes Inception operators calling employees while posing as support staff, sending them to a fake login page that captures single sign-on (SSO) credentials, and coaching them through MFA prompts so the attacker's session is approved.

ReversingLabs adds the infrastructure detail. The lure domains combine the victim's brand with legal terms, in the pattern legal-brand.com and variants. They have no mail records at all (no MX, DKIM or DMARC), so they never pass through email filters. Visitors who are not the target are quietly forwarded to the real company login page. Most targets used Okta; one used NetIQ / OpenText Access Manager.

### The infrastructure in numbers

ReversingLabs grouped the domains it found by confidence:

<figure>
  <img src="/assets/images/experimental/inception-extortion-group-artex-unit-42-lure-domains.svg" alt="Bar chart of Inception lure domains: 21 confirmed SSO kits, 41 high confidence, 4 medium confidence." width="1200" height="675" loading="lazy">
  <figcaption>66 lookalike domains in total, most of them with no direct kit evidence yet. Data: ReversingLabs.</figcaption>
</figure>

Other details from the same research: most domains were registered through NICENIC, registrations cluster between 18:00 and 00:59 UTC, and domains moved behind Cloudflare within minutes. For example, legal-henryschein.com was registered at 19:28 UTC on 8 November 2026, and a reversed variant followed 13 minutes later.

The two vendors give slightly different timings. ReversingLabs says lure domains were registered 3 to 20 days before a victim appeared on the leak site; ZeroFox says 6 to 19 days. ZeroFox adds that the extortion deadline is 24 to 48 hours after the demand.

## Timeline: from phone calls to ARTEX

<figure>
  <img src="/assets/images/experimental/inception-extortion-group-artex-unit-42-timeline.svg" alt="Timeline of the Inception extortion group from late October 2026 vishing to the 15 December Unit 42 brief." width="1200" height="675" loading="lazy">
  <figcaption>Unit 42's ARTEX finding arrived four weeks after the leak site went live. Data: ReversingLabs, ZeroFox, Unit 42.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| Late October | SSO vishing activity linked to the group begins | ReversingLabs |
| 8 November | legal-henryschein.com registered | ReversingLabs |
| 17 November | Leak site goes live with AMD, Cigna, Henry Schein, Paychex, PepsiCo | ReversingLabs, ZeroFox |
| 21 November | Lucid Motors added; seven claimed victims so far | ReversingLabs |
| 24 November | Leak site denies ShinyHunters affiliation | ZeroFox |
| 2 December | ZeroFox counts at least 15 claimed victims | ZeroFox |
| 15 December | Unit 42 ties CL-CRI-1331 to ARTEX | Unit 42 |
| 16 December | CyberScoop reports the finding with Brady's comments | CyberScoop |

## What does ARTEX add to a vishing crew?

ARTEX began in 2026 as an open-source penetration testing project and has spread through many forks. Unit 42's November analysis describes it as a multi-agent framework that targets identity workflows and exposed APIs, then uses stolen credentials and trust relationships to reach cloud environments. It counted 609 internet-facing ARTEX hosts as of October 2026. For background, see [What Is the ARTEX Framework?](/experimental/artex-framework-why-so-popular/).

Brady told CyberScoop that ARTEX and similar tools are typically used for initial access. That gives a Com crew something it usually lacks: a technical route in that does not depend on an employee picking up the phone.

### Two possible explanations

Unit 42 is careful here. Brady said Inception may be building such frameworks into its own initial access work, or it may be working with AOF operators in an initial access broker model. An initial access broker is a criminal who breaks into networks and sells that access to other groups. Unit 42 says it cannot tell which is true.

### It has not replaced the phone call

Brady also said the group still relies on crafted phishing pages that mimic corporate logins, and that this trend has not slowed down. Rohan Gupta, CEO of Diopter, a company that sells call protection, told The IT Nerd that ARTEX adds another access route rather than replacing the old ones, and that the phone call is still the step most companies protect least. Diopter sells into this problem, so read that view with that in mind.

## How does this compare with other ARTEX cases?

ARTEX has appeared in several earlier reports. What is new here is the type of actor.

| Case | Actor type | How ARTEX was seen | Main access route |
|---|---|---|---|
| Inception (Unit 42, Dec 2026) | Com-affiliated extortion brand | Exposed console on port 8787, leftover files | Vishing plus ARTEX API recon |
| Microsoft, Nov 2026 (as cited by CyberScoop) | Cambodia-based financially motivated group | Used alongside conventional tools | Attacks on financial institutions |
| CIA, Treasury, College Board breaches (as cited by CyberScoop) | Various, attribution varies | Linked to ARTEX use in reporting | Mostly exposed systems |

Our earlier coverage of [ARTEX detection guidance from Microsoft](/experimental/artex-detection-microsoft-hunting-guide/) and the [FBI's ARTEX User-Agent warning](/experimental/fbi-ai-warning-i-120526-psa-artex-indicators/) covers the technical side in more depth.

## Who is affected and how do you check exposure?

Unit 42 names four sectors: healthcare, manufacturing, high technology and retail. The leak site victims named so far fit that list. If you work in one of them, run three checks:

- **Lookalike domains.** Search certificate transparency logs and new domain feeds for your brand combined with "legal". ReversingLabs publishes its full domain list.
- **Identity provider logs.** ReversingLabs suggests hunting DNS, proxy and IdP logs from 21 October 2026 onward for sign-ins referred from unfamiliar domains and odd activity after authentication.
- **Web and API logs.** Search for the ARTEX User-Agent strings Unit 42 published, listed in the next section.

## How do you detect Inception and ARTEX activity?

### Indicators Unit 42 published

The brief lists four ARTEX-related User-Agent strings:

| User-Agent | Strength as a signal |
|---|---|
| Mozilla/5.0 (spa-api-recon) | Specific, useful |
| Mozilla/5.0 (spa-api-recon spider) | Specific, useful |
| Mozilla/5.0 (artex-recon) | Specific, useful |
| python-requests/2.34.2 | Weak: a common library string |

User-Agents are easy to change. Treat a match as a reason to look closer, not as proof. Also watch for inbound connections to or from hosts serving a console on TCP 8787, and for sign-up or contact forms submitted with temporary email addresses that start with "artex".

### Behaviours to hunt

Unit 42's November ARTEX analysis says indicators are weak because the tool is forked so often, and recommends hunting behaviour instead. Its examples include short bursts of requests about a second apart followed by 25 to 31 second pauses, a GET after nearly every write, write-then-delete tests on storage buckets, placeholder usernames such as test@example[.]com, and probes of VPN, identity and cloud ports within the same hour.

For the vishing side, alert on MFA method changes, new device enrolments and password resets that follow a help desk call, and on SSO sessions whose referrer is a domain you do not own.

### MITRE ATT&CK

None of the sources publish ATT&CK technique IDs. Our own mapping, not the vendors', would include T1566.004 (Spearphishing Voice), T1595 (Active Scanning), T1078 (Valid Accounts) and T1657 (Financial Theft). Check it against the primary reports before using it in detection content.

## How do you defend against it?

In order of impact:

1. **Lock down the help desk.** Treat any call that ends in a password reset, MFA change or new device as high risk, and verify the caller through a channel the caller did not supply, as Gupta and ReversingLabs both recommend.
2. **Move to phishing-resistant MFA.** FIDO2 keys and passkeys are bound to the real login domain, so a fake legal-brand.com page cannot replay them.
3. **Block lookalike domains early.** Watch for brand plus "legal" registrations and block them at DNS and web proxies.
4. **Close the API map.** Unit 42 recommends removing public OpenAPI specs, source maps and config files with tokens, and requiring authentication on every write endpoint, including staging.
5. **Rate-limit identity endpoints.** Registration, password reset and verification pages should have bot protection and should not reveal whether an account exists.
6. **Hunt for behaviour, not just strings.** Use the User-Agents above as a starting point, then look for the timing patterns ARTEX leaves.
7. **Plan for extortion without encryption.** Inception's deadline is 24 to 48 hours, per ZeroFox, so decide in advance who handles a data theft claim.

## Open questions

- **Who ran ARTEX?** Unit 42 cannot say whether Inception operates it or bought access from a broker who does.
- **How many incidents?** The brief describes one investigated incident plus wider targeting, with no count.
- **Which fork?** The brief does not say which ARTEX version or fork was used.
- **Victim count.** ReversingLabs counted seven claimed victims by 21 November; ZeroFox reported at least 15 by 2 December. Neither number is verified.
- **ShinyHunters.** ZeroFox's link to ShinyHunters remains unconfirmed, and the group denies it.

## The bottom line

Unit 42 has caught a Com-affiliated extortion brand, Inception (CL-CRI-1331), with ARTEX in the picture, which means ARTEX activity in your logs can now point to a data extortion crew as well as to espionage groups. But the phone call is still how Inception usually gets in, so help desk verification and phishing-resistant MFA matter more than any User-Agent rule.

## Sources

- [Unit 42: ARTEX AOF use tied to CL-CRI-1331 (Inception extortion brand), 15 December 2026](https://github.com/PaloAltoNetworks/Unit42-timely-threat-intel/blob/main/2026-12-15-ARTEX-use-in-CL-CRI-1331-activity.txt)
- [CyberScoop: Com-linked extortion group shows signs of using ARTEX, 16 December 2026](https://cyberscoop.com/unit-42-com-extortion-group-inception-artex-ai-framework/)
- [The IT Nerd: Unit 42 ties The Com's newest extortion crew to an AI attack framework, 17 December 2026](https://itnerd.blog/2026/12/17/unit-42-ties-the-coms-newest-extortion-crew-to-an-ai-attack-framework-but-it-still-gets-in-with-a-phone-call)
- [Unit 42: ARTEX and AI-Powered Red Teaming Tools, 11 November 2026](https://unit42.paloaltonetworks.com/artex-and-ai-powered-red-teaming-tools/)
- [ReversingLabs: SSO vishing campaign associated with emerging Inception extortion group, 23 November 2026](https://www.reversinglabs.com/blog/threat-researchers-notebook-sso-vishing-campaign-associated-with-emerging-inception-extortion-group)
- [ZeroFox: New digital extortion collective tied to ShinyHunters, 2 December 2026](https://www.zerofox.com/intelligence/flash-report-new-digital-extortion-collective-tied-to-shinyhunters/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
