---
title: "Binance Hack: How a Fake Job Interview Cost $6.3B"
short_title: "Binance Hack"
description: "The Binance hack began with a fake job interview and a rigged coding test. How attackers took $6.36B in about 20 minutes, and what defenders should change."
date: 2026-12-01
order: 193
image: /assets/images/experimental/binance-hack-6-3-billion-fake-job-interview.png
image_alt: "Binance hack explained, from a fake job interview to a 6.3 billion dollar crypto theft"
tags: [Binance hack, TraderTraitor, North Korea, cryptocurrency theft, EIP-7702, social engineering, incident response]
tldr:
  - "On 29 October 2026 attackers moved about 6.36 billion dollars out of Binance wallets on ten blockchains, most of it in about 20 minutes, according to TRM Labs. It is the largest crypto theft on record."
  - "Binance says the intrusion began in September with a fake job interview: a software engineer ran a coding assignment that installed custom macOS malware no endpoint tool detected."
  - "By 20 October the attackers had compromised two wallet-infrastructure staff and a container deployment token, and on 29 October they used them to reach the wallet signing service. No private key was stolen, Binance says."
  - "The FBI attributes the theft to North Korea's TraderTraitor group, as do TRM Labs and Chainalysis. Binance itself has not named the attackers, and North Korea denies it."
faq:
  - q: "How much was stolen in the Binance hack?"
    a: "Estimates range from about 6.3 billion dollars (Binance's first figure) to 6.36 billion (TRM Labs, at the value when taken) and about 6.4 billion (Chainalysis). Binance later put it at about 6.34 billion. The FBI says more than 6 billion dollars."
  - q: "How did hackers get into Binance?"
    a: "Binance says a software engineer was approached on a job platform in September, went through fake interviews and downloaded a coding assignment containing custom malware. The attackers then compromised two more wallet-infrastructure employees, took credentials and a container deployment token, and on 29 October reached the wallet signing service."
  - q: "Who was behind the Binance hack?"
    a: "The FBI says North Korea was responsible and names the TraderTraitor group, also tracked as Lazarus Group, Jade Sleet and APT38. TRM Labs attributes it to TraderTraitor with high confidence and Chainalysis reaches the same attribution. Binance has not named anyone, and North Korea denies involvement."
  - q: "Were Binance private keys stolen?"
    a: "Binance says it found no evidence of a wallet private key leak. TRM Labs says the attackers instead gained the ability to make Binance's hot wallet signing system sign transactions of their choosing across chains."
  - q: "What is EIP-7702 and how was it used in the Binance hack?"
    a: "EIP-7702 is an Ethereum feature that lets a normal wallet delegate its behaviour to smart contract code by signing an authorization. TRM Labs says the attackers submitted 50 such authorizations, signed by a Binance hot wallet, that pointed it at a sweeper contract only they controlled, so funds arriving later were swept out too."
  - q: "Did Binance customers lose money?"
    a: "Binance says no. It promised to cover all losses from its SAFU fund and company funds, said 98 percent of impacted token assets were replenished by 31 October, and restarted withdrawals in phases from 1 November."
  - q: "How much of the stolen Binance crypto was frozen?"
    a: "TRM Labs counted about 2.7 billion dollars frozen on-chain by 00:30 UTC on 30 October, mostly by Tether and Circle. Binance reported about 2.85 billion frozen or intercepted by 3 November, and Chainalysis about 2.8 billion."
  - q: "How does the Binance hack compare to the Bybit hack?"
    a: "Bybit lost about 1.5 billion dollars in February 2025 after attackers breached a developer machine at its wallet provider Safe{Wallet}; the FBI blamed TraderTraitor. TRM Labs says the Binance theft is about four times larger, and SecurityWeek notes the attackers leaned on market makers and lending platforms rather than cross-chain bridges this time."
---

A software engineer at Binance took a job interview in September. Six weeks later, about 6.36 billion dollars left the exchange's wallets on ten blockchains, most of it in roughly 20 minutes.

