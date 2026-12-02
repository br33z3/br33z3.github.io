---
title: "JERA Data Breach: 428 Records, No Word on How They Got In"
short_title: "JERA Data Breach"
description: "The JERA data breach leaked 428 records, possibly partner details and email addresses, from Japan's largest power generator. Power supply was not affected."
date: 2026-12-02
order: 227
image: /assets/images/experimental/jera-data-breach-428-records-japan-power.png
image_alt: "JERA data breach: 428 records leaked from a system used by Japan's largest power generator"
tags: [JERA data breach, JERA cyberattack, Japan cybersecurity, critical infrastructure, business email compromise, energy sector security, incident response]
tldr:
  - "JERA, the Tokyo Electric and Chubu Electric joint venture that generates about 30% of Japan's electricity, confirmed at about 23:00 on 28 November 2026 that 428 items of its data had leaked after unauthorized access to a system it uses."
  - "JERA's second notice on 30 November says the data may include email addresses and business partner information, but nothing that would seriously affect power supply or plant operations, and no card or payment data."
  - "JERA has not named the system, the entry point or who did it, and as of 2 December no ransomware leak site tracked by ransomware.live lists JERA."
  - "It is JERA's second leak in a month: on 7 November it confirmed 30,337 email addresses from its JERA Sunday movie discount service were stolen through mail vendor Arara."
faq:
  - q: "What happened in the JERA data breach?"
    a: "At about 23:00 on 28 November 2026 JERA confirmed that unauthorized access to a system it uses had leaked 428 items of company data outside the company. It published a first notice on 29 November and a second on 30 November."
  - q: "Was JERA hacked by ransomware?"
    a: "JERA has not said. Its notices describe unauthorized access and data leakage, not encryption or system outages, and as of 2 December 2026 ransomware.live showed no leak-site listing for JERA."
  - q: "What data was leaked in the JERA breach?"
    a: "JERA says the 428 items may include email addresses and information about business partners, and that it is still confirming the content. It says no credit card or other personal financial transaction data has been confirmed leaked."
  - q: "Did the JERA cyberattack affect electricity supply in Japan?"
    a: "No. JERA says there was no system failure and no impact on the operation of its power plants or on electricity supply, and that no information that would seriously affect stable supply has been found in the leaked data."
  - q: "Is the JERA breach the same as the JERA Sunday email leak?"
    a: "No. The JERA Sunday leak, confirmed on 7 November 2026, involved 30,337 email addresses stolen through Arara's email delivery service. The 28 November incident involved a different system, and JERA has not said whether the two are connected."
  - q: "What should JERA business partners do?"
    a: "Expect convincing fake invoices and bank-change requests that use JERA's name. Never change payment details on the strength of an email, check DMARC results and Reply-To domains, and call back on a phone number you already have on file."
  - q: "Who owns JERA?"
    a: "JERA was founded in April 2015 as a 50/50 joint venture of TEPCO Fuel and Power and Chubu Electric Power. It runs the two groups' thermal power and fuel businesses and has about 67 GW of generation capacity."
---

Japan's largest power generator has confirmed a data breach, and it has disclosed almost nothing about it except one number: 428. JERA, which produces roughly a third of the country's electricity, says an intruder got into "a system used by the company" and took 428 items of data, but it has not said which system, how, or who.

In short: the JERA data breach is unauthorized access, confirmed at about 23:00 on 28 November 2026, that leaked 428 records that may include email addresses and business partner information. JERA says power generation and supply were not affected. The company first reported it in a notice on its website on 29 November 2026, and BleepingComputer reported it in English on 1 December.

* TOC
{:toc}

## What happened in the JERA data breach?

JERA's first notice, dated 29 November 2026, says the company confirmed at about 23:00 on 28 November that unauthorized access to a system it uses had caused 428 items of its information to leak outside the company. It says there was no system failure and no effect on its power plants or on electricity supply, and that it took steps to stop the damage spreading as soon as it found the access.

The second notice, on 30 November, adds three details:

- No leaked information that would seriously affect stable power supply or plant operation has been found.
- The data may include email addresses and information about business partners. JERA is still confirming the content and who is affected.
- No credit card or other personal financial transaction data has been confirmed leaked.

That is the whole public record. JERA calls it an incident of "unauthorized access" (不正アクセス), which in Japanese disclosures covers anything from a stolen password to an exploited vulnerability. It has not used the word ransomware or cyberattack.

