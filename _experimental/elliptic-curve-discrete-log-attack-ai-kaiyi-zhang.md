---
title: "Elliptic Curve Discrete Log Attack by AI: Is Bitcoin Safe?"
short_title: "AI ECDLP Attack"
description: "Kaiyi Zhang's AI-written elliptic curve discrete log attack runs in L[1/2] time but needs about 2^151 operations on a 256-bit curve. Bitcoin is safe today."
date: 2026-12-18
order: 493
image: /assets/images/experimental/elliptic-curve-discrete-log-attack-ai-kaiyi-zhang.png
image_alt: "Elliptic curve discrete log attack by AI and what it means for Bitcoin keys"
tags: [elliptic curve discrete log attack, ECDLP, Kaiyi Zhang, offensive AI, OpenAI Codex, Bitcoin security, post-quantum cryptography]
tldr:
  - "On 15 December 2026 Tsinghua postdoc Kaiyi Zhang released a 37-page preprint, hexagon 2612.02490v1, claiming the first public classical algorithm that solves the elliptic curve discrete logarithm problem (ECDLP) in subexponential L[1/2] time."
  - "The paper says it is primarily AI-generated with OpenAI Codex, and that no part of it has yet been both checked and understood by a human. Zhang says his account was banned on the morning of 15 December."
  - "It does not break Bitcoin, Ethereum or TLS today. Zhang's own rough estimate is about 2^151 operations on a 256-bit curve, worse than the roughly 2^128 of Pollard's rho."
  - "Within a day Eike Kiltz posted an AI-generated follow-up improving the constant from the square root of 12 to 2. Defenders should treat this as a signal to speed up crypto agility and post-quantum migration, not to rotate keys in a panic."
faq:
  - q: "Did AI break elliptic curve cryptography?"
    a: "No. Kaiyi Zhang's AI-generated preprint claims an asymptotic advance on the elliptic curve discrete logarithm problem, but by his own rough estimate it needs about 2^151 operations on a 256-bit curve. The best known generic attack, Pollard's rho, needs about 2^128."
  - q: "Is Bitcoin safe after the Kaiyi Zhang ECDLP paper?"
    a: "Yes, for now. Bitcoin uses the 256-bit curve secp256k1, and both Zhang and Scott Aaronson say the new algorithm is slower than existing attacks at that size. Tim Ruffing estimated, as reported by The Block, that it would only beat Pollard's rho on curves above about 20,000 bits."
  - q: "What is the elliptic curve discrete logarithm problem (ECDLP)?"
    a: "Given two points P and Q on an elliptic curve where Q equals P added to itself x times, the ECDLP asks you to find x. In ECDSA and similar schemes, x is the private key and Q is the public key, so solving the ECDLP quickly would expose private keys."
  - q: "What does L[1/2] time mean?"
    a: "L[1/2] is a subexponential running time, written exp((c+o(1)) times the square root of ln q times ln ln q). It grows slower than any exponential in the key size but faster than any polynomial, and the constant c decides when it overtakes older attacks."
  - q: "Which AI model did Kaiyi Zhang use?"
    a: "The preprint lists OpenAI Codex as its tool. In his essay Zhang says he ran GPT 6.3 Astra inside Codex with 32 subagents and a 500,000-token context window on a 200 dollar Pro plan."
  - q: "Why was Kaiyi Zhang's OpenAI account banned?"
    a: "Zhang says his account was banned on the morning of 15 December 2026 and that he moved to another account. Neither he nor OpenAI has publicly given a reason, according to The Hacker News."
  - q: "What is the Kiltz L[1/2, 2] follow-up?"
    a: "On 16 December 2026 Eike Kiltz contributed hexagon 2612.03048v1, also marked primarily AI-generated, which claims an L[1/2, 2] bound, improving Zhang's constant of the square root of 12. Its abstract says large hidden constants make it impractical for NIST P-256 and secp256k1."
  - q: "Should I rotate my ECDSA or ECDH keys now?"
    a: "No emergency rotation is needed because of this paper. The practical steps are to inventory where elliptic curve keys are used, prefer hybrid post-quantum key exchange where available, and make sure algorithms and key sizes can be changed quickly."
---

