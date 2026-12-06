---
title: "Anthropic OpenAI Cryptography Statement: Is ECC Broken?"
short_title: "AI Crypto Statement"
description: "Anthropic and OpenAI confirm their unreleased AI models found the crypto weaknesses behind the NSA warning. What it means for 256-bit ECC and what to do now."
date: 2026-12-06
order: 314
image: /assets/images/experimental/anthropic-openai-cryptography-statement-ecc.png
image_alt: "Anthropic OpenAI cryptography statement: AI labs confirm they found the weaknesses behind the NSA warning"
tags: [Anthropic OpenAI cryptography, elliptic curve cryptography, P-256, post-quantum cryptography, NSA, offensive AI, X25519MLKEM768]
tldr:
  - "On 5 December 2026 Anthropic and OpenAI published a joint statement confirming that researchers at both labs, testing unreleased models, separately found weaknesses in some of the cryptography that protects the internet."
  - "The labs say these are the discoveries the US government referred to in its 2 December post-quantum warning. They say NIST's post-quantum standards are not affected and there is no immediate threat to the public."
  - "Neither lab names an algorithm. Cryptographer Filippo Valsorda reads the NSA advisory as pointing at 256-bit elliptic curves such as P-256 and X25519, while RSA and P-384 look acceptable as a stopgap. That is an interpretation, not a confirmed fact."
  - "Both labs are moving their own systems to post-quantum cryptography in the first half of 2027, are withholding their methods and timelines, and are adding safeguards so their models do not help build new attacks on widely used cryptography."
faq:
  - q: "What did Anthropic and OpenAI say about cryptography?"
    a: "In a joint statement on 5 December 2026, the two labs said their researchers separately found weaknesses in some internet cryptography while testing unreleased models. They reported them to the US government, which referred to them in its 2 December warning."
  - q: "Is elliptic curve cryptography broken?"
    a: "No lab or agency has said so. The statement names no algorithm. Filippo Valsorda reads the NSA advisory as saying 256-bit curves are likely broken or much weaker than thought, but the agencies describe no immediate and widespread threat."
  - q: "Is RSA broken by the AI cryptography discovery?"
    a: "Nothing published says so. The NSA advisory lets RSA 3072 serve as an interim root key size, and rumours reported by John D. Cook say nothing has changed for RSA. Treat that as unconfirmed."
  - q: "Are post-quantum algorithms like ML-KEM and ML-DSA affected?"
    a: "The joint statement says the findings do not affect NIST's post-quantum standards, which rely on different mathematics. They are also unrelated to Anthropic's separate lattice papers of 30 November 2026."
  - q: "Which AI model found the cryptography weakness?"
    a: "The labs have not said. They only say the findings came from testing unreleased models, and they are not publishing their methods or exact discovery timelines."
  - q: "Did the NSA already know about the elliptic curve weakness?"
    a: "That is speculation. A blog post that reached 992 points on Hacker News argues the NSA may have known since 2015, citing its unusual Suite B changes. No agency or lab has confirmed it."
  - q: "What should I do about the AI cryptography warning?"
    a: "Inventory where you use 256-bit elliptic curves, enable hybrid X25519MLKEM768 key exchange, replace any P-256 CA key before 15 March 2027, and plan for ML-DSA signatures, with RSA 3072 or P-384 as a stopgap."
  - q: "Will Anthropic and OpenAI publish the attack?"
    a: "Not for now. The statement says both labs have restricted access to the findings, tightened security around their most capable models and are not publishing their methods."
---

Two AI labs have now admitted they are the source of the week's most unsettling security warning. On 5 December 2026, Anthropic and OpenAI said researchers at each company, testing unreleased models, had separately found weaknesses in some of the cryptography that protects the internet.

The Anthropic OpenAI cryptography statement confirms what the Financial Times had reported earlier in the week, according to The Hacker News: the "Frontier SI companies" behind the NSA's 2 December call for an immediate move to post-quantum cryptography were these two labs. In one line: AI models found a mathematical weakness in widely used public-key cryptography, the labs told the US government, and the government told everyone to migrate faster, without saying what was found. The statement was first published on 5 December 2026 on anthropic.com and openai.com, and is a new development in a story that began with the NSA advisory three days earlier.

