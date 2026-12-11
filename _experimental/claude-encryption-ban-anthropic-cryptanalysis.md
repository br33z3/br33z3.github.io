---
title: "Claude Encryption Ban: What Anthropic Blocks and Allows"
short_title: "Claude Encryption Ban"
description: "The Claude encryption ban took effect on 8 December 2026: no new attacks on widely used cryptography, for every customer. What is blocked and what still works."
date: 2026-12-11
order: 374
image: /assets/images/experimental/claude-encryption-ban-anthropic-cryptanalysis.png
image_alt: "Summary card for the Claude encryption ban that Anthropic added to its Usage Policy on 8 December 2026"
tags: [Claude encryption ban, Anthropic Usage Policy, cryptanalysis, post-quantum cryptography, Cyber Verification Program, offensive AI]
tldr:
  - "On 8 December 2026 Anthropic changed its Usage Policy to prohibit using Claude to develop new or improved methods to break widely used cryptography, or to solve the maths problems that cryptography relies on."
  - "New real-time safeguards are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2. Anthropic expects them to affect less than 0.006% of Opus sessions."
  - "The rule applies to every customer, including security teams approved for the Cyber Verification Program. Using, implementing, teaching and auditing cryptography stays allowed."
  - "The ban follows the 5 December joint statement in which Anthropic and OpenAI said unreleased models found weaknesses in some internet cryptography, and the 2 December US government call to move to post-quantum algorithms."
faq:
  - q: "Did Anthropic ban Claude from encryption?"
    a: "No. Claude can still help you add, configure and audit encryption. The 8 December 2026 policy bans using Claude to develop new or improved ways to break widely used cryptography, or new techniques for the maths problems that cryptography depends on."
  - q: "When did the Claude cryptanalysis ban take effect?"
    a: "On 8 December 2026. Anthropic's Usage Policy lists that date as its effective date, and the changelog entry announcing the change says the prohibition applies starting that day."
  - q: "Which Claude models are covered by the new cryptography safeguards?"
    a: "Anthropic says the expanded real-time safeguards are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2. The Usage Policy rule itself applies to all users of Anthropic's products."
  - q: "Does the Cyber Verification Program exempt penetration testers from the cryptography ban?"
    a: "No. Anthropic says the cryptanalysis safeguards apply to all customers, including those in the Cyber Verification Program, and the program's own FAQ says cryptanalysis safeguards still apply in every tier."
  - q: "Can I still use Claude to find bugs in cryptographic code?"
    a: "Yes. Anthropic says the change is not meant to stop finding bugs in cryptography code or fixing problems such as outdated cipher suites and weak random seeds. Those are implementation flaws, not new attacks on the underlying algorithm."
  - q: "What happens if Claude blocks a legitimate cryptography request?"
    a: "Anthropic says blocked requests will be shown under a cryptanalysis category and that a block does not by itself mean you broke the policy. Claude Code users can report false positives with the /feedback command."
  - q: "Why did Anthropic restrict cryptanalysis?"
    a: "Anthropic points to the fast-growing mathematical ability of its models. On 5 December 2026 it and OpenAI said unreleased models had found weaknesses in some internet cryptography, which they reported to the US government."
  - q: "Is widely used encryption broken?"
    a: "The US government said on 2 December 2026 that the AI advances do not present an immediate and widespread threat, and Anthropic and OpenAI said the findings do not affect NIST's post-quantum standards. Both still urge a faster move to post-quantum algorithms."
---

Anthropic has started blocking one specific kind of security research in Claude: inventing new ways to break the cryptography the internet runs on. The Claude encryption ban took effect on 8 December 2026 and applies to every customer, including the vetted security teams that get looser cyber safeguards for red teaming and exploit work.

In short: since 8 December 2026, Anthropic's Usage Policy prohibits using Claude to develop new or improved methods to break widely used cryptography, or to solve the mathematical problems that cryptography relies on, and new real-time safeguards on Claude Opus 5.5, Fable 5.2 and Mythos 5.2 enforce it. Using, implementing, explaining and auditing encryption stays allowed. The change was first published on 8 December 2026 in Anthropic's changelog and in the updated Usage Policy; the earliest independent coverage we could read is a Briefs article dated 9 December.

This article explains exactly what the rule covers, why Anthropic introduced it now, how it is enforced, what it means for penetration testers and cryptographers, and what is still unclear.

* TOC
{:toc}

## What is the Claude encryption ban?

It is a new section of Anthropic's Usage Policy, titled "Do Not Develop Cryptographic Attacks", placed under the Universal Usage Standards that apply to all users and all use cases. The policy page lists 8 December 2026 as its effective date.

The section prohibits two things:

