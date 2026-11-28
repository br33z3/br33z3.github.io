---
title: "CRAFTY FALCON: AI Agents Raid India's Payment APIs"
short_title: "CRAFTY FALCON"
description: "CRAFTY FALCON is the AI-assisted actor CERT-In says uses ARTEX, PentAGI, Cairn and CyberStrikeAI to drain fintech payment APIs, starting with 1-rupee tests."
date: 2026-11-28
order: 20
image: /assets/images/experimental/crafty-falcon-ai-agents-india-payment-apis.png
image_alt: "CRAFTY FALCON: AI agents abusing payment and disbursement APIs at Indian fintechs and lenders"
tags: [CRAFTY FALCON, CERT-In, fintech security, payment API abuse, offensive AI, ARTEX, PentAGI]
tldr:
  - "CRAFTY FALCON is the name India's CERT-In, through its finance unit CSIRT-Fin, gave on 4 November 2026 to an AI-assisted, financially motivated actor in critical advisory CIAD-2026-0058."
  - "According to reporting on the advisory, the actor hits NBFCs, digital lenders, fintechs, payment aggregators and crypto exchanges, then moves money by calling the victims' own payment and disbursement APIs."
  - "CERT-In reportedly named four open-source offensive AI frameworks in the actor's kit: ARTEX, PentAGI, Cairn and CyberStrikeAI. The Cloud Security Alliance found no earlier public campaign tied to PentAGI."
  - "Some victims that had already remediated were hit again. CERT-In has not named victims, given a loss total or tied the actor to any country."
faq:
  - q: "What is CRAFTY FALCON?"
    a: "CRAFTY FALCON is a financially motivated, AI-assisted threat actor named by India's CERT-In and CSIRT-Fin in critical advisory CIAD-2026-0058 on 4 November 2026. It targets Indian financial firms and steals money through their own payment and disbursement APIs."
  - q: "Which AI tools does CRAFTY FALCON use?"
    a: "Reporting on the advisory says CERT-In named four open-source offensive AI frameworks: the ARTEX family, PentAGI, Cairn and CyberStrikeAI. All four were built for authorised penetration testing and can run multi-step attack chains with little human input."
  - q: "Who does CRAFTY FALCON target?"
    a: "Non-banking financial companies, digital lending platforms, fintech companies, payment aggregators, payment service providers and cryptocurrency exchanges in India, according to the advisory as reported by CNAWS, Secure Blink and the Cloud Security Alliance."
  - q: "Is CRAFTY FALCON linked to China?"
    a: "CERT-In has not attributed CRAFTY FALCON to China or any other state, and has not said where the group is based. Separate research links some of the tools it uses to Chinese developers, but that is a statement about the tools, not the operator."
  - q: "How can banks and fintechs detect CRAFTY FALCON activity?"
    a: "Flag very small test transfers followed by large disbursements, new beneficiaries and unusual volume, especially on weekends and holidays. Also watch cloud management activity such as AWS Systems Manager and Lambda, and outbound LLM API traffic from servers that should not use it."
---

A one-rupee payment is how CRAFTY FALCON checks whether a stolen payment channel works. If it goes through, the large transfers follow, sent through the victim's own disbursement API so the bank sees a trusted client.

In short: CRAFTY FALCON is a financially motivated attacker that India's CERT-In named in a critical advisory on 4 November 2026, and it reportedly uses four open-source offensive AI frameworks to break into fintechs and lenders and drain money through their payment APIs. It is one of the first threat actors a national CERT has defined partly by the AI agents it runs.

The CERT-In advisory itself could not be opened for this article. Everything below comes from public reporting on it by the Cloud Security Alliance, CNAWS, Secure Blink and Ministry of Cyber Affairs, which agree on the core details. The full indicators were shared only with financial entities under restricted handling.

## What is CRAFTY FALCON?

CRAFTY FALCON is the label CSIRT-Fin, the finance-sector team inside CERT-In, gave to an AI-assisted actor in advisory CIAD-2026-0058. The advisory was rated critical and updated an earlier warning from 9 October.

The reported target list is wide: non-banking financial companies (NBFCs), digital lenders, fintech platforms, payment aggregators, payment service providers and crypto exchanges. CERT-In has not named a single victim.

## A short timeline

