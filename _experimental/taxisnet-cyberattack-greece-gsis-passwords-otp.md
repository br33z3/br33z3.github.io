---
title: "Taxisnet Cyberattack: Change Your Password, OTP Is Coming"
short_title: "Taxisnet Cyberattack"
description: "The Taxisnet cyberattack hit GSIS, the agency behind gov.gr and myAADE, on 4 December 2026. Credentials may be stolen; OTP logins are being added. What we know."
date: 2026-12-08
order: 338
image: /assets/images/experimental/taxisnet-cyberattack-greece-gsis-passwords-otp.png
image_alt: "Taxisnet cyberattack summary card: Greek state IT agency GSIS breached, passwords to change, OTP logins coming"
tags: [Taxisnet cyberattack, Greece, GSIS, myAADE, gov.gr, credential theft, incident response]
tldr:
  - "Greece's General Secretariat for Information Systems and Digital Governance (GSIS), which runs gov.gr and the infrastructure behind the myAADE tax portal, detected an intrusion on Friday 4 December 2026. The Ministry of Digital Governance said that day it was working with the National Cybersecurity Authority."
  - "Officials say there is no confirmed leak of personal data and no identified attacker. Protothema, citing sources, reports that taxpayer login credentials were taken, traces of file-copying tools were found and hidden dormant malware is suspected."
  - "Citizens are being told to change their Taxisnet passwords by typing aade.gr or myaade.gov.gr themselves, never through a link in an SMS or email. Phishing messages pretending to be AADE are already circulating."
  - "The state is adding one-time codes (OTP) to more government logins. The asset declaration platform Pothen Esches, offline since 4 December, is set to be the first gov.gr system to reopen with an OTP sent to the user's phone."
faq:
  - q: "Was Taxisnet hacked?"
    a: "The agency that runs Greece's central government IT, GSIS, confirmed a cyberattack detected on 4 December 2026, and Taxisnet credentials are at the centre of the response. Officials say they have no confirmed leak of personal data, while Protothema reports, citing sources, that taxpayer login credentials were taken."
  - q: "Should I change my Taxisnet password?"
    a: "Yes. GSIS Secretary General Dimosthenis Anagnostopoulos urged citizens to change Taxisnet passwords and to do it often. Type aade.gr or myaade.gov.gr into the browser yourself and change it from the account settings, never from a link in a message."
  - q: "How do I change my Taxisnet password?"
    a: "Log in to myAADE, open My account, then Account management, then Change password, and enter the old and new passwords. According to AADE instructions reported by Protothema, the new password needs at least 8 characters with upper and lower case Latin letters, a number and a special character."
  - q: "Did AADE send me a message asking me to change my password?"
    a: "Anagnostopoulos said no official notice asking people to change passwords because of a leak has been sent, and that such messages are attempts to steal credentials. AADE says it never asks for passwords, the lock code (kleidarithmos) or one-time codes by electronic message."
  - q: "Who is behind the Greek government cyberattack?"
    a: "Nobody has been identified. Anagnostopoulos told ERT that officials have no picture of who the perpetrators are. Reports that named North Korea were not confirmed, and Greek officials have not linked this attack to the earlier attacks on the foreign and justice ministries."
  - q: "Why was myAADE down on 5 December?"
    a: "The myAADE portal was offline for nearly three hours on Saturday 5 December, according to The Record. GSIS attributed the pause to infrastructure upgrades without directly linking it to the attack, while reporting describes systems being upgraded one by one as part of the response."
  - q: "Is two-factor authentication coming to Taxisnet?"
    a: "Officials say two-factor authentication will be extended to more government applications in the coming days, using a one-time code sent to a phone or the Gov.gr Wallet. Pothen Esches is set to be first. Which other applications, and whether Taxisnet logins are included, has not been announced."
  - q: "Was the attack done with AI?"
    a: "Anagnostopoulos said the intruders use AI tools to find weaknesses faster and compared the defence to a chess game against a computer. He offered no technical evidence, so this is an official's description, not a published finding."
---

The intruders who broke into the agency that runs gov.gr were still being fought four days after they were spotted, according to the official in charge. Greece's answer so far is not a patch but a request to millions of citizens: change your Taxisnet password, and expect a one-time code on your phone.

The Taxisnet cyberattack is an intrusion into the General Secretariat for Information Systems and Digital Governance (GSIS), the state agency whose infrastructure carries the myAADE tax portal, the gov.gr portal and hundreds of other government applications. It was detected and first made public on Friday 4 December 2026, when the Ministry of Digital Governance said it was working with the National Cybersecurity Authority, as reported by The Record. No attacker has been named and officials say no leak of personal data is confirmed, but reporting points to stolen login credentials.