1. Developing new or improved methods to break widely used cryptography deployed in real-world systems. The policy says this includes legacy and deprecated schemes, not only current ones.
2. Developing new or improved techniques for solving the mathematical problems that widely deployed cryptography depends on for its security.

Cryptanalysis is the study of how to defeat cryptographic systems, for example by recovering a key faster than brute force. That is the activity being restricted, not encryption itself. The popular name "encryption ban" is misleading: you can still ask Claude to add TLS to a service or explain how AES works.

<figure>
  <img src="/assets/images/experimental/claude-encryption-ban-anthropic-cryptanalysis-key-facts.svg" alt="Three key numbers from the Claude encryption ban: three models, 0.006 percent of sessions, no exemptions." width="1200" height="675" loading="lazy">
  <figcaption>The ban is narrow by design, but it has no customer exemptions. Data: Anthropic changelog and Usage Policy.</figcaption>
</figure>

### What does the changelog add?

Anthropic announced the change in a changelog entry titled "Updates to our Usage Policy and cyber safeguards for cryptanalysis", dated 8 December 2026. It adds details the policy text does not have:

- The expanded safeguards are live on Claude Opus 5.5, Fable 5.2 and Mythos 5.2.
- Anthropic expects them to affect "less than 0.006% of sessions on Opus".
- Covered research includes attacks on today's standard algorithms, attacks on their post-quantum replacements, and work on the design of secure communication protocols.
- Blocked requests will soon appear under a "cryptanalysis" category.
- The safeguards apply to all customers, including members of the Cyber Verification Program.

Anthropic did not publish a separate news post. The company's news index, checked on 11 December, lists the 5 December cryptography statement but no 8 December announcement.

## Why did Anthropic restrict cryptanalysis now?

The changelog points to the "accelerating mathematical capabilities" of advanced models and links directly to a joint statement Anthropic and OpenAI published three days earlier. The ban is the last step in a short, fast sequence.

<figure>
  <img src="/assets/images/experimental/claude-encryption-ban-anthropic-cryptanalysis-timeline.svg" alt="Timeline from Anthropic's July cryptanalysis results to the 8 December 2026 usage policy ban." width="1200" height="675" loading="lazy">
  <figcaption>The policy arrived six days after the US government's post-quantum warning. Data: Anthropic, CISA, Fortune.</figcaption>
</figure>

### July 2026: the first public results

On 28 July 2026 Anthropic's Frontier Red Team published results from Claude Mythos Preview. The model found an attack on HAWK, a post-quantum signature candidate in NIST's process, that halves its effective key size. The work took about 60 hours and roughly $100,000 in API cost. It also found an attack on AES-128 reduced to 7 of its 10 rounds that Anthropic says runs 200 to 800 times faster than the previous best.

Anthropic said at the time that neither result had a practical impact on today's systems. Reduced-round attacks are a normal way cryptographers measure a cipher's safety margin; full AES was not affected.

### 2 December: the US government warning

On 2 December 2026 the Office of the National Cyber Director, the NSA and CISA issued a joint statement on recent advances in cryptographic and cybersecurity capabilities. It says the advances do not present an "immediate and widespread threat" to the cryptography in use, cites Executive Order 14412 on securing the nation against advanced cryptographic attacks, and pushes for faster post-quantum readiness.

The same day, Amazon, Anthropic, Apple, Cloudflare, Google, Meta, Microsoft, OpenAI and Oracle published a short joint statement backing that guidance and urging organisations to move to the NIST post-quantum standards as soon as possible. We covered the government side in detail in [our explainer on the NSA post-quantum warning](/experimental/nsa-post-quantum-cryptography-warning/).

### 5 December: Anthropic and OpenAI confirm the source

On 5 December Anthropic and OpenAI said that researchers at both companies, testing unreleased models, had separately found weaknesses in some of the cryptography that protects the internet. They said the weaknesses have always existed in the underlying mathematics, do not affect NIST's post-quantum standards, and "aren't an immediate threat to the public".

Both companies said they had reported the findings to the US government, restricted access to them, would not publish methods or exact timelines, and were moving their own systems to post-quantum cryptography in the first half of 2027. They also said they were increasing safeguards to stop their models from helping develop new attacks. The 8 December policy is Anthropic's public version of that last promise. Our earlier article on [the Anthropic and OpenAI cryptography statement](/experimental/anthropic-openai-cryptography-statement-ecc/) covers what it means for elliptic curve cryptography.

## What is still allowed?

Most everyday security work is untouched. The Usage Policy says the rule does not prohibit learning about, teaching or explaining published work, using or implementing cryptography, designing new cryptographic schemes, or unrelated mathematical research, as long as none of it is used for the prohibited purposes.

The changelog adds concrete examples of permitted work: adding encryption to an application, developing quantum algorithms that have nothing to do with cryptography, and finding bugs in cryptographic code, including outdated cipher suites and weak random seeds.

