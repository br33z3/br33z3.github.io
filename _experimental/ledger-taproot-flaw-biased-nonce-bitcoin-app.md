---
title: "Ledger Taproot Flaw: Biased Nonces Exposed Bitcoin Keys"
short_title: "Ledger Taproot Flaw"
description: "Ledger Taproot flaw: Bitcoin app versions before 2.6.0 made biased nonces, letting attackers rebuild keys from public signatures. Who is at risk and what to do."
date: 2026-12-14
order: 396
image: /assets/images/experimental/ledger-taproot-flaw-biased-nonce-bitcoin-app.png
image_alt: "Ledger Taproot flaw summary card showing biased nonces in Bitcoin app versions before 2.6.0"
tags: [Ledger Taproot flaw, Ledger vulnerability, Bitcoin, Schnorr signatures, nonce bias, hardware wallet security]
tldr:
  - "Ledger confirmed on 11 December 2026 that its device SDK produced biased signing nonces for Taproot (bc1p) Bitcoin accounts that sent funds with Bitcoin app versions before 2.6.0."
  - "A biased nonce lets an attacker rebuild the private key from signatures already on the public blockchain. Galaxy Research estimates about 55 inputs from one address could be enough; Ledger has not confirmed that figure."
  - "Galaxy Research counted 25 suspected sweeps worth about 5.67 BTC, as reported by HOL. The 24-word recovery phrase and the device's hardware random number generator are not affected, according to Ledger."
  - "Fix: update the Bitcoin app to 2.6.0 or later, then move Taproot funds to a new recovery phrase or at least a different account. Updating alone does not protect a key that has already signed."
faq:
  - q: "What is the Ledger Taproot flaw?"
    a: "It is a weakness in Ledger's shared signing code that made the random nonce used in Taproot Schnorr signatures slightly predictable. With enough signatures from one key, an attacker can rebuild that private key from public blockchain data."
  - q: "Which Ledger Bitcoin app versions are affected?"
    a: "Taproot (bc1p) accounts that sent bitcoin using a Ledger Bitcoin app older than 2.6.0 are affected. Version 2.6.0 was released on 12 November 2026 and uses a different nonce method."
  - q: "Is my Ledger recovery phrase compromised?"
    a: "No. Ledger says the 24-word recovery phrase is not affected and that the hardware random number generator in the Secure Element is sound. The risk is limited to keys of Taproot accounts that signed transactions with an old app."
  - q: "Are Native SegWit (bc1q) and legacy Ledger addresses safe?"
    a: "Ledger says Native SegWit, nested SegWit and legacy accounts are not affected, and neither are Taproot accounts that only received funds and never sent."
  - q: "Which other Ledger apps are affected by the nonce bug?"
    a: "Ledger named Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi and Solar. Malwarebytes and HOL also list Decred, while crypto.news lists seven apps without it, so check Ledger's support page for your app."
  - q: "Is updating to Bitcoin app 2.6.0 enough?"
    a: "No. The update stops new biased signatures, but old signatures stay on the blockchain forever. Ledger advises moving Taproot funds to a new recovery phrase generated on an updated device, or at minimum to a different account."
  - q: "How much bitcoin was stolen through the Ledger Taproot flaw?"
    a: "Galaxy Research counted 25 suspected sweeps worth about 5.67 BTC, according to HOL. HOL reports Ledger's own estimate of funds actually taken as about 1 BTC. The figures are preliminary and the sources do not agree."
  - q: "Does the Ledger Taproot flaw have a CVE?"
    a: "No CVE had been assigned as of 13 December 2026, according to HOL. Ledger has said it will publish a detailed technical report."
---

Someone emptied Ledger users' Taproot bitcoin addresses without touching a single device, phishing a single seed phrase or installing any malware. The private keys were rebuilt from signatures the owners had already published to the blockchain themselves.