This article covers what the statement says, what it leaves out, why many cryptographers point at 256-bit elliptic curves, the rumours and theories now circulating, and what defenders should do before anyone publishes the maths.

* TOC
{:toc}

## What did Anthropic and OpenAI announce?

Anthropic and OpenAI said their models found real weaknesses in deployed cryptography, reported them privately, and are now migrating their own systems early. The text is identical on both company sites, with each listing itself first.

The key claims, paraphrased from the statement:

- The weaknesses are in the underlying mathematics and have always existed. In the labs' own words, they "have always existed", so this is not a bug in one library.
- They do not affect NIST's post-quantum standards and are not an immediate threat to the public.
- Both labs reported the findings to the US government and consulted with it on what to disclose and when.
- The US government's 2 December announcement referred to these discoveries.
- The weaknesses are unrelated to Anthropic's lattice cryptography papers.
- Anthropic and OpenAI are pulling their own post-quantum migration forward from several years out to the first half of 2027, with critical systems finishing earlier.
- They have restricted access to the findings, tightened security around their most capable models, and are not publishing methods or exact discovery timelines.
- Both are adding safeguards so their commercial and internal models do not help develop new attacks on widely used cryptography.

<figure>
  <img src="/assets/images/experimental/anthropic-openai-cryptography-statement-ecc-statement-facts.svg" alt="Four figures from the Anthropic and OpenAI joint statement, including zero algorithms named" width="1200" height="675" loading="lazy">
  <figcaption>The statement confirms who found the weakness but names no algorithm. Data: Anthropic and OpenAI joint statement, Hacker News.</figcaption>
</figure>

The statement also cites cryptographer Shafi Goldwasser's view, published that week, that slowing legitimate research will not stop adversaries from making similar discoveries. That is the labs' argument for testing models' cryptographic abilities before release.

### Why it matters that two labs found it separately

Two independent discoveries change the threat model. If one lab's model could find the weakness, it was arguably luck. If two labs' models found it separately, other capable models probably can too. The statement says as much: American labs are not the only research labs.