In short: the Binance hack of 29 October 2026 is the largest cryptocurrency theft on record, and Binance says it started with a fake recruiter, a rigged coding test and custom macOS malware that no endpoint tool caught. The FBI blames North Korea's TraderTraitor group. No wallet private key was stolen; the attackers made Binance's own signing system approve their withdrawals.

This article walks through the intrusion step by step, the on-chain drain, who is affected, how it compares with Bybit, what to detect and what to change.

* TOC
{:toc}

## What happened in the Binance hack?

Between 20:05 and roughly 23:56 UTC on 29 October 2026, attackers moved crypto out of Binance hot wallets on Ethereum, Bitcoin, Tron, XRP Ledger, Solana, Arbitrum, Optimism, Base, Avalanche and Polygon. TRM Labs puts the total at about 6.36 billion dollars at the value when taken, about four times the 1.5 billion dollar Bybit theft of February 2025.

A hot wallet is an exchange wallet whose signing keys stay online so customer withdrawals can be processed quickly. That speed is the point, and in this case it was also the weakness.

Binance's first update on 30 October gave a preliminary root cause: a compromised DevOps engineer's laptop let an attacker reach a service container and submit unauthorized withdrawal transactions. Binance suspended withdrawals, revoked the affected address authorization and said it had found no evidence that any wallet private key leaked.

<figure>
  <img src="/assets/images/experimental/binance-hack-6-3-billion-fake-job-interview-key-numbers.svg" alt="Four headline figures from the Binance hack: amount stolen, drain time, amount frozen and FBI address count." width="1200" height="675" loading="lazy">
  <figcaption>Most of the money moved in about 20 minutes, and issuers froze about 2.7 billion dollars within hours. Data: TRM Labs, FBI via BleepingComputer.</figcaption>
</figure>

### How much was actually stolen?

The sources do not agree on one number, because they measure at different times and prices.

| Source | Figure | Note |
|---|---|---|
| Binance, 30 October | about 6.3 billion dollars | First estimate |
| Binance, 3 November | about 6.34 billion dollars | Via BleepingComputer |
| TRM Labs | about 6.36 billion dollars | Value at time of theft, ten chains |
| Chainalysis | about 6.4 billion dollars | Blog of 30 October |
| FBI | more than 6 billion dollars | Alert of 31 October |

## How did a fake job interview lead to the Binance hack?

Binance published its root-cause account on 3 November, as reported by BleepingComputer. It describes a social engineering operation that ran for about two months before a single coin moved.

### Step 1: the recruiter and the interviews

In September a Binance software engineer was approached on a job platform by someone posing as a project director. Two fake interviews followed: one with a supposed HR representative over live video, backed by a social media profile with personal photos, and one with someone claiming to be the CEO over a social chat app.

### Step 2: the coding assignment

The engineer was asked to download a coding assignment from an online code repository. It contained malicious code. This is the same lure seen in fake developer job tests on public package registries, which we covered in [malicious NuGet packages disguised as take-home tests](/experimental/malicious-nuget-packages-fake-job-assessments/).

### Step 3: the fake pyenv

The malware was, in Binance's words, previously unseen custom malware that endpoint protection did not detect. A script placed a replacement for `pyenv`, the Python version manager, in the macOS Homebrew directory, deleted the real one, renamed the fake into its place and repointed the symlink. The fake then launched a `zsh` shell and ran commands from an attacker-controlled server.

Hijacking a developer tool that runs constantly is a quiet way to persist. Every time the engineer used Python tooling, the attacker's code ran too.

### Step 4: two more employees and a deployment token

By 20 October, Binance says, the attackers had used the engineer's computer and an internal AI tool to compromise two more employees on the wallet-infrastructure team. From them they obtained credentials and a container deployment token, a secret that lets its holder push code into the company's container platform.

### Step 5: the signing service

On 29 October the attackers used those credentials to deploy a malicious script and reach the wallet signing service. BleepingComputer's 30 October report already noted that the attacker had not relied on a single engineer's permissions, which matches the later account of several compromised staff.