A postdoc at Tsinghua University spent four days with an AI coding agent and came out with a classical attack on the mathematics behind Bitcoin, Ethereum and most of the web's key exchange. The paper says no human has yet both checked and understood any part of it.

In short: the elliptic curve discrete log attack released by Kaiyi Zhang on 15 December 2026 is a real asymptotic advance, running in subexponential L[1/2] time, but by his own estimate it needs about 2^151 operations to break a 256-bit key, more than today's best attack, so Bitcoin keys are safe today. The preprint first appeared on 15 December as hexagon 2612.02490v1 and as release `ec-dlog-sqrt12-v1` in the GitHub repository `kzoacn/math` (author handle kzoacn), and reached 296 points on Hacker News the next day.

* TOC
{:toc}

## What did Kaiyi Zhang publish?

Kaiyi Zhang, a postdoc in theoretical computer science at Tsinghua University according to Scott Aaronson, published a 37-page preprint titled "Elliptic Curve Discrete Logarithms in L[1/2] Time". Version 1 is dated 15 December 2026 on the Hexagon preprint server under the identifier 2612.02490v1 and the CC BY 4.0 licence. The GitHub copy sits in a folder named for 16 December, and The Block reports the paper as dated 16 December.

The abstract claims a deterministic classical algorithm that solves the discrete logarithm problem on any elliptic curve over a finite field in worst-case time L_q[1/2, sqrt(12)]. The paper calls it the first publicly described classical approach to an L[1/2] bound for the general problem.

The GitHub API shows the `kzoacn/math` repository was created on 13 December. Release `ec-dlog-lean-v1`, a machine-checked proof of a related result, went out at 18:06 UTC on 15 December, and `ec-dlog-sqrt12-v1`, the main paper, at 20:18 UTC. On 18 December the repository had 170 stars and 42 forks.

<figure>
  <img src="/assets/images/experimental/elliptic-curve-discrete-log-attack-ai-kaiyi-zhang-key-numbers.svg" alt="Four headline numbers from Kaiyi Zhang's AI-generated elliptic curve discrete logarithm preprint" width="1200" height="675" loading="lazy">
  <figcaption>The paper is long, unreviewed and, by its own label, not yet understood by any human. Data: Hexagon, Zhang essay, GitHub issue 3.</figcaption>
</figure>

### Zhang's other results the same week

The elliptic curve paper is one of three discrete logarithm results Zhang describes in an essay titled "Some Progress on the Discrete Logarithm Problem". The others are a deterministic polynomial-time algorithm for discrete logarithms in binary fields (hexagon 2612.02475v1), which he says has very little real-world impact, and an L[1/2, 26] algorithm for prime fields that he says is slower than existing index calculus methods.

## What is the elliptic curve discrete logarithm problem?

The elliptic curve discrete logarithm problem (ECDLP) is the hard problem that protects elliptic curve keys. Given a base point P and a second point Q that equals P added to itself x times, you must find the whole number x.

In ECDSA, ECDH and similar schemes, x is the private key and Q is the public key. Bitcoin and Ethereum sign transactions on the 256-bit curve secp256k1, and The Hacker News cites Bitsight figures putting the NIST curve P-256 behind 43.05% of certificates.

The best known generic classical attack is Pollard's rho, which needs about the square root of the group size. Aaronson puts that at roughly 2^128 operations for a 256-bit curve. Until now no classical method with a proven subexponential running time was public for general elliptic curves, which is why curves can use far shorter keys than RSA.

### What does L[1/2] mean?

L-notation describes running times between polynomial and exponential. L_q[1/2, c] means exp((c+o(1)) sqrt(ln q ln ln q)). The 1/2 sets how fast the cost grows with key size; the constant c, here the square root of 12 (about 3.46), sets where the new method overtakes older ones.

## How does the elliptic curve discrete log attack work?

At a conceptual level, the paper turns the search for x into a sum whose value reveals the answer. The abstract describes four moves.

1. It uses elliptic nets, sequences defined by the curve, to build a weight that is nonzero exactly when xP equals Q.
2. It writes x as a vector of digits and searches by summing that weight over spheres of digit vectors.
3. It links those sums to theta functions and Gaussian lattice sums, which can be evaluated with less work than checking every candidate.
4. It recovers x from where the sums vanish or not.

