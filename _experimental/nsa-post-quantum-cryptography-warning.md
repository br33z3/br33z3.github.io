---
title: "NSA Post-Quantum Warning: What the AI Discoveries Mean"
short_title: "NSA PQC Warning"
description: "The NSA told national security systems to move to post-quantum cryptography now, after AI firms disclosed new findings. What changed and what to do."
date: 2026-12-03
order: 250
image: /assets/images/experimental/nsa-post-quantum-cryptography-warning.png
image_alt: "NSA post-quantum cryptography warning issued after AI companies disclosed cryptography discoveries"
tags: [post-quantum cryptography, NSA, CISA, CNSA 2.0, ML-KEM, offensive AI, cryptography]
tldr:
  - "On 2 December 2026 the ONCD, NSA and CISA said US AI companies had disclosed discoveries that affect the security of some cryptography in use, but that the current assessment is no immediate and widespread threat."
  - "The same day the NSA told owners, operators and vendors of national security systems to immediately accelerate their move to post-quantum cryptography, with an advisory titled Immediate Actions Push Toward PQC."
  - "Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle issued a joint statement backing the call. None of them said which company made which discovery."
  - "Nobody has publicly shown that RSA, elliptic curves or the NIST post-quantum standards are broken. The practical advice is the same as before, only more urgent: inventory, hybrid post-quantum TLS, crypto agility."
faq:
  - q: "What did the NSA say about post-quantum cryptography in December 2026?"
    a: "On 2 December 2026 the NSA told owners, operators and vendors of national security systems to immediately accelerate the transition to quantum-resistant encryption, and published a cybersecurity advisory titled Immediate Actions Push Toward PQC."
  - q: "What were the AI cryptography discoveries the government mentioned?"
    a: "The government has not described them. The joint statement says US AI companies disclosed discoveries that affect some cryptography in use. The Record reports it was not clear whether this refers to Anthropic's lattice papers of 30 November 2026."
  - q: "Has RSA-2048 been cracked?"
    a: "No public evidence shows it. Unit 42 calls the RSA-cracked claims viral rumours, and the NSA advisory, as reported by The Record, says the algorithms it wants removed have not been broken or weakened."
  - q: "Is ML-KEM still safe to use?"
    a: "Yes, according to every source in this article. Cloudflare says Anthropic's lattice attack does not affect deployed systems, and the government and the eight companies are urging migration to the NIST standards, including ML-KEM."
  - q: "Which companies signed the joint statement on post-quantum cryptography?"
    a: "Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. The statement, published on 2 December 2026, says they strongly support the US government guidance and urge migration to NIST's post-quantum standards as soon as possible."
  - q: "What is CNSA 2.0?"
    a: "CNSA 2.0 is the NSA's Commercial National Security Algorithm Suite 2.0, the set of quantum-resistant algorithms required for US national security systems. The new NSA guidance makes it a priority and a requirement in new purchases."
  - q: "Does the NSA warning apply to private companies?"
    a: "The NSA press release is aimed at national security systems. The joint statement from ONCD, NSA and CISA addresses industry more broadly, including cloud providers, chip makers and critical infrastructure in communications, finance, energy and healthcare."
  - q: "What should I do first to prepare for post-quantum cryptography?"
    a: "Build an inventory of where you use public-key cryptography, signatures and firmware validation, then enable hybrid post-quantum key exchange in TLS 1.3 where your software supports it. Both steps appear in the NSA guidance as reported."
---

Three US agencies said on Wednesday that AI companies had told them about discoveries affecting cryptography that is in use today. They did not say which discoveries, which algorithms or which companies. Within hours the NSA told national security systems to move to post-quantum encryption immediately.

