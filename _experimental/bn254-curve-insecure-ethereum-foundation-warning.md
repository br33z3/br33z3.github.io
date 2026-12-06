---
title: "BN254 Curve Insecure: Tornado Cash Told to Withdraw"
short_title: "BN254 Warning"
description: "The Ethereum Foundation says the BN254 curve is now insecure, even against classical attackers. Tornado Cash users should withdraw. L1 and wallets are safe."
date: 2026-12-06
order: 313
image: /assets/images/experimental/bn254-curve-insecure-ethereum-foundation-warning.png
image_alt: "BN254 curve insecure: the Ethereum Foundation warning about the pairing curve used by Tornado Cash"
tags: [BN254, alt_bn128, Ethereum Foundation, Tornado Cash, zk-SNARK, pairing cryptography, BLS12-381]
tldr:
  - "On 6 December 2026 Justin Drake and Antonio Sanso of the Ethereum Foundation wrote that the BN254 curve should be treated as insecure, including against classical, non-quantum attackers."
  - "Tornado Cash relies on BN254, and its users are advised to withdraw calmly over the coming weeks. RAILGUN and Privacy Pools also depend on the curve; their users should follow those projects' guidance."
  - "Ethereum L1, ETH and tokens in ordinary wallets are not at risk. Rollups, bridges and apps that verify BN254 proofs on any chain are told to re-examine their defence in depth."
  - "The advisory names no attack, no security level in bits, no CVE and no exploit. Public estimates of BN254's strength have been falling since 2017, from a 128-bit target to figures of about 110, 100 and 80 bits."
faq:
  - q: "Is the BN254 curve broken?"
    a: "The Ethereum Foundation says BN254 should now be treated as insecure, including against classical attackers. Its 6 December 2026 post does not describe an attack, give a cost or report any exploitation, so it is a warning to migrate rather than a disclosed break."
  - q: "What is the BN254 curve?"
    a: "BN254, also called alt_bn128, is a pairing-friendly elliptic curve over a 254-bit prime field. Ethereum added precompiled contracts for it in 2017 through EIP-196 and EIP-197 so that smart contracts could verify zkSNARK proofs cheaply."
  - q: "Is Ethereum affected by the BN254 warning?"
    a: "Ethereum L1 is not at risk, according to the Ethereum Foundation, and ETH and tokens in ordinary wallets need no action. The risk sits with applications that verify BN254 proofs, such as Tornado Cash, RAILGUN, Privacy Pools and some rollups and bridges."
  - q: "Should I withdraw from Tornado Cash?"
    a: "The Ethereum Foundation recommends that Tornado Cash users calmly withdraw their funds in the coming weeks, one transaction per deposit, to a wallet they control and ideally a fresh address each time. It says not to panic or rush."
  - q: "Are RAILGUN and Privacy Pools affected by BN254?"
    a: "The Ethereum Foundation says both also depend on BN254 and that their users should look to those applications for guidance. No statement from either project was found in the coverage reviewed for this article."
  - q: "BN254 vs BLS12-381: what is the difference?"
    a: "Both are pairing-friendly curves. BLS12-381 uses a 381-bit field and was designed in 2017 to target 128-bit security after attacks lowered BN254's estimate. EIP-2537 adds Ethereum precompiles for BLS12-381 and describes BN254 as providing only 80 bits of security."
  - q: "Is the BN254 warning related to quantum computers?"
    a: "No. The Ethereum Foundation explicitly says BN254 should be treated as insecure against classical, non-quantum attackers. The reason it gives is not quantum computing."
  - q: "Is there a CVE for the BN254 vulnerability?"
    a: "No CVE, patch or technical write-up was published with the advisory. The post gives no attack method, no security level and no finder, so the details remain unknown."
---

The curve that has protected Tornado Cash deposits since 2017 should now be treated as insecure, and not because of quantum computers. On 6 December 2026 the Ethereum Foundation told Tornado Cash users to withdraw their funds over the coming weeks.

