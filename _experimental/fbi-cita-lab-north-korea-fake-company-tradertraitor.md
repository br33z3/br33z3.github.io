---
title: "CITA Lab: The Fake Firm North Korea Used to Hire Victims"
short_title: "CITA Lab"
description: "CITA Lab was a fake blockchain company run by North Korea's TraderTraitor, the FBI says. Its code review tests infected DevOps staff and drained crypto."
date: 2026-12-19
order: 515
image: /assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor.png
image_alt: "CITA Lab, the fake blockchain company the FBI says North Korea's TraderTraitor ran"
tags: [CITA Lab, TraderTraitor, North Korea, FBI, fake job interview, cryptocurrency theft, social engineering]
tldr:
  - "On 17 December 2026 the FBI said CITA Lab, a company that advertised blockchain jobs, was a front run by North Korea's TraderTraitor hackers to target DevOps staff at crypto firms."
  - "Recruiters messaged targets on LinkedIn and the Chinese network Maimai, then set a code review test: clone a repository from git.citalab.com or git.citalab.net and run it. The repository carried malware."
  - "The operation ran from at least late July 2026 until its infrastructure went offline in October. The FBI says victim companies lost cryptocurrency but gives no amounts and names no victims."
  - "The FBI did not tie CITA Lab to the 6.3 billion dollar Binance theft, which also began with a fake job offer that autumn. That link is speculation in some coverage, not an official finding."
faq:
  - q: "What is CITA Lab?"
    a: "CITA Lab presented itself as a full-stack blockchain software company with a website, a careers page and job ads. The FBI says it was a fictitious company operated by North Korea's TraderTraitor group to lure DevOps employees at blockchain and cryptocurrency companies."
  - q: "Is CITA Lab a scam?"
    a: "Yes. According to the FBI public service announcement of 17 December 2026, CITA Lab job offers were social engineering. The code review tests it sent to candidates contained malware that gave North Korean operators access to the victim's employer."
  - q: "Who is TraderTraitor?"
    a: "TraderTraitor is the name the FBI uses for a North Korean state-backed hacking group that targets cryptocurrency companies. The FBI attributed the February 2025 Bybit theft and the October 2026 Binance theft to it."
  - q: "Was CITA Lab behind the Binance hack?"
    a: "The FBI has not said so. UPI, crypto.news and PCMag all note that the 17 December advisory does not link CITA Lab to Binance. Binance says its breach began with a fake job offer in September, which overlaps in time, but no official source connects the two."
  - q: "What are the CITA Lab domains?"
    a: "The FBI lists four: citalab.com, git.citalab.com, citalab.net and git.citalab.net. The FBI says the infrastructure was taken offline in October 2026, and PCMag reports the domains now appear offline."
  - q: "How do I know if a crypto job offer is a North Korean scam?"
    a: "Be suspicious of unsolicited recruiter contact from crypto or blockchain firms, newly registered company domains with thin content and little social media history, and any interview step that asks you to clone and run code. Verify the company through registries and contacts you find yourself."
  - q: "What should I do if I ran a CITA Lab code test?"
    a: "Tell your security team at once and treat the device and any credentials, tokens and keys on it as compromised. The FBI also asks victims to file a report at ic3.gov with the recruiter profiles, phone numbers and websites involved."
  - q: "Which platforms did CITA Lab post jobs on?"
    a: "The FBI lists its own website plus LinkedIn, Job3.co, Medium, dejob.ai, beBee, Jooble, X and Facebook. Direct recruiter messages came through LinkedIn and Maimai."
---

A blockchain start-up called CITA Lab spent the second half of 2026 advertising DevOps jobs on LinkedIn and eight other sites. According to the FBI, it never existed: it was a front for North Korean hackers, and its job interview ended with a coding test that handed them the keys to the candidate's employer.

In short: CITA Lab is a fictitious blockchain company that, the FBI said in a public service announcement on 17 December 2026, was operated by North Korea's TraderTraitor group to target DevOps employees at cryptocurrency companies with fake jobs and malware-laden code review tests. The warning (alert number I-121726-PSA) was first published by the FBI's Internet Crime Complaint Center on 17 December and covered the next day by UPI, PCMag and crypto.news. Victims lost cryptocurrency, the FBI says, but it has not named them or said how much.

* TOC
{:toc}

## What is CITA Lab?

CITA Lab is a fake company. It presented itself as a provider of blockchain infrastructure, with a polished website, a services page, a careers section and open positions, according to the FBI.

