---
title: "ICU Phishing Campaign: 818 Fake Banks, Operator Unmasked"
short_title: "ICU Phishing"
description: "The ICU phishing campaign ran 818 fake bank sites against 170+ US banks and credit unions. The operator's own infostealer infections gave him away."
date: 2026-12-02
order: 225
image: /assets/images/experimental/icu-phishing-campaign-818-fake-bank-sites.png
image_alt: "ICU phishing campaign summary card showing 818 fake bank domains aimed at more than 170 US banks"
tags: [ICU phishing campaign, KELA, bank phishing, phishing kits, credit unions, infostealers, threat intelligence]
tldr:
  - "KELA published research on 25 November 2026 on 'I See You' (ICU), a phishing campaign of 818 fake banking domains, most on .icu, copying more than 170 US banks and credit unions."
  - "On 25 November only 67 domains showed a live fake login, 171 showed the kit's 'Page Expired' licence notice, 424 sat on unreachable servers and 156 were dead."
  - "KELA traced one of 21 hidden origin servers to an operator active since at least 2020, using logs from infostealers that infected his own computers in 2021, 2023 and January 2026."
  - "The operator's name is withheld and was shared with law enforcement. No victim count or loss figure is public. Banks can check exposure with KELA's free Bank Phishing Check."
faq:
  - q: "What is the ICU phishing campaign?"
    a: "ICU, short for 'I See You', is a phishing operation documented by threat intelligence firm KELA on 25 November 2026. It used 818 look-alike domains, most on the .icu top-level domain, to steal online banking logins from customers of more than 170 US banks and credit unions."
  - q: "Which banks are targeted by the 818 fake bank sites?"
    a: "KELA says most targets are mid-sized regional and community banks and credit unions. It has not published the full list, but the operator it identified had targeted Wells Fargo, Chase, Huntington, Discover, Cash App and PayPal customers over several years."
  - q: "How do I know if my bank is being impersonated by ICU?"
    a: "KELA offers a free Bank Phishing Check lookup where a bank or credit union can enter its name or domain. It covers ICU and the earlier 'Suspended' campaign, including recently expired pages."
  - q: "How was the ICU phishing operator identified?"
    a: "KELA linked one origin server to an individual through stealer logs from his own machines. Infostealers infected his computers in 2021, 2023 and January 2026, the first two through cracked spam software he downloaded himself, and the logs show him running the campaign."
  - q: "Is a bank login page on a .icu domain real?"
    a: "No. KELA's advice to customers is blunt: a bank login page on a .icu domain is fake. Open the bank's app or type its address yourself instead of following links in texts or emails."
  - q: "What does the 'Page Expired' message on a phishing site mean?"
    a: "In the ICU kit it means the criminal renting the kit let the licence lapse. The notice tells the reader to contact the developer to renew it, which shows the kit is sold as a service to other operators."
  - q: "Is ICU the same as the 'Suspended' bank phishing campaign?"
    a: "No. KELA says ICU is a separate operation with a different registrar, top-level domain, hosting and phishing kit. The 'Suspended' network, published on 9 November 2026, used 248 live .com look-alikes and showed returning visitors a fake 'account suspended' page."
  - q: "How many people lost money to the ICU phishing campaign?"
    a: "That is not known. Help Net Security notes the public report gives no confirmed victim count or loss estimate. The operator's logs reportedly hold target lists of about 3,750 email addresses, which KELA does not have."
---

A phishing operator built 818 fake bank websites, hid every one behind Cloudflare, and was still caught, because his own computers kept getting infected with password-stealing malware. Those stolen logs now sit in a threat intelligence report, and his name sits with law enforcement.

In short: the ICU phishing campaign ("I See You", named after the .icu domains most of its sites use) is a bank phishing operation that threat intelligence firm KELA first made public on 25 November 2026. It used 818 look-alike domains to steal online banking logins from customers of more than 170 US banks and credit unions, most of them regional and community institutions. KELA traced one of the campaign's servers to an individual operator, active since at least 2020, through infostealer logs from his own machines. Help Net Security covered the findings on 1 December 2026.

This article covers how the ICU kit works, how KELA got past Cloudflare to a person, how it compares with KELA's earlier "Suspended" campaign, and what banks, security teams and customers should do before the holiday fraud peak.

* TOC
{:toc}

## What is the ICU phishing campaign?

ICU is a phishing-as-a-service operation aimed at US online banking customers. Phishing-as-a-service means one party builds and licenses a phishing kit, and other criminals rent it to run their own campaigns. Every ICU site runs the same kit with a different bank's logo and colours swapped in.

