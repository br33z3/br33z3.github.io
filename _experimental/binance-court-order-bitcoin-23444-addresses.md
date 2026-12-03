---
title: "Binance Court Order Sent to 23,444 Hacker Bitcoin Wallets"
short_title: "Binance Court Order"
description: "The Binance court order was served on 23,444 bitcoin addresses tied to the 6.3B dollar hack. 94 percent were already empty. What it can and cannot do."
date: 2026-12-03
order: 243
image: /assets/images/experimental/binance-court-order-bitcoin-23444-addresses.png
image_alt: "Binance court order served on-chain to 23,444 bitcoin addresses linked to the North Korean hack"
tags: [Binance court order, Binance hack, TraderTraitor, North Korea, ADGM Courts, bitcoin tracing, crypto recovery]
tldr:
  - "On 1 December 2026, Binance's Abu Dhabi custodian Nest Clearing and Custody served a court order on 23,444 bitcoin addresses linked to the 29 October Binance hack, using tiny bitcoin transactions as the delivery method."
  - "Galaxy Research counted 21,543 BTC on the served addresses, but 22,122 of them were already empty, and about 85 percent of the coins sit in 19 wallets the FBI flagged."
  - "The order comes from the Abu Dhabi Global Market Courts and caps the worldwide freeze at 6.5 billion dollars. It binds anyone who knowingly handles the assets, but it cannot move or freeze a single bitcoin."
  - "For exchanges, custodians and DeFi operators the practical effect is legal: once an address is on the claimant's daily Living List, touching those funds can mean contempt of court."
faq:
  - q: "What is the Binance court order?"
    a: "It is a pair of orders from the Abu Dhabi Global Market (ADGM) Courts, dated 18 November 2026, won by Nest Clearing and Custody, Binance's Abu Dhabi custodian. One is a worldwide freezing and information order capped at 6.5 billion dollars; the other is a proprietary injunction that bars anyone holding the stolen assets, or anything traced from them, from moving them."
  - q: "How did Binance serve a court order on the hackers?"
    a: "On 1 December 2026 it sent near-zero-value bitcoin transactions to 23,444 addresses. Each carried a short message in English, Chinese and Korean and a link to about 160 pages of court documents, which the court had approved as a valid way to give notice."
  - q: "How much bitcoin do the Binance hackers still hold?"
    a: "Galaxy Research's Alex Thorn counted 21,543 BTC on the served addresses before the notices went out. About 85 percent of it, 18,270 BTC, sits in 19 wallets the FBI flagged as taking funds directly from Binance's hot wallet, and Bitcoin Magazine reported those coins had not moved as of 2 December."
  - q: "Can a court order freeze bitcoin?"
    a: "No. Bitcoin has no issuer that can block an address, and only the holder of a private key can move coins. The order works by making it legally risky for exchanges, custodians and anyone else to accept or handle the traced funds."
  - q: "Who was behind the Binance hack?"
    a: "The FBI said on 31 October 2026 that North Korea was responsible and named the TraderTraitor group, which CoinDesk describes as a subunit of the Lazarus Group. TRM Labs also attributes the theft to TraderTraitor with high confidence."
  - q: "What is the deadline in the Binance court order?"
    a: "Reports differ. CoinDesk wrote that holders have 14 days to send the assets to a nominated address, while Bitcoin Magazine and Unchained reported that the judge kept a revised six-week deadline for handing over assets at the 1 December hearing."
  - q: "How much of the Binance hack has been recovered?"
    a: "Binance's barrister told the court on 1 December that about 2.86 billion dollars had been frozen or recovered, according to Bitcoin Magazine. CoinDesk had reported about 2.85 billion frozen or intercepted on 19 November."
  - q: "Why were most of the 23,444 addresses empty?"
    a: "The attackers split and moved the bitcoin after the theft, so most addresses in the trace were pass-through hops. CryptoSlate reports that the funded addresses outside the 19 FBI-flagged wallets hold 3,273 BTC that was mostly swapped through THORChain."
---

Binance just served legal papers on North Korean hackers by sending them bitcoin. On 1 December 2026, 23,444 addresses tied to the largest crypto theft on record each received a few hundred satoshis and a link to a court order.