<figure>
  <img src="/assets/images/experimental/jera-data-breach-428-records-japan-power-key-numbers.svg" alt="Four headline figures from the JERA data breach, including 428 leaked records and zero supply impact." width="1200" height="675" loading="lazy">
  <figcaption>The breach is small in records and has no effect on supply, but it touches the company that makes about a third of Japan's power. Data: JERA, BleepingComputer, Rocket Boys.</figcaption>
</figure>

### What does "428 items" mean?

JERA counts items (件), not people. Rocket Boys' Security Measures Lab points out that 428 is the number of leaked items confirmed so far, not a final count of victims. One item could be a single email address or a whole partner record. Until JERA publishes a breakdown, nobody outside the company knows how many people or firms are affected.

## Who is JERA?

JERA is a Japanese power generation and fuel company. It was founded in April 2015 as a joint venture of Tokyo Electric Power Company (through TEPCO Fuel and Power) and Chubu Electric Power, with each parent holding 50%. In April 2019 the two parents finished moving their existing thermal power businesses into it, so JERA now handles everything from buying fuel to generating electricity.

The scale is why the breach matters. BleepingComputer puts JERA's installed capacity at about 67 GW. Rocket Boys, citing JERA's own FAQ, says the company generated 227 billion kWh in Japan in the year to 31 March 2025, about 30% of the national total.

### Why did JERA's power plants keep running?

Power plants are run by operational technology (OT): the control systems that drive turbines, boilers and grid connections. Corporate email, contracts and partner lists sit on ordinary IT systems. Rocket Boys notes that a leak of business data does not show that plant control systems were touched. JERA's statement that operations were unaffected fits a breach of IT, not OT, although the company has not said so in those words.

## JERA data breach timeline

The 28 November incident is JERA's second data leak in four weeks. The first went through a vendor, and the two are easy to confuse in search results.

<figure>
  <img src="/assets/images/experimental/jera-data-breach-428-records-japan-power-timeline.svg" alt="Timeline of JERA's two leaks from the October Arara phishing emails to the 30 November second notice." width="1200" height="675" loading="lazy">
  <figcaption>Two separate leaks, a month apart: one through a mail vendor, one through a system JERA uses. Data: JERA notices, issoh.</figcaption>
</figure>

| Date (2026) | Event | Source |
|---|---|---|
| 28-30 Oct | Fake emails sent from news@arara.com to JERA Sunday users | JERA via issoh |
| 2 Nov | JERA says about 110,000 JERA Sunday emails may have leaked | JERA notice |
| 7 Nov | Count confirmed at 30,337 email addresses | JERA notice |
| 28 Nov, about 23:00 | Unauthorized access to a JERA system confirmed, 428 items leaked | JERA first notice |
| 29 Nov | First notice published | JERA |
| 30 Nov | Second notice: email addresses and partner data possible | JERA |
| 1 Dec | BleepingComputer reports the breach in English | BleepingComputer |

### What was the JERA Sunday leak?

JERA Sunday is a movie discount service JERA runs for consumers. It sent coupon emails through Arara Message, an email delivery service from Arara Inc. A third party broke into that service and sent JERA Sunday users phishing emails from news@arara.com between 28 and 30 October, with subjects asking them to confirm their usage or statement details. JERA advised users to delete those emails without opening the links.

On 2 November JERA said about 110,000 addresses might have leaked. On 7 November it confirmed the real figure was 30,337 email addresses. It says the service never collected names, postal addresses, phone numbers, passwords or card numbers.

### Are the two JERA incidents connected?

JERA has not said. issoh notes that the first notice concerns "an external service used by JERA Sunday" and the second "a system used by the company", and that JERA has not published any link between them. That wording also leaves open whether the 28 November system is JERA's own or another vendor's.

## Who is affected and how to check your exposure

Based on JERA's second notice, the people most likely to be affected are JERA's business partners and anyone whose email address was in the breached system. Consumers are less likely to be in this set, but JERA Sunday users were already exposed in the separate October leak.

| Group | Exposure | What to check |
|---|---|---|
| JERA suppliers, customers and contractors | Partner information and contact emails possibly in the 428 items | Watch for JERA notification; review recent payment-change requests |
| JERA Sunday users | 30,337 email addresses confirmed leaked via Arara | Delete mails from news@arara.com dated 28-30 Oct; call your card issuer if you entered card details |
| Electricity customers | No sign of impact on supply or payment data | No action announced |

