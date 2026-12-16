---
title: "Redsys Cyberattack: 500,000 Cards, or 3 Million?"
short_title: "Redsys Cyberattack"
description: "Redsys cyberattack: Spain's card gateway says 500,000 card numbers with CVV codes were taken on 30 November. Bank sources say up to 3 million. What to do."
date: 2026-12-16
order: 430
image: /assets/images/experimental/redsys-cyberattack-500000-cards-3-million.png
image_alt: "Redsys cyberattack summary card: 500,000 cards confirmed, up to 3 million claimed"
tags: [Redsys cyberattack, Redsys data breach, payment card security, web skimming, Spain, e-commerce security, third-party risk]
tldr:
  - "Redsys, the card processing platform owned by Spanish banks, confirmed on the night of 14 December 2026 that card numbers, expiry dates and CVV codes of about 500,000 cards were exposed through its e-commerce payment gateway."
  - "Redsys says it detected and neutralised the incident on 30 November, Cyber Monday. The story was first reported by El Confidencial on 14 December, two weeks later."
  - "Only cards typed in by hand during online purchases are affected, per Redsys: 397,000 Spanish and 103,000 foreign. In-store payments, Bizum, saved cards, Apple Pay and Samsung Pay are not."
  - "El Confidencial, citing bank sources, puts the figure at 2 to 3 million cards and says banks blocked EUR 200 to 300 million in fraud attempts. Redsys denies the higher count and says no fraud is linked so far."
faq:
  - q: "What happened in the Redsys cyberattack?"
    a: "An unauthorised party extracted card data from part of Redsys's e-commerce payment gateway. Redsys says it detected and neutralised the incident on 30 November 2026 and disclosed it on 14 December, after El Confidencial reported it."
  - q: "How many cards were affected by the Redsys data breach?"
    a: "Redsys says about 500,000: 397,000 issued by Spanish banks and 103,000 issued abroad. El Confidencial, citing bank sources, reports 2 to 3 million. Redsys denies the higher figure."
  - q: "What card data was stolen from Redsys?"
    a: "The full card number, expiry date and CVV security code of cards typed in manually during online purchases. Redsys says cardholder names were not included, while El Confidencial suggested they may have been."
  - q: "Are Bizum and in-store card payments affected by the Redsys attack?"
    a: "No, according to Redsys. Payments at physical card terminals, Bizum transfers, purchases with saved cards and Apple Pay or Samsung Pay payments were not affected."
  - q: "How do I know if my card is affected by the Redsys breach?"
    a: "There is no public list or lookup tool. Ask your bank directly, because card replacement is not automatic and each bank decides how to inform its customers. Turn on transaction alerts and check statements since late November."
  - q: "Why did Redsys wait two weeks to disclose the cyberattack?"
    a: "Redsys says disclosing earlier would have helped criminals attempt fraud and that measures it took lowered the risk, citing the GDPR exemption in Article 34(3)(b). Xataka notes the data protection authority can still require notification."
  - q: "Who is behind the Redsys cyberattack?"
    a: "No attacker has been named and no group has claimed it in the sources reviewed. Redsys has not said how the intruder got in, and the forensic investigation is ongoing."
  - q: "What is Redsys?"
    a: "Redsys is the card payment processing company used by most Spanish banks, with Santander, BBVA and CaixaBank holding 75 percent of its capital. It processes card payments for shops in person and online."
---

Somebody spent the busiest shopping weekend of the year copying Spanish card numbers together with their three-digit security codes. The platform they hit, Redsys, sits behind most card payments in Spain, and it stayed silent for two weeks.

In short: the Redsys cyberattack is a breach of the e-commerce payment gateway run by Redsys, the processor owned by Spain's banks, in which card numbers, expiry dates and CVV codes of about 500,000 cards were extracted on or before 30 November 2026. It was first reported on 14 December 2026 by El Confidencial, and Redsys confirmed it that night. Redsys says 500,000 cards; bank sources quoted by El Confidencial say 2 to 3 million.

* TOC
{:toc}

## What is the Redsys cyberattack?

