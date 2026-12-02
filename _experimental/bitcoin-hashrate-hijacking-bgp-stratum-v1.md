---
title: "Bitcoin Hashrate Hijacking: One Fake Route, 1.9 EH/s"
short_title: "Hashrate Hijacking"
description: "Bitcoin hashrate hijacking via a forged BGP route diverted up to 1.9 EH/s from 1,600 mining sites on Stratum V1. How it worked and how to detect it."
date: 2026-12-02
order: 231
image: /assets/images/experimental/bitcoin-hashrate-hijacking-bgp-stratum-v1.png
image_alt: "Bitcoin hashrate hijacking through a forged BGP route that redirected Stratum V1 miners to a fake pool"
tags: [Bitcoin hashrate hijacking, BGP hijack, Stratum V1, Stratum V2, Braiins, RPKI, cryptocurrency mining security]
tldr:
  - "Braiins disclosed on 25 November 2026 that a forged BGP route sent Bitcoin miners on plain-text Stratum V1 to a fake pool server, which passed their work to an attacker's account at another pool."
  - "Episodes grew from 120-400 sites and under 175 PH/s in Latin America (7-12 November) to 1,050-1,600 sites and up to 1.9 EH/s, mostly in Europe, on 20 November."
  - "Miners saw normal hashrate and temperatures. The pool dashboard showed zero, and share difficulty jumped far above anything the real pool sets."
  - "The fix is Stratum V2 or TLS on firmware that verifies certificates, with no plain-text backup pools, plus RPKI route origin validation on the network side."
faq:
  - q: "What is Bitcoin hashrate hijacking?"
    a: "Hashrate hijacking means a third party diverts a miner's proof of work before it reaches the miner's chosen pool and collects the credit and payout. In the November 2026 campaign Braiins described, this was done by rerouting internet traffic to a fake pool server."
  - q: "How did the BGP hijack against Bitcoin miners work?"
    a: "Someone announced a /24 route inside the pool provider's /20 block. Routers prefer the more specific route, so miners connecting to the pool's normal address reached an impostor server instead. DNS was never changed."
  - q: "Which pool was hit by the hashrate hijack?"
    a: "Braiins did not name the pool whose addresses were hijacked or the pool that received the diverted work. It said other large pools' Stratum endpoints were also targeted and that Braiins Pool itself was not breached."
  - q: "How much Bitcoin did the attackers steal?"
    a: "No source gives a figure for the November 2026 campaign. Braiins published hashrate and site counts but no estimate in dollars or bitcoin."
  - q: "Is Stratum V1 safe to use?"
    a: "Braiins says any miner on plain-text Stratum V1 is a target on any pool, because V1 does not encrypt traffic or prove the server is the real pool. It recommends Stratum V2, or Stratum V1 over TLS on firmware that validates certificates."
  - q: "How do I know if my miners were hijacked?"
    a: "Compare the hashrate your miners report with what the pool credits; a gap is the main sign. Also look for share difficulty above your pool's maximum and for mass disconnects in the same second followed by reconnects to the same address."
  - q: "Would RPKI have stopped the Bitcoin BGP hijack?"
    a: "Braiins says turning on RPKI route origin validation would have prevented the attacks on a network that did it. It also tells pools to announce a /24 with a matching ROA limited to that length."
  - q: "Is this the same as the Luxor hashrate attack?"
    a: "No. Luxor reported in mid-November that hashrate was redirected through its Commander fleet software. Braiins described a routing attack, and Decrypt noted the two firms described different mechanisms."
---

For a few minutes at a time, more than a thousand Bitcoin mining sites worked for someone else, and none of their machines noticed. The rigs showed normal hashrate and normal temperatures. Only the pool dashboard showed zero.

In short: Bitcoin hashrate hijacking is the theft of a miner's work on its way to the pool. On 25 November 2026, Braiins, the Prague-based mining pool and firmware company, disclosed a campaign that used a forged BGP route to send miners on unencrypted Stratum V1 to a fake pool server. At its peak on 20 November, up to 1.9 EH/s from 1,050-1,600 sites per episode was diverted to an attacker's account at another pool.