We covered a related step in [Anthropic's logic bugs research](/experimental/anthropic-logic-bugs-ai-ebpf-macos-rust/), where Claude found over 100 eBPF verifier flaws.

## Background: the week that led here

### The timeline

On 21 November, as XDA Developers found in Chromium's public code review, Google replaced the single ECDSA P-256 key that signs Chrome's remote configuration with composite keys that pair ML-DSA-44 with P-256. On 30 November Anthropic published its lattice papers. On 2 December the NSA advised national security systems to move to post-quantum cryptography immediately, covered in our [NSA post-quantum warning explainer](/experimental/nsa-post-quantum-cryptography-warning/). On 3 December Chrome announced it would stop trusting P-256 CA keys on 15 March 2027, which we detailed in [Chrome P-256 distrust](/experimental/chrome-p-256-ca-distrust-march-2027/). On 5 December the labs confirmed their role.

<figure>
  <img src="/assets/images/experimental/anthropic-openai-cryptography-statement-ecc-timeline.svg" alt="Timeline from Chrome's 21 November key swap to the 5 December Anthropic and OpenAI statement" width="1200" height="675" loading="lazy">
  <figcaption>Google changed a P-256 signing key 11 days before the NSA warning; the labs named themselves three days after it. Data: XDA Developers, NSA, Chrome, Anthropic, OpenAI, Ethereum Foundation.</figcaption>
</figure>

On 6 December the Ethereum Foundation said the BN254 pairing curve should be treated as insecure even against classical attackers, as covered in our [BN254 article](/experimental/bn254-curve-insecure-ethereum-foundation-warning/). No source links that warning to the labs' findings, but pairing-based cryptography appears in the NSA's list of things to inventory.

### What the NSA said

The NSA's press release said frontier "SI" companies, its term for advanced AI, had engaged with the government to responsibly disclose recent discoveries affecting some cryptographic systems. A joint statement from the Office of the National Cyber Director, the NSA and CISA said the advances do not present an immediate and widespread threat. Neither named a company or an algorithm.

## Is elliptic curve cryptography broken?

Nobody with first-hand knowledge has said so. The most cited reading comes from cryptographer Filippo Valsorda, who wrote on 2 December that the NSA advisory implies 256-bit elliptic curves (P-256 and Curve25519, meaning X25519 and Ed25519) are likely broken or significantly weaker than believed. He stood by that reading on 4 December after Chrome's P-256 announcement.

### How Valsorda reads the advisory

Elliptic curve cryptography (ECC) is public-key cryptography built on the difficulty of the discrete logarithm problem on an elliptic curve. A 256-bit curve was assumed to give 128 bits of security, the same as AES-128.

Valsorda's argument rests on wording in the advisory:

- It asks organisations to inventory "elliptic curves other than P-384 or P-521", EdDSA and pairing-based cryptography. That excludes P-256 and Ed25519 by name.
- It does not call out RSA.
- It allows RSA 3072 or P-384 as root key sizes while infrastructure moves to post-quantum.
- It now allows the X25519MLKEM768 hybrid key exchange, which the NSA previously resisted.

He also argues the attack is classical, not quantum. His reasoning: a quantum algorithm could not be a significant threat today without a big advance in quantum hardware, and the advisory mentions none.

### What Mozilla said

Mozilla wrote that it understands there has been a substantial advance in classical cryptanalysis against at least one widely used public-key system, though the discovery was not shared with it, according to The Hacker News. That supports the "classical, not quantum" reading without naming the system.

## The rumour: 256-bit curves drop to 85 bits

Mathematician John D. Cook wrote on 5 December that rumours have narrowed from "encryption is broken" to something more specific: a new algorithm that cuts the security of an N-bit elliptic curve key from N/2 bits to N/3 bits, with nothing changed for RSA. He labels it speculation, and so should we.

### What N/3 would mean

Bits of security is a logarithmic scale: each extra bit doubles the attack cost. If the rumour is right, a 256-bit curve would fall from 128 to about 85 bits of security. Cook estimates breaking one key would then cost somewhere between $10 million and $1 billion in energy, around $100 million as a middle figure.

<figure>
  <img src="/assets/images/experimental/anthropic-openai-cryptography-statement-ecc-security-bits.svg" alt="Bar chart comparing assumed and rumoured security bits for 256-bit ECC and P-384" width="1200" height="675" loading="lazy">
  <figcaption>Under the rumoured N/3 attack, P-384 would give what P-256 was supposed to. Unconfirmed. Data: John D. Cook.</figcaption>
</figure>

The same arithmetic explains P-384. At N/3, a 384-bit curve gives 128 bits, exactly what 256-bit curves were thought to provide. That would fit an advisory that keeps P-384 and drops P-256.

Cook also quotes Bitcoin security researcher Justin Drake telling holders of under $10 million in assets that no action is currently required, which suggests a similar cost estimate. Bitcoin signatures use a 256-bit curve.

### Why the rumour fits the evidence and may still be wrong

The N/3 figure is consistent with Chrome, the NSA list and Mozilla's wording. None of them confirms it. The labs explicitly refuse to publish methods, so the rumour cannot be tested yet. Treat it as a planning scenario, not a fact.

## Did the NSA already know? The 2015 theory

A blog post titled "Did AI rediscover a cryptographic attack NSA had known since 2015?" reached 992 points and 675 comments on Hacker News on 4 December. Its author argues that the discovery may be a rediscovery, and that LLMs reproducing it made continued secrecy too risky.

### The evidence offered

- In 2015 the NSA's CNSA 1.0 list required P-384 for ECDSA and ECDH (192-bit security) while letting RSA and finite-field Diffie-Hellman stay at 3072 bits (128-bit security). Elliptic curves alone got a higher bar.
- P-256 had been in the earlier Suite B list and was dropped.
- In August 2015 the NSA told vendors not yet on Suite B elliptic curves not to spend heavily on moving to them and to wait for post-quantum algorithms instead.
- Neal Koblitz and Alfred Menezes examined these oddities in a 2015 paper, "A Riddle Wrapped in an Enigma", which weighed several theories about the NSA and ECC.

The blog says Menezes suspects the same today, citing a LinkedIn post we could not open. If true, the author notes, intelligence agencies could have mounted targeted attacks on 256-bit curve traffic for years. This is inference from policy wording, not evidence, and the NSA has not commented.

## Who is affected and how to check your exposure

If the weakness is in 256-bit elliptic curves, almost everyone is affected, because those curves are the default nearly everywhere. The blog above lists Chrome, Firefox, WireGuard, Signal and WhatsApp as long-time users of Curve25519.

### Where 256-bit curves usually hide

| Use | Typical algorithm | Exposure if 256-bit ECC weakens |
|---|---|---|
| TLS key exchange | X25519 or P-256 ECDHE | Recorded traffic could be decrypted later |
| Web PKI certificates | ECDSA P-256 | Forged certificates; Chrome distrusts P-256 CA keys from 15 March 2027 |
| SSH host and user keys | Ed25519, ECDSA P-256 | Forged authentication |
| VPNs | WireGuard (Curve25519) | Recorded tunnels exposed |
| Code and firmware signing | ECDSA P-256, Ed25519 | Forged updates |
| Blockchains and zk proofs | 256-bit ECDSA (Bitcoin), BN254 | Forged signatures or proofs |

Key exchange and signatures carry different risks. Recorded key exchanges can be attacked later, the harvest-now, decrypt-later problem the NSA mentions. Signatures matter at the moment of verification, so replacing a weak signing key protects you from then on.

## How to detect weak cryptography and track progress

There is no exploit to detect yet, and nothing in the sources suggests anyone outside the labs and the government holds the attack. Detection here means finding where you are exposed.

Useful data sources:

- TLS handshake logs and scanner output, recording the negotiated group (X25519MLKEM768 versus X25519 or P-256).
- Certificate transparency monitoring for your domains, to see which CA key signs each chain.
- SSH server configuration and authorised key files, listing key types in use.
- Code-signing and HSM key inventories.
- Vendor statements on post-quantum readiness, which the NSA tells national security system owners to collect.

Track the share of connections using hybrid key exchange over time. That one number shows whether the migration is real.

## What should defenders do now?

The guidance from the NSA, Valsorda, Chrome and Mozilla points the same way. In priority order:

1. **Turn on hybrid post-quantum key exchange.** X25519MLKEM768 protects new sessions now, and Chrome and Mozilla both recommend it for servers.
2. **Inventory 256-bit curve use.** Cover TLS, PKI, SSH, VPN and signing, plus pairing-based systems.
3. **Replace P-256 CA keys.** Any certificate chain with a P-256 CA key must change before Chrome's 15 March 2027 cut-off.
4. **Upgrade SSH.** Valsorda advises updating to OpenSSH 10.6 and rotating to ssh-mldsa44-ed25519 keys.
5. **Use stopgap signatures where post-quantum ones are not possible.** The NSA allows RSA 3072 or P-384 roots, and RSA 2048 for some legacy cases.
6. **Plan for faster attacks.** Valsorda is already planning contingencies in case attacks on ECC or RSA improve over the coming weeks.

<figure>
  <img src="/assets/images/experimental/anthropic-openai-cryptography-statement-ecc-action-plan.svg" alt="Six-step plan for defenders responding to the AI cryptography discovery" width="1200" height="675" loading="lazy">
  <figcaption>Most of these steps were on post-quantum roadmaps already; the statement moves them to this quarter. Based on NSA, Valsorda, Chrome and Mozilla guidance.</figcaption>
</figure>

The wider industry is moving too. The Hacker News reports that Cloudflare pulled its full post-quantum target forward from 2029 to 2027, and Let's Encrypt aims to offer quantum-resistant certificates from early February 2027.

## How does this compare with earlier AI cryptography findings?

This is not the first time an AI model has produced cryptanalysis, but it is the first time a finding touched deployed systems and triggered a government warning.

| Finding | Date | Target | Practical impact | Published? |
|---|---|---|---|---|
| Claude-derived attack on HAWK | July 2026 | Candidate signature scheme, test parameter | None in production; HAWK withdrawn a day later (per The Hacker News) | Yes |
| Anthropic lattice papers | 30 Nov 2026 | Structured lattice problems | Theoretical; far beyond feasible cost | Yes |
| Anthropic and OpenAI joint finding | Disclosed 5 Dec 2026 | Unnamed "widely used" cryptography | Not immediate, say the labs and agencies | No |
| BN254 warning | 6 Dec 2026 | Pairing curve used by zk apps | Users told to migrate | No attack described |

The pattern is clear. AI cryptanalysis has moved from toy targets to theoretical results to something serious enough to keep secret. Our [explainer on the lattice papers](/experimental/anthropic-lattice-cryptography-attack-ml-kem/) covers the earlier step.

## What it is not: the honest limits

This is not a public break. No paper, code or cost estimate has been released, and the agencies say there is no immediate and widespread threat.

It does not affect ML-KEM or ML-DSA, according to the labs. Valsorda notes the NSA's push toward them suggests no new concern there.

It is not proof that P-256 or Curve25519 fell. That reading comes from policy wording, Chrome's actions and rumours. XDA itself says nothing directly links Google's 21 November key change to the disclosures.

And it does not mean every encrypted message is readable. Even under the rumoured N/3 attack, each key would cost millions of dollars to break.

## Open questions

- **Which algorithm?** The labs and agencies have not said. Every specific claim so far is inference.
- **Which models?** The statement says "unreleased models" and gives no names or dates.
- **How cheap is the attack?** Cook's $10 million to $1 billion range rests on an unconfirmed rumour.
- **Will others find it?** The labs say they are not the only research labs. If a model outside their control rediscovers the method, secrecy ends.
- **Did the NSA know before?** The 2015 theory is unproven, and the agency has not commented.
- **Is BN254 related?** No source has connected the Ethereum Foundation warning to the labs' findings.

## The bottom line

Anthropic and OpenAI have confirmed that their unreleased models found real weaknesses in internet cryptography, serious enough for the NSA to demand a faster post-quantum move and for both labs to rush their own migration to the first half of 2027. The algorithm is still secret, but every public signal points at 256-bit elliptic curves. Enable hybrid key exchange, retire P-256 CA keys and plan for ML-DSA now; waiting for the paper means waiting for the attackers.

## Sources

- [Anthropic: Joint statement from Anthropic and OpenAI on recent advances in cryptography (5 December 2026)](https://www.anthropic.com/news/joint-statement-cryptography)
- [OpenAI: Joint statement from OpenAI and Anthropic on recent advances in cryptography (5 December 2026)](https://openai.com/index/joint-statement-recent-advances-cryptography/)
- [The Hacker News: OpenAI and Anthropic Confirm Internet Cryptography Weaknesses Found During AI Model Testing](https://thehackernews.com/2026/12/openai-and-anthropic-confirm.html)
- [NSA: NSA advises immediate transition to post-quantum cryptography](https://www.nsa.gov/Press-Room/Press-Releases-Statements/Press-Release-View/Article/4662430/nsa-advises-immediate-transition-to-post-quantum-cryptography-to-protect-nation/)
- [Filippo Valsorda: What to Make of the NSA Advisory](https://words.filippo.io/nsa-advisory/)
- [John D. Cook: Cryptography rumors are getting more specific](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)
- [Did AI rediscover a cryptographic attack NSA had known since 2015?](https://an.dywa.ng/ecc.html)
- [Koblitz and Menezes: A Riddle Wrapped in an Enigma (IACR ePrint 2015/1018)](https://eprint.iacr.org/2015/1018)
- [XDA Developers: Google rushed to replace its P-256 signing key in Chrome 11 days before the NSA's AI cryptography warning](https://www.xda-developers.com/google-rushed-replace-cryptographic-signing-key-chrome-before-nsa/)
- [Hacker News discussion of the joint statement](https://news.ycombinator.com/item?id=50775641)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
