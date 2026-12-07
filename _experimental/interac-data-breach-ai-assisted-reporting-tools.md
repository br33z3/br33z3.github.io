---
title: "Interac Data Breach: AI-Assisted, Contained in 24 Hours"
short_title: "Interac Data Breach"
description: "Interac data breach explained: an AI-assisted intruder reached back-office reporting tools, exposing data on up to 7,900 bank customers and staff."
date: 2026-12-08
order: 329
image: /assets/images/experimental/interac-data-breach-ai-assisted-reporting-tools.png
image_alt: "Interac data breach: AI-assisted access to back-office reporting tools used by Canadian banks"
tags: [Interac data breach, Interac, AI-assisted attack, Canada, payments security, incident response, data breach]
tldr:
  - "Interac detected an intrusion on 23 November 2026 and disclosed it on 5 December. An unauthorised party using what Interac calls AI-assisted methods reached non-critical administrative reporting tools that some banks and credit unions use for back-office reporting."
  - "Data exposed: names and email addresses of fewer than 4,300 financial institution employees and fewer than 3,600 financial institution customers, plus a limited number of payment card numbers that Interac says were not linked to names."
  - "Interac says Interac Debit, Interac e-Transfer, Interac Verified, Konek, Interac Direct, bank systems and the Real-Time Rail were not affected, and an independent firm confirmed the incident was contained within 24 hours."
  - "Interac has not named the AI tool, the attacker, the entry point or which steps were automated. The main practical risk for affected people is targeted phishing."
faq:
  - q: "Was there an Interac data breach in 2026?"
    a: "Yes. Interac said on 5 December 2026 that it detected a data security incident on 23 November 2026, in which an unauthorised party using AI-assisted methods accessed non-critical administrative reporting tools used by some financial institutions."
  - q: "Was Interac e-Transfer hacked?"
    a: "No, according to Interac. Its statement says Interac e-Transfer, Interac Debit, Interac Verified, Konek, Interac Direct, financial institution systems and the Real-Time Rail were not impacted."
  - q: "What information was exposed in the Interac breach?"
    a: "Basic contact information such as names and email addresses of financial institution employees who use the reporting tools and of some financial institution customers, plus limited payment card numbers that Interac says were not linked to names and could not be used to make a purchase on their own."
  - q: "How many people were affected by the Interac breach?"
    a: "Interac says fewer than 3,600 financial institution customers and fewer than 4,300 financial institution employees. Some outlets add these to report nearly 8,000 people, but both figures are upper limits, not exact counts."
  - q: "What does AI-assisted mean in the Interac incident?"
    a: "Interac has not explained it. The statement only says the unauthorised party used AI-assisted methods; it does not name a tool, describe the entry point or say which steps of the intrusion used AI."
  - q: "Do I need to do anything after the Interac breach?"
    a: "Interac says no specific action is needed because the information was non-sensitive. It advises watching for unexpected emails, texts or calls, avoiding unfamiliar links and never sharing personal or financial details in response to unsolicited requests."
  - q: "Is this the same as the 2025 2Keys incident?"
    a: "No. In August 2025 a vulnerability in the MFA interface run by Interac subsidiary 2Keys exposed phone numbers and email addresses of some Government of Canada service users. The November 2026 incident involved Interac's own administrative reporting tools."
---

Canada's national debit and e-Transfer network says an intruder using AI-assisted methods got into its systems, and that it took 24 hours to throw them out. The Interac data breach, detected on 23 November 2026 and first disclosed in an Interac statement dated 5 December 2026, did not touch payments: the intruder reached back-office reporting tools and copied contact details of up to 3,600 bank customers and 4,300 bank employees, plus some unlinked card numbers.

That is the short answer. The longer one is more interesting, because Interac is the third Canadian or Canada-facing organisation in two weeks to describe an attacker as AI-assisted, and none of them has yet said what that phrase means in practice.

* TOC
{:toc}

## What is the Interac data breach?

The Interac data breach is an intrusion into non-critical administrative reporting tools that Interac Corp. provides to some of the banks and credit unions that offer its services. According to Interac's own statement, published on 5 December 2026, an unauthorised party "using AI-assisted methods" gained access to those tools, which financial institutions use for routine back-office reporting.

Interac Corp. runs the Interac Debit and Interac e-Transfer networks that most Canadians use daily. That is why the headline mattered: the first question every reader asked was whether money could move. Interac's answer is no.

The statement was signed off by Mario Falvo, Interac's Group Head and Chief Governance, Risk and Compliance Officer, who said: "We contained this incident within 24 hours of detection."

