---
title: "Skala Technologies: 70,000 Leads, 70 Recruits via AI"
short_title: "Skala Technologies"
description: "Skala Technologies used Claude, Codex, Grok and more to run a fake-job pipeline that recruited foreigners for Russia's war, per Anthropic, OpenAI and Meta."
date: 2026-12-18
order: 487
image: /assets/images/experimental/skala-technologies-ai-russian-war-recruitment.png
image_alt: "Skala Technologies recruitment operation that used AI tools and a spyware app to lure foreign job seekers"
tags: [Skala Technologies, OneClickVisa, GTG-23003, threat intelligence, Anthropic, OpenAI, Meta]
tldr:
  - "On 15 December 2026 Anthropic, OpenAI and Meta jointly disclosed a Russia-based operation that used AI tools and social media to recruit foreign job seekers for Russia's war against Ukraine. Anthropic tracks it as GTG-23003."
  - "Anthropic assesses with high confidence that Skala Technologies LLC, a Moscow software company, built and ran the operation. OpenAI also attributes it to Skala, likely working for clients in Russian military recruitment."
  - "Recruits were offered noncombat jobs and pushed to sideload an Android app, OneClickVisa, that could collect location, contacts, call logs, SMS, photos and audio."
  - "The yield was poor: OpenAI counts about 70,000 claimed leads and about 70 recruits since 2025, and Anthropic says at least 15 of roughly 190 September candidates reached Russia."
faq:
  - q: "What is Skala Technologies?"
    a: "Skala Technologies LLC is a Moscow software services company. Anthropic assesses with high confidence that it developed and managed a deceptive recruitment operation for Russia's war, and OpenAI attributes the same operation to it."
  - q: "What is GTG-23003?"
    a: "GTG-23003 is Anthropic's tracking name for the Skala recruitment operation. GTG stands for Generative Threat Group, Anthropic's internal label for actors that misuse its models."
  - q: "What is the OneClickVisa app?"
    a: "OneClickVisa is an Android app recruits were told to install from outside Google Play. Anthropic's analysis found it could collect location, call logs, SMS, contacts, photos, screenshots and up to five minutes of audio, and could lock the screen in a 'lost mode'."
  - q: "Which AI tools did Skala use?"
    a: "OpenAI says the network used about ten AI models and tools, including Claude, Codex, Grok, Gemma, Qwen and Cursor, plus ChatGPT for images and translation. Anthropic describes Claude being used for the CRM, the app, scripts, payroll and travel planning."
  - q: "Which countries were targeted?"
    a: "OpenAI lists about 20 countries, led by Burundi, Sierra Leone, Yemen, Malawi, Zimbabwe, Madagascar and Sudan. Anthropic names Zimbabwe, Eswatini, DR Congo, Botswana and Ecuador among at least 15. Meta says the focus was Southern Africa."
  - q: "How many people were recruited?"
    a: "OpenAI cites about 70 claimed recruits since 2025 from about 70,000 claimed leads. Anthropic says about 190 people entered the pipeline in September 2026, at least 61 were processed for visas and at least 15 arrived in Russia."
  - q: "What did Claude refuse to do for the operation?"
    a: "According to Anthropic, Claude refused to falsify a Zimbabwean bank statement, copy a Russian tourist voucher, create fake guarantee letters for recruits and add military content to promotional material."
  - q: "How can I check if a phone has the OneClickVisa app?"
    a: "Look for OneClickVisa or ReloCare among installed apps, for sideloaded apps holding SMS, call log, location and device administrator rights, and for traffic to the domains in Anthropic's indicator list. Anthropic also published a YARA rule for the app."
---

A Moscow software company built a recruiting machine for Russia's war out of AI coding assistants, chatbots and a spyware app, and it still converted only about one lead in a thousand. That is the picture three AI companies painted on 15 December 2026, when they published coordinated reports on the same operation.

Skala Technologies is the company at the centre of it: Anthropic assesses with high confidence that Skala Technologies LLC built and ran a deceptive recruitment operation, tracked as GTG-23003, that lured foreign job seekers with fake civilian work and moved them toward combat service in Russia. OpenAI attributes the same operation to Skala, and Meta confirms the network on Facebook, Instagram, WhatsApp and Threads.

The disclosure was first published on 15 December 2026 by Anthropic, OpenAI and Meta. The Insider and Defense One covered it on 16 and 17 December. Earlier reporting on Russia recruiting foreigners exists, but the Skala operation and its AI tooling were not public before this date.

* TOC
{:toc}

## What is Skala Technologies?

