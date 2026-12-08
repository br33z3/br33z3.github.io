---
title: "NHN PAYCO Data Breach: 6 Million Exposed via Cloud Hack"
short_title: "NHN PAYCO Breach"
description: "NHN PAYCO data breach: 5.7 million users and 360,000 merchants exposed after attackers used an NVIDIA GPU driver flaw to break into NHN Cloud."
date: 2026-12-08
order: 341
image: /assets/images/experimental/nhn-payco-data-breach-nhn-cloud-gpu-driver-hack.png
image_alt: "NHN PAYCO data breach summary card: 6.06 million members exposed after the NHN Cloud intrusion"
tags: [NHN PAYCO data breach, NHN Cloud, South Korea, cloud security, GPU driver vulnerability, data breach, incident response]
tldr:
  - "NHN PAYCO, the South Korean mobile payment service, said on 8 December 2026 that personal data of about 5.7 million individual members and 360,000 merchant members (about 6.06 million in total) was leaked."
  - "NHN Cloud treats the leak as fallout from an intrusion into its Gwangju National AI Data Center, where an attacker exploited an NVIDIA GPU driver vulnerability to reach a container from about 05:25 on 29 November."
  - "PAYCO says names, addresses, phone and account numbers were encrypted and the keys were not taken, but birth dates, gender, nationality and CI (connecting information) were stored in plain text. Logins, passwords and card data were not leaked."
  - "NHN Cloud asked customers to look for traffic to 84.32.70[.]155 and 66.165.226[.]43. Which GPU driver flaw was used is still unknown."
faq:
  - q: "Was PAYCO hacked?"
    a: "Yes. NHN PAYCO said on 8 December 2026 that malware installed by an unauthorised party leaked personal data of about 5.7 million individual members and 360,000 merchant members. NHN Cloud says the leak is damage from an intrusion into its Gwangju data center."
  - q: "What data was leaked in the PAYCO breach?"
    a: "For individuals: encrypted names, addresses, mobile numbers and account numbers, plus encrypted resident registration numbers and ID card images for some. Dates of birth, gender, nationality and CI were not encrypted, and for some users employer, source of funds and transaction purpose were also exposed in plain text."
  - q: "Were PAYCO passwords or card numbers stolen?"
    a: "NHN PAYCO says login IDs, passwords, payment passwords and card information were not leaked, and that the encryption keys for the encrypted fields were not taken either. That is the company's finding so far, and the investigation is ongoing."
  - q: "How do I check if my PAYCO data was leaked?"
    a: "PAYCO says it is sending text messages to affected members with the leaked items and protection steps, and that users can check on the PAYCO website and app. It has also set up a dedicated desk for damage reports."
  - q: "What happened at NHN Cloud?"
    a: "NHN Cloud said an external party gained unauthorised access and installed malware, starting with an NVIDIA GPU driver vulnerability used to break into a container in its Gwangju data center. It blocked attacker IP addresses, disabled a compromised management tool's API, isolated nodes and revoked leaked privileges."
  - q: "Which NVIDIA vulnerability was used in the NHN Cloud hack?"
    a: "It has not been disclosed. BleepingComputer notes five high-severity NVIDIA GPU display driver flaws published on 30 September 2026, including CVE-2026-47597, but says the vulnerabilities used against NHN Cloud remain unknown."
  - q: "Are other NHN Cloud customers affected?"
    a: "NHN says it is still checking the scale of damage to other customers and affiliates and is sending separate notices to affected customers. NHN Cloud has more than 7,200 customers, but no other affected customer has been named."
  - q: "Is the PAYCO breach linked to the NHN Dooray and NHN KCP incidents?"
    a: "Korean outlets list them as a run of incidents at NHN affiliates: Dooray on 12 November and KCP on 17 November, before the Cloud and PAYCO breaches. No source says they share an attacker or an entry point."
---