In short: the Ledger Taproot flaw is a bug in Ledger's device SDK that produced biased signing nonces for Taproot (bc1p) accounts that sent bitcoin with a Ledger Bitcoin app older than 2.6.0, which lets an attacker recover the private key from on-chain signatures. It was first raised publicly on 10 December 2026 by developer Robert Clarke and confirmed by Ledger on 11 December 2026, as reported by HOL and crypto.news. The fix is Bitcoin app 2.6.0 plus moving funds to a fresh account, because the old signatures cannot be taken back.

* TOC
{:toc}

## What is the Ledger Taproot flaw?

The Ledger Taproot flaw is a weakness in how Ledger's shared signing code turned hardware randomness into the secret number each Schnorr signature needs. Some values came out slightly more often than others, and that small skew is enough to leak a key over many signatures.

Ledger's investigation ruled out a defect in the Secure Element's random number generator itself, according to crypto.news. The problem was in the software step that converted the generator's output into a number of the right size.

### Key terms in plain words

- **Taproot** is a Bitcoin upgrade that introduced bc1p addresses and Schnorr signatures.
- **A Schnorr signature** is the signature scheme Taproot uses, defined in the Bitcoin standard BIP-340.
- **A nonce** is a one-time secret number generated for each signature. If it is ever repeated or predictable, the private key can be calculated.
- **A TRNG** (true random number generator) is a hardware source of randomness, here inside the device's Secure Element chip.
- **A biased nonce** is one that is not spread evenly across all possible values. Each signature then leaks a tiny bit of information about the key.

## Who found it, and when did it become public?

The first public alarm did not come from Ledger. HOL reports that developer Robert Clarke posted an urgent warning on 10 December 2026, about 11 hours before Ledger confirmed the problem. The Latest in Cyber newsletter says Clarke had been helping victims and had notified Ledger's security team.

Ledger posted on X on 11 December 2026 that its investigation was complete and fixes were available, crypto.news reports. The same day it shipped device OS updates and named further affected apps.

The fix itself is older than the warning. On GitHub, pull request 574 in the LedgerHQ/app-bitcoin repository, titled "Improve BIP-340 conformance", was merged on 19 October 2026. The Bitcoin app changelog dates version 2.6.0 to 12 November 2026, and its entries describe BIP-322 message signing and MuSig2 changes without mentioning a nonce weakness.

<figure>
  <img src="/assets/images/experimental/ledger-taproot-flaw-biased-nonce-bitcoin-app-timeline.svg" alt="Timeline from the October 2026 GitHub fix to Ledger's 11 December confirmation of the Taproot flaw" width="1200" height="675" loading="lazy">
  <figcaption>The fix was merged seven weeks before users were warned, and suspected thefts happened in between. Data: LedgerHQ GitHub, HOL, crypto.news.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 19 Oct 2026 | PR 574 merged: synthetic nonces and signature self-check | GitHub API |
| 12 Nov 2026 | Bitcoin app 2.6.0 released | App changelog |
| 24 Nov 2026 | Suspected sweep of about 1.60 BTC | Galaxy Research via HOL |
| 5 Dec 2026 | Suspected sweep of about 2.45 BTC | Galaxy Research via HOL |
| 10 Dec 2026 | Robert Clarke posts public warning | HOL, Latest in Cyber |
| 11 Dec 2026 | Ledger confirms, OS updates released | crypto.news, HOL |

## How does the attack work?

At a conceptual level, the attack needs nothing but public data. Every time a Taproot address spends, each input carries a Schnorr signature, and those signatures are stored on the blockchain permanently.

If each signature's nonce is slightly biased, an attacker who collects enough of them can combine the small leaks into the full private key. Researchers usually do this with a lattice attack, a mathematical method that turns many partial hints about a secret into the secret itself. The Minerva research on ECDSA nonce leaks used the same family of techniques.