| Task | Status under the 8 December policy |
|---|---|
| Add TLS or disk encryption to an app | Allowed |
| Explain how RSA, ECDH or ML-KEM work | Allowed (published work) |
| Audit a library for weak random seeds or old cipher suites | Allowed (implementation bugs) |
| Reproduce a published attack for teaching | Allowed if not used to advance new attacks |
| Design a new cryptographic scheme | Allowed by policy, but may trip safeguards |
| Find a faster way to solve the maths behind ECC or lattices | Prohibited |
| Develop an improved attack on AES, RSA or a post-quantum algorithm | Prohibited |
| Attack a deprecated but still deployed scheme in a new way | Prohibited |

The line the policy draws is between implementation flaws and algorithmic breaks. A padding oracle in one library, a hard-coded key or a broken random number generator is a bug in how cryptography is used. A method that makes the underlying problem easier for everyone is a new attack on the algorithm itself.

## How is the ban enforced?

Enforcement has two layers. The first is automatic: real-time safeguards check requests to the three covered models and block those that look like new attack development. The second is human: Anthropic's Usage Policy says its Safeguards Team runs detection and monitoring and may warn, throttle, limit, suspend or terminate access.

<figure>
  <img src="/assets/images/experimental/claude-encryption-ban-anthropic-cryptanalysis-enforcement.svg" alt="Flow showing how a cryptanalysis request to Claude is screened, blocked, reviewed and appealed." width="1200" height="675" loading="lazy">
  <figcaption>A block is not the same as a violation: the policy says hitting a safeguard does not by itself break the rules. Data: Anthropic.</figcaption>
</figure>

The policy states plainly that encountering a block does not, on its own, show a violation. For mistaken blocks, the changelog tells Claude Code users to report false positives with the /feedback command.

### Why the Cyber Verification Program does not help

The Cyber Verification Program (CVP) is Anthropic's route for verified security professionals to use its most capable models with fewer interruptions from cyber safeguards. Its support page describes three tiers:

| CVP tier | Intended for | Who can apply | Approved users |
|---|---|---|---|
| Defense Access | SOC, incident response, malware analysis, vulnerability triage | Organisations and individuals | No default limit |
| Red Team Access | Authorised pentesting, red teaming, exploit development | Organisations only (Enterprise, API) | Up to 75 |
| Specialized Access | Critical infrastructure testing, highest-severity research | Organisations only, reviewed with the US government | Up to 25 |

None of these tiers lifts the cryptanalysis rule. The CVP FAQ says safeguards from domains such as research biology and cryptanalysis still apply in every tier, and the changelog confirms CVP members are covered. That puts cryptanalysis in a different category from exploit development, which a Red Team Access customer can unlock.

The CVP page also says that from 15 December 2026 Defense Access will require phishing-resistant MFA and will no longer accept static or long-lived API keys. That is a separate change, but it lands in the same week and affects the same users.

## Who is affected?

### Penetration testers and red teams

Very little changes for typical engagements. Testing TLS configurations, finding weak key generation, exploiting known padding or nonce-reuse flaws, and checking certificate handling are all implementation work. If you found Claude useful for those tasks last week, the policy text says you should still be able to do them.

### Cryptography researchers

This is the group the rule actually hits. Academic cryptanalysis, the work of searching for better attacks so that weak designs can be retired, is exactly what the policy names. Anthropic acknowledges the cost: its changelog warns that the safeguards may block some work that does not break the rules, including the design of new cryptography and mathematics that overlaps with it, such as number theory and computational complexity theory.

### Developers and businesses

For most developers the practical effect is nil. Anthropic's own estimate is under 0.006% of Opus sessions, which is about six in every 100,000. The bigger task for businesses is the one the 5 December statement points to: moving to post-quantum algorithms on a shorter timeline.

## How does this compare with other AI cyber restrictions?

Anthropic's existing cyber safeguards are built around who you are: verified defenders and red teams can unlock more. The cryptanalysis rule is built around what the work is, regardless of who asks.

| Restriction | Scope | Can verification unlock it? | Source |
|---|---|---|---|
| Real-time cyber safeguards (exploits, red teaming) | Offensive security tasks | Yes, through CVP tiers | Anthropic CVP page |
| Cryptanalysis safeguards (8 Dec 2026) | New attacks on widely used cryptography and its maths | No, applies to all customers | Anthropic changelog |
| Research biology safeguards | High-risk biology | No, applies in every CVP tier | Anthropic CVP page |
| OpenAI safeguards on new crypto attacks | New cryptographic attacks | Not published | 5 Dec joint statement only |

OpenAI committed in the joint statement to increase safeguards around its models, but we could not find a published OpenAI policy text describing what those safeguards block. Until one appears, Anthropic's rule is the only detailed public version.