Skala Technologies LLC is a software services company registered in Moscow. Anthropic describes it as a front for the recruitment business and says the company appears to be wholly owned by one individual.

Skala sold its work as products. Anthropic counts seven products the company claimed: five under the Skala brand and two under the OneClickVisa and ReloCare brands.

OpenAI names further firms around Skala: X Logistics LLC in Kemerovo, which passed server contracts to Skala; PT Perdagangan Terbaik Indonesia in Bali, which handled paperwork and payments; and Duna Consult LLC in Moscow, which handled arrival logistics.

### Who was behind the operation?

The three companies agree on Skala but differ on how far up they go. Anthropic says it found no evidence that the FSB or the military directs or finances the company. OpenAI says Skala likely worked for clients engaged in Russian military recruitment. Meta names no operator at all.

### What do OneClickVisa, ReloCare and GTG-23003 mean?

They are names for parts of the same operation. GTG-23003 is Anthropic's tracking label; GTG stands for Generative Threat Group. OneClickVisa and ReloCare are the consumer-facing brands and Android apps. The sources describe ReloCare differently: Anthropic says OneClickVisa was renamed ReloCare around August 2026, while OpenAI treats ReloCare as a separate brand aimed at Zimbabwe.

## How the Skala recruitment operation worked

The scheme was a sales funnel. Paid ads produced leads, chats turned leads into candidates, an app collected their data, and a CRM tracked each person until they reached Russia.

<figure>
  <img src="/assets/images/experimental/skala-technologies-ai-russian-war-recruitment-recruitment-pipeline.svg" alt="Six-stage flow from fake job ads through a sideloaded app to enlistment in Russia" width="1200" height="675" loading="lazy">
  <figcaption>Each stage of the Skala pipeline leaned on a different AI tool or platform. Data: Anthropic, OpenAI and Meta reports.</figcaption>
</figure>

### Step 1: fake job ads

Ads on Facebook and Instagram offered jobs as drivers, plumbers and technicians. Meta says the accounts posed as recruiters, visa and relocation agencies and private employers, and posted in student and job-seeking groups. Most Pages posted on only one or two days before being replaced, which Meta calls a burn-and-replace approach.

The pay on offer differs by source. Anthropic cites a one-time $15,000 payment plus about $2,500 a month, and says the $15,000 was never meant to be paid in full. OpenAI cites $10,000 at sign-on, $2,500 a month and $1,000 per referred recruit. Meta saw bonuses of $10,000 to $18,000.

### Step 2: the chat 'recruiter'

Replies were routed to WhatsApp or Facebook Messenger chats. The Insider reports that the first "manager" was a chatbot. Human recruiters took over later, working from scripts Claude drafted in English, French and Spanish, according to Anthropic.

### Step 3: the OneClickVisa app

Candidates were told to install OneClickVisa from outside the Google Play Store. The app told recruits not to mention Russia, especially military topics, according to Anthropic. A screening module in it was named "Export to FSB".

### Step 4: the CRM and the trip

A self-hosted CRM tracked each recruit from first contact to arrival and scored them on travel readiness. Anthropic says Claude helped model routes less likely to be stopped and rehearse cover stories for border agents. OpenAI says recruits were routed to Khanty-Mansi in Siberia.

## How Skala used Claude, Codex, Grok and other AI tools

OpenAI calls this the most technically complex cross-platform setup it has seen, spanning more than 60 services and about ten AI models and tools: Codex, Claude, Cursor, Grok, Gemma, Qwen and others. ChatGPT produced ad images and translations and refined prompts for Grok-generated testimonial videos.

Anthropic's report is the most detailed on its own model. It lists these uses of Claude:

| Use | What Claude did, per Anthropic |
|---|---|
| CRM | Built and maintained the recruit tracker; an agent called Skala bot created client cards |
| Scripts | Drafted recruiter scripts in three languages |
| Targeting | Found WhatsApp, Facebook and Telegram groups in target regions |
| App | Built and maintained OneClickVisa, including a USDT wallet and virtual cards |
| Back office | Payroll, daily reports and dashboards for about 52 staff |
| Travel | Planned routes and rehearsed cover stories |
| Cloaking | Showed an error page to Facebook crawler IP addresses |

### What Claude refused

Anthropic says Claude declined four requests: falsifying a Zimbabwean bank statement, copying a Russian tourist voucher exactly, creating fake guarantee letters for recruits and adding military content to promotional material.

That is the uncomfortable part. Refusals blocked the obviously criminal steps, but the bulk of the work (a CRM, an Android app, payroll, translations) looks like ordinary software tasks when requested one at a time. Defense One reports that when accounts were banned, the operators asked Claude how to evade monitoring and set up replacements.