The BN254 curve, also called alt_bn128, is the pairing-friendly elliptic curve behind Ethereum's zkSNARK precompiles. In a post on the Ethereum Foundation blog, researchers Justin Drake and Antonio Sanso wrote that BN254 should be treated as insecure "including against classical, non-quantum attackers." In plain terms: privacy pools and rollups that verify BN254 proofs need a new curve, while Ethereum L1, ETH and ordinary wallets are not affected. The warning was first published on 6 December 2026 on blog.ethereum.org and picked up the same day by Crypto Briefing, TFTC, Blockchain.News and others.

This article explains what BN254 is, who is affected, why its security has been slipping for years, what the advisory leaves out, and what users and developers should do now.

* TOC
{:toc}

## What is the BN254 curve?

BN254 is an elliptic curve built for pairings, a mathematical operation that lets a verifier check certain relations between curve points in one step. Pairings are what make short zero-knowledge proofs, called zkSNARKs, cheap to verify on chain. A zkSNARK is a proof that a statement is true which reveals nothing else and stays small no matter how large the computation was.

The 254 in the name is the bit size of the prime that defines the field. In Ethereum it is usually called alt_bn128. EIP-196, created on 2 February 2017, defines it as the curve Y^2 = X^3 + 3 over that prime field.

### How BN254 got into Ethereum

Ethereum added three precompiled contracts for the curve in the Byzantium fork. A precompile is a built-in contract at a fixed address that runs native code, so it costs far less gas than the same maths written in Solidity.

| Precompile | Address | What it does | Defined in |
|---|---|---|---|
| ECADD | 0x06 | Adds two BN254 points | EIP-196 (Feb 2017) |
| ECMUL | 0x07 | Multiplies a point by a scalar | EIP-196 (Feb 2017) |
| Pairing check | 0x08 | Checks a product of pairings equals one | EIP-197 (Feb 2017) |

EIP-196 states the purpose directly: these operations are needed to perform zkSNARK verification within the block gas limit. EIP-197, written by Vitalik Buterin and Christian Reitwiessner, adds the pairing check. For years a note on hackmd.io described BN254 as the only curve with precompiled contracts on Ethereum, which is why so many proof systems were built on it.

<figure>
  <img src="/assets/images/experimental/bn254-curve-insecure-ethereum-foundation-warning-key-facts.svg" alt="Four figures: warning on 6 December, 3 privacy apps named, 0 attack details, 254-bit prime." width="1200" height="675" loading="lazy">
  <figcaption>The warning is broad in scope but thin on technical detail. Data: Ethereum Foundation, EIP-196, EIP-197.</figcaption>
</figure>

## What did the Ethereum Foundation say about BN254?

The Ethereum Foundation said BN254 should now be treated as insecure, even against attackers without quantum computers. The post, titled "A security warning about the BN254 curve", is signed by Justin Drake and Antonio Sanso and filed under Security.

Its main points:

- BN254 is relied upon by Tornado Cash and other SNARK-based systems on Ethereum and other networks.
- Tornado Cash users are recommended to withdraw calmly over the coming weeks.
- RAILGUN and Privacy Pools also depend on BN254, and their users should follow those projects' guidance.
- Rollups, bridges and applications using BN254 proofs, on any chain, should re-examine their defence in depth.
- Ethereum L1 is not at risk, ETH and tokens in ordinary wallets need no action, and most Ethereum applications remain unaffected.

Blockchain.News and TFTC report the advisory as citing "recent advancements in mathematical techniques" as the reason. The post itself is short. It contains no links in its body, no numbers and no technical appendix.

## Who is affected by the BN254 warning?

Anything that relies on a BN254 proof being impossible to forge is in scope; anything that only uses ordinary Ethereum signatures is not. Crypto Briefing notes that L1 is safe because Ethereum accounts sign with a different curve, secp256k1.

| In scope | Status per the Ethereum Foundation |
|---|---|
| Tornado Cash | Relies on BN254; users should withdraw over the coming weeks |
| RAILGUN | Depends on BN254; follow RAILGUN's guidance |
| Privacy Pools | Depends on BN254; follow Privacy Pools' guidance |
| Rollups and bridges using BN254 proofs | Re-examine defence in depth, on any chain |
| Ethereum L1 | Not at risk |
| ETH and tokens in ordinary wallets | Not affected, no action needed |
| Most Ethereum applications | Remain unaffected |