<figure>
  <img src="/assets/images/experimental/binance-hack-6-3-billion-fake-job-interview-attack-chain.svg" alt="Six-stage attack chain from a fake job offer to the Binance hot wallet drain on ten blockchains." width="1200" height="675" loading="lazy">
  <figcaption>No exploit and no stolen key: the chain runs from one engineer's laptop to the system that signs withdrawals. Data: Binance via BleepingComputer, TRM Labs.</figcaption>
</figure>

## How did the attackers drain the wallets so fast?

TRM Labs reconstructed the drain from the blockchain. Its core finding is that the attacker "gained the ability to make Binance's hot wallet signing system sign transactions of its choosing across chains," as SecurityWeek quotes it.

### The minute-by-minute drain

- 20:05 to 20:09 UTC: five Binance XRP Ledger wallets sent 233.46 million XRP to one address.
- 20:20 UTC: a Bitcoin hot wallet sent 18,270 BTC, immediately split through a peel chain, a laundering pattern that sends small amounts off a large balance hop by hop.
- About two minutes later: 612.7 million USDT and 46.4 million TRX left a Tron hot wallet.
- 20:20 UTC on Ethereum: one transaction carrying 50 EIP-7702 authorizations, all signed in advance by a Binance hot wallet.
- 3 minutes 24 seconds later: the whole Ethereum wallet balance, including 167,464 ETH and about 1.615 billion USDT, moved out.
- 20:41 to 23:56 UTC: six more sweeps of the same wallet, and a second wave at about 23:05 UTC hit Avalanche and Polygon.

### What is EIP-7702?

EIP-7702 is an Ethereum upgrade that lets an ordinary wallet sign an authorization delegating its behaviour to smart contract code. TRM says the attackers used it to point a Binance hot wallet at a sweeper contract only they controlled. Binance later said this let the theft continue even after it had suspended withdrawals, because anything arriving in that wallet was swept automatically.

On the other nine chains, TRM and Chainalysis say the attackers used ordinary signed transfers. That is why TRM concludes the problem was the signing pipeline, not one Ethereum trick.

<figure>
  <img src="/assets/images/experimental/binance-hack-6-3-billion-fake-job-interview-chains.svg" alt="Bar chart of value stolen from Binance by blockchain, led by Ethereum and Bitcoin." width="1200" height="675" loading="lazy">
  <figcaption>Ethereum and Bitcoin account for about 5.3 billion of the 6.36 billion dollars taken. Data: TRM Labs.</figcaption>
</figure>

### Preparation started at least 36 hours earlier

TRM says the operator wallet was funded with three small Tornado Cash withdrawals from the morning of 28 October, and the sweeper code was tested on other wallets before the main run. Tornado Cash is a mixer that breaks the visible link between deposits and withdrawals on Ethereum.

## Who was behind the Binance hack?

The FBI said on 31 October that North Korea was responsible for the theft of more than 6 billion dollars from Binance "on or about October 29, 2026," according to BleepingComputer. It names the TraderTraitor group, also tracked as Lazarus Group, Jade Sleet and APT38, and published 628 attacker addresses: 608 on Ethereum, 19 on Bitcoin and one on Solana.

TRM Labs attributes the attack to TraderTraitor "with high confidence," citing on-chain and off-chain intelligence. Chainalysis attributes it to the same group, pointing to funds commingled with proceeds of the Bitget theft earlier in the autumn, which had been attributed to North Korean actors.

Binance has not publicly identified the attackers and, per BleepingComputer, has not linked the employee compromise to a specific known campaign. North Korea has denied involvement in a statement carried by state media, as cited on Wikipedia.

Fake recruiters and poisoned developer tooling are a recurring North Korean pattern; see our coverage of [PolinRider poisoning 7,609 GitHub repositories](/experimental/polinrider-github-repositories-poisoned-north-korea/) for another recent example.

## Who is affected, and did customers lose money?

Binance says customers did not lose funds. Its 30 October update promised to "cover all losses from the SAFU fund and the company's funds." SAFU, the Secure Asset Fund for Users, is a reserve Binance set up for exactly this case; Wikipedia, citing the Washington Post, values it at about 1 billion dollars, so company funds had to carry most of the cost.