A flaw in a graphics card driver ended with the personal data of about six million people walking out of a payment app. NHN PAYCO, one of South Korea's best-known mobile wallets, said on 8 December 2026 that its members' data was taken, and its sister company NHN Cloud says the attacker came in through the cloud first.

The NHN PAYCO data breach exposed personal data of about 5.7 million individual members and 360,000 merchant members after an attacker broke into NHN Cloud's Gwangju data center through an NVIDIA GPU driver vulnerability and installed malware. The cloud intrusion was first made public in an NHN Cloud notice on 6 December 2026, reported by BleepingComputer on 7 December; PAYCO disclosed its own leak on 8 December, as reported by the Korea Herald, Korea JoongAng Daily and EDAILY. Nobody has been named as the attacker.

* TOC
{:toc}

## What is the NHN PAYCO data breach?

The NHN PAYCO data breach is the theft of member data from PAYCO, the simple-payment and digital wallet service run by NHN PAYCO, a unit of the Korean internet group NHN. According to the Korea Herald, the company said the leak was caused by malware installed by an unauthorised user.

It is the downstream half of a two-part incident. The upstream half is the NHN Cloud breach, an intrusion into the cloud provider that hosts PAYCO's infrastructure. Asia Economy quotes NHN Cloud as saying it regards the PAYCO leak as damage from the Gwangju data center intrusion. Korean media call the two events the NHN Cloud hacking (NHN클라우드 해킹) and the PAYCO leak (페이코 유출); they are one chain.

### Who is NHN PAYCO?

NHN PAYCO operates the PAYCO app, used for payments, points and money transfers, and signs up merchants who accept it. That is why the breach has two populations: individual members who pay, and merchant members who get paid. CEO Jeong Seung-gyu posted an apology on the PAYCO homepage, according to Asia Economy and The Public.

### What is NHN Cloud?

NHN Cloud is the group's public cloud business. BleepingComputer reports it has more than 7,200 domestic and international customers, including the Bank of Korea, Coupang, HYBE and several government organisations. None of those has been reported as affected. Asia Economy describes the breached site as the Gwangju National AI Data Center, which NHN Cloud operates.

## How did the attackers get in?

The attackers got in through a GPU driver. A GPU driver is the kernel-level software that lets an operating system, and the containers running on it, use a graphics processor; because it runs with high privileges, a bug in it can let code inside a container reach the machine underneath.

According to EDAILY, citing NHN Cloud, the first intrusion attempt came at about 05:25 on 29 November, when the attacker exploited an NVIDIA GPU driver vulnerability to gain access to a container in the Gwangju data center. NHN Cloud's own notice, as quoted by BleepingComputer, describes the cause as unauthorised access by an external party and the installation of malware.

<figure>
  <img src="/assets/images/experimental/nhn-payco-data-breach-nhn-cloud-gpu-driver-hack-attack-chain.svg" alt="Six-step chain from an NVIDIA GPU driver flaw at NHN Cloud Gwangju to PAYCO data theft" width="1200" height="675" loading="lazy">
  <figcaption>The reported path runs from a GPU container in Gwangju to PAYCO's servers in six days. Data: BleepingComputer, EDAILY, Asia Economy, Shin Ilbo.</figcaption>
</figure>

### Container or hypervisor?

The sources use different words for what was breached. BleepingComputer's body text says the flaws were used to breach containers in the Gwangju region, while its headline and NHN's own wording refer to traces of external communication from customer instances on the compromised hypervisor. A hypervisor is the layer that runs virtual machines for many tenants, so the distinction matters: a hypervisor compromise puts every tenant on that host in scope. Until NHN publishes a technical report, treat both as possible.

### From Gwangju to PAYCO

Asia Economy, Shin Ilbo and The Public describe the next steps in similar terms: the attacker exploited a software vulnerability, installed malware in the server management area, and personal data stored on PAYCO's servers was taken out. Asia Economy adds that PAYCO is reportedly hosted in NHN Cloud's Pangyo data center and that the malware appears to have spread from Gwangju to other data centers. That detail comes from one outlet and is phrased as reported, not confirmed.