The FBI says the North Korean group it calls TraderTraitor ran CITA Lab since at least late July 2026. Its job was simple: look real enough that a DevOps engineer at a crypto firm would agree to an interview and then run the test project the interviewer sent.

<figure>
  <img src="/assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor-fbi-website-figure.png" alt="Screenshot of the CITA Lab website offering exchange, wallet and smart contract development services" width="752" height="683" loading="lazy">
  <figcaption>The CITA Lab website looked like any blockchain development shop. Source: <a href="https://www.ic3.gov/PSA/2026/PSA261217">FBI PSA I-121726-PSA, Figure 1</a> (US government work).</figcaption>
</figure>

DevOps staff were the chosen target for a reason. These are the people who hold deployment credentials, cloud access and, at crypto companies, paths toward wallet infrastructure. Compromising one of them can be enough to reach the money.

### Who is TraderTraitor?

TraderTraitor is the FBI's name for a North Korean state-backed hacking group focused on cryptocurrency. The FBI attributed the roughly 1.5 billion dollar Bybit theft in February 2025 to it, crypto.news notes, and in October 2026 the FBI blamed the same group for the theft of more than 6 billion dollars from Binance, as UPI reports.

The CITA Lab advisory itself uses only the name TraderTraitor. It does not mention other vendor names for related North Korean activity, so this article does not map it to any other alias.

## How did the CITA Lab fake job scam work?

The scheme relied on social engineering, not a software vulnerability. The FBI describes a short chain that turned a recruiter message into stolen cryptocurrency.

<figure>
  <img src="/assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor-attack-chain.svg" alt="Six-step chain from fake company and recruiter message to code test, malware, credential theft and drained crypto" width="1200" height="675" loading="lazy">
  <figcaption>Every step before the malware ran was a conversation, which is why technical controls rarely saw it coming. Data: FBI PSA I-121726-PSA.</figcaption>
</figure>

### Step 1: build a believable employer

CITA Lab had its own website and posted vacancies there and on LinkedIn, Job3.co, Medium, dejob.ai, beBee, Jooble, X and Facebook, according to the FBI. Spreading the same ads across many sites makes a company look established to anyone who searches for it.

The FBI also describes the wider tricks the group uses to look legitimate: look-alike domains, email from addresses that resemble real companies, and collaboration platforms set up to imitate a real organisation's infrastructure.

### Step 2: message the right people

Recruiters posing as CITA Lab staff sent direct messages to DevOps employees at blockchain and cryptocurrency companies on LinkedIn and on Maimai, a Chinese professional network similar to LinkedIn. The use of Maimai points to engineers in China being in scope too, though the FBI does not say how many people were contacted or where.

### Step 3: the code review test

After the interview stage came a "skills test" or "code review test". The candidate was asked to clone a repository hosted on git.citalab.com or git.citalab.net and run it on their own machine. A repository is a project folder tracked by the Git version control system; cloning it copies the project locally.

The repository was staged with malware. Running it, as the test required, gave the operators access to the device.

### Step 4: from one laptop to the company's wallets

From that foothold, the FBI says, the actors stole credentials, escalated privileges and exfiltrated the victim company's cryptocurrency holdings. Privilege escalation means gaining higher access rights than the first foothold allowed. The advisory gives no malware family name, file hashes or IP addresses.

## Who was affected?

The FBI says it notified the companies whose DevOps employees were compromised before it went public. It has not named any of them, said how many there were, or put a value on what was stolen, UPI and crypto.news report.

The public warning exists for a different reason: to help companies that have not yet realised they were hit. If any of your engineers interviewed with CITA Lab between late July and October 2026, the FBI's message is that you should assume a compromise until you have ruled it out.

<figure>
  <img src="/assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor-key-numbers.svg" alt="Four figures: four domains named, nine job platforms, about three months active, no hashes published" width="1200" height="675" loading="lazy">
  <figcaption>The advisory is light on technical indicators, so defenders have to hunt by behaviour and by recruiter contact history. Data: FBI PSA I-121726-PSA.</figcaption>
</figure>

### How to check your exposure

1. Search mail, chat and browser history on company devices for citalab.com and citalab.net, including the git subdomains.
2. Search proxy, DNS and firewall logs for the same four domains from late July 2026 onward.
3. Ask DevOps and platform engineers directly whether they were approached by CITA Lab on LinkedIn or Maimai. People often do not report job hunting, so make it clear the question is about security, not loyalty.
4. Check endpoint telemetry for Git clones from unfamiliar hosts followed by build or script execution on the same device.

## Was CITA Lab behind the Binance hack?

No official source says so. This is the question most coverage raised, and the honest answer is that the FBI did not make that link.

