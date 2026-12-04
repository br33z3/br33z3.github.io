---
title: "Operation Silent Payout: $265K Stolen Without a Zero-Day"
short_title: "Silent Payout"
description: "Operation Silent Payout, exposed by Hunt.io on 3 December 2026, pushed 49 payouts worth CLP 249 million (about USD 265,000) through a Chilean payment rail."
date: 2026-12-04
order: 291
image: /assets/images/experimental/operation-silent-payout-hunt-io-payment-fraud.png
image_alt: "Operation Silent Payout summary card showing 49 fraudulent payouts worth about 265,000 US dollars"
tags: [Operation Silent Payout, Hunt.io, payment fraud, Latin America, SMS gateways, open directories, threat intelligence]
tldr:
  - "Operation Silent Payout is a payment fraud campaign that Hunt.io published on 3 December 2026. Its researchers rebuilt it from three open directories that one operator left exposed on two VPS servers between late May and early September 2026."
  - "Hunt.io says the operator used a stolen mutual-TLS client certificate to push 49 accepted payouts, CLP 249 million or about USD 265,000, through a live Chilean payment rail to 44 companies. Acceptance is not proof that every payout settled."
  - "The access came from ordinary weaknesses: a test Flask secret key on an SMS gateway, reused credentials, old Nacos and Grafana bugs, Log4Shell probing and a sandbox flag that skipped an IP allow-list. Hunt.io notes that none of it needed a zero-day."
  - "Targets spanned at least nine countries, eight in Latin America plus Greece. Hunt.io shared its findings with national CERTs before publication and names no threat group."
faq:
  - q: "What is Operation Silent Payout?"
    a: "Operation Silent Payout is the name Hunt.io gave to a financially motivated fraud campaign it published on 3 December 2026. One operator abused SMS gateways, phishing, identity systems and payment infrastructure across at least nine countries, and pushed 49 accepted payouts worth CLP 249 million through a Chilean payment rail."
  - q: "How much money was stolen in Operation Silent Payout?"
    a: "Hunt.io counts 49 accepted payouts totalling CLP 249,000,000, about USD 265,000, sent to 44 beneficiary companies. It stresses that acceptance shows the instructions entered the payment rail, not that each one cleared final settlement."
  - q: "Who is behind Operation Silent Payout?"
    a: "Hunt.io does not name a group or a country. It links all three open directories to a single operator based on shared tooling and reused credentials, and lists the operator's identity as unknown."
  - q: "Which countries were targeted by Operation Silent Payout?"
    a: "Hunt.io names Chile, Argentina, Colombia, Peru, Brazil, Mexico, Uruguay and Honduras, plus Greece through a gaming company that operates there. Chile is the centre of the campaign and the only country where a theft is confirmed."
  - q: "How did Hunt.io find Operation Silent Payout?"
    a: "Its AttackCapture service indexed three open directories, web folders served without authentication, on two VPS hosts. Together they held 2,236 files, including the operator's scripts, logs, stolen keys and Telegram bots."
  - q: "Did Operation Silent Payout use a zero-day?"
    a: "No. Hunt.io says none of the chains needed one. The operator used a test secret key left in production, reused credentials, exposed internal services with 2021 CVEs, a Log4Shell probe and business logic flaws."
  - q: "How can banks and payment firms defend against attacks like Operation Silent Payout?"
    a: "Use unique secret keys per environment, mask OTP codes when they are stored, require a second approval channel for payout APIs that a replayed SMS code cannot satisfy, rotate gateway credentials after any developer-portal compromise, and keep test flags from reaching live payment paths."
  - q: "What are the indicators of compromise for Operation Silent Payout?"
    a: "Hunt.io lists the open directory hosts 45.142.141[.]207 and 206.206.103[.]117, the phishing origin 82.29.129[.]5, the fake Correos de Chile domain correos[.]cl-app[.]beer and the ProxiWare proxy host proxy[.]proxiware[.]com, along with four 2021 CVEs."
---

A single fraud operator moved CLP 249 million, about USD 265,000, out of a Chilean company through a real payment rail, and the evidence came from the operator's own server. Hunt.io found the scripts, logs and stolen keys sitting in three open web directories that anyone could browse.