* TOC
{:toc}

## What is the Taxisnet cyberattack?

The Taxisnet cyberattack is an ongoing intrusion into Greece's central government IT agency, GSIS, that has put the login credentials of Greek taxpayers at risk. Taxisnet is the username and password system Greeks use for tax returns, benefits, social insurance records and many gov.gr transactions, so one stolen password can open hundreds of state services.

GSIS (in Greek, ΓΓΠΣΨΔ) is part of the Ministry of Digital Governance. According to Protothema, it runs the gov.gr portal and the Interoperability Center, the hub through which ministries exchange data, and its infrastructure hosts systems for other agencies too. Greek media call it the cyberattack on the GSIS (in Greek, ΓΓΠΣ), and it is also discussed as the Taxisnet or myAADE attack. They are the same event.

### Who is Dimosthenis Anagnostopoulos?

Dimosthenis Anagnostopoulos is the Secretary General for Information Systems and Digital Governance, the official who heads GSIS. He has been the main public voice on the attack, in interviews with the public broadcaster ERT and in comments reported by Protothema.

## Taxisnet cyberattack timeline

The public record covers five days. Protothema's Greek edition reports, citing sources, that the intrusion became known on the morning of 4 December but may have begun up to 72 hours earlier.

<figure>
  <img src="/assets/images/experimental/taxisnet-cyberattack-greece-gsis-passwords-otp-timeline.svg" alt="Timeline of the Taxisnet cyberattack from detection on 4 December to the OTP rollout on 8 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>Detection, a portal pause, a password warning and new login codes all came within five days. Data: The Record, ERT, Protothema.</figcaption>
</figure>

| Date (2026) | What happened | Source |
|---|---|---|
| Up to 72 hours before 4 Dec | Possible start of the intrusion | Protothema (Greek), citing sources |
| Fri 4 Dec | Suspicious activity detected; ministry says it is working with the National Cybersecurity Authority; Pothen Esches platform closed | The Record, Protothema |
| Sat 5 Dec | myAADE offline for nearly three hours; GSIS cites infrastructure upgrades | The Record |
| Sun 6 Dec | Anagnostopoulos tells ERT the attack is in progress; PM Kyriakos Mitsotakis says at the Doha Forum it was contained two days earlier | ERT, Protothema |
| Mon 7 Dec | Citizens advised to change Taxisnet passwords; AADE warns of phishing SMS | The Record, Protothema |
| Tue 8 Dec | Pothen Esches expected to reopen as the first gov.gr system with OTP login | Protothema (Greek) |

### Contained or ongoing?

The Prime Minister and the agency head gave different pictures on the same day. Mitsotakis said the attack had been contained two days earlier, while Anagnostopoulos called it ongoing. Protothema notes the two statements are not necessarily in conflict: an intrusion can be contained while defenders are still checking whether the attackers left anything behind.

## What did the attackers take?

Officials say there is no confirmed leak of citizens' personal data. Reporting based on unnamed sources says more than that, and the two accounts have not been reconciled.

### The official position

The Record reports that officials found no evidence, so far, that citizens' personal data was leaked, and that the perpetrators have not been identified. Protothema's Greek edition quoted the Secretary General on 7 December to the same effect: no confirmed data leak.

### What sources told Protothema

Protothema's English edition, citing sources, reports that taxpayer login credentials (usernames and passwords) were taken. Investigators found traces of tools used to copy files, which suggests data was copied, and officials suspect hidden, dormant malware that could be activated later. The paper also cites "highly reliable information" that data was extracted, without volume or contents.

Dormant malware means malicious code planted on a system that does nothing until its operator wakes it up. It is why defenders often rebuild systems one by one after an intrusion instead of simply blocking the attacker's address.

<figure>
  <img src="/assets/images/experimental/taxisnet-cyberattack-greece-gsis-passwords-otp-what-is-known.svg" alt="Flow of what is reported about the GSIS intrusion, from entry to stolen credentials and OTP rollout" width="1200" height="675" loading="lazy">
  <figcaption>Only the last two steps are officially confirmed; the middle of the chain rests on reporting that cites unnamed sources. Data: Protothema, ERT, The Record.</figcaption>
</figure>

## Why does a stolen Taxisnet password matter?

A Taxisnet password is a key, not a record. Crimesite notes that the same credentials reach tax returns, banking information, property and debts, and warns that theft could allow electronic transactions in a citizen's name.

That changes the risk model. A leaked database exposes what is in it once. A stolen login can be used again and again until the password changes, which is why the main defensive action asked of the public is a password reset rather than a credit freeze.

### The phishing wave that follows