This article explains how the BGP hijack worked, who is exposed, how to detect it, and what miners, pools, firmware makers and network operators should change. It is based on the Braiins security alert, which first reported the campaign on 25 November 2026, and on coverage by TechTimes, Decrypt, Hardware Busters and Chip Dispatch.

* TOC
{:toc}

## What is Bitcoin hashrate hijacking?

Hashrate is the amount of hashing work a miner does, measured here in petahashes (PH/s) and exahashes per second (EH/s); 1 EH/s is 1,000 PH/s. Miners send that work to a pool as "shares", and the pool pays them according to the shares it credits.

Hashrate hijacking means a third party steals that proof of work before it reaches the pool, then takes the credit and the payout. Braiins described the risk in an April 2020 blog post and warned that it can go unnoticed for a long time, because a careful attacker might take only 1% or 2%.

The November 2026 campaign was not careful in that way. It took everything from the affected sites for minutes or hours at a time, and it used the internet's routing system to do it.

## Who discovered the hashrate hijack and when?

Braiins published its alert, "SECURITY ALERT: Bitcoin Hashrate Hijacking Detected on Stratum V1", on 25 November 2026. It says it had already noticed strange events and started investigating when, in early November, miners reported share difficulty in the hundreds of millions.

Logs from three Antminer S19 machines in Brazil showed the same pattern: the pool connection dropped, the miner reconnected to the same hostname and IP address, and difficulty climbed in steps to 536,870,912. Braiins says its pool-side records for the previous 30 days contain no difficulty that high.

<figure>
  <img src="/assets/images/experimental/bitcoin-hashrate-hijacking-bgp-stratum-v1-timeline.svg" alt="Timeline of the November 2026 hashrate hijack from the first Latin American episodes to the Braiins alert" width="1200" height="675" loading="lazy">
  <figcaption>The campaign moved from Latin America to Europe and grew in under two weeks. Data: Braiins.</figcaption>
</figure>

### Timeline of the campaign

| Date (2026) | What happened, according to Braiins |
|---|---|
| Early November | Miners report share difficulty in the hundreds of millions |
| 7-12 November | 19 episodes, mostly Brazil and Argentina; 120-400 sites and 36-174 PH/s each, lasting 1.5 minutes to 3 hours |
| 16 November | One 3-minute episode in Brazil captured packet by packet by a Brazilian miner with self-built monitoring |
| 20 November | 4 episodes, mostly Europe; 1,050-1,600 sites and 0.6-1.9 EH/s each, lasting 6 to 49 minutes |
| 20 November, evening | The provider blocks the network that propagated the forged route; it has not returned |
| 22 November | Some other address blocks still receive forged announcements |
| 20 and 23 November | Braiins tests seven firmware implementations in its lab |
| 25 November | Alert published; Braiins OS 26.11 and an SV2 proxy released |

Braiins says the first Latin American wave "is not confirmed in the same detail yet", so the 7-12 November numbers rest on less evidence than the 20 November ones.

## How did the BGP hijack work?

The Border Gateway Protocol (BGP) is how networks on the internet tell each other which IP addresses they can reach. When two routes cover the same address, routers prefer the more specific one, meaning the route for the smaller block.

According to Braiins, the pool's network provider announced a block of 4,096 addresses (a /20). Someone announced a block of 256 addresses (a /24) inside it that contained the pool's Stratum address. Routers that accepted the forged route sent miners' traffic to the attacker instead of the pool.

<figure>
  <img src="/assets/images/experimental/bitcoin-hashrate-hijacking-bgp-stratum-v1-attack-chain.svg" alt="Six-step flow from a forged BGP route to shares credited in the attacker's pool account" width="1200" height="675" loading="lazy">
  <figcaption>No miner, pool or DNS record was breached; the attack lived entirely in routing and the unauthenticated protocol. Data: Braiins.</figcaption>