Operation Silent Payout is a payment fraud campaign that threat intelligence company Hunt.io published on 3 December 2026 and that Security Affairs reported on 4 December. Hunt.io says one unnamed operator abused SMS gateways, phishing, government identity systems and payment infrastructure across at least nine countries, then used a stolen mutual-TLS certificate to push 49 accepted payouts to 44 companies. In Hunt.io's own words, "None of it needed a zero-day."

This article explains what Operation Silent Payout is, how the attack paths worked at a conceptual level, who was exposed, what defenders should look for, and what the report leaves open.

* TOC
{:toc}

## What is Operation Silent Payout?

Operation Silent Payout is a financially motivated campaign centred on Chile and reconstructed by Hunt.io from material the attacker left online. The report's full title describes payment fraud across Latin America and beyond, and a quarter-million-dollar theft.

Hunt.io's disclosure note says it shared the findings with the relevant national CERTs before publication, so those teams could notify affected organisations. A CERT is a national computer emergency response team.

The report does not name a threat group, a country of origin or a person. It ties everything to one operator because the same tools, forged sessions and reused credentials appear across all three directories.

### How was it discovered?

Hunt.io's AttackCapture service crawls the internet for open directories. An open directory is a web folder served without authentication, so its file listing is visible to anyone. Attackers often use them to stage tools and forget to lock them down.

AttackCapture captured three such directories on two VPS hosts between late May and early September 2026:

| Host and port | Hosting provider (per Hunt.io) | Captured | Files | Size |
|---|---|---|---|---|
| 45.142.141[.]207:8000 | Materialism s.r.l. (AS39287), Lund, Sweden | 29 May 2026 | 56 | 520 KB |
| 206.206.103[.]117:80 | VIRTUA SYSTEMS SAS (AS197959), San Francisco | 30 July 2026 | 1,201 | 335 MB |
| 206.206.103[.]117:7777 | Same host | 5 September 2026 | 979 | 411 MB |

That is 2,236 files in 20 subdirectories. They included Python scripts, Telegram bot code, logs, stolen signing keys and the operator's own notes.

<figure>
  <img src="/assets/images/experimental/operation-silent-payout-hunt-io-payment-fraud-open-directories.svg" alt="Bar chart of files recovered from the three Operation Silent Payout open directories" width="1200" height="675" loading="lazy">
  <figcaption>Most of the evidence came from one host, which the operator kept using for months. Data: Hunt.io.</figcaption>
</figure>

## When did Operation Silent Payout first become public?

Operation Silent Payout was first reported on 3 December 2026 by Hunt.io in its blog post on the campaign. Security Affairs covered it on 4 December, and aggregators such as Mallory listed it the same day. No earlier public report of the campaign appears in the sources reviewed for this article.

The activity itself is older. Hunt.io dates the payouts to July 2026, with the first directory captured in May and the last in September.

<figure>
  <img src="/assets/images/experimental/operation-silent-payout-hunt-io-payment-fraud-timeline.svg" alt="Timeline of Operation Silent Payout from the first open directory in May 2026 to publication in December" width="1200" height="675" loading="lazy">
  <figcaption>The payouts ran in July; the public report arrived about four months later. Data: Hunt.io, Security Affairs.</figcaption>
</figure>

## How did the Operation Silent Payout attack work?

Hunt.io describes five chained attack paths rather than one exploit. The common thread is that the operator collected secrets, sessions and one-time codes from many places, then combined them until one path reached real money. The walk-through below stays at the level of what happened, not how to repeat it.

<figure>
  <img src="/assets/images/experimental/operation-silent-payout-hunt-io-payment-fraud-attack-paths.svg" alt="Six-stage chain from exposed tooling and forged sessions to 49 accepted payouts" width="1200" height="675" loading="lazy">
  <figcaption>Each stage relied on a configuration or credential mistake, not on new malware or a new vulnerability. Data: Hunt.io.</figcaption>
</figure>

### Step 1: taking over bulk-SMS gateways

A bulk-SMS gateway is a service that banks, pension funds and retailers use to send text messages, including one-time passwords (OTPs). Whoever can read a gateway's message log can read the codes.

Hunt.io says the operator got into three Chilean SMS gateways:

- On the first, a Flask web app ran with a hardcoded secret key named secret_key_test, plus a separate JWT secret. With those, the operator forged admin sessions and bypassed the masking that normally hides message bodies. Hunt.io says the forged session was valid until 2030 and that this gateway exposed at least 10 named institutions. A stolen staff password was also used.
- On the second, the report describes a wrapper around a Tomcat health page and a planted command-execution helper.
- On the third, a stolen SSH password for a jump host and MongoDB credentials.

A script called sms_watch.py pulled the three gateways into one feed, so OTPs for many organisations landed in one place.

### Step 2: phishing and identity abuse

The operator also ran a phishing kit that posed as Correos de Chile, the Chilean postal service, on the domain correos[.]cl-app[.]beer. A bot connected to the kit's admin feed relayed captured card details and OTPs to Telegram.

Hunt.io found tooling aimed at Chile's government identity systems, including ClaveÚnica, the national digital identity login, and a civil-registry lookup. It labels that tooling "deployed, use unverified": the code existed, but no log shows how often it ran.

### Step 3: reused credentials and old bugs

Hunt.io's key takeaways state that credential reuse enabled lateral access across multiple organisations. The report describes the operator moving through data orchestration, ticketing, collaboration and payment-processor environments with the same credentials.

It also found exploit attempts against internet-facing services that were never patched:

| CVE | Product | What the bug does | Status in the report |
|---|---|---|---|
| CVE-2021-29441 | Nacos | Authentication bypass | Targeted, exploitation not confirmed |
| CVE-2021-43798 | Grafana | Arbitrary file read | Targeted, exploitation not confirmed |
| CVE-2021-39226 | Grafana | Snapshot authentication bypass | Targeted, exploitation not confirmed |
| CVE-2021-44228 | Log4j (Log4Shell) | Remote code execution via JNDI lookup | Live callback seen three times, no shell caught |

Log4Shell is the 2021 Log4j flaw that lets a crafted string make a Java server fetch code from an attacker. Hunt.io says the operator's LDAP server received three real lookups, but the four listeners waiting for a reverse shell never received a connection, and the target is unknown.

### Step 4: test environments that reached production

Several paths ran through test systems that were connected to live ones. Hunt.io describes impersonation in a payment processor's certification identity server, followed by attempts against the production server through rotating proxies, with no surviving log of the result.

The clearest example is a Chilean payments platform where, according to the operator's own notes, a "sandbox": true flag skipped the IP allow-list for live transfers. A sandbox flag should only route a request to a test system. Here it switched off a production control.

### Step 5: the payout run

The theft itself used signing material from one victim, a Chilean logistics and e-commerce company. Hunt.io says the operator recovered the company's Rails secret_key_base, which signs session cookies, and its mutual-TLS client certificate and private key. Mutual TLS (mTLS) is a setup where the client also proves its identity with a certificate, and payment APIs often trust it as strong authentication.

With that certificate, a Telegram-controlled bot sent payout instructions. Hunt.io logged 54 attempts, of which 49 returned HTTP 200 with transaction IDs, starting on 24 July 2026. Two were for CLP 7,000,000 and 47 for CLP 5,000,000, several within the same second. The money went to 44 small and mid-sized Chilean companies in construction, retail, logistics and services.

<figure>
  <img src="/assets/images/experimental/operation-silent-payout-hunt-io-payment-fraud-stats.svg" alt="Four key figures from Operation Silent Payout: 265,000 dollars, 49 payouts, 44 beneficiaries, 39 bots" width="1200" height="675" loading="lazy">
  <figcaption>A short burst of identical payouts was enough to move a quarter of a million dollars. Data: Hunt.io.</figcaption>
</figure>

## What tools did the operator use?

The kit was mostly small scripts glued together through Telegram, not a commercial malware family.

- **39 Telegram bot variants.** The payroll bot alone went through 16 versions. Hunt.io says access was limited to two authorised Telegram accounts.
- **OTP relay bots** that pushed codes from the SMS gateways and the phishing kit to the operator.
- **otp_interceptor.py**, which polled a monitoring platform every 15 seconds for OTP headers and tried to replay them against a payroll approval endpoint. Hunt.io found 78 captures but no successful replay.
- **Forged credentials**: the Flask key, a JWT secret, the Rails secret_key_base, OAuth client secrets and the mTLS certificate.
- **ProxiWare**, a residential rotating proxy service. Hunt.io says outbound fraud traffic ran through it on ports 10001 to 24999.