In short: the Binance court order is a worldwide freeze and proprietary injunction from the Abu Dhabi Global Market (ADGM) Courts, won by Binance's Abu Dhabi custodian Nest Clearing and Custody against the unknown holders of about 6.3 billion dollars taken on 29 October 2026. The court let the claimant give notice through near-zero-value bitcoin transactions. The notices cannot freeze a single coin, but they make the funds legally toxic for anyone who touches them.

The theft itself is not new: it happened on 29 October, and CoinDesk first reported the freezing order on 19 November. The new development is the on-chain service, first reported on 1 December 2026 by CryptoSlate, citing Galaxy Research's Alex Thorn, and covered on 2 December by CoinDesk, Bitcoin Magazine and Unchained.

* TOC
{:toc}

## What is the Binance court order?

The Binance court order is two orders issued by the ADGM Courts, a common-law court in Abu Dhabi's financial free zone. CryptoSlate, Bitcoin Magazine and Unchained all date the orders 18 November 2026; Unchained adds that Justice William Stone made them at a private hearing on 16 November, without notice to the hackers.

- **Worldwide Freezing Injunction and Information Order.** It bars the unknown holders from dealing with the assets, worldwide, up to 6.5 billion dollars.
- **Proprietary Injunction and Delivery Up Order.** It bars anyone holding the stolen assets, or anything traced from them, from transferring, swapping or bridging them, and requires them to be handed over.

A proprietary injunction is an order that treats specific assets as belonging to the claimant, so it follows the assets into other hands. A freezing injunction targets the defendant's wealth up to a set amount. Using both is a common way to reach funds that have already moved.

Unchained reports the case number as ADGMCFI-PCA 2026-007. The claimant is represented by Gibson Dunn, and Binance barrister Charlie Falconer spoke at a hearing on 1 December, according to Bitcoin Magazine.

<figure>
  <img src="/assets/images/experimental/binance-court-order-bitcoin-23444-addresses-key-numbers.svg" alt="Three figures: 23,444 addresses served, 22,122 already empty, 21,543 BTC held by served addresses." width="1200" height="675" loading="lazy">
  <figcaption>Most served addresses were empty pass-through hops; the coins that matter sit in a small number of wallets. Data: Galaxy Research via CryptoSlate, CoinDesk, Bitcoin Magazine.</figcaption>
</figure>

## Background: the 6.3 billion dollar Binance hack

On 29 October 2026 attackers drained Binance hot wallets across several blockchains. A hot wallet is an exchange wallet whose signing keys stay online so withdrawals can be processed quickly. Binance put the loss at about 6.3 billion dollars, and CoinDesk traced about 18,270 BTC leaving its bitcoin hot wallet at 20:20 UTC in 11 transactions in block 973,732.

Binance's early account, quoted by CoinDesk, blamed a compromised DevOps engineer's laptop that gave access to a service container, which then submitted unauthorized withdrawals. Binance said it found no evidence that any private key leaked. We covered the full intrusion, from the fake job interview to the drain, in [how a fake job interview led to the 6.3 billion dollar Binance hack](/experimental/binance-hack-6-3-billion-fake-job-interview/).

### Who does the FBI blame?

On 31 October the FBI, the US Secret Service and IRS Criminal Investigation said North Korea was responsible and named the TraderTraitor group, which CoinDesk describes as a subunit of the Lazarus Group. The statement asked node operators, instant exchanges, DeFi services, analytics firms and virtual asset service providers to block transactions linked to more than 600 Ethereum addresses, just under 20 bitcoin addresses and one Solana address.

TRM Labs attributes the theft to TraderTraitor with high confidence, per CoinDesk. TraderTraitor, Lazarus Group and the other vendor names used for it refer to the same North Korean operation in this context; Binance itself has not named the attackers.

<figure>
  <img src="/assets/images/experimental/binance-court-order-bitcoin-23444-addresses-timeline.svg" alt="Timeline from the 29 October Binance hack to the 1 December on-chain court notices." width="1200" height="675" loading="lazy">
  <figcaption>The on-chain notices came 33 days after the theft and two weeks after the orders were made. Data: CoinDesk, CryptoSlate, Unchained, Bitcoin Magazine.</figcaption>
</figure>

## How was the court order served on the blockchain?