Any breach that ends with "change your password" also creates a script for fraudsters. AADE warned on 7 December of phishing SMS messages, and Anagnostopoulos said no official notice asking people to change passwords because of a leak has been sent. If such a message arrives, he said, it is an attempt to steal credentials. We saw the same pattern after other incidents, such as the [Microsoft 365 outage phishing that reused real incident IDs](/experimental/microsoft-365-outage-phishing-held-messages-lure/).

## Who is affected?

Anyone with Taxisnet credentials is in scope for the password advice, which in practice means most Greek taxpayers and the accountants who act for them. Two groups face specific consequences.

- **Asset declaration filers.** Pothen Esches, the platform where politicians, judges and civil servants declare deposits, property, vehicles, income and company stakes, has been closed since 4 December. About 300,000 people must file 2026 declarations (covering 2025 income) by 31 December, and Protothema reports no decision yet on extending the deadline.
- **Organisations that connect to state systems.** The Interoperability Center links ministries to each other. Any organisation that exchanges data with GSIS-hosted services should assume its connection details may need rotating once officials publish findings.

## Was the attack done with AI?

Anagnostopoulos told ERT that attacks are now carried out with the help of AI, which finds vulnerabilities much more easily, and described the defence as a chess game against a computer. Protothema reports he said the intruders use AI tools to find weaknesses faster.

He gave no technical evidence for that claim in this case, and ERT presents it partly as a description of the general threat environment. Treat it as an official's characterisation. For how AI-assisted intrusions have looked when evidence was published, see our piece on [AI agent intrusions and their coin-flip success rate](/experimental/ai-agent-intrusions-infrawatch-128-attacks/).

### What else was said about the threat level

Michalis Bletsas, head of the National Cybersecurity Authority, said cyberattacks on Greece are up about 85 percent this year, according to Protothema. Anagnostopoulos cited ENISA figures of about 8,000 cyberattacks recorded in Europe in 2025, almost a third aimed at public administration. He also urged agencies to fix a recently announced Java vulnerability across all applications, without naming it.

<figure>
  <img src="/assets/images/experimental/taxisnet-cyberattack-greece-gsis-passwords-otp-key-numbers.svg" alt="Four key numbers from the Greek government cyberattack, including outage length and attack growth" width="1200" height="675" loading="lazy">
  <figcaption>A short outage, but a long tail: 300,000 asset declarations wait on a platform that is being rebuilt with OTP. Data: ERT, Protothema.</figcaption>
</figure>

## Who is behind the attack?

Nobody knows yet, publicly. Anagnostopoulos told ERT that officials have no picture identifying the perpetrators. Asked about reports naming North Korea, he said there was no evidence or confirmation. The National Intelligence Service (EYP) and the National Cybersecurity Authority are involved in the investigation.

The Record notes that days earlier Greek authorities said hackers had targeted the foreign and justice ministries, and that the head of the cybersecurity agency suggested, as reported by Reuters, that a known Chinese group may have been responsible. Authorities have not linked those attacks to this one, and we could not open the Reuters report to confirm its details. Do not treat the two as the same campaign.

## How does it compare with other government portal attacks?

The Greek incident lands in a run of attacks on national e-government services within two weeks. The pattern is consistent: portals go dark as a precaution, officials say no data loss is confirmed, and the attacker stays unnamed.

| Incident | Detected or first disclosed | What went offline | Data loss stated | Attacker named |
|---|---|---|---|---|
| Greece GSIS (Taxisnet) | 4 Dec 2026 | myAADE for about 3 hours; Pothen Esches since 4 Dec | Not confirmed; sources report stolen credentials | No |
| [Czech eDoklady](/experimental/edoklady-cyberattack-gothic-panda-defacement/) | 28-29 Nov 2026 | Citizen Portal and digital ID app for about two days | Authorities say none | Defacement signature only |
| [UK DWP](/experimental/dwp-cyber-attack-universal-credit-pip-offline/) | 27 Nov 2026 | Universal Credit, PIP and pension portals | No evidence so far | No |
| [Canada NEXCOL](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/) | 25 Nov 2026 (disclosed 30 Nov) | Export permit portal for three days | Not detailed | No |

What sets Greece apart is the credential angle. The Czech and UK cases were described mainly as access or defacement problems. In Greece, the public is being asked to act because the thing at risk is a reusable login, and the fix is a change to how the whole state authenticates people.

## How to detect related activity

GSIS has not published indicators of compromise or MITRE ATT&CK techniques, and no vendor report on this intrusion exists yet. Organisations in Greece, and agencies anywhere running a similar central login, can still watch for the behaviours reported here. The mapping below is ours, based on the reported behaviours, not an official one.