<figure>
  <img src="/assets/images/experimental/elliptic-curve-discrete-log-attack-ai-kaiyi-zhang-how-it-works.svg" alt="Four conceptual stages of the L[1/2] elliptic curve discrete log attack from elliptic nets to key recovery" width="1200" height="675" loading="lazy">
  <figcaption>The attack trades a brute-force search for structured sums that can be evaluated faster. Data: hexagon 2612.02490v1 abstract.</figcaption>
</figure>

### Two theorems, two levels of proof

The paper makes two claims, and they are not equally checked. Theorem 1.1 cites a Lean 4 proof, a proof checked by computer, that a different deterministic algorithm solves the ECDLP in L_q[1/2, c] time for some unspecified absolute constant c. Theorem 1.2 gives a written mathematical proof of the sharper square-root-of-12 bound for the main algorithm.

The author's comment on Hexagon says the explicit bound has no end-to-end formal verification. Two supplementary Lean checks cover tape locality and a clock calculation under stated assumptions, and the paper notes its checks do not amount to a working implementation.

## Which AI model wrote it, and why was Zhang banned?

The preprint labels itself "Primarily AI-generated text" and lists OpenAI Codex and Lean 4 v4.30.0-rc2 as its tools. Its provenance statement says Zhang set the research objective and Codex contributed substantially to the design, derivations, Lean proofs, tests and writing.

In his essay Zhang names the model as GPT 6.3 Astra, which he says was released on 11 December. He describes running it in a persistent mode with 32 subagents, a 500,000-token context window and a 200 dollar Pro plan. He says the first breakthrough, the prime-field result, took about ten hours, and that all the results came between 11 and 15 December.

Zhang says his account was banned on the morning of 15 December, that he switched to another account, and that he later got the go-ahead to publish. The Hacker News reports that no reason for the suspension has been made public.

### Why the ban matters

The timing fits a wider pattern. On 8 December, as The Hacker News reported, Anthropic changed its usage policy to prohibit using Claude to develop new methods to break widely used cryptography. We covered the joint OpenAI and Anthropic statement in [our analysis of whether ECC is broken](/experimental/anthropic-openai-cryptography-statement-ecc/). Zhang's paper shows that a determined user can still reach this kind of result, and publish it, within a week.

## Is Bitcoin safe? What the numbers say

Bitcoin, Ethereum and TLS are not at practical risk from this paper. Zhang's own very rough estimate, quoted by Aaronson, is about 2^151 operations for a 256-bit curve, against about 2^128 for Pollard's rho. The new attack is asymptotically faster but slower at every key size anyone uses today.

<figure>
  <img src="/assets/images/experimental/elliptic-curve-discrete-log-attack-ai-kaiyi-zhang-operation-estimates.svg" alt="Bar chart comparing Pollard rho at 2^128 with the new elliptic curve discrete log attack at 2^151" width="1200" height="675" loading="lazy">
  <figcaption>At 256 bits the new method needs about 2^23 times more work than the existing attack. Data: Kaiyi Zhang essay, Scott Aaronson.</figcaption>
</figure>

Others put the crossover much further out. The Block reports that Tim Ruffing estimated the method would only beat Pollard's rho on curves above about 20,000 bits, and probably well over 100,000. He said his preliminary assessment relied on an AI model. The Block also reports Wei Dai of 1kx writing that it is not yet a practical break.

The reactions split on significance, not on safety. Matt Corallo called it a "very substantial theoretical chink in the armor", per The Block, while Helius CEO Mert Mumtaz called it galactic and completely impractical. Aaronson called the result dramatic but said he had not checked the proofs himself.

## Who checked it so far?

No peer review has happened. The checking so far is public and partly automated.

On 16 December a GitHub user, enkynakamura, opened issue 3 in `kzoacn/math` after building an independent verifier for Sections 3 to 5. They found 18 bugs, all in their own code, and none in the paper. One discrepancy was traced the same day to a single line in the verifier's script; after the fix, mismatches fell from 144 of 504 cases to zero. Sections 6 to 10 were not checked, and the contributor who found the fix noted that such checks do not establish the complexity bounds.

## How does it compare with earlier results?