| Date | Advisory | What it said, as reported |
|---|---|---|
| 9 Oct 2026 | CIAD-2026-0046 | Intrusions at NBFCs, lenders and fintechs, with fund-transfer API calls from allow-listed infrastructure |
| 15 Oct 2026 | CIAD-2026-0049 | Agentic tooling cut the time from access to impact from days to hours |
| 4 Nov 2026 | CIAD-2026-0058 | Actor named CRAFTY FALCON, severity raised to critical, four AI frameworks named |
| 20 Nov 2026 | CIAD-2026-0062 | Payment fraud through altered business records and approval chains |

The 20 November advisory is reported only by Secure Blink, which notes that CERT-In has not tied it to CRAFTY FALCON by name. Treat that link as unconfirmed.

<figure>
  <img src="/assets/images/experimental/crafty-falcon-ai-agents-india-payment-apis-advisory-timeline.svg" alt="Timeline of four CERT-In advisories from 9 October to 20 November 2026." width="1200" height="675" loading="lazy">
  <figcaption>Severity rose to critical on 4 November; the 20 November advisory is not tied to CRAFTY FALCON by name.</figcaption>
</figure>

## Which AI tools does CRAFTY FALCON use?

CERT-In reportedly named the ARTEX family, PentAGI, Cairn and CyberStrikeAI. Each was released as a security testing tool, and each can chain reconnaissance, exploitation and follow-up steps with little human input.

| Framework | What it is | Earlier misuse on record |
|---|---|---|
| ARTEX | Multi-agent pentest framework, public repo withdrawn | State-linked espionage, see [why ARTEX became so popular](/experimental/artex-framework-why-so-popular/) |
| PentAGI | Self-hosted multi-agent pentest system from VXControl | None found by CSA before this advisory |
| Cairn | Agent harness where agents post findings to a shared board | Criminal campaigns, see [the Cairn zero-day story](/experimental/cairn-ai-agents-found-a-zero-day/) |
| CyberStrikeAI | Go-based platform wrapping 100+ tools | FortiGate mass exploitation, see [the CyberStrikeAI shutdown](/experimental/cyberstrikeai-shut-down-threatbook-forks/) |

PentAGI is the notable addition. On 28 November 2026 its GitHub repository had 35,196 stars and 5,668 forks under the MIT licence. The Cloud Security Alliance found no public campaign attribution for it before this advisory. If you are comparing these tools for legitimate testing, our [Strix vs Shannon vs PentAGI comparison](/experimental/strix-vs-shannon-vs-pentagi-ai-pentest-agents/) covers how PentAGI works.

<figure>
  <img src="/assets/images/experimental/crafty-falcon-ai-agents-india-payment-apis-by-the-numbers.svg" alt="Three figures: four AI frameworks named, PentAGI star count and zero named victims." width="1200" height="675" loading="lazy">
  <figcaption>The tooling is public and popular, while victims and losses remain undisclosed.</figcaption>
</figure>

## How does CRAFTY FALCON steal money?

It goes after the payment plumbing, not the customers. According to the reporting, the advisory describes this pattern:

- Entry through internet-facing test and staging systems, then a move into production.
- Abuse of cloud management services, named as AWS Systems Manager and Lambda.
- Reverse-engineered or altered client apps used to call payment APIs directly.
- IP allow-lists bypassed by routing through shared third-party fetcher pools.
- Web shells planted through file-upload and deserialization flaws in PHP and Node.js.
- Micro-transactions as small as one rupee before larger transfers.
- Merchant settlement API abuse and theft of crypto wallet keys.

The AI fingerprint, per Ministry of Cyber Affairs' summary, is a large number of similar custom scripts refined quickly, which CERT-In called consistent with AI-assisted development. Attacks were reportedly timed for weekends and holidays.

<figure>
  <img src="/assets/images/experimental/crafty-falcon-ai-agents-india-payment-apis-payment-theft-chain.svg" alt="Four-stage flow from staging system entry to large transfers through the victim's own API." width="1200" height="675" loading="lazy">
  <figcaption>The bank sees a trusted client, which is why verifying each transaction matters more than IP allow-lists.</figcaption>
</figure>

## Why were remediated victims hit again?

Because cleaning up a finding is not the same as removing the attacker. CSIRT-Fin reportedly kept receiving reports of successful attacks at organisations that had received restricted advisories and fixed the listed issues.

