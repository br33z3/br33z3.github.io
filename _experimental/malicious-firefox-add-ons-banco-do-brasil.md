---
title: "Malicious Firefox Add-ons: 19 Fakes Target Banco do Brasil"
short_title: "Banco do Brasil Add-ons"
description: "Socket found 19 malicious Firefox add-ons, still live on AMO, that steal Banco do Brasil business passwords, cookies and one-time codes. How to block them."
date: 2026-12-15
order: 420
image: /assets/images/experimental/malicious-firefox-add-ons-banco-do-brasil.png
image_alt: "Malicious Firefox add-ons posing as Banco do Brasil diagnostic tools to steal corporate banking logins"
tags: [Firefox add-ons, Banco do Brasil, browser extension malware, banking fraud, Socket, threat intelligence]
tldr:
  - "Socket's Threat Research Team reported on 14 December 2026 that 19 malicious Firefox add-ons, published in 89 versions since 11 February 2026, target Banco do Brasil corporate internet-banking customers."
  - "The add-ons pose as 'diagnostic' tools that fake bank support staff ask victims to install. They show a replica password dialog, record every form field, upload cookies and browser storage every few seconds, and can push a full-screen prompt for one-time codes."
  - "Mozilla soft-blocked one related add-on on 28 August 2026, but Socket says all 19 listings were still live on addons.mozilla.org when it published, and they shipped 81 more versions after that block."
  - "Defenders should block the published add-on IDs with Firefox enterprise policy, treat any add-on ID ending in @bb.com.br as suspect, and alert on DNS traffic to the 54 domains in Socket's indicator list."
faq:
  - q: "Which Firefox add-ons target Banco do Brasil?"
    a: "Socket lists 19 live add-ons with names such as GF Diagnostico Usuarios, Diagnostico Empresas, Gestor Juridica, Cliente Juridica and BBModulo Gerente. Ten of them use add-on IDs ending in @bb.com.br, such as auditoria@bb.com.br and gestor@bb.com.br, which the bank does not publish."
  - q: "Are the malicious Banco do Brasil add-ons still on the Firefox add-ons site?"
    a: "Socket said all 19 listings were still live on addons.mozilla.org when it published its report on 14 December 2026. Only one related add-on, diagnostico-usuario@websessiondiagnostic.com, was soft-blocked by Mozilla, on 28 August 2026."
  - q: "What data do the fake Banco do Brasil Firefox add-ons steal?"
    a: "Later versions capture the value of every input field on every site, including passwords, and upload cookies, localStorage and sessionStorage every 5 to 8 seconds. Earlier versions copied bank login requests and showed a fake dialog asking for the branch, account and 8-digit account password."
  - q: "How do victims end up installing these add-ons?"
    a: "Socket describes a social-engineering lure: someone posing as bank support tells the business customer to install a 'diagnostic' add-on, and early versions only activated after a 6-digit code given by that fake support contact. Banco do Brasil warns that such fraud arrives by email, SMS, WhatsApp or phone."
  - q: "How do I check if a malicious add-on is installed in Firefox?"
    a: "Open about:addons and about:support and compare the installed add-on IDs with Socket's list. Treat any add-on with an ID ending in @bb.com.br, or a bank-branded 'diagnostic' or 'modulo' name, as suspect and remove it."
  - q: "What should a company do if one of these add-ons was installed?"
    a: "Socket advises changing the chave J and account passwords from a clean device, asking the bank to end sessions and review transactions, and re-enrolling any authorisation device if a code was typed into an unexpected prompt. Treat every site visited while the add-on was installed as exposed."
  - q: "Who is behind the Banco do Brasil Firefox add-on campaign?"
    a: "Socket does not attribute the campaign to a known group. By inference it describes a Portuguese-speaking actor focused on Brazil, and it says the activity shares a target with Positive Technologies' 2025 Phantom Enigma report but no code or infrastructure."
  - q: "Can firms block Firefox extensions centrally?"
    a: "Yes. Firefox enterprise policies include an ExtensionSettings policy that can block specific add-on IDs with installation_mode set to blocked, or allow only an approved list. Socket recommends an allowlist on machines used for corporate banking."
---

Nineteen add-ons on Mozilla's official store pretended to be Banco do Brasil "diagnostic" tools, and Socket says every one of them was still available when it went public. Over ten months they grew from a simple password grabber into a remote-controlled stealer that can paint a fake one-time-code prompt over the real bank page.

The campaign is a set of malicious Firefox add-ons aimed at Banco do Brasil's corporate internet-banking customers. It was first reported on 14 December 2026 by Socket's Threat Research Team (researcher Kush Pandya), and The Hacker News covered it on 15 December. Socket says there was no public reporting on these add-ons before its own, and it does not tie them to any known group.