PAYCO's own account, per Asia Economy, is that an external attack on the infrastructure services it uses began around 05:25 on 29 November, the same moment NHN Cloud gives for the Gwangju intrusion.

## NHN PAYCO data breach timeline

The incident sits inside a longer run of trouble at NHN affiliates. Asia Economy and The Public both list two earlier November incidents before the cloud breach.

<figure>
  <img src="/assets/images/experimental/nhn-payco-data-breach-nhn-cloud-gpu-driver-hack-timeline.svg" alt="Timeline of NHN group security incidents from the Dooray breach on 12 November to the PAYCO disclosure on 8 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Four NHN affiliates reported security incidents in less than four weeks. Data: Asia Economy, The Public, BleepingComputer, EDAILY.</figcaption>
</figure>

| Date (2026) | What happened | Source |
|---|---|---|
| 12 Nov | NHN Dooray, the group's work collaboration platform, is hacked; some customer companies' employee data and work data (email, messenger) leak | Asia Economy, The Public |
| 17 Nov | At NHN KCP, the payment processor, an outsider abnormally accesses a customer inquiry page and views 160 sales receipts | Asia Economy, The Public |
| 29 Nov, about 05:25 | First intrusion attempt at NHN Cloud Gwangju via an NVIDIA GPU driver flaw | EDAILY and Asia Economy, citing NHN Cloud and PAYCO |
| 4 Dec | NHN Cloud separately reports a DDoS attack on its Pyeongchon (KR2) region; not linked to the breach | BleepingComputer |
| 5 Dec, about 14:00-18:00 | PAYCO personal data taken out | The Public |
| 6 Dec | NHN Cloud publishes its breach notice, saying no personal data leak confirmed; PAYCO confirms its leak the same day | BleepingComputer, The Public, EDAILY |
| 7 Dec, 09:00 KST | NHN Cloud restores API access across all regions after emergency stabilisation | BleepingComputer |
| 8 Dec | NHN PAYCO discloses the leak of about 6.06 million members | Korea Herald, JoongAng Daily, EDAILY |

### Where the sources disagree

EDAILY says PAYCO detected the breach on 5 December and confirmed the leak on 6 December; the Korea Herald says it was detected on Sunday, 6 December. Asia Economy dates NHN Cloud's disclosure to 7 December, while BleepingComputer and The Public place it on 6 December. The core facts, the 29 November start and the 8 December disclosure, are consistent across all of them.

## What data was leaked?

The leak is large, and the encryption story is mixed. The headline figures are about 5.7 million individual members and about 360,000 merchant members, roughly 6.06 million records in total according to EDAILY. Some English reports cite only the 5.7 million figure.

<figure>
  <img src="/assets/images/experimental/nhn-payco-data-breach-nhn-cloud-gpu-driver-hack-key-numbers.svg" alt="Key numbers from the NHN PAYCO data breach, including 5.7 million individual and 360,000 merchant members" width="1200" height="675" loading="lazy">
  <figcaption>Six days passed between the first cloud intrusion and the theft of PAYCO data; NHN Cloud serves more than 7,200 customers. Data: EDAILY, Korea Herald, BleepingComputer.</figcaption>
</figure>

### Individual members

| Field | Stored as | Who |
|---|---|---|
| Name, address, mobile number, bank account number | Encrypted | All affected |
| Resident registration number, ID card image | Encrypted | Some members |
| Employer, source of funds, transaction purpose | Not encrypted | Some members |
| CI (connecting information), date of birth, gender, nationality | Not encrypted | All affected |

CI, or connecting information, is a Korean identifier derived from a person's identity verification that lets different online services recognise the same individual without sharing the resident registration number. A leaked CI does not unlock an account by itself, but it is a stable identifier tied to a real person, which is useful for fraud and profiling.

### Merchant members

For merchants, Shin Ilbo and EDAILY report that contact details, email addresses and settlement account numbers were encrypted. The representative's name, settlement bank and account holder name, business registration number, trade name and partner member number were not. For some merchants, the representative's home address and resident registration number were also exposed in encrypted form.