BleepingComputer reports that Binance said 98 percent of impacted token assets were replenished by 31 October, and that withdrawals restarted in phases from 1 November. Deposits were not affected, according to Binance's own update.

The wider exposure is to the rest of the industry. The FBI, with the US Secret Service and IRS Criminal Investigation, asked exchanges, blockchain operators and other virtual asset service providers to block transactions linked to the listed laundering addresses.

### How much was frozen?

Stablecoin issuers moved fast. TRM counted about 2.7 billion dollars frozen on-chain by 00:30 UTC on 30 October, including about 1.77 billion USDT by Tether and about 825 million USDC by Circle, plus Ripple, World Liberty Financial and the Arbitrum Security Council. Binance reported about 2.85 billion frozen or intercepted by 3 November.

The attackers raced the freezes. TRM says they sold about 325 million USDT to market makers through UniswapX at more than 10 percent below market, and borrowed ETH against USDT on Aave and JustLend. TRM says they still held more than 420,000 ETH and 18,270 BTC, about 2.4 billion dollars, beyond any issuer's reach.

<figure>
  <img src="/assets/images/experimental/binance-hack-6-3-billion-fake-job-interview-timeline.svg" alt="Timeline of the Binance hack from the September fake job interview to the 3 November root cause report." width="1200" height="675" loading="lazy">
  <figcaption>Two months of quiet access, then a drain measured in minutes. Data: Binance via BleepingComputer, TRM Labs, FBI via BleepingComputer.</figcaption>
</figure>

## How does the Binance hack compare with Bybit and other cases?

The closest comparison is Bybit, the previous record holder. Both started with a compromised developer machine and ended with a legitimate signing process approving attacker transactions.

| | Binance, October 2026 | Bybit, February 2025 |
|---|---|---|
| Amount | about 6.36 billion dollars (TRM) | about 1.5 billion dollars |
| Entry point | Binance engineer hit via fake job interview | Developer machine at wallet provider Safe{Wallet} |
| What was abused | Hot wallet signing service, ten chains | Multi-signature wallet system |
| FBI attribution | North Korea, TraderTraitor | North Korea, TraderTraitor actors |
| Laundering | Market makers, Aave, JustLend (SecurityWeek) | Heavy use of THORChain, at least 240 million dollars per Arkham |

SecurityWeek also notes shared traits with the KelpDAO theft of April 2026: an operator wallet funded through a mixer, long preparation and signatures collected in advance.

The difference that matters for defenders is the entry point. At Bybit the attackers went through a supplier. At Binance, by its own account, they went through a job interview and the company's own engineers. For another case where one developer credential opened a much larger door, see our article on the [1Password breach and the stolen GitHub token](/experimental/1password-breach-stolen-github-token/).

## How do you detect an intrusion like the Binance hack?

None of the sources publish MITRE ATT&CK mappings or host indicators for the malware. The behaviours below come from Binance's account and TRM's analysis; the technique IDs are our mapping, not the sources'.

### On developer endpoints

- Recruitment contact that moves to a social chat app and ends in "download this repository and run it" (T1566.003, spearphishing via service; T1204.002, user execution of a malicious file).
- Changes to binaries in the Homebrew prefix that were not made by `brew`, in particular `pyenv` being deleted, replaced or having its symlink repointed (T1554, compromise host software binary).
- A developer tool such as `pyenv` spawning `zsh` and then making outbound network connections.
- Use of internal tools, including AI assistants, to send files or links to colleagues in other teams.

### On infrastructure

- Container deployment tokens used from a new device, at an unusual time or to deploy into a namespace the user rarely touches (T1078, valid accounts).
- Any new workload that can call the wallet signing service, and any signing request without a matching business record.

### On-chain

TRM recommends monitoring Ethereum-compatible wallets for EIP-7702 delegations, meaning code appearing at an address that should have none, and treating a request for many authorizations across a range of nonces as an indicator of compromise. Exchanges should screen deposits against the FBI's 628 addresses and TRM's labels; the full list is in the FBI alert, linked from BleepingComputer's report.