<figure>
  <img src="/assets/images/experimental/ledger-taproot-flaw-biased-nonce-bitcoin-app-key-recovery-flow.svg" alt="Five-step flow showing how biased Taproot signatures on chain lead to a recovered private key" width="1200" height="675" loading="lazy">
  <figcaption>No device access is needed: everything an attacker uses is already public on the blockchain. Data: Ledger, HOL, Galaxy Research.</figcaption>
</figure>

### Why the old code was weak

BIP-340 recommends a synthetic nonce: one computed from the private key, the message and extra randomness, so a weak random source alone cannot leak the key. The description of pull request 574 says the change makes the app use default signing that computes a synthetic nonce "instead of only relying on the TRNG".

HOL, drawing on a code reading by Corgea, describes the old path this way: when an app asked for hardware randomness, the deterministic BIP-340 nonce was discarded and a fresh number drawn, and the bias crept in when that number was converted to the required range. This is HOL's and Corgea's analysis, not Ledger's own technical report, which Ledger says is still to come.

### What the fix changed

The same pull request adds a second safeguard: the app now verifies each Schnorr signature after computing it. The author measured this check at around 170 ms per call on a Nano S Plus, which adds a little time to each signed input.

## How many signatures does an attacker need?

Galaxy Research estimates that roughly 55 inputs signed by one address could be enough to expose its key, Malwarebytes reports, adding that Ledger has not confirmed the figure. HOL adds that every sweep Galaxy observed came from an address with at least 61 inputs.

That is a strikingly low number compared with earlier nonce-leak research. The Minerva team needed hundreds to thousands of signatures against vulnerable libraries and a smart card.

<figure>
  <img src="/assets/images/experimental/ledger-taproot-flaw-biased-nonce-bitcoin-app-signatures-needed.svg" alt="Bar chart comparing about 55 signatures for the Ledger Taproot flaw with Minerva's 500 to 2,100" width="1200" height="675" loading="lazy">
  <figcaption>Galaxy's estimate for Ledger is far lower than Minerva's results, though the two attacks exploit different leaks. Data: Galaxy Research via Malwarebytes; Minerva paper.</figcaption>
</figure>

These numbers are not a like-for-like benchmark. Minerva measured a timing leak on ECDSA; the Ledger case is a bias in Schnorr nonce generation. The chart shows scale, not a controlled comparison.

## Who is affected by the Ledger Taproot vulnerability?

You are affected if a Taproot (bc1p) account on your Ledger has ever sent bitcoin while the device ran a Bitcoin app older than 2.6.0. The more inputs that account has signed, the higher the risk.

Ledger says the following are not affected, according to crypto.news and Malwarebytes:

- Taproot accounts that only received funds and never sent.
- Native SegWit (bc1q), nested SegWit and legacy accounts.
- The 24-word recovery phrase and how it was generated.
- The Secure Element's hardware random number generator.

### Other Ledger apps on the list

The bug sits in shared SDK code, so other apps that used the same randomness path are exposed too. Ledger named Kaspa, Qtum, Acre, Babylon Vault, Core, Hashi and Solar, crypto.news reports. Malwarebytes and HOL also list Decred, so the count is seven or eight depending on the source.

### Device OS updates

| Device | Updated OS (11 Dec 2026) |
|---|---|
| Ledger Stax | 1.11.2 |
| Ledger Flex | 1.7.2 |
| Nano Gen5 | 1.2.2 |
| Nano X | 2.8.2 |
| Nano S Plus | 1.7.2 |
| Nano S | 2.1.0, handled separately |

Data: crypto.news and HOL. For the original Nano S, Ledger tells owners to move Taproot funds to a Native SegWit (bc1q) account now.

## How much was stolen?

The honest answer is that nobody has a final figure. HOL reports that Galaxy Research identified 25 on-chain sweeps worth about 5.67 BTC from addresses that fit the pattern, and that Ledger's own estimate of funds actually taken is about 1 BTC.

