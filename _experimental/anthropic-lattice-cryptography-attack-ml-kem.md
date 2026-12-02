---
title: "Anthropic Lattice Cryptography Papers: Is ML-KEM Broken?"
short_title: "Anthropic Lattice Papers"
description: "Anthropic's lattice cryptography papers give a quantum attack on Module-LWE found by a Claude model. It is real but galactic: ML-KEM and ML-DSA are not broken."
date: 2026-12-02
order: 223
image: /assets/images/experimental/anthropic-lattice-cryptography-attack-ml-kem.png
image_alt: "Anthropic lattice cryptography papers and what they mean for ML-KEM and ML-DSA"
tags: [Anthropic lattice cryptography, post-quantum cryptography, ML-KEM, ML-DSA, Module-LWE, offensive AI, crypto agility]
tldr:
  - "On 30 November 2026 Anthropic published four papers on lattice cryptography, with Lean 4 proofs, in its anthropics/formal-math GitHub repository. Anthropic says an internal research Claude model discovered the results."
  - "The headline result is a quantum algorithm that runs in quasi-polynomial time against some Ring-LWE and Module-LWE problems, the maths family behind ML-KEM (FIPS 203) and ML-DSA (FIPS 204)."
  - "It does not break ML-KEM or ML-DSA. The independent Cryptography Incident Review Group (21 cryptographers) calls the cost galactic: even 2^1000 quantum operations would be far below what the smallest parameter sets need."
  - "The advice is to keep migrating to post-quantum cryptography, prefer hybrid key exchange such as X25519MLKEM768, pick the highest security level you can, and build systems that can swap algorithms quickly."
faq:
  - q: "Did Anthropic break post-quantum encryption?"
    a: "No. Anthropic published a theoretical quantum attack on some structured lattice problems, but both Anthropic and the independent Cryptography Incident Review Group say it has no practical effect on ML-KEM or ML-DSA as deployed. The attack would need far more quantum computation than the best previously known attacks."
  - q: "Is ML-KEM broken by Anthropic's lattice papers?"
    a: "No. ML-KEM keeps each lattice component at degree 256 and raises security by adding components, while the new algorithm only gains as the component degree grows. The review group says even 2^1000 quantum operations would fall far short for ML-KEM-512."
  - q: "What did Anthropic publish on 30 November 2026?"
    a: "Four papers and a Lean 4 formalisation in the anthropics/formal-math repository on GitHub. The main paper is titled 'Galactic quasi-polynomial quantum algorithms for integral and module lattices'; the other three prove new links between lattice problems."
  - q: "Did Claude discover the lattice attack?"
    a: "Anthropic's repository says the results were discovered by an internal research Claude model and that the Lean formalisation was written by AI models. The model is unreleased and Anthropic has not named it."
  - q: "What is the Cryptography Incident Review Group (CIRG)?"
    a: "CIRG is a group of 21 cryptographers, including Dan Boneh, Matthew Green, Chris Peikert and Vadim Lyubashevsky, acting in a personal capacity. It received Anthropic's results on 16 November and published an initial assessment on 30 November 2026."
  - q: "Should we stop migrating to ML-KEM?"
    a: "No. CIRG says delaying the post-quantum transition would prolong reliance on RSA and elliptic-curve systems that a quantum computer could break with far fewer resources than this new attack needs."
  - q: "Are RSA and elliptic-curve cryptography affected by Anthropic's papers?"
    a: "No. The papers are about lattice problems only. Rumours before publication claimed RSA had been broken, but Tenable reports that cryptographer Nadim Kobeissi confirmed the significant result did not concern RSA."
  - q: "What is a galactic algorithm?"
    a: "A galactic algorithm is one that is asymptotically faster than older methods but only on inputs so large it will never be used in practice. Tenable reports that one step of the new algorithm on a rank-1,024 lattice prepares about 2^840 copies of a quantum state."
---

An unreleased Claude model has found a new quantum attack on the mathematics behind the world's new post-quantum encryption standards. The attack is real, it has been checked by machine, and it is so expensive that its own authors call it galactic.