UPI states plainly that the FBI did not connect the CITA Lab operation to the Binance attack in its latest advisory. crypto.news says the same, and PCMag notes the FBI did not say whether TraderTraitor used CITA Lab against Binance employees. At least one site ran a headline claiming CITA Lab was behind the Binance hack; we could not open that article and found no primary source to support the claim.

What is true is that the timelines overlap. Binance said in its 3 November update that its breach began in September 2026, when a software engineer received a fake employment opportunity, crypto.news reports. CITA Lab was active from late July and went offline in October, the month of the Binance theft. Overlap is not evidence, and until Binance or the FBI says otherwise, treat the two as separate.

<figure>
  <img src="/assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor-timeline.svg" alt="Timeline from CITA Lab activity in July 2026 to the Binance theft and the FBI warning in December" width="1200" height="675" loading="lazy">
  <figcaption>The CITA Lab operation and the Binance breach ran in the same months, but no official source links them. Data: FBI, UPI, crypto.news, PCMag.</figcaption>
</figure>

For the full Binance story, see our breakdown of [how a fake job interview led to the 6.3 billion dollar Binance hack](/experimental/binance-hack-6-3-billion-fake-job-interview/).

## Why fake recruiters keep working

Fake job offers are now the main way North Korea gets inside crypto companies, and the numbers explain why the effort is worth it. Chainalysis, in a report published on 17 December, counted nearly 8 billion dollars in suspected North Korean cryptocurrency theft across 41 attacks in 2026, as reported by UPI and crypto.news. TRM Labs puts the 2026 North Korean total at 7.41 billion dollars, up from 1.82 billion in 2025, crypto.news reports.

<figure>
  <img src="/assets/images/experimental/fbi-cita-lab-north-korea-fake-company-tradertraitor-theft-figures.svg" alt="Bar chart of North Korean crypto theft rising from 1.82 billion dollars in 2025 to about 8 billion in 2026" width="1200" height="675" loading="lazy">
  <figcaption>One theft, Binance, accounts for most of North Korea's 2026 haul, which is why a single compromised engineer matters so much. Data: TRM Labs and Chainalysis, as reported by crypto.news and UPI.</figcaption>
</figure>

The figures differ by firm because each uses its own methods and cut-off dates, so treat them as estimates. Both agree on the shape: one huge theft, Binance at 6.36 billion dollars by TRM Labs' count, plus a long tail of smaller ones. Our article on [North Korea's 2026 crypto theft totals from TRM Labs](/experimental/north-korea-crypto-theft-2026-trm-labs/) goes deeper into that data.

The lure works because it fits normal behaviour. Engineers expect take-home tasks, they expect to clone a repository, and they expect to run it. Nothing about the request looks like an attack.

## How CITA Lab compares with other North Korean job lures

CITA Lab is one of several fake-employer operations reported in recent weeks. They differ in delivery but share the same idea: make the victim run the code themselves.

| Operation | Reported by | Fake front | How code runs | Target |
|---|---|---|---|---|
| CITA Lab | FBI, 17 Dec 2026 | Blockchain infrastructure company | Candidate clones and runs a test repo from git.citalab | DevOps staff at crypto firms |
| Binance intrusion | Binance, 3 Nov 2026 | Fictitious company | Engineer downloads an assignment to a work computer | Binance software engineer |
| Contagious Interview Git lure | Security Alliance (SEAL), 10 Dec 2026 | deaisolutions persona | A hidden Git filter runs a script on plain git status | Developers and crypto users |
| Bros Labs | SlowMist researcher, via crypto.news, 18 Dec 2026 | Fictitious company | Not detailed | Blockchain developers and ops staff |

The SEAL report is worth reading next to the FBI advisory because it shows how far these lures have moved beyond "please run npm install". In that case the repository arrives as an archive with a crafted `.git` folder. A Git filter defined in the folder's configuration runs a script whenever Git reads the working tree, so even a read-only `git status`, or an editor checking Git status in the background, triggers the download. SEAL attributes that operator to Contagious Interview with moderate confidence and does not mention CITA Lab or TraderTraitor.

We have covered other variants of the same playbook, including [malicious NuGet packages hidden in fake job assessments](/experimental/malicious-nuget-packages-fake-job-assessments/) and the [1Password breach that started with a fake job interview](/experimental/1password-breach-root-cause-fake-job-interview/).

## How to detect a fake job interview compromise

The FBI publishes only domains, so detection has to rely on behaviour. These are the signals worth building on, drawn from the FBI advisory and the SEAL research.

### Log sources to watch