JERA has said it will publish further details as it confirms them. If you are in the 428 records, Japan's privacy rules make it likely you will be told directly (see below).

## Was it ransomware, and who did it?

Nobody knows yet, and JERA has not named an actor. Its notices describe data theft, not encrypted servers or outages, which is the opposite of how most ransomware incidents first appear.

As of 2 December 2026, ransomware.live, which tracks extortion leak sites, listed no JERA victim. Its Japan page showed three other Japanese companies posted by the Incransom group on 30 November, which shows how busy Japan currently is for extortion crews, but none of them is JERA. A listing could still appear: groups often post a victim days or weeks after the theft.

This article does not guess at attribution. If a group claims the attack, the claim should be treated as unverified until JERA confirms it.

## How the JERA breach compares to other recent cases

428 records is very small next to other Asian breaches this autumn. What sets JERA apart is who was hit, not how much was taken.

<figure>
  <img src="/assets/images/experimental/jera-data-breach-428-records-japan-power-comparison.svg" alt="Bar chart comparing records exposed in the JERA data breach with KEPCO, New Balance Japan and JERA Sunday." width="1200" height="675" loading="lazy">
  <figcaption>JERA's 428 records barely register next to KEPCO's 1.5 million or New Balance Japan's 3.74 million. Data: JERA, BleepingComputer.</figcaption>
</figure>

| Incident | Sector | Records | How data left | Operations hit? |
|---|---|---|---|---|
| JERA, 28 Nov 2026 | Power generation, Japan | 428 items | Unauthorized access to a system JERA uses | No |
| JERA Sunday via Arara, Oct 2026 | Consumer service of a power firm | 30,337 emails | Breach of mail vendor Arara | Not reported |
| KEPCO, Nov 2026 | Electric utility, South Korea | About 1.5 million | Customer, employee and contractor data exposed | Not reported |
| New Balance Japan via KARTE, Nov 2026 | Retail | 3.74 million | Breach of PLAID's KARTE analytics platform | Not reported |

The two utility cases bracket the risk. In our breakdown of the [KEPCO data breach](/experimental/kepco-data-breach/), the damage was mass personal data. At JERA the count is tiny but the data is about business relationships, which is exactly what fraudsters need for invoice scams.

### A wave of Japanese breaches

BleepingComputer counts JERA as the latest in a run of Japanese victims this year, including McDonald's Japan, Nikkei, Japan Airlines, KDDI, Daiichi Kosho, IDC Frontier, Sakura Internet and Nihon Kotsu. It reports that Macnica researcher Yutaka Sejiyama has logged 288 incidents involving personal data theft or exposure in Japan since January. Sejiyama found attackers probing websites and APIs for access-control, authentication and configuration flaws, and exploiting known vulnerabilities.

Vendor platforms are a recurring path. PLAID's November 20 update, as reported by BleepingComputer, put the number of Japanese companies affected by the KARTE breach at 570. We covered how that happened in [the KARTE breach and its integration keys](/experimental/karte-breach-plaid-integration-keys-754-companies/). JERA's October leak followed the same vendor pattern through Arara.

## What JERA has not said: open questions

The notices leave out most of what a defender would want to know. issoh lists the gaps as of 30 November:

1. **Which system was breached.** "A system used by the company" could be an in-house application or a cloud service run by a vendor.
2. **How the attacker got in.** No entry point, vulnerability or stolen credential has been named.
3. **What the 428 items are.** No split between email addresses, partner records and anything else.
4. **Whether a contractor is involved.** Given the Arara case a month earlier, this matters for every company that shares data with JERA.
5. **Where the data went.** JERA's Japanese text says the data "leaked outside" (外部に流出). BleepingComputer translated a line as information "leaked to the public". JERA's own wording does not say the data was published, and no leak site lists it.
6. **When the access started.** JERA gives the time it confirmed the leak, not the time the intruder first got in.

### What does JERA's security programme look like?

Rocket Boys cites JERA's sustainability disclosures: the company runs security governance under a CISO, a security sub-committee linked to its risk management committee, and a SIRT (security incident response team, the group that handles incidents across the company). In fiscal 2024 it gave security training to 4,747 people once a year and ran phishing drills for 4,858 people twice a year. Those figures describe past effort and say nothing about how this intrusion happened.

## How to detect follow-on attacks using JERA data