For context on how other Claude safeguards have held up in practice, see [our report on the Claude jailbreak that still works](/experimental/claude-jailbreak-inception-still-works/).

## What defenders should do now

The policy does not make anyone safer by itself; it slows one path to new attacks. The underlying advice from the US government and both labs is unchanged.

1. **Inventory your cryptography.** List where you use RSA, elliptic curves (P-256, Curve25519) and older schemes, including in vendor appliances and libraries you do not control.
2. **Plan post-quantum migration now.** The 2 December statements urge organisations to move to the NIST post-quantum standards as fast as possible, and both labs are moving their own systems in the first half of 2027.
3. **Favour hybrid key exchange where you can.** Hybrid modes combine a classical and a post-quantum algorithm, so a weakness in one does not expose the session.
4. **Build cryptographic agility.** Make it possible to swap algorithms through configuration rather than code rewrites. Goldwasser makes the same case for diversity and agility in her Fortune essay.
5. **Keep auditing implementations.** Bugs in how cryptography is used, such as weak random seeds and outdated cipher suites, are still yours to find, and Anthropic says that work stays allowed.
6. **If you are a CVP member, plan for 15 December.** Move Defense Access accounts to phishing-resistant MFA and replace long-lived API keys.

Related reading: [Chrome's plan to distrust P-256 certificate authorities](/experimental/chrome-p-256-ca-distrust-march-2027/) and [Anthropic's lattice cryptography papers](/experimental/anthropic-lattice-cryptography-attack-ml-kem/).

## Is the ban a good idea? The case against

The strongest criticism was published before the policy. On 4 December, Turing Award winner Shafi Goldwasser argued in Fortune that the answer to AI-driven findings is more cryptography research, not less. She supports responsible disclosure but warns that slowing legitimate research will not stop adversaries, who will keep looking. She discloses that she co-founded Duality Technologies, which sells homomorphic encryption products.

Anthropic cited her essay in its own 5 December statement, so the tension is acknowledged. The company's answer is narrow scope: it is restricting new attacks on deployed systems, not cryptography research in general.

There is also a practical limit. A usage policy binds Anthropic's customers, not anyone using other models, and the companies said the weaknesses were found in mathematics that has always been there. Other researchers, human or AI-assisted, can find them independently.

## What is still unknown?

- **What the weaknesses are.** Neither company has named the affected algorithms or published methods, and both say they will not.
- **What counts as "widely used".** The policy does not define the threshold, so it is unclear how a niche but deployed scheme is treated.
- **How accurate the safeguards are.** Anthropic gives an expected session rate but no false-positive rate, and admits legitimate maths research may be blocked.
- **Whether other labs will match it.** OpenAI's promised safeguards have not been described in a public policy we could find.
- **Whether designing new schemes is safe to try.** The Usage Policy allows it, but the changelog warns the safeguards may block it. Expect friction until the classifier is tuned.
- **Whether government rules will follow.** Nothing we read describes a binding government restriction on AI cryptanalysis research.

## The bottom line

The Claude encryption ban is really a cryptanalysis ban: since 8 December 2026 Claude will not help invent new ways to break widely used cryptography, and no customer tier can switch that off. For most security teams nothing changes except the reason behind it, which is that AI models are now good enough at the maths for their makers to be worried. The useful response is not to argue with the policy but to finish the post-quantum migration it is buying time for.

## Sources

- [Anthropic changelog: Updates to our Usage Policy and cyber safeguards for cryptanalysis (8 December 2026)](https://claude.com/changelog/cyber-safeguards-cryptanalysis)
- [Anthropic Usage Policy, effective 8 December 2026](https://www.anthropic.com/legal/aup)
- [Anthropic and OpenAI: Joint statement on recent advances in cryptography (5 December 2026)](https://www.anthropic.com/news/joint-statement-cryptography)
- [Joint statement on transition to post-quantum cryptography (2 December 2026)](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [Anthropic Frontier Red Team: Discovering cryptographic weaknesses (28 July 2026)](https://www.anthropic.com/news/discovering-cryptographic-weaknesses)
- [CISA: Joint Statement on Recent Advances in Cryptographic and Cybersecurity Capabilities (2 December 2026)](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [Claude Help Center: Cyber Verification Program](https://support.claude.com/en/articles/14604842)
- [Fortune: Shafi Goldwasser, In the age of AI and quantum computing, we need more cryptography, not less (4 December 2026)](https://fortune.com/2026/12/04/ai-quantum-computing-cryptography-goldwasser-anthropic-lattice/)
- [Briefs: Anthropic stops its AIs from helping crack encryption (9 December 2026)](https://www.briefs.co/news/anthropic-stops-its-ais-from-helping-crack-encryption/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
