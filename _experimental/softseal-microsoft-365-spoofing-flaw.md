---
title: "SoftSeal: Microsoft 365 Flaw Let Phishers Forge 101 Brands"
short_title: "SoftSeal M365 Flaw"
description: "SoftSeal Microsoft 365 flaw: phishers forged GitHub, Cisco and 99 more brands with emails that passed SPF, DMARC and ARC. How it worked and how to spot it."
date: 2026-12-14
order: 398
image: /assets/images/experimental/softseal-microsoft-365-spoofing-flaw.png
image_alt: "SoftSeal Microsoft 365 flaw: a forged brand email passing SPF, DMARC and ARC checks"
tags: [SoftSeal, Microsoft 365, email spoofing, SPF, DMARC, ARC, phishing]
tldr:
  - "SoftSeal is Guardio Labs' name for a phishing campaign that abused Microsoft 365 inbound connectors to send email as 101 brands, including GitHub, Cisco, Accenture and Hilton."
  - "The forged messages passed SPF, DMARC and ARC because Microsoft's own filtering wrote spf=pass and signed it, then relayed the mail through Microsoft's shared outbound servers."
  - "Guardio reported the flaw on 9 November 2026, Microsoft shipped an out-of-band fix on 6 December and published advisory ADV260002 on 10 December. Guardio went public on 14 December."
  - "Guardio saw 50,000+ emails and estimates tens of millions globally. Any domain whose SPF record includes Microsoft 365, about one in six of the top 10,000, was exposed."
faq:
  - q: "What is SoftSeal?"
    a: "SoftSeal is the codename Guardio Labs gave to a phishing campaign, active from October 2026, that abused a flaw in how Microsoft 365 handled inbound connectors. Attackers sent emails as 101 well-known brands and the messages passed SPF, DMARC and ARC checks."
  - q: "Which brands were spoofed in the SoftSeal campaign?"
    a: "Guardio says 101 brands were forged. The ones named in the report and press coverage are GitHub, Cisco, Accenture, Hilton, American Airlines and UBS. The brands themselves were not breached; their names were forged through Microsoft's infrastructure."
  - q: "Has Microsoft fixed the SoftSeal flaw?"
    a: "Yes. According to Guardio, Microsoft confirmed the issue on 5 December 2026 and deployed an out-of-band fix on 6 December. Microsoft published advisory ADV260002 on 10 December, and the attackers' tenants were taken down."
  - q: "Do Microsoft 365 customers need to do anything about SoftSeal?"
    a: "The fix was applied on Microsoft's side, and Microsoft said it saw no evidence of unauthorized access to customer tenants, mailboxes or data. Defenders should still search mail received since October 2026 for the header pattern Guardio published and review their own inbound connectors."
  - q: "How did SoftSeal emails pass SPF and DMARC?"
    a: "The attacker added a forged Received header containing an IP address taken from the brand's SPF record. Microsoft's Enhanced Filtering evaluated SPF against that IP, recorded a pass, sealed the verdict with ARC and relayed the mail from Microsoft servers, which the brand's SPF record already trusted."
  - q: "How can I detect SoftSeal emails?"
    a: "Guardio suggests looking for a combination of signals: an H: IP in X-Forefront-Antispam-Report that differs from the connecting IP (CIP:), SFP:1501, FromEntityHeader: HybridOnPrem, a Return-Path matching the From domain, and an X-OriginatorOrg tenant unrelated to that domain."
  - q: "Is SoftSeal the same as EchoSpoofing?"
    a: "No. Both were found by Guardio Labs and both produced authenticated spoofed mail, but EchoSpoofing in 2024 abused a Proofpoint routing misconfiguration, while SoftSeal abused Microsoft 365 inbound connectors and Microsoft's own SPF evaluation."
  - q: "Does SoftSeal have a CVE number?"
    a: "None of the sources we read name a CVE. Microsoft tracked the issue as advisory ADV260002, and Guardio's disclosure references MSRC case 179287."