This article explains what the add-ons do, how the lure works, who is exposed, and how to find and block them.

* TOC
{:toc}

## What are the malicious Firefox add-ons targeting Banco do Brasil?

They are 19 browser extensions listed on addons.mozilla.org (AMO), Mozilla's add-on store, between 11 February and 7 December 2026. A browser extension, also called an add-on, is a small program that runs inside the browser and, with the right permissions, can read and change every page the user opens.

According to Socket, the 19 listings came from 19 throwaway developer accounts and shipped 89 public versions in total. Each account was created roughly 2 to 22 minutes before its listing went up. The add-ons carry names that sound like bank support utilities, such as Verificação Completa Chave J, GF Diagnostico Usuarios, Diagnostico Empresas, Gestor Juridica and BBModulo Gerente.

### Why do some add-on IDs end in @bb.com.br?

Every Firefox add-on declares an ID, often written like an email address. Ten of the 19 use IDs on the bb.com.br pattern, for example auditoria@bb.com.br, gestor@bb.com.br and portalcliente@bb.com.br. bb.com.br is the bank's real domain, but anyone can type it into an add-on manifest, so the ID proves nothing about who built it. Socket advises treating any add-on ID ending in @bb.com.br as suspect.

### 19 or 20 add-ons?

The numbers differ slightly between sources. Socket counts 19 live listings. The Hacker News headline also says 19, but its bullet list has 20 entries because it includes diagnostico-usuario@websessiondiagnostic.com, the add-on Mozilla blocked in August. Both counts describe the same campaign.

<figure>
  <img src="/assets/images/experimental/malicious-firefox-add-ons-banco-do-brasil-key-figures.svg" alt="Headline figures: 19 live add-ons, 89 builds, 54 actor domains and 53 average daily users" width="1200" height="675" loading="lazy">
  <figcaption>A small user count hides a busy operation: 89 builds and dozens of fresh domains in ten months. Data: Socket Threat Research.</figcaption>
</figure>

## Who is the target?

The target is the business side of Banco do Brasil, one of Brazil's largest banks. Socket says the add-ons focus on the PJ (pessoa jurídica, meaning legal entity or company) platform on autoatendimento.bb.com.br, and specifically on its login and account-password flows. The Hacker News refers to the business platform as BB Digital PJ.

That choice matters. Corporate accounts usually hold larger balances than personal ones and are run by finance staff who expect to deal with bank support. A message saying support needs to "run a diagnostic" is plausible in that setting.

### How many people installed them?

AMO reported 53 average daily users across all 19 listings, with 14 on GF Diagnostico Usuarios, and no weekly downloads. Socket points out that AMO derives these figures from update checks, so they are not a victim count. In targeted business fraud, a handful of installs at the right companies can still be very costly.

## How does the attack work?

The add-ons are not spread by drive-by downloads. Socket describes a social-engineering lure in which the victim is persuaded to install the add-on.

### The fake support lure

Someone posing as bank support asks the business customer to install a "diagnostic" add-on. Early builds stayed quiet until the user entered a 6-digit activation code "from support", which was checked on the attacker's server. That step keeps casual reviewers and automated scanners from seeing the malicious behaviour, and it ties each install to a live conversation with the fraudster.

Banco do Brasil's own guidance, cited by both Socket and The Hacker News, says this kind of fraud reaches companies by email, SMS, WhatsApp or phone, often with scare tactics such as a threat to close the account within 24 hours.

### Getting past Firefox's banking protection

Mozilla has a protection called Quarantined Domains: since July 2023, according to Socket, add-ons are blocked by default on six Brazilian online-banking hosts, including autoatendimento.bb.com.br. Socket found that one build's popup walks the user through turning that protection off for the add-on. In other words, the lure has to talk the victim past a safeguard built for exactly this threat.

<figure>
  <img src="/assets/images/experimental/malicious-firefox-add-ons-banco-do-brasil-attack-chain.svg" alt="Six-step chain from a fake bank support call to encrypted upload of stolen banking data" width="1200" height="675" loading="lazy">
  <figcaption>The add-on does nothing clever until a person is talked into installing and enabling it. Data: Socket Threat Research.</figcaption>
</figure>

## What do the add-ons steal?

Socket splits the code into two phases. Both are aimed at taking over a corporate banking session.

### Phase one: bank logins and a fake password dialog

From February and March 2026, the add-ons copied the body and headers of Banco do Brasil token login requests, matched by keywords in the URL. From 3 March, a content script on pages whose address contained apf-apj-autoatendimento drew a replica of the bank's "select an account and enter the password" dialog, hid the real password box, and collected the branch (agência), account (conta) and 8-digit account password in plain text. Socket counted 18 builds carrying this fake dialog.