</figure>

### Why route monitoring stayed quiet

The forged route listed the real owner of the address block as its origin. Braiins says alerts that fire on a change of origin network would not catch this. The owner of the hijacked block confirmed to Braiins that it never announced the route and that the diverted connections never reached its network.

### What the miners saw

Every affected miner got a TCP reset on its pool connection in the same second. Within a second it reconnected to the same hostname and IP, but now reached a different server. In the 16 November capture, Braiins says two servers answered on the same IP, and the second was "six network hops closer".

That fake server accepted any username and password. It handed out real jobs from another large public pool and credited the resulting shares to the attacker's own worker account there. Braiins says that pool "was not part of the attack" and does not name it.

When an episode ended, a second reset sent the miners back to the real pool, and hundreds of sites returned in the same second. On the real pool's side, the sessions simply timed out more than two minutes after the miners had left.

### Why Stratum V1 made it possible

Stratum V1 is the protocol most miners use to talk to pools. It sends data in plain text and does not prove that the server is the real pool. So a miner that reaches the right IP address has no way to tell it is talking to an impostor. Braiins puts it bluntly: "Any miner on plain Stratum V1 is a target, on any pool."

## How big was it?

The diverted hashrate grew from under 175 PH/s to 1.9 EH/s in two weeks, according to Braiins. Affected miners ran at least 12 firmware types across hundreds of networks.

<figure>
  <img src="/assets/images/experimental/bitcoin-hashrate-hijacking-bgp-stratum-v1-hashrate-growth.svg" alt="Bar chart comparing diverted hashrate per episode in the Latin American and European waves" width="1200" height="675" loading="lazy">
  <figcaption>The largest 20 November episode diverted roughly eleven times the hashrate of the largest early-November one. Data: Braiins.</figcaption>
</figure>

Braiins reads the early, smaller episodes as a trial run: "We interpret this as testing the waters." It also says forged routes hit other large pools' Stratum endpoints, and that "the data does not suggest that mining was the only target in every case", since those address blocks host thousands of unrelated services.

### How much was stolen?

Nobody has said. Braiins published no figure in dollars or bitcoin, and none of the coverage reviewed for this article adds one. Because the work was relayed to a third pool, the payout depends on how that pool credited the attacker's account, which is not public.

## Who is affected and how to check your exposure

Anyone whose miners connect to a pool over plain `stratum+tcp://` is exposed, whatever the pool. That includes backup pool entries: Braiins saw one stock miner fail over to a backup on a different address, then switch back to the hijacked primary two minutes later.

### Firmware is part of the problem

Braiins tested seven firmware implementations on 20 and 23 November. Braiins OS 26.11 rejected every bad certificate. Two other widely used firmwares offered TLS but accepted invalid certificates, and the rest had no TLS for third-party pools. Braiins did not name the two.

That matters because encryption without verification does not help here. As Braiins says, "TLS without verification gives the miner an encrypted connection to the thief."

### Pools are part of the problem too

On 23 November Braiins checked the public endpoints of the largest pools and found that most offered only plain-text Stratum V1. If your pool has no TLS or Stratum V2 endpoint, you cannot fix this from the miner side alone.

Quick exposure checklist:

- List every pool URL configured on every machine, including backups.
- Flag any `stratum+tcp://` entry.
- Check whether your firmware validates TLS certificates and hostnames, not just whether it offers TLS.
- Ask your pool whether it offers a TLS-only port or Stratum V2.

## How do you detect a hashrate hijack?

The main sign is a gap between the hashrate your miners report and the hashrate the pool credits. During the attack, miners looked healthy while the pool showed zero.

<figure>
  <img src="/assets/images/experimental/bitcoin-hashrate-hijacking-bgp-stratum-v1-detection-signals.svg" alt="Four detection figures comparing real and fake pool share difficulty and handshake latency" width="1200" height="675" loading="lazy">
  <figcaption>Share difficulty far above the pool maximum and a suspiciously fast handshake both pointed to the fake server. Data: Braiins.</figcaption>