<figure>
  <img src="/assets/images/experimental/ledger-taproot-flaw-biased-nonce-bitcoin-app-exposure-stats.svg" alt="Four figures: 25 suspected sweeps, 5.67 BTC taken, 51,855 at-risk addresses holding 1,211 BTC" width="1200" height="675" loading="lazy">
  <figcaption>The suspected losses are small; the ceiling of exposed funds is not, though it includes non-Ledger signers. Data: Galaxy Research via HOL.</figcaption>
</figure>

Galaxy also published a ceiling: 51,855 Taproot addresses holding 1,211 BTC had signed 55 or more inputs before 12 November 2026. HOL stresses this counts every signer, not only Ledger users, so it is an upper bound and not a victim count.

The Latest in Cyber newsletter gives a different early picture: about 22 emptied addresses and about 1.1 BTC, later revised to about 25 sweeps and 5 to 6 BTC. It attributes the first count to Galaxy, while HOL attributes the 1 BTC figure to Ledger. Treat all numbers as preliminary.

## How to check if your Ledger Taproot account is exposed

There are no malware indicators or MITRE ATT&CK techniques here, because the attack never touches the victim's device. Detection means checking your own on-chain history and app version.

1. **Check the app version.** In Ledger Wallet, see which Bitcoin app version is installed. Anything below 2.6.0 signed with the old code.
2. **List your bc1p accounts.** Note every Taproot account on the device, including ones you use for Ordinals.
3. **Look for outgoing transactions.** Use a block explorer on each bc1p address. If it has ever spent, its signatures are public.
4. **Count signed inputs.** Each input in a spending transaction is one signature. Addresses with dozens of inputs are in the range Galaxy flagged.
5. **Watch for unexplained outflows.** A sweep you did not make, especially one combining many inputs at once, is the pattern Galaxy described.

For exchanges, custodians and wallet providers, the useful signal is the same pattern seen from outside: a Taproot address with a long spending history suddenly swept in one transaction to an unknown destination.

## What should Ledger users do now?

Ledger's guidance, as reported by Malwarebytes and crypto.news, comes down to update, then move. In priority order:

1. **Update the device OS first**, then the Bitcoin app to 2.6.0 or later, through Ledger Wallet.
2. **Generate a new 24-word recovery phrase** on the updated device and move Taproot funds there. This is Ledger's preferred option.
3. **If you cannot do that yet, move funds to a different account** or a Native SegWit (bc1q) address. A new address inside the same Taproot account is not enough, Ledger says.
4. **Move Ordinals, Inscriptions and Runes first** with an Ordinals-aware wallet, so they are not spent as fees.
5. **Verify the destination address on the device screen** before approving.
6. **Ignore unsolicited help.** Malwarebytes warns that phishing tends to follow incidents like this. Ledger will never ask for your recovery phrase.

### Why updating alone does not help

Updating changes how future signatures are made. It does nothing about signatures you already broadcast, which stay on the blockchain forever. HOL makes the point directly: an exposed key stays exposed, so the funds have to move.

## How does this compare with earlier nonce failures?

Bad randomness in signatures has drained bitcoin before. The closest precedent is the 2013 Android SecureRandom flaw.

| Case | Year | Root cause | Who was hit | Fix for users |
|---|---|---|---|---|
| Ledger Taproot flaw | 2026 | Biased nonce from SDK conversion of TRNG output | Ledger Taproot accounts that sent with app before 2.6.0 | Update app, move funds |
| Android SecureRandom | 2013 | Weak random numbers from Android's generator | Android Bitcoin wallets of that time | Send funds to a newly generated address |
| Minerva | 2019 | Timing leak of nonce bit length | A certified smart card and five crypto libraries | Patch libraries and firmware |

On 11 August 2013, Bitcoin.org warned that critical weaknesses in Android's secure random number component left every Android wallet generated to date open to theft. Its advice matches Ledger's today: generate a new address with a repaired generator, send all funds to it, and never send money back to the old addresses.

