---
title: "Chrome P-256 Distrust: 1 in 4 New Certificates at Risk"
short_title: "Chrome P-256 Distrust"
description: "Chrome P-256 distrust starts 15 March 2027: CA keys on ECDSA P-256 lose trust. 27.5% of November's new certificates were signed by one. How to check yours."
date: 2026-12-04
order: 274
image: /assets/images/experimental/chrome-p-256-ca-distrust-march-2027.png
image_alt: "Chrome P-256 distrust: Chrome will stop trusting ECDSA P-256 certificate authority keys on 15 March 2027"
tags: [Chrome P-256 distrust, ECDSA P-256, secp256r1, Web PKI, TLS certificates, post-quantum cryptography, certificate authorities]
tldr:
  - "On 3 December 2026 the Chrome Security Team said that from 15 March 2027 Chrome intends to stop trusting certificate authority keys that use ECDSA P-256 (secp256r1). Sites whose chain includes one get a full-page warning."
  - "The rule targets CA keys in the chain, not the site's own key. ctlogs.dev counts 27.5% of November 2026's new certificates, about 173 million, as signed by an issuing CA with a P-256 key."
  - "Google Trust Services, ZeroSSL, SSL.com and Sectigo are the largest such issuers, per ctlogs.dev. Let's Encrypt says its ECDSA roots and intermediates already use 384-bit keys."
  - "Check every CA certificate in your chain for prime256v1, ask your CA or CDN for a P-384 or RSA chain, move your own keys to P-384 and turn on X25519MLKEM768."
faq:
  - q: "What is the Chrome P-256 distrust?"
    a: "It is a plan announced by the Chrome Security Team on 3 December 2026. From 15 March 2027 Chrome intends to stop trusting certification authority keys that use ECDSA P-256. A site whose certificate chains to such a CA will show a full-page interstitial warning until it installs a new certificate from a CA that does not use a P-256 key."
  - q: "Does Chrome's P-256 change affect my site's own ECDSA P-256 key?"
    a: "Not under the 15 March 2027 rule. Chrome's post targets CA keys in the chain. A P-256 key on your own leaf certificate is not what the date covers, although Chrome strongly encourages operators to move their own keys off P-256 as well."
  - q: "Which certificate authorities use P-256 keys?"
    a: "Chrome has not named them. A ctlogs.dev count of November 2026 certificates lists Google Trust Services, ZeroSSL, SSL.com and Sectigo as the largest issuers signing with P-256 intermediates. Sulat found Google Trust Services' WE1, Cloudflare TLS Issuing ECC CA 3 and Sectigo OV E36 in the chains it tested."
  - q: "Is Let's Encrypt affected by the Chrome P-256 distrust?"
    a: "Let's Encrypt says its ECDSA roots and intermediates already use 384-bit keys, so its ECDSA chains do not include a P-256 CA key. It still recommends that ACME clients request P-384 certificates by default and RSA certificates at 3072 bits."
  - q: "How do I check if my certificate chain uses a P-256 CA?"
    a: "Download the full chain the server sends, for example with openssl s_client -showcerts, and inspect each certificate. A certificate marked CA:TRUE whose public key curve is prime256v1 is a P-256 CA key and is what Chrome means."
  - q: "Why is Chrome distrusting P-256?"
    a: "Chrome gives no technical reason beyond acting with increased urgency. The move follows an NSA advisory calling for an immediate post-quantum transition after AI companies disclosed cryptographic discoveries. Mozilla says it understands there was a substantial classical advance against at least one widely deployed public-key system, but no break of P-256 has been published."
  - q: "Is P-256 broken?"
    a: "No public attack on P-256 has been shown. Cryptographer Filippo Valsorda reads the NSA advisory as a sign that 256-bit elliptic curves are likely broken or much weaker than thought, but that is an interpretation, and the US agencies say the advances do not present an immediate and widespread threat."
  - q: "What should replace a P-256 certificate chain?"
    a: "A classical certificate from a CA that uses P-384 or RSA keys. Chrome says ideally one that is CNSA 1.0 compliant. Post-quantum Merkle Tree Certificates are expected from early 2027 but will not be ready to fix every chain before the March deadline."