The Redsys cyberattack is what Redsys called a possible unauthorised extraction of information from a small part of its online payment gateway. The data taken is the trio needed for most online purchases: full card number, expiry date and CVV.

Only cards that shoppers typed in by hand on merchant payment pages are affected, according to Redsys. Its statement, reported by elDiario.es, Infobae and The Next Web, says these were not affected:

- payments at physical card terminals in shops;
- Bizum transfers;
- online purchases with a card already saved at the merchant;
- Apple Pay and Samsung Pay payments (named by Infobae and Libre Mercado).

Redsys says it has found no fraud linked to the incident. Bank sources quoted by El Confidencial describe something different, covered below.

### What is Redsys?

Redsys is the card processing company that most Spanish banks rely on. elDiario.es reports that Santander, BBVA and CaixaBank together hold 75 percent of its capital, and Xataka cites an October 2025 European Central Bank report saying every large Spanish bank outsources card issuing and processing to it.

The scale is large. Xataka cites Redsys's website figure of more than 3.2 billion e-commerce operations in 2025, and ATLABYTE, citing Redsys, gives about 1.6 million merchants and about 21.5 billion transactions a year. A payment gateway is the service that takes card details from a shop's checkout and passes them to the banks for approval, so a flaw there touches many shops at once.

<figure>
  <img src="/assets/images/experimental/redsys-cyberattack-500000-cards-3-million-key-figures.svg" alt="Four figures from the Redsys breach: 500,000 cards, 397,000 Spanish, 103,000 foreign, 14 days" width="1200" height="675" loading="lazy">
  <figcaption>By Redsys's own count, one in five exposed cards was issued outside Spain, and disclosure came two weeks after detection. Data: Redsys statement via elDiario.es, Xataka and The Next Web.</figcaption>
</figure>

## When did the Redsys breach happen?

Redsys says it detected and neutralised the incident on 30 November 2026, which was Cyber Monday. El Confidencial places the window wider, between Black Friday on 27 November and 30 November, according to elDiario.es. A Redsys spokesperson limited it to the 30th.

The public learned about it two weeks later. El Confidencial broke the story on Monday 14 December, and Redsys published its statement that night. Libre Mercado had its report online at 23:17 and Ara's English edition at 23:59 the same day.

| Date | Event | Source |
|---|---|---|
| 27 Nov 2026 | Black Friday; start of the window reported by El Confidencial | elDiario.es |
| 30 Nov 2026 | Redsys detects and neutralises the incident | Redsys statement |
| 30 Nov onward | Redsys notifies regulators; dates not disclosed | Xataka |
| 14 Dec 2026 | El Confidencial reports the attack | elDiario.es, Libre Mercado |
| 14 Dec 2026, night | Redsys confirms about 500,000 cards | elDiario.es, Ara |
| 15 Dec 2026 | Explainers on what to do; banks tighten checks | elDiario.es, Infobae, Xataka |

<figure>
  <img src="/assets/images/experimental/redsys-cyberattack-500000-cards-3-million-timeline.svg" alt="Timeline of the Redsys cyberattack from Black Friday on 27 November to disclosure on 14 December" width="1200" height="675" loading="lazy">
  <figcaption>The intrusion fell on the busiest online shopping days of the year; cardholders heard about it only after a newspaper did. Data: El Confidencial via elDiario.es, Redsys statement and Libre Mercado.</figcaption>
</figure>

## How many cards were affected: 500,000 or 3 million?

Redsys says about 500,000 cards, split into 397,000 issued by Spanish entities and 103,000 issued abroad. It describes that as about 0.34 percent of the cards on its platform, though sources word the denominator differently: Ara says the domestic network, while ATLABYTE and Libre Mercado say all payment instruments Redsys operates.

El Confidencial reported a much larger number. After checking with two directly affected entities, it put the count at three million cards, according to elDiario.es. Xataka and The Next Web describe the El Confidencial bank sources as saying two to three million. Redsys denies the higher figure.

IBTimes offers one possible reading of the gap: that three million may be the number of cards used in the period rather than the number exposed. That is the outlet's own explanation and is not attributed to Redsys or a bank.