## Who was targeted?

The targets were economically vulnerable men of military age in low-income countries. OpenAI lists about 20 countries, with Burundi, Sierra Leone, Yemen, Malawi, Zimbabwe, Madagascar and Sudan as the main ones. Anthropic names Zimbabwe, Eswatini, DR Congo, Botswana and Ecuador and says at least ten others were hit. Meta describes worldwide targeting focused on Southern Africa, plus diaspora groups and foreign students.

<figure>
  <img src="/assets/images/experimental/skala-technologies-ai-russian-war-recruitment-key-figures.svg" alt="Three headline figures for the Skala Technologies recruitment operation from OpenAI's report" width="1200" height="675" loading="lazy">
  <figcaption>Tens of thousands of leads produced only dozens of recruits. Data: OpenAI.</figcaption>
</figure>

## Did it work? The numbers

Barely. OpenAI counts about 70,000 claimed leads since 2025, a figure that includes negative reactions to ads, and about 70 claimed recruits. That is roughly 0.1 per cent. In Zimbabwe the success rate was 0.4 per cent.

Anthropic's snapshot of September 2026 shows the funnel narrowing at every step. Its report calls the outcome extremely low returns.

<figure>
  <img src="/assets/images/experimental/skala-technologies-ai-russian-war-recruitment-september-funnel.svg" alt="Bar chart of the September 2026 recruitment funnel from 190 candidates to one enlistment" width="1200" height="675" loading="lazy">
  <figcaption>Of about 190 people who entered the pipeline in September, one was recorded as enlisted. Data: Anthropic.</figcaption>
</figure>

The operation was still run like a business. On 27 August 2026 alone it spent $390 on ads and logged 1,153 leads at $0.34 each, 2,326 messages and 16 passports, according to Anthropic. Managers had quotas of 30 leads a day and three recruits a month.

Low conversion does not mean low harm. The Insider, citing The New York Times, reports that some recruits have died in the war. OpenAI notes at least 6.5 million roubles in unpaid wages.

## The OneClickVisa app: spyware with a visa form

The app is the part most relevant to defenders, because it turned recruits' phones into tracking devices. Anthropic's static analysis found 35 commands that trigger 26 actions. Static analysis means reading the app's code without running it.

Required permissions included geolocation, camera, microphone, contacts, SMS, call logs and bank account access. The app could:

- report location, calls and messages and list installed apps;
- take photos and screenshots and record up to five minutes of audio;
- enter a "lost mode" that reports location about every 30 seconds, shows a full-screen lock banner and sounds an alarm;
- block its own uninstall, and with device administrator rights lock or wipe the phone;
- report when the phone stayed still for 90 minutes during working hours.

OpenAI adds that the apps could covertly photograph the user. The INPACT and All Eyes on Wagner investigators examined version 1.2.98 and also report surveillance and device-control features, according to The Insider.

## Timeline of the Skala operation

<figure>
  <img src="/assets/images/experimental/skala-technologies-ai-russian-war-recruitment-timeline.svg" alt="Timeline of the Skala operation from January 2026 domain registration to December disclosure" width="1200" height="675" loading="lazy">
  <figcaption>The operation ran for most of 2026 before the coordinated takedown. Data: Anthropic and Meta reports.</figcaption>
</figure>

Anthropic dates the main domain, oneclickvisa[.]pro, to 18 January 2026 and the CRM domain to 20 January. An account was flagged in September 2026 after about three and a half months of activity, and Anthropic's threat intelligence team then mapped at least 12 accounts. Meta removed the ads in October. OpenAI says its own investigation began with a tip from Anthropic.

## How this compares with earlier recruitment reporting

Russia recruiting foreigners under false pretences was already documented. What is new is the operator's name, the AI-built tooling and the inside view of the funnel.

| Source and date | What it showed |
|---|---|
| The Insider, February 2026 | Published intercepts on foreign recruitment, cited by Anthropic |
| Zimbabwe foreign ministry, March 2026 | Public warning about recruitment to Russia, per Anthropic |
| CITE, August 2026 | Reported a Russian national arrested at Harare airport in June |
| Amnesty International, September 2026 | Reported on recruitment of foreign nationals and human trafficking |
| Anthropic, OpenAI, Meta, 15 December 2026 | Named Skala, the apps, the AI tools and the funnel numbers |

### How the three company reports differ