### How to check your exposure

If you hold funds in an app, the question is simple: does it prove things with zkSNARKs, and on which curve? Privacy pools are the obvious case. For anything else, check the project's documentation or ask it directly.

If you build or audit contracts, look for calls to addresses 0x06, 0x07 and especially 0x08. A contract that calls the 0x08 pairing precompile is almost certainly verifying a BN254-based proof, because that is the only job EIP-197 gives it. Off-chain verifiers and other chains do not use these addresses, so search proving-system configuration and library code for the names bn254, bn128 and alt_bn128 as well.

## Why is BN254 considered insecure?

The advisory does not explain the new result, but BN254's security margin has been shrinking in public for almost a decade. Pairing curves are attacked through the number field sieve (NFS), a family of algorithms for discrete logarithms in the finite field that the pairing maps into. Every improvement in NFS lowers the strength of curves like BN254.

### A slow decline in published estimates

A hackmd.io note on BN254 says its security dropped from 128 bits to about 100 after the work of Kim and Barbulescu. Zcash, which used a BN curve at the time, wrote in March 2017 that the same NFS variant reduced a conservative estimate to around 110 bits. Barbulescu and Duquesne's paper "Updating key size estimations for pairings", published in the Journal of Cryptology in 2018, argued that recent NFS progress forces new key sizes for popular pairings.

EIP-2537, the proposal for BLS12-381 precompiles, goes further. Its motivation section aims for 120+ bits of security, compared with an existing BN254 precompile that it says provides only 80 bits.

<figure>
  <img src="/assets/images/experimental/bn254-curve-insecure-ethereum-foundation-warning-security-estimates.svg" alt="Bar chart of published BN254 security estimates falling from 128 bits to 110, 100 and 80 bits." width="1200" height="675" loading="lazy">
  <figcaption>Each new estimate of BN254's strength has been lower than the last. Data: hackmd.io/@jpw, Zcash 2017, EIP-2537.</figcaption>
</figure>

### What changed on 6 December

The earlier estimates described a curve below its target but still out of reach for most attackers. The new advisory says BN254 should be treated as insecure against classical attackers, which is a different claim. The post does not say how much cheaper an attack has become, who found it, or whether anyone has run it.

<figure>
  <img src="/assets/images/experimental/bn254-curve-insecure-ethereum-foundation-warning-timeline.svg" alt="Timeline from the 2017 alt_bn128 precompiles to the Ethereum Foundation BN254 warning in December 2026." width="1200" height="675" loading="lazy">
  <figcaption>BN254 went from Ethereum's standard SNARK curve to a curve to migrate away from. Data: EIP-196, EIP-197, Zcash, EIP-2537, Ethereum Foundation.</figcaption>
</figure>

## What could an attacker do with a BN254 break?

The sources do not agree on the main risk, and the advisory does not settle it. A break of the curve underlying a SNARK can, in principle, threaten two different properties.

- **Soundness:** whether a proof can be forged. Several outlets frame the Tornado Cash risk as possible forged proofs or unauthorised withdrawals.
- **Privacy:** whether a withdrawal can be linked to its deposit. Crypto Briefing cites an unnamed analysis that a powerful attacker could shrink the effective anonymity set of Tornado Cash withdrawals about sevenfold, and labels such assessments speculative.

The Ethereum Foundation's own advice, to withdraw calmly rather than urgently, suggests it does not see an attack under way. Crypto Briefing and Shattered both report that no practical attack runtime or exploitation has been confirmed.

## What should Tornado Cash users do?

Withdraw over the coming weeks, without rushing. The Ethereum Foundation gives specific guidance:

1. Do not panic and do not rush; each withdrawal is one transaction per deposit.
2. Withdraw to a wallet you control.
3. Use a fresh address for each withdrawal for better privacy.
4. Never share your note, which the post calls the key to your deposit.
5. Expect fake sites and fake recovery services, and enter your note only into a Tornado Cash interface you trust.