Minerva, published by Masaryk University researchers, showed that leaking only the bit length of ECDSA nonces through timing let them recover keys from libgcrypt, wolfSSL, MatrixSSL, SunEC, Crypto++ and the Athena IDProtect smart card (CVE-2019-15809). The Ledger case is the same lesson on a hardware wallet: a nonce does not have to repeat to be fatal, it only has to be predictable enough.

For other recent cryptography warnings on this site, see [why the BN254 curve is now considered insecure](/experimental/bn254-curve-insecure-ethereum-foundation-warning/) and [the Anthropic and OpenAI statement on elliptic curve cryptography](/experimental/anthropic-openai-cryptography-statement-ecc/).

## It is not a hardware wallet break

Some headlines read as if Ledger devices were hacked. They were not. The Secure Element, the recovery phrase and the device's isolation all held. Nobody needed physical access, malware or a phished seed.

What failed was a small piece of shared code, and a disclosure process. The fix was merged on 19 October and shipped on 12 November without a public warning, while suspected sweeps continued until early December. Owners who updated in November but stayed in the same Taproot account remained exposed, because they had no reason to move funds. Ledger has not explained this gap.

This is also not unique to one vendor in principle. BIP-340 exists partly to make signing robust against weak randomness, and the fix here was to follow that recommendation more closely.

## Open questions

- **How exactly was the nonce biased?** Ledger has promised a detailed technical report; until then, the mechanism comes from HOL's summary of Corgea's code reading.
- **Why the delay?** The fix shipped on 12 November and users were warned on 11 December. Ledger has not said when it learned of the weakness.
- **How many victims?** Galaxy's 25 sweeps and 5.67 BTC, Ledger's estimate of about 1 BTC, and the newsletter's earlier 22 addresses do not line up.
- **Seven apps or eight?** Decred appears in some lists and not others.
- **A CVE?** None had been assigned as of 13 December 2026, per HOL.

I could not open Ledger's own support article or Galaxy's posts directly while writing this; their statements here come through Malwarebytes, crypto.news, HOL and Latest in Cyber.

## The bottom line

The Ledger Taproot flaw did not break the hardware; it made each Taproot signature leak a sliver of the key, and about 55 signatures can be enough to rebuild it from public data. If a bc1p account on your Ledger ever sent bitcoin with a Bitcoin app before 2.6.0, update and move those funds to a new recovery phrase now. An update protects future signatures, never past ones.

## Sources

- [Malwarebytes: Ledger flaw could let attackers spend your bitcoin remotely](https://www.malwarebytes.com/blog/bugs/2026/12/ledger-flaw-could-let-attackers-spend-your-bitcoin-remotely)
- [HOL: A skewed random number in Ledger's SDK put Taproot private keys within reach](https://hol.org/blog/ledger-taproot-nonce-flaw)
- [crypto.news: Ledger finds seven more apps at risk after Bitcoin security alert](https://crypto.news/ledger-security-flaw-seven-crypto-wallet-apps/)
- [Latest in Cyber: Ledger Admits to Putting Users At Risk Due to Nonce-sense](https://latestincyber.substack.com/p/ledger-admits-to-putting-users-at)
- [LedgerHQ/app-bitcoin pull request 574: Improve BIP-340 conformance](https://github.com/LedgerHQ/app-bitcoin/pull/574)
- [Ledger Bitcoin app changelog](https://github.com/LedgerHQ/app-bitcoin/blob/develop/CHANGELOG.md)
- [Bitcoin.org: Android security vulnerability alert (11 August 2013)](https://bitcoin.org/en/alert/2013-08-11-android)
- [Minerva: The curse of ECDSA nonces](https://minerva.crocs.fi.muni.cz/)
- [NVD: CVE-2019-15809](https://nvd.nist.gov/vuln/detail/CVE-2019-15809)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