In short: Anthropic's lattice cryptography papers, published on 30 November 2026, describe a quantum algorithm that runs in quasi-polynomial time against some Ring-LWE and Module-LWE problems, but ML-KEM and ML-DSA are not broken and organisations should keep migrating to them. The story first became public that day through Anthropic's anthropics/formal-math GitHub repository and the same-day assessment by the independent Cryptography Incident Review Group (CIRG), after about a week of rumours.

* TOC
{:toc}

## What did Anthropic publish?

Anthropic published four mathematics papers on lattice cryptography and a Lean 4 formalisation of their main statements. All of it sits in the `lattices` folder of the `anthropics/formal-math` repository on GitHub, added in a single commit on 30 November 2026 and released under the Apache-2.0 licence. The repository had about 1,600 stars and 220 forks when we checked it through the GitHub API on 2 December.

The four papers are:

| # | Title (as given in the repository) | Lean-checked main statements |
|---|---|---|
| 1 | Galactic quasi-polynomial quantum algorithms for integral and module lattices | 81 |
| 2 | Approximate search SVP reduces to SIS and SIVP and, quantumly, to LWE and GapSVP | 24 |
| 3 | A converse of the dual attack, and a quantum equivalence of SIVP and LWE at small noise rates | 19 |
| 4 | Public-key encryption from GapSVP within O(n), classically | 8 |

That is 132 main statements and 190 further intermediate statements, all checked by the Lean proof assistant. Lean is a programming language in which mathematical proofs can be written so that a computer verifies every step.

The repository README states that the results were discovered by an internal research Claude model and that the formalisation was written by AI models. It labels the project a research artefact that is not maintained.

<figure>
  <img src="/assets/images/experimental/anthropic-lattice-cryptography-attack-ml-kem-key-numbers.svg" alt="Four headline numbers: four papers, 132 Lean-checked statements, 21 reviewers and zero practical breaks." width="1200" height="675" loading="lazy">
  <figcaption>Four papers, 132 machine-checked statements, 21 outside reviewers and no practical break of the standards. Data: Anthropic formal-math repository, CIRG, Tenable.</figcaption>
</figure>

## What is lattice cryptography, and why does it matter now?

Lattice cryptography builds encryption and signatures on problems about points in a high-dimensional grid, called a lattice. The best-known problem is Learning With Errors (LWE): recover a secret from a set of linear equations that each carry a small random error.

Ring-LWE and Module-LWE are "structured" versions of LWE. They arrange the numbers in polynomial rings, which makes keys and ciphertexts much smaller. Module-LWE is the problem underneath the two flagship NIST post-quantum standards:

- **ML-KEM** (FIPS 203), a key-encapsulation mechanism used to agree on encryption keys.
- **ML-DSA** (FIPS 204), a digital signature scheme.

Security Affairs notes that both standards were finalised on 13 August 2024. Tenable writes that ML-KEM is now the default post-quantum key exchange in browsers, CDNs and OpenSSH, usually in the hybrid form X25519MLKEM768. A hybrid key exchange combines a classical algorithm (here X25519) with a post-quantum one, so an attacker must break both.

That is why a new attack on Module-LWE, even a theoretical one, made headlines. These are the algorithms meant to protect today's traffic against tomorrow's quantum computers.

## How does the Anthropic lattice attack work?

The main result is a quantum algorithm that solves certain module-lattice problems in quasi-polynomial time. Quasi-polynomial means the running time grows like n to the power of a logarithm of n: faster than any exponential, slower than any polynomial.

### What it targets

CIRG summarises Anthropic's main claim as a quantum algorithm against certain module-lattice problems, including some versions of Ring-LWE and Module-LWE. The repository's own Lean statement says a single quantum program solves search Module-LWE in quasi-polynomial time for every fixed rank, for large ring degrees and for almost all public matrices.