<figure>
  <img src="/assets/images/experimental/bn254-curve-insecure-ethereum-foundation-warning-tornado-cash-steps.svg" alt="Five steps from the Ethereum Foundation for Tornado Cash users withdrawing after the BN254 warning." width="1200" height="675" loading="lazy">
  <figcaption>The Ethereum Foundation's advice is to exit calmly and protect the deposit note. Data: Ethereum Foundation.</figcaption>
</figure>

### The bigger short-term risk: scams

The fifth point matters most to defenders. A public warning that tells thousands of people to move funds from a privacy tool is ideal cover for phishing. Expect lookalike Tornado Cash front ends, fake "BN254 migration" tools and support accounts asking for deposit notes. Anyone who asks for your note can take your deposit.

## How do you detect and respond to BN254 risk?

For users there is nothing to detect locally; the risk sits in on-chain verifier contracts. For teams running or monitoring protocols, these are practical signals.

### On-chain monitoring

- Inventory every contract you operate that calls 0x08, the alt_bn128 pairing precompile, and every off-chain service that verifies BN254 proofs.
- Watch for withdrawals or state transitions accepted by those verifiers that do not match an expected deposit, nullifier or batch. A forged proof would look valid to the contract, so reconcile accounting independently.
- Alert on sudden volume spikes through BN254-dependent bridges and pools, which can signal either panic exits or abuse.

### Phishing and brand monitoring

- Monitor new domains and social accounts using your project name with words like withdraw, recovery, migrate or BN254.
- Tell users in advance which URLs and accounts are official, and that you will never ask for a note, seed phrase or private key.

## What should developers and rollups do?

Developers should plan a move off BN254 now, even without a published attack. A prioritised list:

1. **Inventory.** List every circuit, verifier contract, trusted setup and library that assumes BN254, including dependencies on other chains.
2. **Add defence in depth.** This is the advisory's own wording. Limits on withdrawal size and rate, delays, guardian or multisig checks and independent accounting reduce the damage from a forged proof.
3. **Choose a replacement curve.** BLS12-381 is the established alternative on Ethereum, with precompiles defined in EIP-2537. Hash-based proof systems are another path.
4. **Plan the migration of state.** Moving a privacy pool or rollup to a new proof system means new circuits and, for some proof systems, a new trusted setup. Users must be able to exit the old system safely.
5. **Communicate.** Publish a clear statement on whether you use BN254 and what you are doing about it. The Ethereum Foundation pointed RAILGUN and Privacy Pools users to their projects; silence leaves room for scammers.

TFTC reports that Vitalik Buterin posted on X on 4 December about a migration path for privacy verification centred on EIP-8288, with gas figures for quantum-safe verification. That claim appears in only one of the sources reviewed here, so treat it as reported, not confirmed.

## BN254 vs BLS12-381: how do they compare?

BLS12-381 was designed in 2017 because BN254's margin was already falling. Zcash wrote that a BN curve at the 128-bit level under the conservative estimate would need a field of about 384 bits, hurting performance, so it chose BLS12-381 with a 381-bit field instead.

| | BN254 (alt_bn128) | BLS12-381 |
|---|---|---|
| Field size | 254-bit prime | 381-bit prime |
| Ethereum precompiles | 0x06-0x08 (EIP-196, EIP-197) | 0x0b-0x11 (EIP-2537) |
| Introduced | EIPs created Feb 2017 | Curve named by Zcash in Mar 2017; EIP-2537 created Feb 2020 |
| Security target | 128 bits originally | 128-bit level (Zcash); 120+ bits (EIP-2537) |
| Later estimates | ~110, ~100, 80 bits | No reduction cited in these sources |
| EF status, Dec 2026 | Treat as insecure | Not mentioned in the advisory |

One source, Blockchain.News, says Drake identified BLS12-381 as potentially exposed to similar risks. The advisory itself does not mention BLS12-381, and no other source reviewed repeats the claim. Shattered describes BLS12-381 as the main alternative with a larger margin.