In short: the NSA post-quantum warning of 2 December 2026 was issued after US AI companies disclosed new cryptographic findings to the government. Officials say these are not an immediate and widespread threat, but they want migration to post-quantum cryptography (PQC) sped up now. The story first became public on 2 December 2026 through a joint statement from the Office of the National Cyber Director (ONCD), the NSA and CISA, published on cisa.gov. It follows Anthropic's lattice papers of 30 November, which we covered in [Anthropic's lattice cryptography papers explained](/experimental/anthropic-lattice-cryptography-attack-ml-kem/).

* TOC
{:toc}

## What did the NSA and CISA announce?

Two things happened on 2 December 2026, and it helps to keep them apart.

The first was a short joint statement from ONCD, the NSA and CISA. It says the newest "frontier" models from US AI companies have solved some previously unsolved mathematical problems, and that this has consequences for cryptographic systems. It says those companies disclosed discoveries that affect the security of some cryptography currently in use.

The statement then adds its key qualifier. The agencies' current assessment, made together with the companies, is that the advances "do not present an immediate and widespread threat" to that cryptography. It asks industry and government to upgrade digital infrastructure quickly, and says the administration is widening its work with AI developers, cloud providers, chip designers and critical infrastructure operators in communications, financial services, energy and healthcare.

The second was a separate NSA press release aimed at national security systems (NSS), the classified and military networks the NSA sets cryptographic rules for. According to The Record, it told their owners, operators and vendors to "immediately accelerate" the move to quantum-resistant encryption. The NSA tied this to "harvest now, decrypt later": adversaries collecting encrypted data today to decrypt it once they can.

<figure>
  <img src="/assets/images/experimental/nsa-post-quantum-cryptography-warning-timeline.svg" alt="Timeline from Anthropic sharing lattice results on 16 November to the NSA warning on 2 December." width="1200" height="675" loading="lazy">
  <figcaption>The path from private disclosure to a federal warning took 17 days. Data: CIRG, Cloudflare, CISA, The Record, Anthropic.</figcaption>
</figure>

### The advisory: Immediate Actions Push Toward PQC

The NSA also published a cybersecurity advisory titled "Immediate Actions Push Toward PQC". The NSA's own site refused our automated requests, so the details below come from The Record and The Hacker News, which both read it.

According to The Record, the advisory tells operators to find and remove several encryption methods that are not approved for US government use, including ones widely used to secure websites, sign software and run cryptocurrencies. The Record stresses that the advisory does not say those algorithms are broken or weakened. For systems that cannot be upgraded yet, it suggests larger versions of established algorithms, such as 3,072-bit RSA, as a stopgap.

The Hacker News lists the NSS actions: make CNSA 2.0 a priority and a requirement in every new purchase, inventory every use of public-key encryption, digital signatures and firmware validation, and plan replacements for equipment that cannot switch. It also lists interim steps for everyone: TLS 1.3 with post-quantum settings, certificate authorities that handle the new algorithms, reissued certificates and isolation of what cannot be upgraded.

## Who disclosed what? The eight-company joint statement

Late on 2 December, eight companies published a joint statement on post-quantum cryptography: Amazon, Anthropic, Apple, Cloudflare, Google, Microsoft, OpenAI and Oracle. It appeared on Anthropic's and OpenAI's websites.

The statement is short. The companies say they "strongly support" the government guidance, urge organisations to move to the algorithms in NIST's post-quantum standards as soon as possible, and say they are working to help governments and organisations make the change.

What the statement does not say matters more. It does not say which of the eight made a disclosure, what was found, or which algorithms are affected. The Record notes that it was not clear whether the agencies' warning referred to Anthropic's published research.

<figure>
  <img src="/assets/images/experimental/nsa-post-quantum-cryptography-warning-key-numbers.svg" alt="Key numbers: three agencies, eight companies, 73 percent post-quantum traffic and 2,268 Hacker News points." width="1200" height="675" loading="lazy">
  <figcaption>Three agencies and eight companies spoke on one day, and developers paid close attention. Data: CISA, Anthropic, Cloudflare, Hacker News.</figcaption>
</figure>

### Is this about Anthropic's lattice papers?