### What was not taken

NHN PAYCO says login IDs and passwords, payment passwords and card information were not leaked, and that the decryption keys for the encrypted fields were not compromised. EDAILY quotes the company saying key information was exposed in an encrypted state. That is the company's own finding at the time of disclosure.

## Who is affected and how to check exposure

Three groups need to act. PAYCO's individual members and merchant members are the confirmed victims. NHN Cloud customers are the open question: NHN told Asia Economy it is checking the scale and scope of damage to other customers and NHN affiliates, and BleepingComputer reports NHN is sending separate data leak notices to affected customers.

For PAYCO users, The Public reports that the company is sending text messages to affected members listing the leaked items and protection steps, and that users can check exposure through the PAYCO website and app. Shin Ilbo reports a dedicated damage report desk, and EDAILY says compensation is planned.

For NHN Cloud customers, the practical check is network history. NHN asked customers to look for communication with two addresses, published by BleepingComputer:

- 84.32.70[.]155
- 66.165.226[.]43

If you find traffic to either, especially from GPU workloads or instances in the Gwangju region from 29 November onward, treat the workload as compromised.

## How to detect related activity

NHN has not published malware names, hashes or MITRE ATT&CK techniques. The mapping below is ours, based on the behaviours the sources describe, and is meant to give defenders a starting point.

### Network and cloud logs

- **Indicator sweep.** Search firewall, VPC flow, proxy and DNS logs for the two IPs above, going back to at least 29 November 2026.
- **Management API use.** NHN disabled the API of a compromised management tool. Review your own cloud control plane and management tool audit logs for API calls from unfamiliar addresses or at odd hours.
- **Large outbound transfers.** The PAYCO data left in a four-hour afternoon window, according to The Public. Alert on unusual egress volume from database and application servers.

### Host and container signals

- **Escape to host (ATT&CK T1611).** On GPU nodes, look for container processes touching host paths, new kernel modules, or unexpected root processes whose parent is a container runtime.
- **Exploitation for privilege escalation (T1068).** Crashes or kernel warnings in the NVIDIA driver followed by new privileged processes are worth investigating.
- **Valid accounts (T1078).** NHN revoked privileges it believed had leaked. Rotate and review service accounts and tokens available to GPU workloads.
- **Persistence in management layers.** Compare agents, scheduled jobs and binaries on management servers against a known-good baseline.

For how a GPU driver bug can turn an ordinary GPU pod into root on its host, see our explainer on [NVIDIA CVE-2026-47597 and GPU pod escapes](/experimental/nvidia-cve-2026-47597-gpu-pod-host-root/). BleepingComputer lists that CVE among five NVIDIA driver flaws published on 30 September 2026, alongside CVE-2026-47503, CVE-2026-47496, CVE-2026-47591 and CVE-2026-47501, but stresses that the flaw used against NHN Cloud is unknown.

## What should users and defenders do now?

Act in this order.

1. **PAYCO users: expect phishing.** Names, phone numbers and birth dates are enough to make a fake PAYCO, bank or police message look real. Do not follow links in messages about the breach; check your status in the PAYCO app itself.
2. **PAYCO users: watch your accounts.** Bank account numbers were leaked, even if encrypted. Review bank statements and enable transaction alerts.
3. **Merchants: verify payment change requests by phone.** Representative names, business registration numbers and settlement banks are now known to outsiders, which is the raw material for invoice and settlement fraud.
4. **NHN Cloud customers: sweep for the two IPs** and preserve logs from 29 November onward before they roll over.
5. **Anyone running GPU workloads: patch NVIDIA drivers.** Install the current NVIDIA driver releases on every GPU host and node image, and rebuild images rather than relying on running hosts being updated.
6. **Limit GPU container privileges.** Do not give GPU pods host mounts, privileged mode or broad service account rights they do not need, and keep GPU tenants on separate nodes from sensitive data.
7. **Encrypt the identifiers too.** PAYCO encrypted names and account numbers but left CI, birth dates and nationality in plain text. Treat stable identifiers as sensitive data.