## How does this compare with other December 2026 crypto warnings?

The BN254 warning lands in a busy week for cryptography. On 3 December the Chrome Security Team said it intends to stop trusting ECDSA P-256 certificate authority keys from 15 March 2027, which we covered in [Chrome P-256 Distrust: 1 in 4 New Certificates at Risk](/experimental/chrome-p-256-ca-distrust-march-2027/). The NSA's call for a faster move to post-quantum cryptography after AI firms disclosed new findings is covered in [NSA Post-Quantum Warning: What the AI Discoveries Mean](/experimental/nsa-post-quantum-cryptography-warning/), and the lattice research behind some of it in [Anthropic Lattice Cryptography Papers: Is ML-KEM Broken?](/experimental/anthropic-lattice-cryptography-attack-ml-kem/).

| Warning | Date | What it targets | Attack published? |
|---|---|---|---|
| BN254 (Ethereum Foundation) | 6 Dec 2026 | Pairing curve in SNARK systems | No |
| Chrome P-256 distrust | 3 Dec 2026 | P-256 CA keys in TLS chains | No |

The Ethereum Foundation post does not say whether its warning is connected to the other announcements. Readers should not assume it is.

## What is still unknown about the BN254 warning?

- **The attack.** No method, cost, runtime or paper has been published.
- **The new security level.** The advisory gives no bit estimate, so it is unclear how far below the earlier 80 to 110 bit figures the curve now sits.
- **Who found it.** No researcher or team is named as the source of the new result.
- **Soundness or privacy.** Sources disagree on whether forged proofs or de-anonymisation is the main concern.
- **Project responses.** No statements from RAILGUN, Privacy Pools, Linea, zkSync, Polygon, Scroll or Aztec appeared in the coverage reviewed for this article.
- **BLS12-381.** Whether it faces similar pressure rests on a single secondary report.

## The bottom line

The Ethereum Foundation now says BN254 should be treated as insecure even against classical attackers, so anything that trusts a BN254 proof needs a migration plan. Ordinary ETH holders need to do nothing, Tornado Cash users should withdraw calmly, and everyone should expect a wave of scams that use this warning as bait.

## Sources

- [A security warning about the BN254 curve, Ethereum Foundation, 6 December 2026](https://blog.ethereum.org/2026/12/06/bn254-security-warning)
- [Ethereum Foundation warns of BN254 flaw affecting Tornado Cash and other SNARK systems, Crypto Briefing, 6 December 2026](https://cryptobriefing.com/ethereum-foundation-tornado-cash-bn254-warning/)
- [Ethereum Foundation Declares BN254 Curve Insecure, Tells Tornado Cash Users to Withdraw, TFTC, 6 December 2026](https://www.tftc.io/bn254-insecure-ethereum-foundation-tornado-cash-withdrawal-warning)
- [Ethereum Foundation Issues Security Warning on BN254 Curve, Blockchain.News, 6 December 2026](https://blockchain.news/news/ethereum-foundation-bn254-security-warning)
- [BN254 Declared Insecure: 3 Privacy Apps Face Scrutiny, Shattered, 6 December 2026](https://shattered.io/bn254-insecure-ethereum-foundation-tornado-cash-railgun-privacy-pools-dec-6/)
- [EIP-196: Precompiled contracts for addition and scalar multiplication on alt_bn128](https://eips.ethereum.org/EIPS/eip-196)
- [EIP-197: Precompiled contracts for optimal ate pairing check on alt_bn128](https://eips.ethereum.org/EIPS/eip-197)
- [EIP-2537: Precompile for BLS12-381 curve operations](https://eips.ethereum.org/EIPS/eip-2537)
- [BLS12-381: New zk-SNARK Elliptic Curve Construction, Zcash, March 2017](https://zodl.com/new-snark-curve/)
- [Updating key size estimations for pairings, Barbulescu and Duquesne](https://eprint.iacr.org/2017/334)
- [BN254 notes, hackmd.io/@jpw](https://hackmd.io/@jpw/bn254)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