Two numbers describe a module lattice: the degree n of each polynomial ring and the rank k, the number of ring components. CIRG's footnote gives the running time as n to the power poly(k) times log n, for module lattices over power-of-two cyclotomic rings. For a fixed rank, that becomes n to the O(log n).

### Where it gains, and where it does not

The speedup grows as the degree n of each structured component grows. Scott Aaronson, after reading the released paper, added that the cost is also exponential in a polynomial of the rank. CIRG's third footnote explains why this matters: ML-KEM and ML-DSA keep n fixed at 256 and reach higher security by increasing the rank instead.

So the attack's advantage sits in exactly the direction the NIST standards do not scale. Aaronson relays a point from cryptographer Noah Stephens-Davidowitz that ML-KEM-512 uses rank 2, which leaves the attack impractical "merely" because its constants are enormous.

### What it does not do

CIRG reports that Anthropic found no improvement in classical attacks on any mainstream lattice cryptosystem and no improvement in quantum attacks on unstructured lattices. The other three papers prove new connections between lattice problems. Tenable writes that Anthropic says these raise confidence in unstructured lattice schemes such as FrodoKEM.

## Is ML-KEM broken? Why "galactic" matters

No. Anthropic's own statement, quoted by Security Affairs, is that the results "do not have practical, real-world consequences for today's security systems."

A galactic algorithm is one that beats older methods only on inputs so large that nobody will ever run it. The numbers here show why the word fits:

- Tenable reports that one step of the algorithm on a rank-1,024 lattice prepares about 2^840 copies of a quantum state. The observable universe holds roughly 2^266 atoms.
- CIRG says that even 2^1000 quantum operations would be far below the attack's cost for ML-KEM-512 and ML-DSA-44, the smallest parameter sets, under assumptions favourable to the attacker. (Our copy of the CIRG page rendered this number without its superscript; Tenable quotes it as 2^1,000.)
- CIRG adds that the attack needs large-scale quantum computation, which costs far more than classical computation of the same size.

<figure>
  <img src="/assets/images/experimental/anthropic-lattice-cryptography-attack-ml-kem-scale.svg" alt="Bar chart comparing 2^266 atoms in the universe with 2^840 states and 2^1000 operations." width="1200" height="675" loading="lazy">
  <figcaption>The attack's cost dwarfs the number of atoms in the universe; even 2^1000 operations fall short for ML-KEM-512. Data: Tenable, CIRG.</figcaption>
</figure>

Against the standards as deployed, CIRG says the attack requires "vastly more computation than the best previously known attacks." Anthropic, according to Tenable, still regards ML-KEM and ML-DSA as two of the strongest public-key algorithms available and sees no need to change their parameters.

## What role did Claude play?

Anthropic credits an internal, unreleased research Claude model with discovering the results, and says AI models wrote the Lean formalisation. The README adds that AI readers compared the Lean statements against the paper text, and a separate document lists where the formal statements depart from the papers.

The review side also used AI. CIRG's second footnote says the group used AI models to help optimise the attack and estimate its cost.

Anthropic has not named the model or the human researchers involved, and none of the pages we read describe how much human guidance the model received. This is not the first time an Anthropic model has surfaced a serious security finding: an unreleased Claude model also independently found the [PXEcute UEFI Secure Boot bypass](/experimental/pxecute-cve-2026-97631-uefi-pxe-secure-boot-bypass/) in September. The difference is scale. PXEcute was one bug in one driver; this is new mathematics about a whole family of cryptosystems.

## Who reviewed it, and when did it become public?

The Cryptography Incident Review Group received Anthropic's draft results on 16 November 2026. Its website lists 21 members acting in a personal capacity, including Dan Boneh (Stanford), Matthew Green (Johns Hopkins), Nadia Heninger (UC San Diego), Chris Peikert (University of Michigan), Vadim Lyubashevsky (IBM Research) and Daniele Micciancio (UC San Diego). Security Affairs reports that Anthropic also shared drafts with the US government.

### The rumour week