---

From 15 March 2027, Chrome plans to show a full-page warning on any HTTPS site whose certificate chain includes a certificate authority key on ECDSA P-256. More than one in four certificates issued last month were signed by exactly such a key.

The Chrome P-256 distrust was first published on 3 December 2026 by the Chrome Security Team in a short post titled "Keeping HTTPS Connections Safe in Chrome". In plain terms: Chrome will stop trusting CA keys that use the P-256 curve (also called secp256r1 or prime256v1), and sites that chain to one need a new certificate from a different CA before the deadline. The site's own key is not the target. This article explains who is affected, how to check a chain in two minutes, and what the announcement does and does not say about why.

* TOC
{:toc}

## What is the Chrome P-256 distrust?

The Chrome P-256 distrust is a planned change to which certificates Chrome accepts. Chrome's post says that as of 15 March 2027 it "intends to stop trusting" CA keys using ECDSA P-256, and that after that date users will see a full-page interstitial on sites with TLS certificates that chain to such a CA.

ECDSA is the Elliptic Curve Digital Signature Algorithm, the signature scheme most modern TLS certificates use. P-256 is the 256-bit prime curve NIST standardised for it, and the most common curve on the web. A CA key is the private key a certificate authority uses to sign the certificates it issues.

Chrome says the replacement certificate must come from a CA that does not use a P-256 key, "ideally one that is CNSA 1.0 compliant". CNSA 1.0 is the NSA's earlier Commercial National Security Algorithm suite, which lists P-384 for ECDSA, as Sulat points out from the NSA advisory's appendix. Chrome says it has already contacted every CA with an impacted key. It names none of them.

<figure>
  <img src="/assets/images/experimental/chrome-p-256-ca-distrust-march-2027-key-numbers.svg" alt="Four headline numbers: 101 days to the deadline, 27.5 percent, 173 million certificates, 8 of 39 sites." width="1200" height="675" loading="lazy">
  <figcaption>The deadline is short and the affected share of new certificates is large. Data: Chrome Security Team, ctlogs.dev, Sulat.</figcaption>
</figure>

### Key facts at a glance

| Item | Detail |
|---|---|
| Announced | 3 December 2026, Chrome Security Team |
| Effective date | 15 March 2027 (stated intention, not yet enforced) |
| What loses trust | CA keys using ECDSA P-256 (secp256r1) anywhere in the chain |
| What does not | The site's own leaf key, under this rule |
| User impact | Full-page interstitial warning in Chrome |
| Fix | New certificate from a CA without a P-256 key, ideally CNSA 1.0 (P-384) |
| Also recommended | Move server keys off P-256, enable hybrid X25519MLKEM768 |
| Longer-term plan | Post-quantum Merkle Tree Certificates, "very early next year" |

## Why is Chrome distrusting P-256 now?

Chrome's only stated reason is that it is shifting the ecosystem "at a further accelerated pace to reflect increased urgency". It does not describe an attack on P-256.

The urgency comes from the week's other announcements. The NSA published an advisory urging National Security Systems owners to accelerate an immediate transition to post-quantum cryptography, citing recent discoveries disclosed by AI companies to the US government. We covered that advisory and the reaction to it in our piece on [the NSA post-quantum warning](/experimental/nsa-post-quantum-cryptography-warning/). The joint statement from ONCD, NSA and CISA, as quoted by Cloudflare and ctlogs.dev, says the advances "do not present an immediate and widespread threat" to the cryptography in use.

### What Mozilla and Valsorda say the discovery is

Mozilla's cryptography engineers wrote on 3 December that the nature of the discoveries was not disclosed to them, but that they understand there has been "a substantial advance in classical cryptanalysis" of at least one widely deployed public-key cryptosystem. Mozilla's working assumption is a threat that is immediate but narrow, aimed at high-value targets by well-resourced state actors.

Cryptographer Filippo Valsorda read the NSA advisory line by line on 2 December. His conclusion is that 256-bit elliptic curves, meaning P-256 and Curve25519, X25519 and Ed25519, are "likely broken or significantly weaker" than believed. He bases this on the advisory telling owners to inventory any elliptic curve other than P-384 or P-521, while not calling out RSA. That is his reading, not a published attack, and Chrome does not say its date follows from it.