## Who was affected by Operation Silent Payout?

Hunt.io names Chile, Argentina, Colombia, Peru, Brazil, Mexico, Uruguay and Honduras, plus Greece through a gaming company with operations in Greece and Brazil. Security Affairs summarised this as nine Latin American countries; Hunt.io's own key takeaways say eight in Latin America plus Greece.

The organisations named in the report include payment processors, digital wallets, banks, SMS gateways, a postal service lure and government identity services. Being named does not mean money was lost. Hunt.io marks most chains outside Chile as attempted, weaponised or with an unconfirmed outcome. The only confirmed theft is the Chilean payout run.

### How to check your exposure

You are in the risk group if any of these apply:

- You run or rely on a bulk-SMS provider for OTPs and cannot confirm how it stores message bodies.
- Your payout or transfer API trusts an mTLS certificate or an SMS OTP as the final approval.
- Internet-facing Nacos or Grafana instances are still on 2021-era versions.
- Your test, certification or sandbox environments share credentials or network paths with production.
- Any Flask, Rails or JWT secret in production was copied from a template or test config.

## How to detect Operation Silent Payout activity

Hunt.io does not publish a separate detection rule set or file hashes. Its indicators and behaviours still give defenders a starting point. The full table is in the [Hunt.io report](https://hunt.io/blog/operation-silent-payout-payment-fraud-latin-america).

### Indicators published by Hunt.io

| Type | Indicator | Role |
|---|---|---|
| IPv4 | 45.142.141[.]207 | Open directory, port 8000 |
| IPv4 | 206.206.103[.]117 | Open directories, ports 80 and 7777 |
| IPv4 | 82.29.129[.]5 | Origin of the Correos de Chile phishing server |
| Domain | correos[.]cl-app[.]beer | Correos de Chile phishing lure |
| Infrastructure | proxy[.]proxiware[.]com | Rotating proxy used for fraud traffic |

Blocking ProxiWare outright may catch legitimate users of the same service, so treat it as a hunting lead rather than a hard block.

### Behaviours and log sources

- **Payment API logs:** bursts of payouts with round, identical amounts to many new beneficiaries within seconds. That pattern is the most direct signal in this case.
- **Certificate use:** the same mTLS client certificate used from new IP ranges, residential proxies or outside business hours.
- **SMS gateway audit logs:** admin sessions with no matching login event, sessions with very long expiry dates, or bulk exports of message bodies.
- **Identity provider logs:** impersonation events in certification or test realms, and token requests to production from the same sources.
- **Web server and WAF logs:** requests for the Nacos and Grafana CVE paths, and JNDI strings in headers that indicate Log4Shell probing.
- **Cloud logs:** calls to the instance metadata service from orchestrators or BI tools that have no reason to make them.

### MITRE ATT&CK techniques in the report

Hunt.io maps the activity to these techniques:

| Tactic | Technique |
|---|---|
| Reconnaissance | T1595 Active Scanning |
| Resource Development | T1587.001 Develop Capabilities: Malware |
| Initial Access | T1190 Exploit Public-Facing Application |
| Credential Access | T1552.001 Credentials in Files |
| Credential Access | T1606 Forge Web Credentials |
| Defense Evasion | T1090 Proxy |
| Defense Evasion | T1562.007 Disable or Modify Cloud Firewall (business logic bypass) |
| Collection | T1114 and T1056.004 (SMS interception) |
| Exfiltration | T1041 Exfiltration Over C2 Channel (Telegram relay) |
| Impact | T1657 Financial Theft |
| Execution | T1610 Deploy Container, T1053 |

## How to mitigate the risk

Hunt.io gives nine recommendations. Ordered here by how directly they would have stopped the confirmed theft:

1. **Add an independent second approval for payouts.** A replayed SMS OTP or a stolen client certificate should never be enough on its own to release money.
2. **Never ship test secret keys.** Give every environment a unique, high-entropy Flask, Rails and JWT secret, and rotate it whenever exposure is possible.
3. **Mask OTPs when they are stored,** not only when they are shown in an admin console.
4. **Revalidate privilege claims server-side.** A signed token that says the user is an admin should be checked against a system of record.
5. **Rotate payment gateway credentials,** including SWIFT and ISO 20022 OAuth secrets, after any sign of a developer-portal or collaboration-tool compromise.
6. **Patch or isolate Nacos and Grafana** against the 2021 CVEs, and keep them off the internet.
7. **Lock down cloud metadata access** with IMDSv2 and a hop limit of 1, and audit which internal tools can reach it.
8. **Rotate orchestrator database credentials** on a schedule and keep them out of plaintext connection strings.
9. **Restrict untrusted procedural languages** on Postgres instances that weaker application tiers can reach.

To these, add one lesson from the sandbox bypass: test flags must never change security controls on a production path. Review code paths where a "sandbox" or "test" parameter skips allow-lists or approvals.

## How does it compare with other recent fraud operations?

Operation Silent Payout is the third fraud operation in two weeks exposed because the attackers left their own workspace or infrastructure visible. Our earlier coverage of the [Godfather Tech Android fraud kit](/experimental/godfather-tech-android-fraud-kit-flying-eagle/) and the [ICU phishing campaign against 170 US banks](/experimental/icu-phishing-campaign-818-fake-bank-sites/) describes the other two.

| | Operation Silent Payout | Godfather Tech kit | ICU phishing campaign |
|---|---|---|---|
| Researcher | Hunt.io | CloudSEK | KELA |
| First reported | 3 December 2026 | 26 November 2026 | 25 November 2026 |
| How it was found | Three open directories | Exposed development workspace | Origin servers and infostealer logs |
| Main target | Payment rails, SMS gateways, identity | Android banking app users | US banks and credit unions |
| Method | Stolen keys, forged sessions, OTP theft | Malicious app with fake screens | Fake bank login sites |
| Confirmed loss | CLP 249 million accepted | Not published | Not published |
| Attribution | Single unnamed operator | Chinese-speaking Telegram seller | Unnamed operator, shared with police |

The difference is that Silent Payout did not need victims to install anything or type a password into a fake site for the theft that succeeded. It went after the back end: the gateways, keys and APIs that banks and merchants trust. That makes it closer to the secret-harvesting in [React2Keys](/experimental/react2keys-react2shell-credential-theft/) than to classic banking malware.

## What is still unknown?

Hunt.io is careful to separate confirmed outcomes from capability. Several things remain open:

- **Settlement.** The 49 payouts were accepted by the provider. Hunt.io says that confirms entry into the payment rail, not final settlement.
- **Identity tooling.** No log shows how many times the ClaveÚnica command ran.
- **Production identity bypass.** No output log confirms whether the attempts against the processor's production identity server worked.
- **OTP replay.** The interceptor captured 78 codes, but the logs show no successful replay and the payroll bot shows no confirmed approvals.
- **Other countries.** Transfers in Colombia, Peru, Mexico, Argentina and Brazil are marked as attempted or capability-confirmed, with outcomes unconfirmed.
- **The operator.** Hunt.io lists the identity as unknown, and this article does not speculate.
- **Country count.** Hunt.io says eight Latin American countries plus Greece; some coverage says nine Latin American countries.

## The bottom line

Operation Silent Payout shows that a quarter of a million dollars can leave a company through its own trusted payment channel without any new exploit. A test key, a reused password, an unmasked OTP and a stolen certificate were enough.

For banks, payment processors and anyone who sends money by API, the takeaway is to stop treating a certificate or an SMS code as the last line of defence, and to check that nothing labelled "test" can touch production.

## Sources

- [Hunt.io: Operation Silent Payout, payment fraud across Latin America and beyond (3 December 2026)](https://hunt.io/blog/operation-silent-payout-payment-fraud-latin-america)
- [Security Affairs: Operation Silent Payout, hackers steal $265,000 through legitimate payment systems (4 December 2026)](https://securityaffairs.com/204654/cyber-crime/operation-silent-payout-hackers-steal-265000-through-legitimate-payment-systems.html)
- [Mallory: Operation Silent Payout steals $265,000 through Latin American payment systems](https://mallory.ai/stories/01a241d2-4719-7b06-a141-ec51e3ac65d7)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