Zhang's paper is the newest step in a fast sequence. A Bochum group (Akshima, Bacho, Huang, Kiltz, Nishaburi, Nooripoor, Tittelbach and Wiedijk) posted version 0.1 of "A subexponential time algorithm for elliptic curve discrete logarithm" on 28 October 2026, later ePrint 2026/3187. The Block reports Wei Dai describing that result as conditional.

Then, on 16 December, Eike Kiltz contributed hexagon 2612.03048v1, also labelled primarily AI-generated with OpenAI Codex version 6.3. It claims L_q[1/2, 2], beating Zhang's constant, with a deterministic version when the group order's factorisation is known and a Las Vegas version otherwise. Its abstract says large hidden constants make it impractical for NIST P-256 and secp256k1. It drew 120 points on Hacker News.

<figure>
  <img src="/assets/images/experimental/elliptic-curve-discrete-log-attack-ai-kaiyi-zhang-timeline.svg" alt="Timeline of subexponential elliptic curve discrete logarithm results from October to December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Seven weeks from a conditional result to two unconditional AI-written claims a day apart. Data: Hexagon, GitHub, Hacker News, Shtetl-Optimized.</figcaption>
</figure>

| Result | Date | Type | Claimed cost | Practical on 256-bit curves? |
|---|---|---|---|---|
| Pollard's rho | Long-standing | Classical, generic | about 2^128 | Infeasible |
| Bochum group, ePrint 2026/3187 | 28 Oct 2026 | Classical, conditional (per Wei Dai) | Subexponential | No |
| Zhang, hexagon 2612.02490 | 15 Dec 2026 | Classical, AI-generated | L[1/2, sqrt(12)], about 2^151 | No, slower than rho |
| Kiltz, hexagon 2612.03048 | 16 Dec 2026 | Classical, AI-generated | L[1/2, 2] | No, per its abstract |
| [Anthropic lattice papers](/experimental/anthropic-lattice-cryptography-attack-ml-kem/) | 30 Nov 2026 | Quantum, against lattices | Quasi-polynomial, galactic | Not relevant to ECC |

The pattern matters more than any single row. Constants in this kind of bound tend to fall once a method exists, and the gap between the square root of 12 and 2 closed in about a day.

## Who is affected, and how do you check exposure?

Anyone using elliptic curve keys is in scope in principle, and nobody is at practical risk today. Exposure is about where long-lived elliptic curve keys protect high-value or long-term secrets.

Places to look:

- TLS certificates and key exchange using P-256 or X25519
- SSH host and user keys of type ecdsa or ed25519
- Code-signing, firmware-signing and document-signing keys
- JSON Web Tokens signed with ES256 or EdDSA
- Cryptocurrency wallets, especially addresses whose public keys are already on-chain

On that last point, Cointelegraph reports that Ethereum Foundation researcher Justin Drake advised institutions holding more than 1 billion dollars at exposed public keys to consider moving funds. That warning concerned an unpublished attack his team found, not Zhang's paper.

## How do you detect elliptic curve key exposure?

This is a research result, not an intrusion, so there are no indicators of compromise or MITRE ATT&CK techniques; none of the sources publishes any. Detection here means knowing your cryptography.

- **TLS scans**: enumerate certificate key types and negotiated groups on external and internal endpoints.
- **SSH inventory**: list host keys and authorised keys by algorithm across servers.
- **Code and config search**: grep for curve names (secp256k1, prime256v1, P-256) and JWT algorithms in repositories.
- **A cryptographic bill of materials (CBOM)**: a machine-readable list of which algorithms each system uses, so a future break becomes a query, not a project.
- **Wallet review**: identify which addresses have revealed their public key by spending.

## What should defenders do?

1. **Do not rotate in a panic.** The paper does not give anyone a practical attack on 256-bit curves.
2. **Build the inventory above** so you can answer "where do we use P-256 and secp256k1" in minutes.
3. **Keep migrating to post-quantum key exchange.** Prefer hybrid modes that pair a classical curve with ML-KEM, as covered in our [NSA post-quantum warning analysis](/experimental/nsa-post-quantum-cryptography-warning/).
4. **Make algorithm changes cheap.** Crypto agility, the ability to swap algorithms and key sizes by configuration, is the real defence against a fast-moving field.
5. **Consider larger curves for long-lived keys.** Zhang himself recommends RSA-3072 or P-384 in the short term and post-quantum schemes in the long term; treat that as his advice, not a standard.
6. **Track the review.** Watch the GitHub issues, Hexagon versions and expert commentary for a corrected or lower constant.