This is not the same story as the recent lattice papers. Valsorda calls that result "completely theoretical" and takes the NSA's continued push towards ML-KEM and ML-DSA as a sign there is no new concern about them. Our [explainer on the Anthropic lattice papers](/experimental/anthropic-lattice-cryptography-attack-ml-kem/) covers that side.

## Who is affected by the Chrome P-256 distrust?

Anyone whose certificate chain includes a CA certificate with a P-256 key. That is decided by the CA you use and, for many sites, by the CDN or hosting platform that picks the CA for you.

ctlogs.dev, a Certificate Transparency search service, counted every new TLS certificate from CAs in the CCADB database in November 2026: 629.3 million in total. It found that 64 issuing CAs with P-256 keys signed 173.2 million of them, 27.5% of the month. Certificate Transparency (CT) is the system of public, append-only logs to which CAs must submit every certificate they issue.

<figure>
  <img src="/assets/images/experimental/chrome-p-256-ca-distrust-march-2027-issuing-ca-keys.svg" alt="Bar chart of November 2026 certificates by issuing CA key, with ECDSA P-256 at 27.5 percent." width="1200" height="675" loading="lazy">
  <figcaption>More than a quarter of last month's new certificates were signed by a P-256 issuing CA. Data: ctlogs.dev.</figcaption>
</figure>

### Which CAs sign with P-256?

ctlogs.dev names Google Trust Services, ZeroSSL, SSL.com and Sectigo as the largest issuers signing with P-256 CA keys. It also notes that Google Trust Services uses RSA 2048 and P-256 intermediates, and that 72.6% of its November certificates had P-256 leaf keys.

The counts by CA and by certificate tell different stories. Mozilla says most intermediate and root certificates already use stronger algorithms such as P-384 and RSA-4096, and ctlogs.dev agrees when counting CAs. Counted by certificate, the busiest intermediates of the biggest issuers carry the weaker keys.

### Real sites in the blast radius

Sulat's JP Caparas pulled the full chains of 39 well-known sites on 4 December. Eight chained through a P-256 CA key:

| CA key above the site | Sites in Sulat's test |
|---|---|
| Google Trust Services WE1 (P-256) | bitcoin.org, Coinbase, Fastmail, Kraken, npm, Signal |
| Cloudflare TLS Issuing ECC CA 3 under SSL.com (P-256) | Visa |
| Sectigo OV E36 (P-256) | Intel |

Sulat says seven of the eight were served by Cloudflare. Its own site, news.sulat.com, was in the same position because Cloudflare's Universal SSL was set to Google as the CA. The test used one connection per site, so a site may send a different chain to Chrome, and Sulat notes it did not test Chrome itself.

### Who is likely safe

Let's Encrypt says its ECDSA roots and intermediates use 384-bit keys and its RSA roots use 4096-bit keys. A Let's Encrypt chain therefore does not include a P-256 CA key, even when the leaf is P-256. In Sulat's sample, eight other sites had P-256 leaf certificates under P-384 or RSA CAs, which the 15 March rule does not touch.

## How do you check a certificate chain for a P-256 CA?

Read every certificate the server sends and look for a CA certificate whose key is on prime256v1. That is the curve name OpenSSL prints for P-256.

<figure>
  <img src="/assets/images/experimental/chrome-p-256-ca-distrust-march-2027-check-steps.svg" alt="Six steps to check a site and remediate a P-256 CA key in its certificate chain." width="1200" height="675" loading="lazy">
  <figcaption>The check takes minutes; the fix usually depends on your CA or CDN. Based on Chrome, Mozilla, Let's Encrypt and Sulat guidance.</figcaption>
</figure>

### A quick command-line check

This saves each certificate in the chain to its own file and prints the subject, curve and CA flag:

```bash
HOST=example.com
openssl s_client -connect $HOST:443 -servername $HOST -showcerts </dev/null 2>/dev/null \
  | awk '/BEGIN CERT/{n++} n{print > ("chain" n ".pem")}'
for f in chain*.pem; do
  echo "== $f"
  openssl x509 -in "$f" -noout -subject -text | grep -E 'subject=|ASN1 OID|CA:(TRUE|FALSE)'
done
```