A content script is code that an extension injects into web pages it has permission to access, which lets it read and change what the user sees.

### Phase two: capture everything

From 17 August 2026, with GF Diagnostico Usuarios version 4.1.0, the add-ons moved to Manifest V2 and widened their reach. Manifest V2 is the older Firefox extension format, which still allows broad background access. Socket says phase-two builds:

- capture the full value of every input, text area and drop-down on every site and frame, passwords included;
- upload cookies, including HttpOnly cookies that page scripts cannot normally read, plus localStorage and sessionStorage, every 5 to 8 seconds;
- report the active tab's address every 3 to 15 seconds and on each navigation;
- send the public IP address, browser user agent and an install ID.

Socket notes that the bank's front end keeps session tokens in sessionStorage, under names it lists, but says it confirmed this only in code, not in a live session. Fifteen of the 19 listings were serving phase-two builds when Socket published.

### Remote control and one-time codes

From 29 September 2026, the add-ons poll the operator's server for commands and can render attacker-supplied HTML as a full-screen overlay in the active tab. The overlay asks for a code, such as a one-time code, and sends back whatever the user types. Socket is careful to say this is inferred from the client code; it did not observe the server side.

This is the step that defeats many second factors. If the operator is watching a live session, a prompt for "the code you just received" looks routine to the victim.

### Hiding the traffic

Later builds tightened operational security:

| Date | Change Socket observed |
|---|---|
| 6 Oct 2026 | Adaptive polling, as fast as every 1.5 seconds |
| 19 Oct 2026 | Command-and-control traffic encrypted with AES-256-GCM |
| 28 Oct 2026 | Server addresses hidden with Base64 encoding |
| 30 Oct 2026 | API routes renamed and a new custom header |
| 5 Nov 2026 | Self-uninstall command added |
| 17 Nov 2026 | Polling every 2 seconds, 3-second heartbeat |

Command and control (C2) is the channel an attacker uses to send instructions to malware and receive stolen data. Socket points out a weakness here: the AES key comes from a passphrase hardcoded in all 45 encrypted builds, so defenders who captured traffic can decrypt it.

Socket also highlights what the add-ons do not use: none of the 89 builds uses eval, new Function, WebSockets, Telegram, Discord or webhooks. Apart from public-IP lookups to api.ipify.org and icanhazip.com, all requests go to the operator's own /api/*.php endpoints.

<figure>
  <img src="/assets/images/experimental/malicious-firefox-add-ons-banco-do-brasil-timeline.svg" alt="Timeline of the Banco do Brasil add-on campaign from first listing to Socket's report" width="1200" height="675" loading="lazy">
  <figcaption>One Mozilla block in August did not stop the campaign; the most capable features arrived after it. Data: Socket Threat Research.</figcaption>
</figure>

## What infrastructure does the campaign use?

Socket lists 53 domains used for C2 in the form api.&lt;domain&gt;/api/, plus one more actor domain, conexaoprotocolo.com, that appears only inside an add-on's domain list, for 54 in total. Examples include chavejverificacao.com, websessiondiagnostic.com, chronvera.com, corsasedan.com and unosedan.com.

According to Socket, the domains are .com registrations at NameCheap with one-year terms and Cloudflare name servers, registered in 17 batches between 5 January and 7 December 2026. The first registration came 36 days before the first listing, which suggests planning rather than improvisation.

Socket also found an early-warning signal: a tiny 177-byte placeholder page titled "Global Route Hub" appeared on candidate domains before they were used in builds. Watching for that page on newly registered domains could surface infrastructure before it goes live. The full list of 54 domains, 89 build hashes and other indicators is in Socket's report; link to it rather than copying from secondary coverage.

## How did Mozilla respond?

Mozilla soft-blocked one add-on, diagnostico-usuario@websessiondiagnostic.com, on 28 August 2026 for deceptive or fraudulent functionality. A soft block disables installed copies but lets users re-enable them. Socket says the other 19 listings went on to publish 81 more versions after that block and remained live when it published. The Hacker News reports no separate statement from Mozilla.

## How does this compare with other extension campaigns?

Malicious extensions are a steady trend in December 2026 coverage, but this one stands out for being on the official store and for its narrow target.

| Campaign | Browser | Delivery | Main goal | Reported by |
|---|---|---|---|---|
| Banco do Brasil add-ons | Firefox | Official AMO listings, fake support lure | Corporate bank logins, session theft, one-time codes | Socket, 14 Dec 2026 |
| [Roblox stealer extensions](/experimental/roblox-malware-youtube-chrome-extensions-stealer/) | Chrome | YouTube videos, Developer mode install | Cookies, passwords, wallets, AI sessions | Check Point, 4 Dec 2026 |
| [Lunex Stealer fake Google Translate](/experimental/lunex-stealer-fake-google-translate-extension/) | Chromium | Installed by a stealer after a script loader | CSP stripping, file access, command execution | ThreatDown, 3 Dec 2026 |