If you hold funds in privacy protocols built on BN254, that is a separate and more urgent issue; see our [BN254 warning explainer](/experimental/bn254-curve-insecure-ethereum-foundation-warning/).

## What it is not: the honest limits

It is not a working attack. There is no implementation, no hardware measurement and no recovered key.

It is not verified. The sharp bound rests on a written proof that, by the author's own label, no human has yet both checked and understood, and only a weaker statement is machine-checked.

It is not proof that AI labs hold a secret break. Zhang speculates in his essay that frontier labs have long since found more efficient attacks, but he gives no evidence. It is also not about quantum computing: this is a classical algorithm.

## Open questions

- **Is the square-root-of-12 proof correct?** Only Sections 3 to 5 have been independently exercised, and only on small fields.
- **How far can the constant fall?** Kiltz improved it to 2 in a day. Nobody has published a reason it must stop there.
- **What is the real crossover point?** Zhang says it loses at 256 bits; Ruffing, via The Block, puts the crossover in the tens of thousands of bits. Neither is a careful cost model.
- **Why was the account banned?** No public explanation exists.
- **What else is unpublished?** Drake referred to a seven-person Ethereum Foundation team finding a "much more devastating attack" that has not been released, according to Cointelegraph. Cointelegraph inferred that a separate remark by Drake about a Chinese cryptographer referred to Zhang.
- **Prior claims.** The preprint's reference list cites an earlier subexponential claim by Liu, Zhang and Ren (ePrint 2026/3020), which we could not open to compare.

## The bottom line

Kaiyi Zhang's AI-written elliptic curve discrete log attack is a genuine theoretical shift: classical subexponential ECDLP is now a public, partly machine-checked claim, improved again within a day. It does not threaten Bitcoin, Ethereum or TLS keys today, because at 256 bits it costs more than the attack we already had. The lesson for defenders is speed: know where your curves are, and make them easy to replace.

## Sources

- [Hexagon: Elliptic Curve Discrete Logarithms in L[1/2] Time (2612.02490v1)](https://hexagonmath.org/2612.02490v1)
- [Hexagon: Eike Kiltz, Elliptic Curve Discrete Logarithms in L[1/2, 2] Time (2612.03048v1)](https://hexagonmath.org/2612.03048v1)
- [GitHub: kzoacn/math releases](https://github.com/kzoacn/math/releases)
- [GitHub: kzoacn/math issue 3, independent verifier](https://github.com/kzoacn/math/issues/3)
- [Kaiyi Zhang: Some Progress on the Discrete Logarithm Problem](https://www.kaiyizhang.com/articles/discrete-logarithms.html)
- [Scott Aaronson: Kaiyi Zhang's (and GPT's) advance on elliptic curve discrete log](https://scottaaronson.blog/?p=10496)
- [The Block: AI-generated research claims new theoretical advance in breaking cryptography used by Bitcoin](https://www.theblock.co/news/ecosystems/2026-12-16-ai-generated-research-claims-new-theoretical-advance-in-breaking-cryptography-used-by-bitcoin-but-method-remains-impractical-455792)
- [The Hacker News: AI-generated attack on Bitcoin and Ethereum cryptography goes public but stays impractical](https://thehackernews.com/2026/12/ai-generated-attack-on-bitcoin-and.html)
- [The Hacker News: Anthropic bans use of Claude AI to develop new attacks on widely used cryptography](https://thehackernews.com/2026/12/anthropic-bans-use-of-claude-ai-to.html)
- [Cointelegraph: Justin Drake urges Tornado Cash users to exit over the coming days](https://cointelegraph.com/news/justin-drake-urges-tornado-cash-users-to-exit-over-the-coming-days)
- [Implicator: Did GPT 6.3 Astra just weaken elliptic curve encryption?](https://www.implicator.ai/tsinghua-mathematician-kaiyi-zhang-says-he-used-gpt-6-3/)
- [Bochum group: subexponential-ecdl repository](https://github.com/bochum-crypto/subexponential-ecdl)
- [Hacker News discussion (296 points)](https://news.ycombinator.com/item?id=50914594)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