How to read the result:

- `ASN1 OID: prime256v1` with `CA:TRUE` is a P-256 CA key. This is what Chrome's date targets.
- `ASN1 OID: prime256v1` with `CA:FALSE` is your own leaf key. Not covered by the March rule, but worth moving.
- `ASN1 OID: secp384r1` or an RSA key on every CA certificate means the chain is clear.

### Checking at scale

For a large estate, one connection per host is not enough, because CDNs and load balancers may serve different chains to different clients. Three data sources help:

1. **Certificate Transparency.** Search CT logs for every certificate issued for your domains and note the issuing CA. A CT search shows certificates you did not request as well, which is a useful side benefit.
2. **CDN settings.** On Cloudflare, Sulat points to the Universal SSL CA setting under SSL/TLS, Edge Certificates. Sulat notes that Cloudflare's documentation lists Let's Encrypt, Google Trust Services and SSL.com as the options.
3. **ACME client configuration.** Record which CA and key type each ACME client requests. Certbot has defaulted to ECDSA P-256 for new certificates since version 2.0, per ctlogs.dev.

## What should defenders and site operators do?

Act on the chain first, because that is what breaks on 15 March. Then use the same work to get ahead of the wider post-quantum change.

1. **Inventory every public certificate chain** and flag any CA certificate on prime256v1. Include API hosts, mail servers with web front ends and anything behind a CDN, since a site can serve more than one chain.
2. **Ask your CA or CDN for a P-384 or RSA chain in writing, with a date.** Chrome says it has contacted all CAs with impacted keys, so they should already have a plan. If not, switching CA is the fallback.
3. **Move your own keys to P-384.** Let's Encrypt now recommends ACME clients request P-384 for ECDSA and 3072 bits for RSA. ctlogs.dev gives the Certbot form: renew once with `--key-type ecdsa --elliptic-curve secp384r1 --force-renewal`, and later renewals keep it. In acme.sh the option is `--keylength ec-384`, and in Caddy the global option `key_type p384`.
4. **Enable hybrid post-quantum key exchange (X25519MLKEM768).** Chrome, Mozilla and the NSA all point to it. Where it is not possible, Mozilla recommends enabling P-384 for key exchange, which even TLS 1.2 servers support.
5. **Automate renewal through ACME everywhere.** Mozilla and Let's Encrypt both say this is what lets sites swap certificates quickly in the next incident, and certificate lifetimes are shrinking anyway.
6. **Plan for Merkle Tree Certificates.** Let's Encrypt asks ACME clients to add support for profiles, ML-DSA and landmark relative certificates.

### Watch the other 15 March changes

DigiCert's trust calendar, cited by Sulat, lists the same date for two more Chrome changes: removal of client authentication from public TLS certificates and the next cut in certificate lifetimes. ctlogs.dev says no certificate issued from March 2027 can last more than 100 days. Teams fixing chains should handle all three at once.

## How does this compare with earlier crypto transitions?

The web has changed its keys before, and it was slow. Mozilla recalls that TLS once accepted 512-bit RSA keys, with the minimum rising to 1,024 bits in 2012 and 2,048 bits in 2014. ctlogs.dev found that the shift from RSA to ECDSA, with no deadline at all, took almost twelve years: ECDSA first passed 1% of new certificates in September 2014, and RSA fell below half only in June 2026.

The difference this time is a fixed date and a browser enforcing it. Here is how the main players lined up on 3 December:

| Organisation | Position on P-256 in the Web PKI | Date |
|---|---|---|
| Chrome | Distrust P-256 CA keys; full-page warning | 15 March 2027 |
| Mozilla | Evaluating interim steps away from P-256; will coordinate with CAs first | No date |
| Let's Encrypt | ECDSA roots and intermediates already P-384; recommends P-384 leaf keys | MTCs aimed for early February 2027 |
| Cloudflare | Moves its fully post-quantum target from 2029 to 2027; first MTCs early 2027 | Does not mention Chrome's date |
| NSA | Inventory curves other than P-384 or P-521; use RSA 3072 or P-384 for roots as a stopgap | Immediate |