Public reporting attributes this at least partly to incomplete eradication: leftover credentials, tokens and footholds. An agent that re-scans at machine speed finds those leftovers quickly.

## The catch: what we do not know

The public picture has real gaps, and some coverage fills them with guesses.

- **No loss figure.** CERT-In disclosed none. Secure Blink mentions a press figure of 300 crore rupees but says it could not confirm it.
- **No attribution.** CERT-In has not linked the actor to China or any state. CNAWS cites a Reuters report linking some of the tools to China, which says nothing about who ran them.
- **No victim count.** The advisories do not say how many institutions were hit.
- **No proof of systemic damage.** CNAWS says public evidence does not show compromise of India's core payment infrastructure.

The AI label also does not mean the techniques are new. Exposed staging servers, allow-list trust and weak secret hygiene are old problems. The agents mainly compress the time between finding a gap and cashing it out.

## What should defenders do about CRAFTY FALCON?

The recommendations reported from the advisory are practical and apply well beyond India:

- **Verify the transaction, not the network.** Replace IP allow-lists with identity controls such as mTLS, signed requests and tightly scoped keys.
- **Hunt the money pattern.** Alert on a tiny test transfer followed by a large disbursement, new beneficiaries, and abnormal velocity. Add cooling periods for new payees.
- **Separate non-production.** Staging and UAT should not share credentials, tokens or network paths with production.
- **Watch the cloud control plane.** Monitor AWS Systems Manager, Lambda and similar audit logs in real time.
- **Treat client apps as untrusted.** Validate everything server-side and use app attestation and request signing.
- **Assume persistence.** After an incident, rotate all credentials and verify eradication forensically before calling it closed.
- **Staff the quiet hours.** Lower alert thresholds and keep coverage on weekends and holidays.
- **Spot the tools.** Look for offensive AI frameworks and LLM API traffic on hosts that are not used for development.

## The bottom line

CRAFTY FALCON shows open-source AI pentest agents moving from espionage into plain financial theft. The agents did not invent new attacks; they made old weaknesses in payment APIs and staging systems faster to find and cash out. The fix is equally old: verify each transaction, separate test from production, and finish the clean-up.

## Sources

- Cloud Security Alliance Labs, [CSA Research Note: CRAFTY FALCON and autonomous offensive AI frameworks](https://labs.cloudsecurityalliance.org/research/csa-research-note-crafty-falcon-autonomous-offensive-ai-fram/)
- CNAWS, [Crafty Falcon and India's Financial Sector: AI-Driven Cyberattacks Expose a New Security Threat](https://cnaws.in/situational-reports/crafty-falcon-and-india-s-financial-sector-ai-driven-cyberattacks-expose-a-new-security-threat), 6 November 2026
- Secure Blink, [CRAFTY FALCON: AI Attackers Abuse Payment APIs at Indian Fintechs](https://www.secureblink.com/threat-research/crafty-falcon-ai-attackers-abuse-payment-ap-is-at-indian-fintechs/), 6 November 2026
- Secure Blink, [CERT-In ties AI Agentic Frameworks to Bank Payment Fraud](https://www.secureblink.com/threat-feeds/cert-in-ties-ai-agentic-frameworks-to-bank-payment-fraud/), 25 November 2026
- Ministry of Cyber Affairs (independent site, not a government portal), [Machine-Speed Financial Theft: CERT-In Names CRAFTY FALCON](https://ministryofcyberaffairs.com/news/machine-speed-financial-theft-cert-in-names-crafty-falcon-as-ai-assisted-threat-actor-escalates-attacks-on-bfsi-entities-a4e07bb0-a14b-46eb-bb1c-a9610f19f883), 4 November 2026
- Agentic Security newsletter, [Agentic Intrusions: CRAFTY FALCON and Chainalysis](https://agenticsecurity.substack.com/p/agentic-security-27-agentic-intrusions), 12 November 2026
- GitHub API, [vxcontrol/pentagi](https://github.com/vxcontrol/pentagi), retrieved 28 November 2026
- CERT-In, [Advisory CIAD-2026-0058](https://www.cert-in.org.in/s2cMainServlet?VLCODE=CIAD-2026-0058&pageid=PUBVLNOTES02) (primary source, not reachable for this article)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