</figure>

Indicators Braiins lists:

| Signal | What Braiins observed |
|---|---|
| Share difficulty | Steps up to 536,870,912, and 2,147,483,640 in one log; Braiins Pool never sets more than 16,777,216 |
| Handshake latency | About 30 ms from Brazil to the fake server, versus about 280 ms to the real pool |
| Disconnects | Mass TCP resets in the same second, then reconnects to the same hostname and IP |
| Authentication | Fake server accepted any username and password |
| Whatsminer log | The line `JSON-RPC unexpected mining.configure value: subscribe-extranonce` on every fake-server connection; it can also appear with real pools |
| Pool side | Many clients across many networks timing out in the same minute and returning in the same second |

### Route monitoring for pools

Braiins tells pools to check their own address blocks in RIPE RIS or RouteViews, which are public archives of BGP announcements, for anything since 1 November. Look for more-specific prefixes and for unexpected networks next to your provider in the route path. An origin-change alert alone will miss this attack.

The sources publish no IP addresses, ASNs or other network indicators, and Braiins does not map the activity to MITRE ATT&CK.

## How to stop it: mitigation steps

Braiins gives separate advice for each group. In priority order:

### Miners and hosting providers

1. Ask your pool for a TLS or Stratum V2 endpoint today. If it has none, use a proxy or encrypted tunnel, or move to a pool that does.
2. Delete every `stratum+tcp://` entry, backups included.
3. Use Stratum V2 (`stratum2+tcp://` with the pool's public key in the URL) or TLS (`stratum+ssl://`, sometimes written `stratum+tls://`) only on firmware that refuses bad certificates.
4. Alert on share difficulty above your pool's maximum and on gaps between reported and credited hashrate.
5. On Braiins OS, note that "the upgrade alone changes nothing": after moving to 26.11 you still have to change the pool URLs. On 26.10 and older, use only Stratum V2 URLs.
6. If your machines cannot validate certificates, Braiins offers a free SV2 proxy for Linux, or Windows through WSL, which it calls a first release.

### Pools

1. As a stop-gap, open a TLS-only port with a publicly trusted certificate.
2. Add Stratum V2 support.
3. Audit route announcements for your addresses since 1 November.
4. Ask your hosting or DDoS provider to announce a /24 containing the Stratum endpoint, with a matching RPKI ROA limited to that length.

### Firmware makers and network operators

1. Firmware makers should verify certificates and hostnames by default, ship current root certificates, implement Stratum V2 with pool key validation, and never fall back to plain text silently.
2. Network operators should turn on RPKI route origin validation.

RPKI (Resource Public Key Infrastructure) lets an address owner publish a signed Route Origin Authorization (ROA) that says which network may announce its prefix and how specific that announcement may be. Route origin validation is a router dropping announcements that contradict it. Braiins says this "would have prevented the attacks on your network".

### How Stratum V2 helps

In Stratum V2, the last part of the pool URL is the pool's public key, and the miner drops any server that cannot prove it holds the matching private key. Braiins's 2020 post adds that V2 connections use authenticated encryption, so the work cannot be read or redirected in transit.

## How does it compare with earlier hashrate thefts?

This is not the first time someone has stolen mining work, but it differs from the most recent case in method.

| | SecureWorks case (2014) | Luxor Commander (Nov 2026) | Braiins BGP campaign (Nov 2026) |
|---|---|---|---|
| Method | BGP routing trick | Hashrate redirected through Luxor's Commander fleet software | Forged more-specific BGP route plus fake Stratum V1 server |
| Scale | About $83,000 in mining rewards (Braiins) | Just over a dozen client accounts (Luxor, per TechTimes) | Up to 1,600 sites and 1.9 EH/s per episode |
| Victim-side fix | Not stated in sources | Luxor patched in two hours and will repay clients | Stratum V2 or verified TLS, RPKI |

TechTimes, citing Sophos, adds that the 2014 attacker ran for four months across 51 networks at 19 ISPs. Third-party estimates of 64,000 machines and 13 EH/s for the Luxor case circulated, but TechTimes notes Luxor has not confirmed them. Decrypt says Luxor tied its incident to AI-assisted attacks and that the two firms described somewhat different mechanisms.

Theft against crypto users usually targets keys and wallets, as in the [$6.3B Binance hack through a fake job interview](/experimental/binance-hack-6-3-billion-fake-job-interview/) or the [Electrum-LTC fee bump exploit](/experimental/electrum-ltc-exploit-fee-bump-litecoin-theft/). Hashrate hijacking is different: nothing in the victim's wallet changes. The loss is income that never arrives.

## The catch: what it is not, and what remains unknown

It is not a breach of Braiins Pool. Braiins says the attack "didn't breach Braiins Pool or the miners' infrastructure", and pool balances were not touched. It is also not a DNS attack; hostnames resolved normally.

The sources leave important gaps:

- **Who did it.** Braiins does not name or attribute the attacker.
- **Which pools and networks.** Braiins names no hijacked pool, relay pool, provider, propagating network or ASN.
- **How much money.** No dollar or bitcoin figure exists for this campaign.
- **Whether it is over.** Braiins says the route has not returned since 20 November but calls it "still a live threat". Chip Dispatch and Cryptonomist described the campaign as still active when they published.
- **Exact dates.** Coverage disagrees on Luxor's date (14 or 15 November), and Chip Dispatch's claim that the 20 November wave was "sixfold to thirtyfold larger" does not appear in the Braiins alert.
- **A puzzling line.** In its encryption section, Braiins writes that the attacker "does not earn any bitcoin", yet elsewhere it says the shares went to the attacker's account. The alert does not resolve this.

## What this means next

Two things changed in November. The attack grew more than tenfold in hashrate within two weeks, and it reached Europe after starting in Latin America. Braiins's warning that plain Stratum V1 is a target "on any pool" means every operator still using it carries the same exposure, whatever pool it uses.

The fixes are not new. Braiins has pushed Stratum V2 since 2020, and RPKI has existed for years. What is new is evidence that someone is using the gap at scale.

## The bottom line

A single forged route was enough to put more than a thousand mining sites to work for someone else, with no malware and no breach. The defence is to stop trusting the network path: use Stratum V2 or TLS that verifies certificates, delete plain-text backups, and watch for any gap between what your miners report and what your pool credits.

## Sources

- [Braiins: SECURITY ALERT, Bitcoin Hashrate Hijacking Detected on Stratum V1](https://braiins.com/blog/bitcoin-hashrate-hijacking-unencrypted-stratum-v1)
- [Braiins: Hashrate Robbery, Stratum V2 Fixes This (and More) (2020)](https://braiins.com/blog/hashrate-robbery-stratum-v2-fixes-this-and-more)
- [TechTimes: Bitcoin hashrate hijacked at 1,000+ sites, Braiins says](https://www.techtimes.com/articles/331579/20261126/bitcoin-hashrate-hijacked-1000-sites-braiins-says-rigs-looked-healthy-pool-credited-zero.htm)
- [Decrypt: Another Bitcoin mining firm flags hashrate hijacking attacks](https://decrypt.co/383999/another-bitcoin-mining-firm-hashrate-hijacking-attacks)
- [Hardware Busters: Forged BGP route diverted up to 1.9 EH/s from Bitcoin miners](https://hwbusters.com/news/forged-bgp-route-diverted-up-to-1-9-eh-s-from-bitcoin-miners-and-their-rigs-never-noticed/)
- [Chip Dispatch: BGP hijacks diverted up to 1.9 EH/s from Bitcoin miners](https://chipdispatch.com/articles/bgp-hijacks-diverted-up-to-1-9-eh-s-from-bitcoin-miners-braiins-says)
- [The Cryptonomist: Bitcoin mining hijacking attack exploits BGP route flaws](https://en.cryptonomist.ch/2026/11/26/bitcoin-mining-hijacking-attack/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