Possibly, but nobody has confirmed it. On 30 November Anthropic published four papers, produced with internal Claude models, describing a quantum algorithm against certain module-lattice problems. Those problems underlie ML-KEM and ML-DSA, two of the NIST post-quantum standards.

Cloudflare's cryptography team wrote on 1 December that the research is purely theoretical and does not affect deployed systems. Its post says the attack on ML-DSA would need more than 2 to the power 1,000 operations, against a target security level of 2 to the power 128. It also says the attack would need at least billions of logical qubits.

That creates an odd gap. The one AI cryptography result that is public points to no practical threat, yet the government is asking for faster migration. Either the agencies are acting on that result out of caution, or the companies disclosed something else that has not been published.

## Why the warning landed after a week of rumours

The warning did not arrive in a vacuum. SecurityWeek reported on 1 December that there had been days of online speculation that an AI lab had broken widely used encryption. It reports that Elon Musk replied to a claim that a frontier lab had cracked 2048-bit RSA by saying he had heard it from a few people.

According to The Hacker News, Cloudflare CEO Matthew Prince posted on X on 2 December that his company had been briefed on something big. Asked whether RSA-2048 had been cracked, he replied: "There are things worse than that."

Unit 42, Palo Alto Networks' research team, published its own assessment on 2 December. It calls the RSA-cracked claims viral rumours and says they are false. No source we read offers any evidence that RSA, elliptic curves or the NIST post-quantum standards have been broken in practice.

The interest is real, however. The NSA press release reached 2,268 points and 1,107 comments on Hacker News. In Google Trends for the past week in the US, searches for "post quantum cryptography" stayed flat until 2 December and then climbed to their weekly peak, still rising when we checked.

## What is post-quantum cryptography, in one paragraph?

Post-quantum cryptography means public-key algorithms designed to resist attackers with large quantum computers. Today's key exchange and signatures, RSA and elliptic-curve cryptography (ECC), rest on factoring and discrete logarithms, which Shor's algorithm solves on a large enough quantum computer. NIST finalised three replacement standards in August 2024: ML-KEM (FIPS 203) for key establishment, and ML-DSA and SLH-DSA for signatures. Cloudflare points out that quantum attacks on RSA and ECC would come before any attack on lattices.

## How does this compare with existing PQC deadlines?

The warning changes urgency, not the rulebook. The deadlines below were already set before December, and none of the new statements published so far replaces them with new dates.

| Who | Rule | Deadline | Source |
|---|---|---|---|
| NSA, national security systems | New commercial NSS must support quantum-resistant algorithms | From 2027 | The Hacker News, citing the NSA |
| NSA, national security systems | Legacy systems that cannot support them phased out | 2030 | The Hacker News, citing the NSA |
| US Executive Order 14412 (June 2026) | High-value systems: post-quantum key establishment | 2030 | The Record |
| US Executive Order 14412 | High-value systems: post-quantum signatures | 2031 | The Record |
| US Executive Order 14412 | All federal migration complete | 2035 | The Record |
| NIST IR 8547 | Quantum-vulnerable algorithms deprecated and removed | 2035 | The Hacker News |
| UK NCSC | Discovery and planning; highest-priority migration; full migration | 2028; 2031; 2035 | The Hacker News |

<figure>
  <img src="/assets/images/experimental/nsa-post-quantum-cryptography-warning-deadlines.svg" alt="Timeline of US and UK post-quantum migration deadlines from 2027 to 2035." width="1200" height="675" loading="lazy">
  <figcaption>The deadlines did not move on 2 December; the pressure to beat them did. Data: The Record, The Hacker News.</figcaption>
</figure>

The UK took a calmer line. The Hacker News quotes NCSC CTO Ollie Whitehouse as saying the agency's advice "remains unchanged". The US message is the same direction at higher speed.

## How is the industry responding?

WireGuard is the clearest early example. On 2 December, its author Jason A. Donenfeld wrote on the project mailing list that the project knows about the recent discussion of AI-assisted mathematical advances and is charting a path forward.