---

An email from github.com that passes SPF, DMARC and ARC is supposed to be from GitHub. For about two months it was not: a phishing operation sent mail as GitHub, Cisco, Accenture, Hilton and 97 other brands, and Microsoft's own servers vouched for every message.

SoftSeal is the name Guardio Labs gave to this campaign and to the Microsoft 365 flaw behind it. In short, attackers used a free Microsoft 365 tenant and an inbound connector to make Microsoft evaluate SPF against a forged IP address, sign the resulting "pass", and deliver the mail through its shared outbound servers. Microsoft fixed it on 6 December 2026, published advisory ADV260002 on 10 December, and Guardio researcher Shaked Biner published the full write-up on 14 December 2026.

* TOC
{:toc}

## What is SoftSeal?

SoftSeal is a brand-spoofing phishing campaign that ran from October 2026 until early December 2026, and the codename for the Microsoft 365 weakness it abused. Guardio Labs, the research team of the browser security company Guardio, found it in its own customer telemetry.

The flaw was first made public on 10 December 2026, when Microsoft published advisory ADV260002, as reported by Crypto Briefing. The SoftSeal name and the technical details first appeared on 14 December 2026 in Guardio's report, and The Hacker News, Security Boulevard and Crypto Briefing covered it the same day. We could not open the Microsoft advisory page itself, so its exact wording is not quoted here.

What makes SoftSeal different from ordinary spoofing is that nothing looked wrong to the receiving mail system. In Guardio's words, "every message passed SPF, DMARC and ARC".

<figure>
  <img src="/assets/images/experimental/softseal-microsoft-365-spoofing-flaw-key-numbers.svg" alt="Four SoftSeal figures: 101 brands, 50K+ emails seen, one in six top domains exposed, two hops." width="1200" height="675" loading="lazy">
  <figcaption>The campaign was large and the exposure was wider still: any brand that trusts Microsoft 365 in its SPF record could be forged. Data: Guardio Labs.</figcaption>
</figure>

## Background: what SPF, DKIM, DMARC and ARC are supposed to prove

To see why SoftSeal matters, it helps to know what each email check does.

- **SPF (Sender Policy Framework)** is a DNS record that lists the servers allowed to send mail for a domain. A receiver checks whether the sending IP is on that list.
- **DKIM (DomainKeys Identified Mail)** is a cryptographic signature a sender adds to a message so receivers can confirm the domain vouches for it.
- **DMARC (Domain-based Message Authentication, Reporting and Conformance)** tells receivers what to do when mail fails, and passes when SPF or DKIM passes for a domain that matches the visible From address.
- **ARC (Authenticated Received Chain)** lets an intermediate mail server record the authentication results it saw and seal them with its own signature, so a later server can trust those results even after forwarding.

Large brands that use Microsoft 365 include Microsoft's servers in their SPF record. Guardio says about one in six of the world's top 10,000 domains do this. That trust is reasonable as long as only the brand's own tenant can send through those servers as the brand. SoftSeal broke that assumption.

## How did the SoftSeal attack work?

Guardio describes a four-step chain. The steps below are conceptual; the point for defenders is which trust decision failed at each stage.

### Step 1: a free tenant with an inbound connector

The attacker opened a free Microsoft 365 account and linked their own mail server, a rented VPS, through an inbound connector. An inbound connector is an Exchange Online setting that tells Microsoft 365 to accept mail from a specific outside server, typically an organisation's own on-premises mail system in a hybrid setup.

The attacker chose the on-premises connector type, accepted any sender domain, and authenticated the VPS with a TLS certificate. Guardio says Microsoft did not check whether the tenant owned the sender domains it relayed. As a result Exchange stamped the traffic as `FromEntityHeader: HybridOnPrem`, the label for mail from an organisation's own servers.

### Step 2: a forged header with the brand's own IP