<figure>
  <img src="/assets/images/experimental/redsys-cyberattack-500000-cards-3-million-disputed-count.svg" alt="Bar chart comparing Redsys's 500,000 card count with bank-source estimates of 2 and 3 million" width="1200" height="675" loading="lazy">
  <figcaption>The highest estimate is six times the official count, and nobody has published data that settles it. Data: Redsys statement; El Confidencial bank sources via Xataka and elDiario.es.</figcaption>
</figure>

### Were names stolen too?

Redsys says no. Infobae and Libre Mercado report that cardholder names were not part of the data. Xataka notes El Confidencial suggested names were taken as well. Without names, some fraud is harder, but many online shops do not check the name against the card.

## How did the attackers get in?

Nobody has said. elDiario.es points out that the Redsys statement does not explain how the attack happened, and says the forensic investigation will take a long time. No vulnerability, stolen credential or third-party supplier has been named.

The only technical analysis comes from outside. Rafael López of Check Point, quoted by elDiario.es, argues that the theft of CVV codes is itself a clue. Card rules forbid storing the CVV after a payment is approved, he notes, so the codes were most likely captured as shoppers typed them.

He gives two possibilities. Malicious code could have been injected into the page where card details are entered, or the gateway's own code could have been altered so that payment data went to a third party as well as to Redsys. Both are forms of web skimming: an attack, also called formjacking or Magecart, in which an attacker injects code into a website to copy what users type into a form and send it to a server the attacker controls.

<figure>
  <img src="/assets/images/experimental/redsys-cyberattack-500000-cards-3-million-skimming-hypothesis.svg" alt="Four-step flow of the web skimming hypothesis for the Redsys cyberattack" width="1200" height="675" loading="lazy">
  <figcaption>This is one expert's reading of why CVV codes were taken, not a finding from Redsys. Hypothesis by Check Point's Rafael Lopez via elDiario.es.</figcaption>
</figure>

That reading fits the details Redsys did give: only manually typed cards are affected, while saved cards and wallet payments, where no CVV is typed, are not. But it remains a hypothesis until Redsys or investigators publish findings.

### Who is behind it?

No attacker has been named and no group has claimed the attack in any source reviewed for this article. López says the lack of visible sales on criminal forums does not prove the data was not sold. Treat any claim linking a specific group to this breach as unverified.

## Has the stolen data been used for fraud?

The two sides disagree here too. Redsys says it has identified no fraudulent transactions tied to the incident.

El Confidencial, citing bank sources, reports that banks blocked fraudulent payment attempts worth between EUR 200 million and 300 million, as relayed by Xataka. Redsys has not confirmed that figure.

What is confirmed is the defensive reaction. Redsys says it applies stricter anti-fraud rules to the affected range of cards, requiring a second verification on the cardholder's phone or blocking suspicious transactions, according to Infobae and Libre Mercado. elDiario.es reports that some banks blocked suspicious charges and, in some cases, blocked legitimate customer payments along with them. IBTimes reports that some customers were told their cards might need renewing.

One loose end: Iberia's payment page had a problem on the Monday night of the disclosure. Xataka says no link to the breach has been confirmed.

## Why did Redsys wait two weeks?

Redsys gives two reasons. It cites security criteria: publishing earlier would have told criminals what was exposed and helped them attempt fraud, according to elDiario.es and Infobae. It also cites Article 34(3)(b) of the GDPR, which exempts a company from telling individuals when later measures mean the high risk is no longer likely to materialise.

Xataka questions that reading. It notes the threshold is stricter than simply reducing risk, and that under Article 34(4) the supervisory authority can still require the company to notify people. Banking sources told elDiario.es they waited until the scope of affected cards was known and security was reinforced.

Neither Redsys nor the banks have said when the banks were informed.

### Which authorities were notified?

Redsys says it notified the Bank of Spain, the Spanish Data Protection Agency (AEPD), the National Centre for the Protection of Critical Infrastructure (CNPIC) and the Cybersecurity Coordination Office, per elDiario.es, Infobae and El Confidencial Digital. An earlier elDiario.es piece lists the National Cryptologic Centre instead of the last two. Xataka notes none of these bodies had made a public statement.