His advice for now uses features that already exist. WireGuard's optional 256-bit pre-shared key (PSK) means that if the key is shared over a secure offline channel, an attacker must break the symmetric ChaCha20 key rather than the elliptic-curve exchange. Where that is not possible, users can run a post-quantum key exchange inside the tunnel and feed the result into the PSK slot. He says some VPN providers already do this.

He also says he has begun investigating a WireGuard v2, and that the protocol's versioned design allows its primitives to be replaced. His one-line summary of the challenge: "ECC was really in an ergonomic sweet spot, which we'll have to move on from."

Cloudflare reports that 73% of human traffic to its network is already post-quantum encrypted. It began migrating in 2019 and enabled post-quantum encryption for all websites and APIs in 2022. For many web services, the key exchange part of the migration is already done at the edge; certificates and signatures are the harder half.

## Who is affected, and how do you check your exposure?

Every organisation that uses public-key cryptography is in scope eventually. The NSA guidance binds national security systems and their vendors directly. Federal agencies are bound by Executive Order 14412. Everyone else is being asked, not ordered.

Exposure is highest where data has to stay secret for many years, because of harvest now, decrypt later, and where keys are hard to change: firmware signatures, hardware roots of trust and long-lived devices. The Hacker News reports the NSA's point that these are hard to update after deployment, so PQC needs to be built in when equipment is bought.

### Building a cryptographic inventory

A cryptographic inventory is a list of every place your systems use cryptography, with the algorithm, key size, library and owner. Without one you cannot answer the question every board will now ask: what do we have that is quantum-vulnerable?

Start with the sources you already have:

- **TLS endpoints:** scan external and internal services for protocol versions, key exchange groups and certificate algorithms.
- **Certificates:** export your certificate authority and certificate lifecycle tool records to find RSA and ECDSA certificates and their expiry dates.
- **SSH:** check server and client configurations for the key exchange algorithms offered.
- **VPNs:** list IPsec and WireGuard tunnels and whether a PSK or post-quantum exchange is in use.
- **Code signing and firmware:** list signing keys and the devices that verify them.
- **Software bills of materials:** search for cryptographic libraries and their versions.

## How should defenders detect weak spots and track progress?

There is no attack to detect here, so "detection" means measuring your own cryptography. Track three numbers over time: the share of TLS connections using a hybrid post-quantum key exchange, the number of certificates and signing keys still on RSA or ECC, and the number of devices that cannot be upgraded.

Watch your TLS termination logs and load balancer metrics for the negotiated key exchange group, and alert when a high-value service falls back to a classical-only exchange. Treat any device that cannot run TLS 1.3 as a candidate for isolation, as the NSA guidance suggests.

## What should organisations do now?

The guidance from the NSA, the eight companies, Cloudflare and the CIRG cryptographers points the same way. In priority order:

1. **Do not pause.** Unit 42 says pausing post-quantum upgrades is a mistake, and no source suggests waiting for clarity.
2. **Build the inventory.** Cover public-key encryption, signatures and firmware validation, as the NSA advisory asks.
3. **Turn on hybrid post-quantum TLS.** Use TLS 1.3 with a hybrid exchange that combines a classical and a post-quantum algorithm, such as X25519 with ML-KEM, where your libraries support it.
4. **Make PQC a purchasing requirement.** National security systems must prioritise CNSA 2.0; everyone else should ask vendors for their post-quantum roadmap in contracts now.
5. **Plan certificate and signing changes.** Make sure your certificate authorities can issue post-quantum certificates and plan to reissue those on deprecated algorithms.
6. **Isolate what cannot move.** Segment and monitor legacy devices; larger RSA keys, such as 3,072-bit, are a stopgap, not a destination.
7. **Design for crypto agility.** Make algorithms configurable so the next change is a setting, not a rebuild.