Before handing a message to Microsoft, the attacker added a forged `Received` header containing an IP address copied from the target brand's SPF record. For the GitHub sample, Guardio says the injected IP, 166.78.71.131, belongs to GitHub's SPF record.

With Enhanced Filtering for Connectors switched on (the `EFSkipLastIP` setting), Microsoft 365 looks past the connector's IP and evaluates SPF against an earlier hop in the headers. That is the feature's purpose: hybrid customers who route mail through another system first want the original sender checked. Here, the "original sender" was a line of text the attacker wrote.

### Step 3: Microsoft seals the verdict

Microsoft's filter recorded `spf=pass` and wrote it into an `ARC-Authentication-Results` header sealed by mx.microsoft.com. Guardio notes the seal itself was genuine even though the attacker supplied the evidence behind it. The mail then left through Microsoft's shared outbound pool.

Guardio also says the Return-Path stayed on the impersonated domain without Sender Rewriting Scheme (SRS) rewriting, outbound mail carried an undocumented `SFP:1501` value, and a mail flow rule stripped `Received` headers to hide the trail.

### Step 4: the recipient trusts Microsoft

At the receiving end, Gmail in Guardio's examples, the message arrived from a Microsoft outbound IP. Because GitHub's SPF record includes Microsoft 365, SPF passed for github.com, DMARC aligned, and the ARC seal from Microsoft confirmed the earlier pass. The email landed in the inbox looking fully legitimate.

<figure>
  <img src="/assets/images/experimental/softseal-microsoft-365-spoofing-flaw-attack-chain.svg" alt="Six-stage SoftSeal chain from a free tenant and inbound connector to inbox delivery." width="1200" height="675" loading="lazy">
  <figcaption>Every stage used a real Microsoft feature; the flaw was that none of them checked who owned the sender domain. Data: Guardio Labs.</figcaption>
</figure>

## Which brands were spoofed, and how big was it?

Guardio counted 101 forged brands. Those named in the report and press coverage are GitHub, Cisco, Accenture, Hilton, American Airlines and UBS. The attacker tenant seen in Guardio's samples was named UNICEFUSA11.onmicrosoft.com; Guardio stresses it has no connection to UNICEF.

| Measure | Figure | Who says so |
|---|---|---|
| Brands forged | 101 | Guardio Labs |
| Emails in Guardio's own visibility | 50,000+ over two months | Guardio Labs |
| Last 30 days (10 Nov to 9 Dec) | 40,000+ emails across 76 brands | Guardio Labs |
| Estimated global volume | Tens of millions | Guardio Labs estimate |
| Top 10,000 domains exposed | About one in six | Guardio Labs |
| Unauthorized access to customer tenants or data | No evidence | Microsoft, as reported by The Hacker News |

Treat the volume figures carefully. The 50,000 figure is what Guardio itself observed among its customers; the tens-of-millions figure is Guardio's extrapolation, not a count from Microsoft. The brands were not breached: their names were forged, and their own systems were never touched.

Guardio's report also contains a small inconsistency. Its 30-day chart runs to 9 December, while its text says the campaign had gone silent by 6 December, the day of the fix.

## Timeline: from October to the fix

<figure>
  <img src="/assets/images/experimental/softseal-microsoft-365-spoofing-flaw-timeline.svg" alt="Timeline from the October 2026 campaign start to Guardio's 14 December SoftSeal report." width="1200" height="675" loading="lazy">
  <figcaption>Microsoft fixed SoftSeal 27 days after Guardio's report, eight days before the details went public. Data: Guardio Labs, Crypto Briefing.</figcaption>
</figure>

| Date | Event |
|---|---|
| October 2026 | Campaign begins, per Guardio |
| 9 November 2026 | Guardio reports to the Microsoft Security Response Center (case 179287) |
| 5 December 2026 | Microsoft confirms the issue |
| 6 December 2026 | Out-of-band fix deployed for Microsoft Defender for Office 365; campaign goes silent |
| 10 December 2026 | Microsoft publishes advisory ADV260002 |
| 14 December 2026 | Guardio publishes the SoftSeal report |