## How does Redsys compare with British Airways and Cleverbridge?

Card breaches that include the CVV are rarer and more damaging than ordinary data leaks, because number, expiry and CVV are enough for most online fraud. Two earlier cases help put Redsys in context.

| | British Airways (2018) | Cleverbridge (2026) | Redsys (2026) |
|---|---|---|---|
| Type of target | Airline website and app | Software reseller | National card processor |
| How data was taken | 22 lines of skimming JavaScript | Not disclosed | Not disclosed; skimming suggested by an expert |
| Cards or people | 429,612 people (ICO) | Not disclosed | 500,000 (Redsys) or 2-3 million (bank sources) |
| CVV taken | About 244,000 customers | Yes, in some cases | Yes |
| Detection and disclosure | Public statement 7 Sep 2018 | Detected 4 Nov 2026 | Detected 30 Nov, disclosed 14 Dec 2026 |
| Outcome | GBP 20 million ICO fine, Oct 2020 | Investigation | Investigation |

The British Airways breach, as summarised on Wikipedia, began with a supplier employee's stolen login without multi-factor authentication, followed by skimming code on the BA site that sent payment data to an attacker-controlled site. For the Cleverbridge case, see our breakdown of [the Cleverbridge breach and why CVV codes were reachable](/experimental/cleverbridge-data-breach-cvv-codes/).

The difference with Redsys is the position in the chain. BA and Cleverbridge are merchants. Redsys is the shared layer behind thousands of merchants, so one compromise reaches cards from every bank that uses it, including 103,000 foreign-issued ones. That is the same shape as the [Ryanair breach through payment firm Apexx](/experimental/ryanair-data-breach-apexx-575000-passengers/), where the brand customers knew was not the one that was hacked.

## Who is affected and how do you check?

If you typed your card details by hand into an online checkout in Spain around 27 to 30 November 2026, your card may be in scope. Cards issued abroad can be affected too if they were used with a merchant on Redsys's gateway.

There is no public list or lookup tool, elDiario.es reports. Card replacement is not automatic: each bank decides how to inform its customers, so you may need to ask. Signs that you are in scope:

- your bank contacted you about the incident, or asked you to confirm payments by phone;
- a legitimate online payment was unexpectedly blocked after 30 November;
- you see small unfamiliar charges since late November, which fraudsters often use to test a card.

## What should cardholders do now?

1. **Ask your bank directly** whether your card is in the affected range, and request a replacement if it is. A new number makes the stolen data worthless.
2. **Turn on transaction notifications** in your banking app, as Redsys recommends, and check statements back to late November, including small amounts (advice from Xataka and FACUA via elDiario.es).
3. **Ignore messages about the breach.** Redsys warns that criminals may send texts or emails asking you to replace your card or click a link. Contact your bank only through its app or official phone number, and never share codes or passwords.
4. **Report unknown charges at once** and block the card in the app if you can. elDiario.es notes you have up to 13 months to dispute a charge, and banks must generally refund by the end of the next business day.
5. **Remember the low-value gap.** Infobae notes that EU rules let payments under EUR 30 go through without extra verification, and Xataka notes that strong authentication may not apply at merchants outside the European Economic Area.

## What should merchants and payment teams do?

The sources publish no indicators of compromise or MITRE ATT&CK techniques for this incident. Detection here means watching your own payment pages and your provider, using the skimming hypothesis as the threat to test for.

### Detection

- **Payment page integrity:** monitor every script that loads on checkout and payment pages, and alert on new or changed scripts.
- **Outbound requests:** watch for payment pages calling domains that are not your gateway or analytics providers; a Content Security Policy in report mode gives you that log for free.
- **Fraud signals:** a rise in card-not-present fraud reports clustered on customers who bought between 27 and 30 November is the clearest sign your checkout was in the affected path.
- **Provider notices:** confirm you receive Redsys and acquirer bulletins, since merchants have not been told how many shops were involved.

### Mitigation, in priority order