<figure>
  <img src="/assets/images/experimental/nsa-post-quantum-cryptography-warning-action-plan.svg" alt="Six-step NSA post-quantum cryptography action plan from inventory to crypto agility." width="1200" height="675" loading="lazy">
  <figcaption>The advisory's steps are ordinary migration work done sooner. Based on NSA guidance as reported by The Hacker News and The Record.</figcaption>
</figure>

## What it is not: the honest limits

This is not a public break of any cryptosystem. The joint statement says the threat is not immediate and widespread, the NSA advisory as reported says the algorithms it wants removed are not broken, and the only published AI result, Anthropic's, is described by its reviewers as far beyond practical reach.

It is also not proof that AI has made quantum computers arrive sooner. AI is clearly being pointed at hard mathematics. Google DeepMind, for example, described on 23 November how teams of Gemini agents cut the cost of several quantum algorithms for chemistry and fusion problems. That post does not mention cryptography.

For a wider view of how AI is being used on the attack side today, see our piece on [the agentic offensive frameworks CISA named](/experimental/agentic-offensive-frameworks-cisa-alert/), and our report on [how the UK AI Security Institute tests AI hacking ability](/experimental/zero-energy-cyber-range-gpt-6-2-astra-aisi/).

## Open questions

- **What was disclosed?** The government says discoveries affect "some cryptography currently in use" but names no algorithm and no company.
- **Is it the Anthropic result or something else?** The Record says this is unclear, and neither the agencies nor the eight companies have said.
- **Which algorithms does the advisory list?** The Record describes them only by use: websites, software signing and cryptocurrencies.
- **Will deadlines change?** Nothing published so far moves the 2030, 2031 or 2035 dates.
- **Will Congress learn more?** The Hacker News, citing Nextgov, reports that two House Homeland Security Committee members asked for a classified briefing from Anthropic and OpenAI.

## The bottom line

The US government has told its most sensitive networks to move to post-quantum cryptography now, on the strength of AI discoveries it has not described. No public evidence shows that RSA, elliptic curves or ML-KEM are broken today. The safe response is the one already planned, done faster: inventory your cryptography, switch on hybrid post-quantum TLS and make every new purchase quantum-ready.

## Sources

- [CISA: Joint statement on recent advances in cryptographic and cybersecurity capabilities (ONCD, NSA, CISA)](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)
- [The Record: Feds say AI firms disclosed recent discoveries on cryptography](https://therecord.media/cisa-oncd-nsa-cryptography-warnings-quantum-resistance-guidance)
- [The Hacker News: NSA urges immediate post-quantum migration after undisclosed AI cryptography discoveries](https://thehackernews.com/2026/12/nsa-urges-immediate-post-quantum.html)
- [Anthropic: Joint statement on transition to post-quantum cryptography](https://www.anthropic.com/news/joint-statement-post-quantum-cryptography)
- [Cloudflare: Post-quantum cryptography is still safe](https://blog.cloudflare.com/pq-is-still-safe/)
- [SecurityWeek: Amid encryption rumors, Anthropic reveals AI-found attack on PQC](https://www.securityweek.com/amid-encryption-rumors-anthropic-reveals-ai-found-attack-on-pqc/)
- [Unit 42: Perspectives on the cryptographic threat horizon](https://unit42.paloaltonetworks.com/cryptographic-threat-horizon/)
- [Cryptography Incident Review Group: Initial assessment of Anthropic's findings on lattice cryptography](https://cirg.org/statements/1/)
- [WireGuard mailing list: Post Quantum WireGuard, WireGuard v2, ongoing AI discoveries](https://lists.zx2c4.com/pipermail/wireguard/2026-December/009817.html)
- [Google DeepMind: Finding faster quantum algorithms with agents and formal verification](https://deepmind.google/blog/finding-faster-quantum-algorithms-with-agents-and-formal-verification/)
- [Hacker News discussion of the NSA press release](https://hn.algolia.com/?q=NSA%20advises%20immediate%20transition%20to%20post-quantum%20cryptography)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