Beyond the fix, The Hacker News reports that Microsoft deployed a worldwide containment rule in Defender for Office 365 that makes matching messages fail authentication, and acted against the tenants involved.

## Do Microsoft and Guardio agree?

Mostly, with one notable difference. According to The Hacker News, Microsoft's FAQ says on-premises inbound connectors are not designed for bulk relay and calls this use "a misuse of the feature". Guardio's VP of research, Yuval Barkan, responded that cloud tenants had no such restriction, and that Guardio reproduced the issue on free trial tenants.

The disagreement matters for future cases. If a feature can be "misused" by any free tenant with no ownership check, the line between misuse and vulnerability is thin. Barkan also told Security Boulevard he expects more attacks of this kind and that end users are unlikely to spot them.

## Who was affected and how do you check exposure?

Three groups should care.

1. **Recipients** of forged mail: anyone, on any mail provider, who received phishing that appeared to come from one of the 101 brands between October and early December 2026.
2. **Brands whose SPF record includes Microsoft 365** (`include:spf.protection.outlook.com`). Their domain could be forged with passing authentication during that window.
3. **Microsoft 365 tenants** in general, whose own inbound connectors use the same features and deserve a review.

To check whether forged mail reached your users, search message headers in your mail logs for the pattern below. To check whether your brand was used, look at DMARC aggregate reports for unexpected volume passing SPF from Microsoft outbound IPs, then sample those messages.

## How do you detect SoftSeal emails?

Guardio published a concrete header combination. A single item on its own is weak; the combination is the signal.

| Header signal | What to look for |
|---|---|
| `X-Forefront-Antispam-Report` | An `H:` IP that differs from the connecting `CIP:` IP |
| `X-Forefront-Antispam-Report` | `SFP:1501` |
| Exchange metadata | `FromEntityHeader: HybridOnPrem` |
| `Return-Path` | Matches the From domain, with no SRS rewriting |
| `X-OriginatorOrg` | A tenant unrelated to the From domain, such as a random *.onmicrosoft.com name |

Indicators named by Guardio include the attacker tenant UNICEFUSA11.onmicrosoft.com and the spoofed IP 166.78.71.131 (a legitimate GitHub address used as a forgery). See Guardio's report for its full sample headers rather than blocking on these alone.

Useful log sources:

- **Secure email gateway and mailbox message trace** with full headers retained, so the fields above can be queried after the fact.
- **User-reported phishing mailboxes**, since forged mail from familiar brands tends to be reported rather than blocked.
- **DMARC aggregate reports** for brand owners.
- **Identity logs** for sign-ins following a reported lure, since the goal of brand phishing is usually credential theft.

The sources do not publish MITRE ATT&CK mappings. Our own mapping is Phishing (T1566), Impersonation (T1656) and Establish Accounts: Cloud Accounts (T1585.003) for the free attacker tenant.

## What should defenders do now?

1. **Hunt back to October 2026.** Run the header combination above against retained mail and user-reported phishing. Prioritise anything that led to clicks or sign-ins.
2. **Reset credentials for anyone who entered them** on a page reached from a matching email, and revoke their sessions.
3. **Review your own inbound connectors.** In Exchange Online, list connectors and question any on-premises type connector that accepts all sender domains or that nobody can explain.
4. **Brand owners: watch DMARC reports.** Look for SPF passes from Microsoft outbound ranges that your tenant did not send, and keep DKIM signing enabled for your own mail.
5. **Do not treat authentication results as proof of identity.** Train users and tune rules so that a passing DMARC result is one signal among several, not a reason to trust a link.
6. **Track the advisory.** Read ADV260002 in the Microsoft Security Update Guide and follow any guidance Microsoft adds there.

## How does SoftSeal compare with earlier spoofing cases?

SoftSeal is not the first time trusted email infrastructure was turned into a forgery service. Guardio's own EchoSpoofing research in 2024 is the closest relative, and the re-sent mail problem Unit 42 described this month shows a related blind spot.