1. Use hosted payment pages or tokenised saved cards where possible, so card data never passes through your own scripts.
2. Lock down payment page scripts with a strict Content Security Policy and Subresource Integrity, which makes injected code fail to load.
3. Require multi-factor authentication for every admin and supplier account that can change checkout code, the gap behind the BA breach.
4. Apply strong customer authentication to all card payments you can, including low-value ones, while the affected range is in circulation.
5. Prepare a customer message that says what you will never ask for, before phishing based on this breach reaches your users.

For another example of a shared supplier turning one breach into many, see the [Optimizely supply chain attack that reached 178 brands](/experimental/optimjack-optimizely-supply-chain-attack/).

## What is still unknown?

- **Entry point.** Redsys has not said how the attacker got in or which part of the gateway was hit.
- **Real scale.** 500,000 from Redsys against 2 to 3 million from bank sources, with no public data to settle it.
- **Fraud.** Redsys reports none; El Confidencial reports EUR 200 to 300 million in blocked attempts.
- **Window.** 30 November according to Redsys, 27 to 30 November according to El Confidencial.
- **Names.** Redsys says no; El Confidencial suggested yes.
- **Merchants.** No count of affected shops, and no named bank has said how many of its cards it replaced.
- **Attacker.** No name, no claim, no data sale seen.

## The bottom line

The Redsys cyberattack put card numbers and CVV codes of at least 500,000 cards in criminal hands during Black Friday week, and Spain learned about it from a newspaper two weeks later. The official count and the bank-source count differ by up to six times, and the method is still unknown. If you paid online in Spain in late November, ask your bank about your card rather than waiting to be told.

## Sources

- [elDiario.es: What we know about the Redsys cyberattack and what to do (Spanish)](https://www.eldiario.es/tecnologia/ciberataque-redsys-no-comunico-si-tarjeta-afectada_1_13737392.html)
- [elDiario.es: Cyberattack on Redsys steals data of at least half a million cards (Spanish)](https://www.eldiario.es/economia/ciberataque-plataforma-pagos-redsys-roba-datos-tres-millones-tarjetas-credito-espanolas_1_13736423.html)
- [Xataka: Redsys acknowledges a cyberattack that exposed at least 500,000 cards (Spanish)](https://www.xataka.com/seguridad/redsys-confirma-ciberataque-unas-500-000-tarjetas-bancarias-potencialmente-afectadas-espana)
- [Infobae: Redsys cyberattack exposed data of 500,000 cards on 30 November (Spanish)](https://www.infobae.com/espana/2026/12/15/un-ciberataque-a-redsys-expuso-los-datos-de-500000-tarjetas-bancarias-el-pasado-30-de-noviembre/)
- [The Next Web: Cyberattack on Spain's Redsys exposes data from 500,000 bank cards](https://thenextweb.com/news/redsys-cyberattack-500000-bank-cards)
- [Libre Mercado: Redsys cyberattack on Black Friday exposes 500,000 cards (Spanish)](https://www.libertaddigital.com/libremercado/2026-12-14/un-ciberataque-a-redsys-en-el-black-friday-expone-los-datos-de-500-000-tarjetas-7505548/)
- [Ara: Redsys detects a fraud attempt on 500,000 cards](https://en.ara.cat/economy/redsys-the-network-that-banks-use-detects-fraud-attempt-500-000-cards_1_5943387.html)
- [IBTimes: Cyberattack exposes data from 500,000 cards](https://mx.ibtimes.com/redsys-cyberattack-card-data-exposed-5669)
- [ATLABYTE: Spanish payment processor Redsys reports data breach](https://atlabyte.com/en/news/spanish-payment-processor-redsys-reports-data-breach-affecting-500000-cards)
- [El Confidencial Digital: Redsys cyberattack (Spanish)](https://www.elconfidencialdigital.com/seguridad/ciberataque-redsys-44-bancos-hackeados-tenia-fallos-seguridad-corregir/202612151900001510931.html)
- [Wikipedia: British Airways data breach](https://en.wikipedia.org/wiki/British_Airways_data_breach)
- [Wikipedia: Web skimming](https://en.wikipedia.org/wiki/Web_skimming)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