The pattern is the same in each case: a browser extension sits where passwords, cookies and one-time codes are typed, so it can see more than most desktop malware. The difference here is that the add-ons passed store listing and stayed there. Socket also notes that Positive Technologies' 2025 Phantom Enigma report targeted Banco do Brasil too, but says it found no shared code or infrastructure markers.

For another example of attackers dressing up as a real bank, see our breakdown of [JANET#LEDGER's fake Halkbank statements](/experimental/janet-ledger-vip-keylogger-fake-halkbank-statements/).

## How to detect the malicious add-ons

Socket's guidance gives defenders several concrete places to look.

### On endpoints

- Check about:addons and about:support in Firefox, and search each profile's extensions.json, for the add-on IDs in Socket's list.
- Look for bank-branded add-on names such as "Gestor BB PJ", "Atendimento Empresa BB" or "Operador (PJ)", which Socket lists as names to watch.
- Hunt in extension code for strings Socket names, including div-senha-conta, DRAW_SURFACE, UNINSTALL_EXTENSION and X-Transport-Enc.

### In network and DNS logs

- Alert on DNS or proxy traffic to the 54 domains, especially api.* subdomains.
- Look for requests to /api/*.php with an X-Transport-Enc: v1 or X-Cache-Tag: v1 header, and JSON bodies with v, iv and ct fields.
- Watch for clients polling endpoints such as remote-commands.php, dispatch.php, e06.php or nx06.php every few seconds.
- Watch for new domains on the elisabeth and simon Cloudflare name servers that serve the "Global Route Hub" page.

### ATT&CK techniques Socket maps

Socket maps the activity to 21 MITRE ATT&CK techniques. The most useful for detection engineering are T1176.001 (Browser Extensions), T1056.001 (Keylogging), T1056.002 (GUI Input Capture), T1111 (Multi-Factor Authentication Interception), T1539 (Steal Web Session Cookie), T1185 (Browser Session Hijacking), T1573.001 (Symmetric Cryptography) and T1041 (Exfiltration Over C2 Channel).

## How to protect your organisation

In priority order:

1. **Block the known IDs now.** Use the Firefox ExtensionSettings enterprise policy with installation_mode set to blocked for every ID in Socket's list.
2. **Allowlist add-ons on banking machines.** Socket recommends allowing only approved add-ons on computers used for corporate banking. That also stops the next campaign with new IDs.
3. **Keep Quarantined Domains on.** Do not let users override Firefox's default block on banking hosts; treat any instruction to disable it as a red flag.
4. **Brief finance and treasury staff.** Real bank support will not ask you to install a browser add-on. Share Banco do Brasil's warning about calls, WhatsApp messages and 24-hour account-closure threats.
5. **If an add-on was installed, act from a clean device.** Change the chave J and account passwords, ask the bank to end sessions and review transactions, re-enrol any authorisation device if a code was typed into an unexpected prompt, and treat every site used during the infection as exposed.
6. **Feed the indicators into DNS filtering.** Block the 54 domains and monitor for the placeholder page on new registrations.

## Open questions

The sources leave several gaps:

- **Losses.** Neither Socket nor The Hacker News reports any confirmed fraud amounts or named victim companies.
- **Server side.** The overlay and one-time-code theft are inferred from client code; Socket did not see the operator's server issue those commands.
- **Self-removal.** Socket describes an uninstall command added in November but says it did not test it, and that later builds replaced it with a routine that did not actually remove the add-on.
- **Store response.** Why 19 listings survived a related block in August is not explained, and no Mozilla statement was published alongside the coverage.
- **Attribution.** Socket's view of a Portuguese-speaking, Brazil-focused actor is an inference, not a link to a known group.

## The bottom line

The Banco do Brasil add-ons show that an official store listing is not proof of safety: 19 fake bank tools stayed live on AMO for months while gaining keylogging, session theft and a remote prompt for one-time codes. The fix is policy, not vigilance: allowlist add-ons on every machine that touches corporate banking, and never let a "support" caller decide what runs in your browser.

## Sources

- [Socket: malicious Firefox add-ons target Banco do Brasil corporate customers](https://socket.dev/blog/malicious-firefox-add-ons-banco-do-brasil)
- [The Hacker News: 19 malicious Firefox extensions target corporate banking passwords, cookies and one-time codes](https://thehackernews.com/2026/12/19-malicious-firefox-extensions-target.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