<figure>
  <img src="/assets/images/experimental/interac-data-breach-ai-assisted-reporting-tools-key-numbers.svg" alt="Four figures from the Interac data breach: 3,600 customers, 4,300 employees, 24 hours, 12 days." width="1200" height="675" loading="lazy">
  <figcaption>The incident was small and fast to contain; the public statement came 12 days after detection. Data: Interac.</figcaption>
</figure>

### When was it first reported?

Interac detected the activity on 23 November 2026. The earliest public source found for this article is Interac's own news statement, dated 5 December 2026. National coverage followed on 6 and 7 December, including CTV News, Global News, CBC and CP24. Global News reported that the statement was released over the weekend. No credible report of the incident before 5 December was found.

## What data was exposed?

Interac's statement lists two categories of information that the intruder could reach through the reporting tools.

| Data type | Whose | Interac's description |
|---|---|---|
| Names and email addresses | Financial institution employees who use the reporting tools | Basic contact information |
| Names and email addresses | Some financial institution customers | Basic contact information |
| Payment card numbers | Not stated | Limited, not linked to names or other personal details |

Interac says the card numbers did not come with the additional information needed to make a purchase or payment. It does not say how many card numbers were involved. Cybersecurity News noted the same gap and added that Interac did not say whether records were copied, only that they were accessed.

### How many people were affected?

Interac gives two upper limits: fewer than 3,600 financial institution customers and fewer than 4,300 financial institution employees. Several outlets added these together. Global News and FF News wrote "nearly 8,000"; MLQ.ai put "7,900" in its headline and described the counts as "roughly" those figures.

That arithmetic overstates the precision. Interac said "fewer than" for both groups, so the real total is somewhere below 7,900, and Interac has not said how far below.

<figure>
  <img src="/assets/images/experimental/interac-data-breach-ai-assisted-reporting-tools-scope.svg" alt="Flow from AI-assisted access to reporting tools, then contact data and unlinked card numbers." width="1200" height="675" loading="lazy">
  <figcaption>Interac describes the reach of the intrusion in four steps, and the first one, how the attacker got in, is the one it has not explained. Data: Interac.</figcaption>
</figure>

## Was Interac e-Transfer hacked?

No. Interac's statement names every service it says was not affected:

- Interac Debit
- Interac e-Transfer
- Interac Verified
- Konek and Interac Direct
- Financial institution systems
- The Real-Time Rail

It also says there is no ongoing threat. Those are Interac's own claims; the independent third-party firm it hired confirmed the 24-hour containment, but the firm has not been named and has not published anything itself.

The distinction is worth understanding. An administrative reporting tool is software that lets bank staff pull reports about transactions or customers; it sits beside the payment rails rather than inside them. Losing it exposes data, not money flows. That is a better outcome than a payment-side compromise, but it is still an outcome: the reporting layer holds names and emails of people who work in banks, which is exactly the list a phishing crew would want.

## What does "AI-assisted" mean here?

Nobody outside Interac knows. The statement uses the phrase once and gives no detail: no tool name, no entry method, no description of which steps were automated. MLQ.ai, citing CBC, reported that Interac did not disclose the suspected origin or motive. Cybersecurity News pointed out that Interac also did not identify the attacker.

An AI-assisted attack, in general use, is an intrusion where the attacker uses AI models or AI agents to speed up some of the work, such as scanning for exposed services, reading error messages, writing scripts or sorting stolen data. It does not mean the AI acted alone. Without detail from Interac, it is not possible to say whether this was an autonomous agent working through a web application, a human using a chatbot to write a script, or something in between.

### Why companies are using the phrase now

The label is spreading fast. In the two weeks before Interac's statement:

- On 30 November 2026 the Government of Canada said, according to SecurityWeek and the Associated Press, that unauthorised activity over several weeks appeared to come from attackers using AI tools, and that some public services might go offline while patches were installed. That story is covered in depth in our article on the [Canada AI cyberattack and the NEXCOL export portal breach](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/).
- On 3 December 2026 DoorDash told customers, as reported by BleepingComputer, that attackers used automated AI tools to exploit a vulnerability, probing its systems between 22 October and 25 November. See [DoorDash data breach: AI tools, 34 days, no user count](/experimental/doordash-data-breach-ai-tools/) and the follow-up on [273.9 million emails and The Cabal](/experimental/doordash-breach-273-million-emails-the-cabal/).

DoorDash's spokesperson said, per BleepingComputer, that "AI is changing how attacks happen". Interac said it is accelerating security work "to keep pace with AI-assisted attacks." Neither company has published technical evidence for the AI attribution. That does not make the claims false, but readers should treat "AI-assisted" as the victim's description, not as a verified finding.

<figure>
  <img src="/assets/images/experimental/interac-data-breach-ai-assisted-reporting-tools-timeline.svg" alt="Timeline from Interac detecting the intrusion on 23 November to national coverage on 7 December." width="1200" height="675" loading="lazy">
  <figcaption>Interac's disclosure landed in a fortnight when three organisations blamed AI-assisted attackers. Data: Interac, SecurityWeek/AP, BleepingComputer.</figcaption>