| | SoftSeal (2026) | EchoSpoofing (2024) | Re-sent email phishing (2026) |
|---|---|---|---|
| Found by | Guardio Labs | Guardio Labs | Palo Alto Networks Unit 42 |
| Abused component | Microsoft 365 inbound connectors and Enhanced Filtering | A Proofpoint routing misconfiguration | Personal mailbox redirect rules |
| Authentication result | SPF, DMARC and ARC pass | Spoofed mail that looked like it came from trusted brands | SPF, DKIM and DMARC can pass |
| Scale reported | 101 brands, tens of millions estimated | Millions of spoofed messages | 380 lures in a 37-organisation sample |
| Fixed by | Microsoft, server side | Proofpoint, after disclosure | No single fix; detection needed |

For the third case, see our breakdown of [re-sent email phishing and redirect rules](/experimental/resent-email-phishing-redirect-rules/). For another lure that rode on Microsoft 365 trust, read about the [Microsoft 365 outage phishing held-messages lure](/experimental/microsoft-365-outage-phishing-held-messages-lure/), and for the landing pages these emails tend to lead to, see [DOM mirroring phishing and AiTM kits](/experimental/dom-mirroring-phishing-domdiffer-aitm/).

The common thread: each case turns a trust relationship meant for convenience (shared sending infrastructure, a forwarding relay, a hybrid connector) into a path that skips the question "does this sender own this domain?".

## It is not magic: the limits of SoftSeal

SoftSeal produced convincing envelopes, not compromised brands. The attacker never controlled GitHub's or Cisco's systems or keys, and DKIM signatures for those domains were not forged.

It also depended on a specific combination: a brand whose SPF includes Microsoft 365, Enhanced Filtering looking past the last hop, and an IP the filter would accept. Guardio says Enhanced Filtering rejected low-reputation injected IPs in its testing, which is why the attacker copied real IPs from brand SPF records.

And it is closed. Since 6 December the containment rule makes matching mail fail authentication, according to Microsoft as reported by The Hacker News, and the campaign tenants are gone.

## Open questions

- **Who ran the campaign?** None of the sources attribute it to a known actor, and we will not guess.
- **What were the lures?** The coverage focuses on the spoofing mechanism, not the landing pages or what the attackers stole.
- **How many people were phished?** Guardio's numbers measure emails, not victims, and Microsoft has not published volumes.
- **What exactly does ADV260002 say?** We could not open the advisory text, so customer guidance should be checked there directly.
- **Were other tenants doing the same?** Guardio names one tenant in its samples; whether others used the technique independently is not stated.

## The bottom line

SoftSeal shows that a passing SPF, DMARC and ARC result proves which infrastructure vouched for an email, not who wrote it. For two months, Microsoft's own filters signed forged verdicts for 101 brands. The flaw is fixed, but the habit of treating "authenticated" as "trusted" is the part defenders still need to fix.

## Sources

- [Guardio Labs: "SoftSeal" Microsoft 365 flaw let phishers forge brands](https://guard.io/labs/softseal---microsoft-365-flaw-let-attackers-forge-emails-from-major-brands)
- [The Hacker News: Microsoft 365 flaw let attackers spoof over 100 brands and bypass email authentication](https://thehackernews.com/2026/12/microsoft-365-flaw-let-attackers-spoof.html)
- [Security Boulevard: Report details massive phishing attack using authenticated Microsoft 365 emails](https://securityboulevard.com/2026/12/report-details-massive-phishing-attack-using-authenticated-microsoft-365-emails/)
- [Crypto Briefing: Microsoft 365 flaw let attackers spoof over 100 brands in phishing campaign, Guardio says](https://cryptobriefing.com/microsoft-365-flaw-softseal-brand-spoofing/)
- [Microsoft Security Update Guide: ADV260002](https://msrc.microsoft.com/update-guide/vulnerability/ADV260002)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