| Point | Anthropic | OpenAI | Meta |
|---|---|---|---|
| Operator named | Skala Technologies, high confidence | Skala Technologies, likely for clients | None |
| Headline numbers | 190 in, 15 arrived (Sept) | 70,000 leads, about 70 recruits | None |
| Staff | About 52, five Moscow offices | About 50, Moscow and Raduzhny | None |
| Focus | Claude misuse, app analysis | Cross-platform tooling | Platform enforcement |

Other cases on this site where operators leaned on commercial AI include [Silent Lynx using an AI agent for espionage in Tajikistan](/experimental/silent-lynx-hermes-ai-agent-tajikistan-espionage/) and [Operation Snowball's jailbroken agent against a telecom](/experimental/operation-snowball-jailbroken-deepseek-agent-telecom/). Skala differs because the AI ran a back office rather than a hacking campaign.

## How defenders and platforms can detect it

There is no network intrusion to hunt here, so detection sits with mobile device owners, platforms and organisations that support at-risk job seekers. None of the three reports maps the activity to MITRE ATT&CK.

### Indicators published by the sources

Anthropic published a downloadable indicator list and a YARA rule for the app. YARA is a pattern-matching format for identifying malware files. Key indicators include:

- core domains: oneclickvisa[.]pro, oneclickvisa-app[.]pro, oneclickvisa[.]net, relocare[.]app, crmocv[.]ru, skalafoundation[.]com, skalafoundation[.]ru, skala-tech[.]com;
- fake news sites: zw-today[.]com, zim-daily[.]com, afri-beat[.]com;
- a shared Moscow server at 158.255.3[.]189 that hosted several of these sites.

Use the full list in Anthropic's report rather than this excerpt.

### Behaviours worth flagging

- **Mobile fleets:** sideloaded apps holding SMS, call log, location and device administrator rights together, especially ones that block uninstall.
- **Ad and social platforms:** Pages that post for one or two days and vanish, and landing pages that serve error pages to the platform's own crawler addresses, a trick called cloaking.
- **AI providers:** single accounts that combine CRM building, passport data handling and border-evasion questions. Anthropic stresses that banning single accounts is not enough; detection has to follow the network.

## What defenders should do

1. **Block the published indicators** in mobile threat defence, DNS filtering and secure web gateways, using Anthropic's indicator ZIP.
2. **Run the YARA rule** against Android app samples collected by your mobile threat defence or sandbox.
3. **Restrict sideloading** on managed Android devices and alert on new device administrator grants.
4. **Warn at-risk communities.** Universities with foreign students, diaspora organisations and job-placement services in the targeted countries should explain the lure: civilian jobs in Russia with large sign-on bonuses and an app to install.
5. **Share signals across platforms.** The takedown worked because Anthropic tipped OpenAI and both approached Meta. Trust and safety teams should have a route for that kind of exchange.
6. **Review AI usage policies** if you run an AI platform: Anthropic responded by making deceptive recruitment its own enforcement area with dedicated detection.

## Open questions

- **Who paid Skala?** OpenAI says likely military recruitment clients; Anthropic found no evidence of FSB or military direction. Neither names a client.
- **Were the payments real?** Anthropic could not confirm salaries, bribes at border hubs or the 500,000-rouble payments per enlisted recruit that the files describe.
- **How many people were harmed?** The recruit counts come from the operators' own records, which may be inflated or incomplete.
- **Is it over?** Meta is monitoring for the network to return, and Anthropic says its new detection has already caught accounts created after the first bans.

## The bottom line

Skala Technologies shows how far a small company can get when it treats commercial AI models as its engineering, marketing and HR departments: a CRM, a spyware app and multilingual scripts, built by about 50 people. The output was tiny, about 70 recruits from 70,000 leads, but each one was a person deceived into a war. The useful lesson for defenders is that coordinated sharing between AI providers and platforms, not single-account bans, is what took it down.

## Sources

- [Anthropic: Disrupting a deceptive recruitment operation (GTG-23003)](https://www.anthropic.com/news/disrupting-deceptive-recruitment-russia)
- [OpenAI: How OpenAI disrupted a deceptive Russian war recruitment operation](https://oai.link/disrupting-deceptive-war-recruitment-russia)
- [Meta: Reporting a deceptive recruitment network across tech platforms](https://transparency.meta.com/recent-updates/reporting-deceptive-recruitment-network-across-tech-platforms)
- [The Insider: Russian company used AI to develop app for recruiting foreigners](https://theins.press/en/news/300755)
- [Defense One: Inside a deceptive, global, AI-powered Russian recruiting campaign](https://www.defenseone.com/threats/2026/12/inside-deceptive-global-ai-powered-russian-recruiting-campaign/417874/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