## How does it compare with other NHN and Korean incidents?

The PAYCO leak is the most serious of four NHN group incidents in four weeks, and the only one with a confirmed leak of millions of records.

| Incident | Date (2026) | What happened | Scale stated |
|---|---|---|---|
| NHN Dooray | 12 Nov | Collaboration platform hacked; employee and work data of some customers leaked | Not stated |
| NHN KCP | 17 Nov | Abnormal access to a customer inquiry page | 160 sales receipts viewed |
| NHN Cloud | From 29 Nov | GPU driver flaw used to breach Gwangju infrastructure; malware installed | 7,200+ customers potentially in scope; no other victim named |
| NHN PAYCO | 5-8 Dec | Personal data taken from PAYCO servers | About 5.7M individuals and 360K merchants |

No source says the four share an attacker. What they share is a parent company and, in the cloud and PAYCO cases, the same infrastructure. Korea has seen other large leaks this season, such as the [Korea Post data breach of about 730,000 registered mail users](/experimental/korea-post-data-breach-730000-registered-mail/), but PAYCO is different in kind: the victim's data was taken through its hosting provider. A similar provider-to-tenant pattern appeared in the [Rackspace Spot breach that exposed Kubernetes secrets](/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown/).

## What is still unknown?

- **The exact vulnerability.** NHN Cloud has not named the NVIDIA flaw or the driver version.
- **Container or hypervisor.** The wording differs between sources, and the answer decides how many tenants were exposed.
- **How the malware reached PAYCO.** Asia Economy says it spread to other data centers, but no source explains the path from Gwangju to PAYCO's servers.
- **Other victims.** NHN is still checking damage to other customers and affiliates.
- **The attacker.** No person, group or country has been named, and no source links the Dooray, KCP, Cloud and PAYCO incidents to one actor.
- **Regulatory follow-up.** BleepingComputer reports NHN Cloud reported to KISA; PAYCO reported to the Financial Supervisory Service and the Personal Information Protection Commission, according to Shin Ilbo and The Public. No investigation results have been published.

## The bottom line

The NHN PAYCO data breach shows how a single driver bug on a cloud GPU host can become a consumer data breach at a tenant two steps away. About six million PAYCO members and merchants lost personal data, with some identifiers left unencrypted, while passwords and card numbers were reportedly spared. If you run GPU workloads on shared infrastructure, patch the drivers, cut container privileges and check your logs for the two addresses NHN published.

## Sources

- [BleepingComputer: Hackers exploit NVIDIA driver flaws in NHN Cloud hypervisor breach](https://www.bleepingcomputer.com/news/security/hackers-exploit-nvidia-driver-flaws-in-nhn-cloud-hypervisor-breach/)
- [Korea Herald: Personal info of some 5.7m digital wallet service users breached in cyberattack](https://www.koreaherald.com/article/10962763)
- [Korea JoongAng Daily: NHN Payco cyberattack exposes personal data of 5.7 million users and merchants](https://www.koreajoongangdaily.com/korea/nhn-payco-cyberattack-exposes-personal-data-of-57-million-users-and-merchants/13012070)
- [EDAILY (English): Payco leaks personal information of 6.06 million users](https://en.edaily.co.kr/news/eda202612085429/)
- [EDAILY (Korean original)](https://www.edaily.co.kr/News/Read?newsId=03109446645676552&mediaCodeNo=257)
- [Asia Economy: NHN Cloud data center hacking aftermath, PAYCO also breached (Korean)](https://view.asiae.co.kr/article/2026120816461645201)
- [The Public: NHN affiliates breached one after another (Korean)](https://www.thepublic.kr/news/articleView.html?idxno=330497)
- [Shin Ilbo: NHN PAYCO, 5.7 million account and resident numbers leaked (Korean)](https://www.shinailbo.co.kr/news/articleView.html?idxno=5092730)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