Before publication, rumours spread that AI labs had made cryptographic breakthroughs. Security Boulevard reported on 29 November that Scott Aaronson had heard claims about faster factoring, then withdrew that comment, and later said he knew of an upcoming theoretical result with no immediate threat to deployed systems. Tenable says some rumours falsely claimed RSA was broken, and that cryptographer Nadim Kobeissi confirmed the real result did not concern RSA.

CIRG surfaced publicly on 29 November, and published its "Initial Assessment of Anthropic's Findings on Lattice Cryptography" on 30 November, the same day as the papers. On Hacker News, the CIRG statement drew more than 800 points and over 430 comments within a day.

<figure>
  <img src="/assets/images/experimental/anthropic-lattice-cryptography-attack-ml-kem-timeline.svg" alt="Timeline from 16 November private sharing to 30 November publication of the Anthropic lattice papers." width="1200" height="675" loading="lazy">
  <figcaption>Two weeks of private review, a few days of rumours, then papers and an independent assessment on the same day. Data: CIRG, Security Boulevard, Scott Aaronson, Tenable.</figcaption>
</figure>

## How does this compare with other cryptanalysis results?

The closest comparison is not another AI bug find but the history of quantum attacks on public-key crypto. Shor's algorithm breaks RSA and elliptic curves in polynomial time on a large quantum computer. Tenable stresses that this, not the new lattice result, remains the real quantum threat.

| Result | Target | Classical or quantum | Practical today? |
|---|---|---|---|
| Shor's algorithm | RSA, elliptic curves | Quantum, polynomial time | Needs a large quantum computer; the main reason to migrate |
| Anthropic lattice papers (30 Nov 2026) | Some Ring-LWE and Module-LWE problems | Quantum, quasi-polynomial time | No; galactic for ML-KEM and ML-DSA parameters |
| Attacks using OpenAI's ETH refutation (2026) | Structured lattices | Classical, slightly subexponential | CIRG mentions them as separate from Anthropic's result; it gives no practical break |
| Claude-derived HAWK-256 key recovery (July 2026) | HAWK signature scheme | Reported by Security Affairs only | Security Affairs says the HAWK team withdrew the scheme the next day |

The HAWK row rests on a single source, and we could not verify it independently. It is included because it shows a pattern: AI-assisted cryptanalysis has moved from finding implementation bugs to producing attacks on algorithm designs. Our [Vidoc OpenAI Codex security model](/experimental/vidoc-openai-codex-ai-security-model/) article covers the same trend on the software side.

## Who is affected, and how do you check your exposure?

Today, nobody's data is exposed by these papers. The practical question is whether your post-quantum plans assume structured lattices are the only answer.

You are relying on Module-LWE if you use:

- TLS with the X25519MLKEM768 hybrid group, now common in browsers and CDNs according to Tenable.
- OpenSSH's post-quantum key exchange.
- Any product that advertises ML-KEM or ML-DSA support, including code-signing and PKI pilots.

### Building a crypto inventory

There is no indicator of compromise and no MITRE ATT&CK technique here, because nobody is attacking anything. The equivalent of detection is a cryptographic inventory: knowing which algorithms each system negotiates.

Useful sources are TLS termination and load-balancer logs that record the negotiated key-exchange group, SSH server configuration and logs showing which key-exchange algorithms are offered and chosen, certificate inventories that list signature algorithms, and software bills of materials that name crypto libraries. The aim is to answer two questions per system: does it already use ML-KEM or ML-DSA, and could it switch algorithms by configuration rather than by rewrite?

## What should defenders do?

CIRG's recommendations are clear, and none of them is "stop". In priority order:

1. **Keep migrating to post-quantum cryptography.** CIRG says delaying would prolong reliance on systems that a quantum computer could break with far fewer resources than this attack needs.
2. **Use hybrid key exchange.** CIRG encourages hybrids that combine different mathematical foundations; Tenable recommends X25519MLKEM768 as the common choice.
3. **Choose the highest security level each application can support.** For ML-KEM that means preferring larger parameter sets where performance allows.
4. **Design for crypto agility.** CIRG asks for systems where an individual scheme can be replaced quickly. Avoid hard-coding algorithm choices in firmware, protocols or long-lived data formats.
5. **Watch for follow-up work.** CIRG expects the attack to be improved soon; the open question is whether improvements reach the NIST parameter sets.