JERA has published no indicators of compromise and no MITRE ATT&CK techniques for this incident. The realistic threat for everyone else is what happens next: business email compromise (BEC), where a criminal poses as a known supplier or customer to redirect a payment. Leaked partner names and email addresses make those lures far more convincing. In ATT&CK terms, defenders should watch for phishing (T1566) that uses JERA's name.

<figure>
  <img src="/assets/images/experimental/jera-data-breach-428-records-japan-power-partner-email-check.svg" alt="Five-step check JERA business partners can run before acting on a payment email." width="1200" height="675" loading="lazy">
  <figcaption>DMARC catches spoofed JERA addresses, but only a domain allow-list and a call-back catch lookalike domains. Based on guidance from issoh.</figcaption>
</figure>

### Signals to watch in email logs

- **DMARC failures on jera.co.jp.** DMARC is the email check that confirms the From domain's owner actually sent the message. A message claiming to be from jera.co.jp with `dmarc=fail` in its Authentication-Results header is spoofed.
- **Reply-To mismatches.** A From address at JERA with a Reply-To at another domain is the classic setup for moving a payment conversation off the real company.
- **Lookalike domains.** issoh points out that a criminal who registers a similar domain can pass SPF, DKIM and DMARC. Only checking the sender against a list of known partner domains catches this.
- **Payment-detail changes.** Any request to change bank details, sent by email, in the weeks after a supplier breach deserves a manual review.

### Signals for JERA Sunday users

Mail from news@arara.com dated 28-30 October asking you to confirm usage or a statement should be deleted unopened, as JERA advised. If you entered card details on a linked page, contact your card issuer.

## What should defenders do now?

For companies that work with JERA or any large supplier that has just disclosed a breach, in order of priority:

1. **Freeze email-only payment changes.** Confirm every bank-detail change by calling a phone number already on file, not one in the email.
2. **Brief finance and procurement today.** issoh recommends sharing four checks with accounting and purchasing staff: call-backs, Reply-To checks, caution with unexpected invoice attachments or login links, and a set way to read DMARC results.
3. **Add jera.co.jp to a known-partner domain list** in your mail gateway and flag near-matches.
4. **Publish your own DMARC policy** so criminals cannot spoof your domain to JERA or to your other partners.
5. **Inventory what you share with vendors.** Both JERA leaks went through systems handling contact data. List which third-party platforms hold your customer and partner lists, and whether they enforce MFA.
6. **Separate IT from OT.** For utilities and manufacturers, keep business systems and control systems apart so a data breach stays a data breach. Rocket Boys lists limiting IT-to-OT traffic as a core control for power companies.

For more on why identity and vendor access keep showing up in Asian intrusions this season, see our analysis of the [Osaki Electric ransomware attack and its VPN without MFA](/experimental/osaki-electric-ransomware-vpn-mfa/).

### What Japanese law requires JERA to do

issoh notes that under Japan's privacy regulator, the Personal Information Protection Commission, a leak that may have been done for an unlawful purpose, such as through unauthorized access, must be reported to the commission and the affected people must be told, regardless of how many records are involved. Business contacts' names and email addresses count as personal information. So partners in the 428 records should expect direct notice from JERA.

## The bottom line

The JERA data breach is small in numbers and did not touch the power grid, but it hit the company that makes about a third of Japan's electricity, and it is JERA's second leak in a month. The data most likely taken, partner contacts and email addresses, is the raw material for invoice fraud, so JERA's partners should treat every payment email in its name as suspect until JERA says what was in those 428 items.

## Sources

- [JERA: Leak of information due to unauthorized access to our system (first report), 29 November 2026](https://www.jera.co.jp/news/notice/20261129_2615)
- [JERA: Leak of information due to unauthorized access to our system (second report), 30 November 2026](https://www.jera.co.jp/news/notice/20261130_2616)
- [JERA: 2026 notices list, including the JERA Sunday updates of 2 and 7 November](https://www.jera.co.jp/news/notice/2026)
- [BleepingComputer: Japan's largest power company JERA hacked, operations unaffected](https://www.bleepingcomputer.com/news/security/japans-largest-power-company-jera-confirms-breach-operations-unaffected/)
- [issoh: JERA unauthorized access, first and second reports and how partners can spot fake emails](https://www.issoh.co.jp/tech/details/20587/)
- [Rocket Boys Security Measures Lab: JERA cyberattack, 428 items leaked](https://rocket-boys.co.jp/security-measures-lab/jera-cyberattack-428-data-leak-202611/)
- [ransomware.live: Japan victims page](https://ransomware.live/map/JP)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