</figure>

## Interac's 2025 2Keys incident: is this the same thing?

No, but it is the obvious comparison and many readers will remember it. In September 2025 Interac republished a Treasury Board of Canada Secretariat statement about 2Keys Corporation, an Interac subsidiary that provided a multi-factor authentication interface used for Canada Revenue Agency, Employment and Social Development Canada and Canada Border Services Agency accounts.

According to that statement, a routine software update created a vulnerability, and between 3 and 15 August 2025 phone numbers and some email addresses were exposed. The government was alerted on 17 August 2025. Some exposed phone numbers then received spam texts with a link to a fraudulent site. The incident was classed as a non-material privacy incident.

| | 2Keys (2025) | Interac reporting tools (2026) |
|---|---|---|
| System | MFA interface run by subsidiary 2Keys | Interac administrative reporting tools |
| Cause given | Vulnerability from a routine software update | Unauthorised party using AI-assisted methods |
| Exposure window | 3 to 15 August 2025 | Detected 23 November 2026, contained within 24 hours |
| Data | Phone numbers, email addresses | Names, email addresses, limited unlinked card numbers |
| Who | Users of CRA, ESDC, CBSA sign-in | Bank and credit union customers and employees |
| Known follow-on abuse | Spam texts with fraudulent link | None reported so far |

Two things stand out. First, both incidents hit services that sit next to Interac's core rails rather than the rails themselves. Second, the 2Keys exposure was followed by phishing texts. That is the most realistic risk this time as well.

## Comparison with other AI-attributed breaches

| | Interac | DoorDash | Government of Canada |
|---|---|---|---|
| Disclosed | 5 Dec 2026 | 3 Dec 2026 | 30 Nov 2026 |
| Victim's wording | AI-assisted methods | Automated AI tools | Attackers using AI tools |
| Entry point named | No | A vulnerability, not identified | No |
| Data | Contact data, unlinked card numbers | Contact and delivery data | Not stated in full |
| Scale given | Under 3,600 customers, under 4,300 staff | Not stated by DoorDash | Not stated |
| Attacker named | No | No | No |

The pattern is consistent: a confident AI label, little technical detail, no named actor. For defenders that means the useful lessons are about what was reached and how fast it was contained, not about the AI.

## Who is affected and how to check

If you are a customer of a Canadian bank or credit union, you are affected only if your institution was one of those using the reporting tools and your details were in them. Interac says affected individuals do not need to take specific action. It has not published a lookup tool, so the practical check is to watch for a notice from your bank or credit union.

If you work at a financial institution that uses Interac's reporting tools, assume your name and work email may be in the exposed set. That makes you a target for phishing that mentions Interac, the incident, or your institution's reporting workflows.

### Canadian breach notification rules in brief

Under PIPEDA, Canada's federal private-sector privacy law, organisations must report a breach of security safeguards to the Office of the Privacy Commissioner and notify affected individuals when it is reasonable to believe the breach creates a real risk of significant harm. The OPC's guidance says that test weighs how sensitive the information is and how likely it is to be misused. Organisations must keep records of every breach of security safeguards for two years, whether or not it meets the threshold. Interac's statement does not say whether it reported the incident to the OPC.

## How to detect intrusions like this

Interac has not published indicators of compromise or MITRE ATT&CK mappings, so there is no list to hunt for. The defensive lessons come from the shape of the incident: a back-office web tool, accessed by an outsider, with data exfiltration as the goal.

### Log sources that matter

- **Web application and reverse proxy logs** for reporting portals: unusual request rates, enumeration of report IDs or customer records, and access from new user agents or hosting-provider IP ranges.
- **Identity provider logs**: sign-ins to reporting tools from new locations, sessions without the usual MFA step, and service accounts that suddenly log in interactively.
- **Data loss and egress monitoring**: large exports, bulk report generation, or report downloads outside business hours.
- **Database audit logs**: wide SELECT queries against customer tables issued by application accounts that normally run narrow queries.

### Behaviours that suggest automation

The Canadian Centre for Cyber Security's guidance on frontier AI, published in May 2026, recommends continuous monitoring and behaviour-based detection rather than relying on signatures. In practice, automated tooling tends to be fast, systematic and persistent: many similar requests in quick succession, methodical walking through IDs or endpoints, and quick reaction to error messages. Our guide on [how to detect AI agent attacks](/experimental/detect-ai-agent-attacks-unit-42-ncsc-signals/) covers those timing and behaviour signals in more detail.

## What should defenders do?

A prioritised list for financial institutions and for any organisation that runs back-office tools for partners:

1. **Warn affected staff now.** Tell employees who use partner reporting tools that their names and emails may be exposed, and that phishing mentioning Interac or the incident is likely.
2. **Treat reporting portals as production systems.** Put them behind the same SSO, phishing-resistant MFA and conditional access as customer-facing systems. The Cyber Centre's frontier AI guidance specifically recommends phishing-resistant MFA for all accounts.
3. **Patch internet-facing tools quickly.** The same guidance tells organisations to prepare for more frequent patching because AI shortens the time between disclosure and exploitation.
4. **Minimise what reporting tools hold.** Masking card numbers and limiting customer fields in back-office reports reduces what any intruder can take. Interac's limited, unlinked card numbers show this already paid off in part.
5. **Rate-limit and alert on bulk access.** Cap exports and report generation per account and alert when an account exceeds its normal pattern.
6. **Apply zero trust to non-human identities.** The Cyber Centre recommends zero-trust controls for non-human identities, including AI agents. Review API keys and service accounts that can reach reporting systems.
7. **Rehearse 24-hour containment.** Interac's main success was speed. Test whether you could isolate a partner-facing tool, revoke its credentials and confirm scope within a day.

## What is still unknown?

- **The entry point.** Interac has not said whether the attacker used stolen credentials, a software flaw, a misconfiguration or something else.
- **What "AI-assisted" means.** No tool, model or automated step has been described.
- **The attacker.** No actor or motive has been named, and no group has publicly claimed the intrusion in any source reviewed for this article.
- **Exact counts.** Both figures are upper limits, and the number of card numbers is not given.
- **Whether data was copied.** Interac says information was accessed; Cybersecurity News notes it did not say whether records were taken.
- **Regulator notification.** The statement does not mention the OPC or any other regulator.
- **The forensic firm.** Interac relies on an independent firm's confirmation but has not named it.

Sources also differ on small points. Global News and FF News report nearly 8,000 people; MLQ.ai reports 7,900 and treats Interac's upper limits as approximate counts; Cybersecurity News calls the card numbers "partial" where Interac says "limited".

## The bottom line

The Interac data breach is small by the numbers and reassuring on payments: no money rails, no bank systems, and containment within 24 hours. Its real significance is the label. Interac is the latest Canadian organisation to say AI helped an attacker, and like the others it has not shown how. Defenders should act on what is known, back-office tools are targets and partner staff are now phishing bait, and keep asking victims to publish the evidence behind the AI claim.

## Sources

- Interac, [Interac statement on data security incident: payment and verification services not affected](https://www.interac.ca/en/content/news/interac-statement-on-data-security-incident-payment-and-verification-services-not-affected/), 5 December 2026
- Interac, [A statement regarding 2Keys Corporation notice of non-material privacy incident](https://www.interac.ca/en/content/news/a-statement-regarding-2keys-corporation-notice-of-non-material-privacy-incident-involving-non-sensitive-personal-information/), 9 September 2025
- CTV News, [Interac confirms data security incident that used 'AI-assisted methods'](https://www.ctvnews.ca/business/article/interac-confirms-ai-assisted-data-security-incident/), 7 December 2026
- Global News, [Interac says some customer data was exposed in AI-assisted cyberattack](https://globalnews.ca/news/12181781/interac-ai-cyberattack/), 7 December 2026
- Cybersecurity News, [Interac data breach](https://cybersecuritynews.com/interac-data-breach/), 7 December 2026
- FF News, [Interac statement on data security incident](https://ffnews.com/news/interac-statement-on-data-security-incident-payment-and-verification-services-no-06740b0a), 7 December 2026
- MLQ.ai, [Canada's Interac discloses AI-assisted data security incident](https://mlq.ai/news/canadas-interac-discloses-ai-assisted-data-security-incident-affecting-7900-customers-and-staff/), 6 December 2026
- SecurityWeek (Associated Press), [Canadian government detects suspected AI-assisted cyberattack](https://www.securityweek.com/canadian-government-detects-suspected-ai-assisted-cyberattack-warns-some-services-may-go-offline/), 1 December 2026
- BleepingComputer, [DoorDash discloses data breach caused by AI-powered cyberattack](https://www.bleepingcomputer.com/news/security/doordash-discloses-data-breach-caused-by-ai-powered-cyberattack/), 3 December 2026
- Office of the Privacy Commissioner of Canada, [What you need to know about mandatory reporting of breaches of security safeguards](https://www.priv.gc.ca/en/privacy-topics/business-privacy/breaches-and-safeguards/privacy-breaches-at-your-business/gd_pb_201810/)
- Canadian Centre for Cyber Security, [Frontier artificial intelligence (ITSAP.10.050)](https://www.cyber.gc.ca/en/guidance/frontier-artificial-intelligence), May 2026

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