The court approved what Unchained describes as a transaction of nil value as a valid way to give notice. In practice the claimant sent the smallest amount each address type accepts, between 294 and 546 satoshis, roughly 18 to 33 cents, according to CoinDesk and Bitcoin Magazine. A satoshi is the smallest unit of bitcoin, one hundred-millionth of a coin.

### The sequence on 1 December

1. **Test batch.** At 03:03 UTC a single address paid 20 addresses, CryptoSlate reports, citing Galaxy's Alex Thorn.
2. **Mass send.** About 2 hours and 40 minutes later, 12 more transactions reached the remaining 23,424 addresses (CryptoSlate, Unchained). Bitcoin Magazine says they landed in a single block.
3. **The message.** Each notice carried the words "Please see" in English, Chinese and Korean, followed by a link. Unchained says the link opens about 160 pages of court documents on a Binance file server.
4. **The cost.** The whole run cost under 0.1 BTC including fees, about 5,800 dollars by CoinDesk's estimate.

Unchained credits an on-chain analyst known as Mononaut with first flagging the transfers. None of the sources says whether the message was written into an OP_RETURN output, the standard field for attaching data to a bitcoin transaction, so we do not assume it.

<figure>
  <img src="/assets/images/experimental/binance-court-order-bitcoin-23444-addresses-how-service-works.svg" alt="Six-step flow showing how the Binance court order was served through bitcoin transactions." width="1200" height="675" loading="lazy">
  <figcaption>Service by blockchain turns the attacker's own addresses into the mailbox. Data: Unchained, Bitcoin Magazine, CryptoSlate.</figcaption>
</figure>

### Did the notices reach everyone?

Not quite. Falconer told the court the notices had reached tens of thousands of wallets with 10 still outstanding, and Justice Stone called the gap "probably de minimis," Bitcoin Magazine reports.

CryptoSlate also says 6,165 further addresses on the claimant's list had not yet been notified, and that 342 of those hold 1,535.72 BTC between them. Bitcoin Magazine puts Gibson Dunn's Living List at about 26,000 addresses. Those numbers do not add up to the same total, and no source explains the gap.

## Where is the stolen bitcoin now?

Galaxy Research's Alex Thorn counted 21,543 BTC on the 23,444 served addresses before the notices arrived. That figure is reported identically by CryptoSlate, Bitcoin Magazine and Unchained.

| Group of addresses | Count | BTC held | Source |
|---|---|---|---|
| FBI-flagged wallets fed directly from Binance | 19 | 18,270 (about 85 percent) | Galaxy via CryptoSlate, Bitcoin Magazine |
| Other funded addresses | 1,303 | 3,273 | CryptoSlate |
| Empty when served | 22,122 | 0 | CryptoSlate, CoinDesk |
| Funded but not yet served | 342 | 1,535.72 | CryptoSlate |

The arithmetic holds: 19 plus 1,303 funded addresses is 1,322, and 23,444 minus 22,122 empty ones is also 1,322. CoinDesk puts the empty share at about 94 percent.

<figure>
  <img src="/assets/images/experimental/binance-court-order-bitcoin-23444-addresses-where-the-bitcoin-is.svg" alt="Bar chart showing most stolen bitcoin sits in 19 FBI-flagged wallets rather than thousands of small addresses." width="1200" height="675" loading="lazy">
  <figcaption>Nineteen wallets hold most of the coins; the rest is spread thin and has largely been swapped. Data: Galaxy Research via CryptoSlate.</figcaption>
</figure>

### Why have the 19 wallets not moved?

CoinDesk described them on 30 October as 17 wallets of exactly 1,000 BTC, one of 832.5 BTC and one of 437.7 BTC. Bitcoin Magazine reported they had not moved as of early 2 December, when the 18,270 BTC was worth about 1.1 billion dollars, down from about 1.4 billion at 30 October prices.

The sources do not say why the attackers are waiting. CryptoSlate notes that most of the smaller funded balances were swapped through THORChain, a cross-chain swap protocol that lets users trade native bitcoin for other assets without a central exchange.

## What can the Binance court order actually do?

It cannot freeze bitcoin. Bitcoin Magazine says plainly that the notices cannot freeze coins on their own, and CryptoSlate points out that bitcoin has no issuer able to block an address. Only the holder of the private key can move funds.