## What should defenders do now?

1. **Treat hiring contacts as an attack path.** Tell engineers, especially those near production secrets, that coding assignments from recruiters are a known lure. Run them only in a disposable VM with no corporate credentials.
2. **Make signers check intent, not just identity.** A signing service that signs whatever an authenticated caller submits will sign for an attacker who has that caller's token. Tie each signature to an independent withdrawal record and policy limits.
3. **Reject unexpected EIP-7702 authorizations.** TRM says signing policies should refuse them unless expected. Alert on any delegation on a treasury wallet.
4. **Split signing by chain and wallet tier.** TRM's advice: one compromised path should not reach all ten chains at once.
5. **Protect deployment tokens like keys.** Short lifetimes, device binding and a second approver for deployments that touch wallet infrastructure.
6. **Monitor developer laptops for tool tampering.** Baseline package-manager directories and alert on changes outside the package manager.
7. **Rehearse the freeze call.** Issuers froze billions within hours because Binance and analytics firms moved fast. Keep issuer and law enforcement contacts current.

## What is still unknown?

- **The malware.** Binance describes behaviour but has not published a name, hashes or a full technical report, so there are no host indicators to hunt with yet.
- **The exact count.** Binance, TRM, Chainalysis and the FBI give figures from more than 6 to about 6.4 billion dollars; none is an audited loss.
- **The start time.** TRM puts the first transfer at 20:05 UTC; Chainalysis says around 4:20 p.m. Eastern, which is 20:20 UTC.
- **The AI tool.** Binance says an internal AI tool helped the attackers reach two more employees, but not how.
- **Where the rest goes.** About 2.4 billion dollars remained under attacker control in TRM's count, and the FBI expects laundering through DeFi platforms and instant swap services.

## The bottom line

The Binance hack did not need a zero-day or a stolen private key. It needed one engineer to run a coding test, two more colleagues to be reached from inside, and a signing service that trusted whoever held the right token. Defenders should read it as a hiring-pipeline and signing-policy failure first, and a crypto story second.

## Sources

- [Binance: Security Incident Update (2026-10-30)](https://www.binance.com/en/support/announcement/detail/c5a8729a97ac486d963784d96c5642d7)
- [BleepingComputer: Binance links 6.3 billion dollar crypto theft to compromised DevOps laptop](https://www.bleepingcomputer.com/news/security/binance-links-63-billion-crypto-theft-to-compromised-devops-laptop/)
- [BleepingComputer: FBI links 6.3 billion dollar Binance crypto heist to North Korean hackers](https://www.bleepingcomputer.com/news/security/fbi-links-63-billion-binance-crypto-heist-to-north-korean-hackers/)
- [BleepingComputer: Binance says fake job interview led to 6.3 billion dollar crypto heist](https://www.bleepingcomputer.com/news/security/binance-says-fake-job-interview-led-to-63-billion-crypto-heist/)
- [TRM Labs: North Korea steals 6.36 billion dollars from Binance](https://www.trmlabs.com/resources/blog/north-korea-steals-usd-6-36-billion-from-binance-in-the-largest-hack-in-history)
- [Chainalysis: The 6.4 billion dollar Binance hack, tracing the North Korea link](https://www.chainalysis.com/blog/binance-exploit-latest-findings-and-response/)
- [SecurityWeek: 6 billion dollar Binance hack bears hallmarks of North Korea's TraderTraitor](https://www.securityweek.com/6-billion-binance-hack-bears-hallmarks-of-north-koreas-tradertraitor/)
- [Hackread: Binance probes DevOps engineer's hacked laptop after 6.3 billion dollar theft](https://hackread.com/binance-devops-engineer-hacked-laptop-billion-theft/)
- [Wikipedia: Binance](https://en.wikipedia.org/wiki/Binance) and [Wikipedia: Bybit](https://en.wikipedia.org/wiki/Bybit)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