KELA counts 818 fake banking domains, most on .icu, a cheap generic top-level domain. They copy more than 170 US banks and credit unions. KELA says new domains were still being registered in mid-November, so the campaign was growing when the report went out.

<figure>
  <img src="/assets/images/experimental/icu-phishing-campaign-818-fake-bank-sites-by-the-numbers.svg" alt="Four headline figures of the ICU phishing campaign: 818 domains, 170+ banks, 21 servers, 67 live pages." width="1200" height="675" loading="lazy">
  <figcaption>Hundreds of domains, but only 67 were showing a live fake login on the day KELA counted. Data: KELA.</figcaption>
</figure>

### Who found it and when was it first reported?

KELA's Cyber Intelligence Center published the research on its blog on 25 November 2026 (the page metadata records 07:52 UTC). According to Help Net Security, KELA started tracking about 640 domains in early November and had reached 818 by 25 November. Registrations came in waves through 2026.

KELA released the findings in three forms: a public blog post, a redacted report with indicators of compromise for defenders, and a full unredacted report for law enforcement on request.

## How does an ICU phishing site work?

A victim usually arrives from a text message or an email, KELA says. The page does not open with a login form. It opens with a fake security check.

### Step 1: an alarming alert

On one site KELA captured, the first screen was an "Unusual Wire Activity Detected" alert asking the visitor to confirm or deny a wire transfer. In a season full of real fraud alerts, that kind of message feels routine and creates urgency at the same time.

### Step 2: a cloned bank login that asks twice

Next comes a copy of the bank's login page. It asks for the password twice. KELA's reading is that this lets the operator catch typos and confirm the password works before using it.

<figure>
  <img src="/assets/images/experimental/icu-phishing-campaign-818-fake-bank-sites-attack-chain.svg" alt="Four-step flow from a text or email lure to a fake wire alert, a cloned login and credential collection." width="1200" height="675" loading="lazy">
  <figcaption>The ICU kit puts an urgent wire-transfer check in front of the fake login to make the request feel normal. Data: KELA, Help Net Security.</figcaption>
</figure>

### Step 3: credentials leave by two routes

Stolen logins go to admin panels on throwaway hosts and to Telegram bots, KELA says. Help Net Security adds that some links passed through an intermediary site before the fake login, and that captured usernames and passwords went to separate collection sites the operator reviewed through a control panel or webmail.

### The "Page Expired" screen

When a site's licence runs out, the kit replaces the bank page with a "Page Expired" notice telling the reader to contact the developer to renew it, "only if you know him". KELA points out that line is written for the criminals renting the kit, not for victims. It is the clearest evidence that ICU is a commercial product rather than one person's toolkit.

## How many ICU sites are actually live?

Far fewer than 818 at any one moment. KELA's snapshot from 25 November 2026 breaks the domains down like this:

| Status on 25 November 2026 | Domains |
|---|---|
| Serving a live bank login page | 67 |
| Showing the kit's "Page Expired" notice | 171 |
| Live or recently expired (sum of the two above) | 238 |
| On servers that were unreachable | 424 |
| Dead | 156 |
| Total | 818 |

Help Net Security reports that KELA matched all but 11 of the 238 live or recently expired domains to a specific institution, using page branding or the domain name.

<figure>
  <img src="/assets/images/experimental/icu-phishing-campaign-818-fake-bank-sites-domain-status.svg" alt="Bar chart of ICU domain status: 424 unreachable, 171 expired, 156 dead and 67 live logins." width="1200" height="675" loading="lazy">
  <figcaption>Most ICU domains were dormant or expired on the day of the count, but dormant infrastructure can be switched back on. Data: KELA.</figcaption>
</figure>

### Why the real number of fake pages is probably higher

Some banks were impersonated on subdomains of a single domain. A wildcard certificate, one TLS certificate that covers every subdomain of a domain, means public Certificate Transparency logs can show only the wildcard entry and not each bank-branded subdomain under it. Certificate Transparency logs are public records of every certificate issued, and defenders often watch them for look-alike names. Help Net Security notes that this gap means the count of fake login pages is likely higher than the domain count.

## Who is targeted by the 818 fake bank sites?

Customers of mid-sized regional and community banks and credit unions, mostly. KELA's reasoning is that these institutions often have fewer resources to spot and take down look-alike domains than the largest national banks.