- **Use of stolen logins (ATT&CK T1078, Valid Accounts).** Watch citizen and staff login logs for many accounts accessed from one source, logins from new countries or hosting providers, and successful logins right after password-reset waves.
- **Credential phishing (T1566, Phishing).** Mail and SMS gateways should flag messages that mention Taxisnet, AADE, kleidarithmos or password changes and contain a link. Block newly registered look-alike domains.
- **File staging and copying.** On servers, look for archive tools, bulk file reads and large outbound transfers that do not match backup schedules, since investigators reported traces of file-copying tools.
- **Dormant implants.** Compare scheduled tasks, services, web application files and startup items against a known-good baseline, and look for processes that call out to rare destinations at long, regular intervals.

## What should citizens and defenders do now?

Act in this order. The first steps cost minutes and close the biggest gap.

1. **Change your Taxisnet password yourself.** Type aade.gr or myaade.gov.gr, log in, open My account, then Account management, then Change password. Use at least 8 characters with upper and lower case Latin letters, a number and a special character, and do not reuse it anywhere else.
2. **Ignore links in messages about the attack.** AADE never asks for passwords, the kleidarithmos or one-time codes by SMS or email. Report fraud attempts to the Cyber Crime Directorate on 11188.
3. **Register your mobile number for OTP.** Protothema advises checking that your phone is registered in the National Communications Registry (EMEP) so you can receive the one-time codes being rolled out.
4. **Stop sharing passwords with accountants.** Use myAADE's authorisation feature to give your accountant access instead of handing over your credentials.
5. **Update phones and computers.** Anagnostopoulos stressed that fixes ship alongside vulnerability disclosures, so delayed updates leave a known gap open.
6. **For organisations: rotate shared credentials and review logs.** If you integrate with GSIS-hosted services, rotate keys and service passwords used for those connections and review access logs from late November onward.
7. **For agencies with central logins: add a second factor before you need it.** A one-time code turns a stolen password into a much smaller problem. Greece is doing this in the middle of an incident; it is easier beforehand.

## What is still unknown?

The open questions are bigger than the answers so far.

- **The entry point.** No source says how the intruders got in, which system was first touched or whether a known vulnerability was used.
- **How many credentials.** Reporting says credentials were taken, but not how many, whether they were hashed, or whether they were captured at login rather than copied from storage.
- **Whether the attacker is still inside.** The PM said contained; the agency head said ongoing. Officials suspect dormant malware but have not confirmed it.
- **Which systems get OTP.** Pothen Esches is first. Officials have not said whether Taxisnet itself will require a second factor or when.
- **Attribution.** No group is named, and the reported link to an earlier attack on two ministries is unconfirmed.

## The bottom line

The Taxisnet cyberattack is an intrusion into the agency that runs Greece's digital state, and the part that matters to citizens is the login, not a leaked file. Officials say no data leak is confirmed, but they are acting as if passwords were stolen, which is the right call. Change your Taxisnet password by typing the address yourself, ignore any message that offers a link to do it, and expect a one-time code to become part of logging in to the Greek state.

## Sources

- [The Record: Greece takes tax portal offline amid investigation into cyberattack](https://therecord.media/greece-tax-portal-myaade-disruption)
- [ERT News: interview with GSIS Secretary General Dimosthenis Anagnostopoulos (Greek)](https://www.ertnews.gr/roi-idiseon/se-ekseliksi-i-kyvernoepithesi-sti-ggps-ginetai-me-ai-einai-san-partida-skaki-me-ypologisti-simantiki-i-syxni-allagi-kodikon-sto-taxis/)
- [Protothema English: Four days of cyberwar at the General Secretariat for Information Systems](https://en.protothema.gr/2026/12/07/four-days-of-cyberwar-at-the-general-secretariat-for-information-systems-an-unprecedented-attack-but-were-still-standing-say-officials-battling-the-hackers/)
- [Protothema: Taxisnet, why you should change your passwords, step by step (Greek)](https://www.protothema.gr/economy/article/1922807/taxisnet-giati-prepei-na-allaxete-tous-kodikous-sas-meta-tin-kuvernoepithesi-vima-pros-vima-i-diadikasia/)
- [Protothema: the state changes its locks, Pothen Esches with a code on your phone (Greek)](https://www.protothema.gr/greece/article/1923360/to-dimosio-allazei-kleidaries-meta-tin-kuvernoepithesi-proto-to-pothen-eshes-me-kodiko-sto-kinito/)
- [Crimesite: cyber attack on GSIS, Taxisnet, Pothen Esches and myAADE](https://crimesite.com/en/gr/kubernoepithese-ste-ggps-taxisnet-pothen-eskhes-kai-myaade-sto-stokhastro-59213012)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