What the order changes is legal exposure for everyone else:

- **Third parties are bound.** Unchained reports that the proprietary order covers listed addresses plus a Living List published daily, and that a newly listed address binds third parties 24 hours after they get notice of it.
- **Contempt risk.** CryptoSlate says knowingly helping to breach the order could be contempt of court.
- **Good-faith exception.** Holders who receive notice must hand over the assets unless they file a sworn statement that they acquired them in good faith, according to CoinDesk and Bitcoin Magazine.
- **Enforcement abroad.** At the 1 December hearing the judge allowed Binance to seek enforcement in Singapore without coming back to Abu Dhabi, per Bitcoin Magazine and Unchained.

### The deadline: 14 days or six weeks?

The sources disagree. CoinDesk's 2 December report says holders must send the assets to a nominated address within 14 days. Bitcoin Magazine and Unchained say that at the 1 December hearing Justice Stone kept a revised six-week deadline for handing over assets, and that returned funds will be held apart from Binance's other holdings until ownership is decided. Readers relying on the deadline should check the court documents themselves.

## How does on-chain service compare with other recovery tools?

The bitcoin notices are one lever among several in this case. The others work very differently, and the comparison shows why stablecoins were frozen within hours while bitcoin needed a court.

| Recovery tool | Who acts | Effect on funds | Reported result |
|---|---|---|---|
| Stablecoin issuer freeze | Issuer, such as Tether | Blocks the token at the contract level | Tether froze more than 1.56 billion dollars (CoinDesk, 19 November) |
| US forfeiture action | Department of Justice | Seizure or restraint of identified assets | DOJ sought authority over more than 1.2 billion dollars (CoinDesk) |
| ADGM freezing and proprietary orders | Court, enforced against people and firms | Legal bar on dealing; no technical freeze | Notices served on 23,444 bitcoin addresses |
| Agreements with protocols and firms | Claimant and respondents | Voluntary returns or holds | Agreement in principle with the Arbitrum Foundation; Resolv returned assets (Bitcoin Magazine) |

In total, Binance's barrister put the amount frozen or recovered at about 2.86 billion dollars at the 1 December hearing, according to Bitcoin Magazine. CoinDesk had reported about 2.85 billion on 19 November, so little has changed in two weeks.

Unchained lists the named respondents as unknown persons plus BitGo Bank and Trust, the Arbitrum Foundation and Polygon Labs, with no wrongdoing alleged against those three. Sources also differ on scope: CoinDesk referred to 18 firms bound by the order, while Bitcoin Magazine reported orders sought against 11 defendants with agreements reached or close with five more.

## Who is affected, and how do you check exposure?

The order matters most to anyone who could end up holding traced funds: exchanges, OTC desks, custodians, payment processors, swap services and node or RPC operators.

1. **Exchanges and custodians.** Screen deposits against the FBI's published addresses and the claimant's Living List. A deposit from a listed address after the 24-hour notice window is no longer just a compliance question.
2. **Swap and bridge operators.** The proprietary order explicitly covers swapping and bridging traced assets, per Unchained. Services that routed hacker funds before the order should expect information requests.
3. **Wallet owners who received a notice by mistake.** If an address you control received one of these transactions, the safe step is legal advice, not interaction with the link. Our inference, not a claim from the sources: dust transactions with links are a familiar phishing pattern, and copycat notices are likely, so verify any court link against the ADGM Courts or published reporting before opening it.

## How do defenders detect activity around the traced funds?

The sources publish no MITRE ATT&CK mappings for the court process; the intrusion-side techniques are covered in our [Binance hack breakdown](/experimental/binance-hack-6-3-billion-fake-job-interview/). For on-chain monitoring, the useful signals are:

- **Movement from the 19 FBI-flagged wallets.** Any outbound transaction from these wallets is the event every analytics vendor will alert on. The addresses are in the FBI statement linked from CoinDesk's 31 October report.
- **Peel chains.** A peel chain sends small amounts off a large balance, hop by hop. CoinDesk traced this pattern immediately after the 29 October outflow.
- **THORChain swaps from traced addresses.** CryptoSlate reports that most of the smaller balances were swapped this way, so swaps from Living List addresses are a key indicator.
- **New addresses on the Living List.** Because new entries bind third parties after 24 hours, compliance teams should ingest the list daily rather than weekly.