The operator KELA identified has a longer target list. Over several years, KELA says, he targeted customers of Wells Fargo, Chase, Huntington, Discover, Cash App and PayPal. That history comes from the operator's own logs, not from the 818-domain ICU set specifically.

### Has anyone lost money?

Nobody has said. The public report gives no confirmed victim count and no estimate of losses, as Help Net Security points out. The operator's logs reportedly hold phishing target lists of about 3,750 email addresses, mostly US individuals and businesses, but KELA does not have that list.

## How did KELA find the hidden servers behind Cloudflare?

Every ICU domain sits behind Cloudflare. Cloudflare acts as a reverse proxy: visitors see Cloudflare's addresses, and the real hosting machine, called the origin server, stays hidden. A takedown can remove a domain while the origin keeps running and serves the next one.

The cover had a gap. In the first hours after a domain is registered, before Cloudflare is switched on, it often points straight at its real server. KELA tracked those moments in historical DNS and NetFlow data. NetFlow is network traffic metadata (who talked to whom, when, and how much) collected by network operators. Help Net Security adds that email routing records and related addresses exposed more hosts. The result was 21 origin servers.

### From one server to one person

One of the 21 servers helped send the campaign's emails. According to Help Net Security, two hostnames the operator managed through a personal account had pointed to it, and records from a January 2026 malware infection contained a saved administrator login for that same server.

That is the pivot. An infostealer is malware that copies saved passwords, browser cookies, screenshots and system details from an infected computer and sends them to whoever runs it. Those logs are then traded or sold. The operator's machines were infected three times:

| When | What the logs showed, per KELA and Help Net Security |
|---|---|
| 2021 | Infection via cracked spam software he downloaded himself; a screenshot shows him downloading a cracked copy of SendBlaster Pro while logged in to his own webmail |
| 2023 | Second infection, again from cracked spam software; helped tie accounts across years to one person |
| January 2026 | Logs show him buying virtual phone numbers, setting up hosting and certificates, installing the kit, sending lures and reviewing stolen credentials |

<figure>
  <img src="/assets/images/experimental/icu-phishing-campaign-818-fake-bank-sites-timeline.svg" alt="Timeline from the operator's 2020 start and infostealer infections to KELA's 25 November report." width="1200" height="675" loading="lazy">
  <figcaption>Five years of the operator's own stealer logs did more to expose him than any of the 818 domains. Data: KELA, Help Net Security.</figcaption>
</figure>

The January 2026 machine also held Evilginx, an open-source tool that captures login sessions by sitting between the victim and the real site, and a local AI model he used to write lures. KELA says its researchers rebuilt this picture from historical network records and malware-collected data, without logging in to any of the operator's accounts.

KELA adds one more detail: the operator runs a YouTube channel. It has not published his name, and shares the identity and evidence only with verified law enforcement agencies on request.

## ICU vs the "Suspended" campaign: how do they compare?

ICU is KELA's second large US bank phishing find in a month. On 9 November 2026 it published research on the "Suspended" infrastructure. KELA states plainly that ICU is a separate operation, with a different registrar, top-level domain, hosting and phishing kit.

| | Suspended (published 9 Nov 2026) | ICU (published 25 Nov 2026) |
|---|---|---|
| Size | 248 live domains on 25 Oct; 300+ seen since May 2026 | 818 domains; 67 live logins on 25 Nov |
| Institutions copied | 189 US financial institutions | More than 170 US banks and credit unions |
| Domain style | [keyword]-[bank].com, with words like secure, disable, protect, cancel | Mostly .icu domains, some banks on subdomains |
| Signature trick | Returning visitors get a fake "account suspended" page | Licence-based "Page Expired" screen; password asked twice |
| Focus | Many business banking and treasury logins | Wire-transfer alert lure, retail and business customers |
| Hosting | Behind Cloudflare; origins on shared cPanel hosting | Behind Cloudflare; 21 origin servers found |
| Operator | Not identified; strongest lead a UK home broadband connection | One operator identified, active since at least 2020 |

Taken together, KELA says, the two campaigns show sustained pressure on customers of US regional banks and credit unions. The difference is depth: with Suspended, KELA reached a home connection that it called a lead rather than an identification. With ICU, it reached a named person.

Phishing kits keep adding tricks to survive. We covered two other recent examples: [TheMailer, a kit that rewrites lures with AI until they reach the inbox](/experimental/themailer-ai-phishing-kit-inbox-loop/), and [the DOM mirroring technique behind the DOMDIFFER adversary-in-the-middle kit](/experimental/dom-mirroring-phishing-domdiffer-aitm/). ICU is simpler than both. Its weak point was the operator, not the kit.