- **DNS and proxy logs** for the four CITA Lab domains and for newly registered domains contacted from engineering laptops.
- **Endpoint process telemetry** for a Git clone or archive extraction followed within minutes by a script interpreter (Node.js, Python, a shell) making outbound network connections.
- **Git configuration in unfamiliar folders.** SEAL advises reading `.git/config` and `.git/info/attributes` as plain text before running any Git command in a project you did not clone yourself, and treating filter, fsmonitor, sshCommand, pager or hooksPath entries that point into `.git` as red flags.
- **Identity and cloud logs** for new sessions, token use or privilege changes tied to an engineer shortly after they ran an external project.
- **Wallet and signing systems** for transactions or approvals that do not match change tickets.

### MITRE ATT&CK mapping

The FBI does not publish ATT&CK technique IDs. Based on the behaviour it describes, the closest matches are Phishing: Spearphishing via Service (T1566.003), Establish Accounts (T1585), User Execution: Malicious File (T1204.002), Valid Accounts (T1078) and Exfiltration over C2 channel (T1041). This is our mapping, not the FBI's.

## What defenders should do now

The FBI lists ten mitigations. Here they are ranked by how much risk each removes, with our notes.

1. **Ban running interview code on company devices.** The FBI recommends a policy that forbids downloading and executing code for external hiring processes on company devices and approved personal devices. This single rule would have stopped CITA Lab.
2. **Do not clone or run repositories from unverified sources.** If an engineer must look at external code, do it in a disposable, isolated environment with no company credentials.
3. **Put EDR on every device that touches the network,** including personal devices where allowed, as the FBI advises. EDR (endpoint detection and response) records process and network activity so you can see what a test project actually did.
4. **Make reporting easy.** Tell staff to report suspicious recruiter contact to the security team immediately, and do not punish them for job hunting.
5. **Verify the company before engaging.** The FBI suggests checking business registries, industry news, WHOIS domain age, contact details found independently and trusted industry contacts. New domains, thin content and little social media presence are warning signs.
6. **Treat unsolicited offers from crypto, blockchain and investment firms as possible social engineering,** and train staff on recruitment-based attacks.
7. **Report incidents to the FBI** at ic3.gov with the recruiter profiles on LinkedIn, Maimai, Telegram or WhatsApp, phone numbers and websites involved.

For wallet operators, add one more: assume that any engineer with deployment rights is a target, and make sure no single person's laptop can move funds without a second, independent approval.

## Open questions

The advisory leaves a lot unsaid, and the coverage has not filled the gaps.

- **How many victims, and how much was stolen?** The FBI confirms thefts but gives no numbers.
- **What malware was used?** No family name, hashes or command-and-control addresses are published, which limits hunting.
- **Is CITA Lab connected to Binance?** The timing overlaps, but neither the FBI nor Binance has linked them.
- **Did the lure reach Maimai users in China at scale?** The FBI names the platform but gives no figures.
- **Is Bros Labs the same operation under a new name?** SlowMist's researcher flagged it as a suspected Lazarus operation active since December, according to crypto.news, but no one has connected it to CITA Lab.

## The bottom line

CITA Lab shows that North Korea's most profitable hacking tool in 2026 is a convincing job offer, not an exploit. The FBI's warning comes months after the infrastructure went dark, so its real value is as a prompt to look back. If your engineers took a coding test from an unfamiliar blockchain firm this year, check what that code did.

## Sources

- [FBI / IC3: North Korean TraderTraitor operated fictitious company CITA Lab, PSA I-121726-PSA (17 December 2026)](https://www.ic3.gov/PSA/2026/PSA261217)
- [UPI: FBI says North Korean hackers used fake firm to steal crypto (18 December 2026)](https://www.upi.com/Top_News/World-News/2026/12/18/North-Korea-hackers-crypto-theft-fake-firm-FBI/9101797583209)
- [crypto.news: FBI exposes North Korean fake crypto job scam as thefts near 8 billion dollars (18 December 2026)](https://crypto.news/fbi-north-korean-hackers-fake-crypto-recruitment-scam/)
- [PCMag via Yahoo News: A fake company called CITA Lab was actually a North Korean hacking op (18 December 2026)](https://www.yahoo.com/news/us/articles/fake-company-called-cita-lab-162531873.html)
- [Security Alliance (SEAL): Tracing Contagious Interview's Git and ClickFix attacks to the same OtterCandy infrastructure (10 December 2026)](https://radar.securityalliance.org/tracing-contagious-interviews-git-and-clickfix-attacks-to-the-same-ottercandy-infrastructure/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