<figure>
  <img src="/assets/images/experimental/chrome-p-256-ca-distrust-march-2027-timeline.svg" alt="Timeline from the NSA advisory in December 2026 to Chrome's P-256 CA distrust on 15 March 2027." width="1200" height="675" loading="lazy">
  <figcaption>The interim fix has to land before post-quantum certificates are widely available. Data: NSA, Chrome, Mozilla, Let's Encrypt, Cloudflare, ctlogs.dev.</figcaption>
</figure>

### Why not jump straight to post-quantum certificates?

Because they are not ready for the public web. ctlogs.dev notes that an ML-DSA-44 public key is 1,312 bytes and its signature 2,420 bytes, against about 65 and 72 bytes for P-256. A plain swap would add kilobytes to every handshake, which is why Chrome backs Merkle Tree Certificates, where a CA signs a batch once and the browser checks a short proof. Mozilla says there is no publicly trusted post-quantum CA yet. Until there is, the March fix is a classical P-384 or RSA chain.

## It is not a break, and it is not the whole fix

Three points get lost in the coverage.

First, nobody has published an attack on P-256. Chrome cites urgency, Mozilla describes a classical advance against "at least one" system without naming it, and the US agencies say there is no immediate and widespread threat. Treat Valsorda's reading as informed expert inference.

Second, moving a CA off P-256 does not protect past traffic. Encryption and authentication are separate jobs, as Cloudflare explains: a broken certificate key lets an attacker impersonate a server from then on, while recorded traffic is protected only by the key exchange. Sites still on plain X25519 or P-256 key exchange are exposed to "harvest now, decrypt later" regardless of their certificate.

Third, the CT logs themselves sign with P-256. ctlogs.dev counted 55 usable and 25 qualified Chrome-listed logs on 3 December, all signing their timestamps with ECDSA P-256 keys. Chrome's post does not say how that will be handled.

## What is still unknown?

- **Which CAs Chrome means.** Chrome has not published a list of affected CA certificates, so operators must check chains themselves.
- **What the discovery is.** No source has described the cryptanalytic result, its cost or whether it affects P-256 specifically.
- **Whether Apple and Microsoft follow.** Neither root program has announced a matching date in the sources we read. Mozilla has a plan but no date.
- **Leaf keys and X25519.** Chrome only "strongly encourages" moving server keys off P-256 and sets no date. If Valsorda is right about 256-bit curves, X25519 key exchange is next.
- **Whether 15 March holds.** Chrome describes the date as an intention. The CAs it contacted may push back, or the date could move earlier if attacks improve.

## The bottom line

Chrome has given the web 101 days to remove P-256 CA keys from certificate chains, and ctlogs.dev's data shows that touches more than a quarter of new certificates. The fix is ordinary: a P-384 or RSA chain from your CA, P-384 for your own keys, and hybrid post-quantum key exchange. Check your chain this week, because the hard part is waiting on your CA or CDN, not the command line.

## Sources

- [Keeping HTTPS Connections Safe in Chrome, Chrome Security Team, 3 December 2026](https://blog.google/security/keeping-https-connections-safe-in-chrome/)
- [Accelerating our post-quantum transition, Mozilla, 3 December 2026](https://blog.mozilla.org/en/mozilla/post-quantum-transition/)
- [Cryptographic Algorithm Plans and Recommendations, Let's Encrypt, 3 December 2026](https://letsencrypt.org/2026/12/03/crypto-algorithms)
- [Project Quantum Leap: Cloudflare will be fully post-quantum in 2027, Cloudflare, 3 December 2026](https://blog.cloudflare.com/project-quantum-leap/)
- [What to Make of the NSA Advisory, Filippo Valsorda, 2 December 2026](https://words.filippo.io/nsa-advisory/)
- [Post-quantum TLS: nine in ten new certificates use P-256 or RSA-2048, ctlogs.dev](https://ctlogs.dev/blog/post-quantum-tls-certificates)
- [Chrome plans to stop trusting P-256 certificate authorities, Sulat, 4 December 2026](https://news.sulat.com/2026/12/04/chrome-p256-ca-keys/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