## How do you detect ICU phishing domains?

KELA has not published MITRE ATT&CK mappings or a public indicator list. Indicators are in the redacted report, available on request. Based on what the public sources describe, these are the signals worth building on.

### Domain and certificate monitoring

- **Newly registered .icu domains containing your brand.** KELA specifically recommends watching low-cost top-level domains such as .icu, including domains that look parked or expired.
- **Wildcard certificates on look-alike domains.** One wildcard entry in Certificate Transparency logs can hide several bank-branded subdomains, so treat a wildcard on a suspicious name as a reason to enumerate its subdomains.
- **"Page Expired" pages.** KELA's lookup counts recently expired pages because an expired page means a working phishing site was there until recently.

### Network and traffic signals

- **Admin panels and webmail logins on newly registered .icu domains** in your own traffic, which KELA lists as a hunting lead for security teams.
- **Origin servers from the redacted report.** Block them at the network edge. Removing a Cloudflare front leaves the server running.

### Customer-side fraud signals

- Logins from new devices shortly after a customer reports an "unusual wire activity" message.
- Customers who report being asked for their password twice on what they thought was your site.

## What should banks and credit unions do now?

In priority order:

1. **Check exposure today.** Enter your institution's name or domain in KELA's free Bank Phishing Check. It covers ICU and the Suspended campaign.
2. **Push listed domains into blocklists and fraud alerts.** Add any domain impersonating you to email and web filters and to customer fraud monitoring.
3. **File takedowns at two layers.** Send requests to the domain registrar and to Cloudflare. KELA stresses that removing only the Cloudflare front leaves the origin serving.
4. **Recheck before closing a case.** KELA's Suspended research showed kits that fake their own takedown for repeat visitors. Confirm a site is gone from a fresh IP address over several days.
5. **Warn customers before the holiday rush.** Tell them plainly that you will never ask them to confirm a wire transfer through a link.
6. **Reduce the value of a stolen password.** Phishing-resistant sign-in, such as passkeys, and step-up checks on new payees blunt a kit that only harvests passwords. They do less against session-capture tools like Evilginx, which this operator also held, so session and device anomaly checks matter too.

## What should bank customers do?

KELA's advice for customers is short:

- Open your bank's app, or type its web address yourself. Do not follow links in texts or emails.
- Treat any urgent message about an unusual transaction as suspect, and call the number on the back of your card.
- Check the address bar before you sign in. KELA's rule: a bank login page on a .icu domain is fake.

The same habits protect against the fake verification pages covered in our guide to [ClickFix attacks in 2026](/experimental/clickfix-attacks-2026-new-variants-detection/), where the lure is also an urgent security check.

## Open questions

- **How many victims?** No victim count, loss figure or affected bank list is public.
- **Who controls the rest?** KELA links the operator to one of 21 origin servers. Help Net Security notes that control of the other 20 servers, and of the campaign's registrar and Cloudflare accounts, is unverified.
- **Who sold the kit?** The "Page Expired" notice points to a separate developer licensing the kit. KELA has not named that developer or said how many other operators rent it.
- **Will the identification lead to charges?** KELA has handed its evidence to law enforcement. No arrest or charge has been reported.
- **How complete is the count?** Subdomains behind wildcard certificates mean the true number of fake pages is likely higher than 818 domains suggest.

## The bottom line

The ICU phishing campaign is large but ordinary: one rented kit, hundreds of cheap .icu domains and Cloudflare in front. What makes it notable is how it unravelled. An operator who installed cracked spam tools on his own computers ended up feeding infostealer logs that showed him running the campaign. For banks, the practical lesson is to check the KELA lookup, take down both the domain and the origin, and tell customers that no real bank asks them to confirm a wire through a link.

## Sources

- [KELA: 818 Fake US Banking Sites: Pre-Holiday Phishing Campaign Exposed (25 November 2026)](https://www.kelacyber.com/blog/818-fake-us-banking-sites-pre-holiday-phishing-campaign-exposed/)
- [KELA: Not Actually Suspended: How a Bank-Phishing Network Fakes Its Own Takedown (9 November 2026)](https://www.kelacyber.com/blog/bank-phishing-campaign-fake-takedown/)
- [Help Net Security: Phishing operator targeting US banks exposed by malware on his own computers (1 December 2026)](https://www.helpnetsecurity.com/2026/12/01/kela-u-s-banks-phishing-report/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