## What should exchanges and crypto firms do now?

1. **Ingest the FBI address list and the Living List into deposit screening**, and log the time each address was added so you can show when notice was received.
2. **Freeze first, ask later on matches.** A held deposit can be released; a forwarded one may create contempt exposure under the proprietary order, as CryptoSlate describes.
3. **Prepare a good-faith record.** If traced funds reach you, document how and when you acquired them, since the sworn good-faith statement is the stated exception.
4. **Brief support teams on fake notices.** Customers may receive dust with links; tell them not to open links from unsolicited transactions.
5. **Keep law enforcement and issuer contacts current.** The fastest recoveries in this case came from issuer freezes within hours, not courts within weeks.
6. **Fix the root cause in your own house.** The theft started with a developer endpoint. North Korean groups keep using poisoned developer tooling, as in [PolinRider's 7,609 poisoned GitHub repositories](/experimental/polinrider-github-repositories-poisoned-north-korea/), and fake investor or recruiter approaches like the [fake VC crypto scam the FBI warned about](/experimental/fake-vc-crypto-scam-fbi-startup-founders/).

## Open questions

- **The deadline.** CoinDesk says 14 days; Bitcoin Magazine and Unchained say six weeks. The court papers would settle it.
- **The address count.** 23,444 served plus 6,165 unserved does not match a Living List of about 26,000.
- **The defendants.** CoinDesk's 18 firms and Bitcoin Magazine's 11 defendants plus five agreements do not line up, and Unchained says Circle was dropped while CoinDesk named it as bound.
- **Precedent.** None of the sources we read cites an earlier case of a court approving service through bitcoin transactions, so we make no claim about whether this is the first.
- **Enforceability.** CryptoSlate notes the hackers are unlikely to take part, and enforcement outside Abu Dhabi may depend on recognition in other courts. Singapore is the only other jurisdiction named so far.
- **The 18,270 BTC.** Nobody knows when or how the 19 wallets will move, which is the question that decides how much of the remaining value can ever be recovered.

## The bottom line

The Binance court order turned the hackers' own bitcoin addresses into a mailbox: 23,444 notices for under 0.1 BTC. It cannot stop North Korea from moving coins, but it makes every exchange, swap service and custodian that touches them a potential party to contempt. For defenders, the lesson is that recovery now runs on legal tooling as much as on-chain tracing, and compliance teams need to ingest that tooling as fast as they ingest threat intelligence.

## Sources

- [CryptoSlate: Binance uses bitcoin itself to serve North Korean hackers with a 6.5 billion dollar court order](https://cryptoslate.com/binance-uses-bitcoin-itself-to-serve-north-korean-hackers-with-a-6-5-billion-court-order/)
- [CoinDesk: Binance serves North Korean hackers a court order via 23,444 tiny bitcoin payments](https://www.coindesk.com/markets/2026/12/02/binance-serves-north-korean-hackers-a-court-order-via-23-444-tiny-bitcoin-payments)
- [Bitcoin Magazine: Binance serves bitcoin hackers a court order on-chain](https://bitcoinmagazine.com/news/binance-court-order-bitcoin-hackers)
- [Unchained via Yahoo Finance: Binance's Abu Dhabi custodian uses bitcoin blockchain to serve hack freeze orders](https://finance.yahoo.com/markets/crypto/articles/binance-abu-dhabi-custodian-uses-113027549.html)
- [CoinDesk: Binance wins 6.5 billion dollar freezing order against hackers](https://www.coindesk.com/business/2026/11/19/binance-wins-usd6-5-billion-feezing-order-against-hackers-behind-crypto-s-largest-theft)
- [CoinDesk: FBI confirms North Korea's role in Binance hack](https://www.coindesk.com/policy/2026/10/31/fbi-confirms-north-korea-s-role-in-usd6-billion-binance-hack-asks-defi-community-to-block-btc-eth-sol-addresses)
- [CoinDesk: Binance hacker splits bitcoin into 19 wallets that no one can freeze](https://www.coindesk.com/markets/2026/10/30/binance-hacker-splits-usd1-4-billion-of-bitcoin-into-19-wallets-that-no-one-can-freeze)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