CIRG also urges NIST and other bodies to standardise more public-key systems built on diverse designs, and asks frontier AI labs to share their findings, including failed attempts.

<figure>
  <img src="/assets/images/experimental/anthropic-lattice-cryptography-attack-ml-kem-defender-steps.svg" alt="Five-step flow: inventory crypto, keep migrating, go hybrid, maximise security level, build agility." width="1200" height="675" loading="lazy">
  <figcaption>The response to the Anthropic lattice papers is to keep moving, not to pause. Based on CIRG recommendations.</figcaption>
</figure>

## What is it not? The honest limits

It is not a break. No ML-KEM key, ML-DSA signature or TLS session can be attacked with this work, on any computer that exists or is planned.

It is also not nothing. Anthropic, as Tenable reports, says the results lowered its long-term confidence in structured lattices. Aaronson calls the main result a major development in cryptanalysis while assuming, as he states, that it is correct.

And the AI angle cuts both ways. The machine-checked proofs make the claims unusually easy to verify, but Lean only checks that the formal statements follow from their definitions. Anthropic's own departures document lists places where the formal statements differ from the papers, so human reading still matters.

## Open questions

- **How far can the attack improve?** CIRG calls improvement reasonable to expect. Aaronson notes that the impact may depend strongly on whether the rank dependence can be reduced.
- **How much did humans steer the model?** The sources say a Claude model discovered the results but do not describe the workflow, the prompts or the time spent.
- **What happened to HAWK?** The July HAWK-256 key recovery appears only in Security Affairs among the sources we read.
- **Paper titles differ.** Aaronson reported a longer pre-release title for the main paper than the one in the repository; the content appears to be the same.
- **Who else knows?** CIRG asks labs to publish what they tried. Whether other labs hold unpublished cryptanalysis is unknown.

For how AI is being used on the attack side today, see our breakdown of the [agentic offensive frameworks CISA named](/experimental/agentic-offensive-frameworks-cisa-alert/).

## The bottom line

An AI model has produced genuine, machine-checked new cryptanalysis against the maths behind ML-KEM and ML-DSA, and it changes nothing you need to do this quarter. The attack is galactic for the deployed standards, so the right response is to keep migrating, prefer hybrids, and make sure you can swap algorithms when the next result is less theoretical.

## Sources

- [Anthropic formal-math repository, lattices folder (GitHub)](https://github.com/anthropics/formal-math/tree/main/lattices)
- [Anthropic formal-math: where the Lean statements differ from the papers](https://github.com/anthropics/formal-math/blob/main/lattices/docs/departures.md)
- [Cryptography Incident Review Group: Initial Assessment of Anthropic's Findings on Lattice Cryptography](https://cirg.org/statements/1/)
- [Cryptography Incident Review Group: members](https://cirg.org/)
- [Tenable: Anthropic's lattice cryptography papers, what they mean for post-quantum security](https://www.tenable.com/blog/anthropics-lattice-cryptography-papers-what-they-mean-for-post-quantum-security)
- [Scott Aaronson: Now It Can Be Told](https://scottaaronson.blog/?p=10405)
- [Security Affairs: Anthropic Claude discovers new weaknesses in lattice cryptography](https://securityaffairs.com/204448/ai/anthropic-claude-discovers-new-weaknesses-in-lattice-cryptography.html)
- [Security Boulevard: AI cryptography rumors stir security concerns as experts form review group](https://securityboulevard.com/2026/11/ai-cryptography-rumors-stir-security-concerns-as-experts-form-review-group/)
- [Hacker News discussion of the CIRG assessment (Algolia search)](https://hn.algolia.com/?q=Initial%20Assessment%20of%20Anthropic%27s%20Findings%20on%20Lattice%20Cryptography)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
