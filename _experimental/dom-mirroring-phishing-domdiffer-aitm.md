---
title: "DOM Mirroring Phishing: The AiTM Trick Behind DOMDIFFER"
short_title: "DOM Mirroring Phishing"
description: "DOM mirroring phishing lets kits like DOMDIFFER log in from the attacker's own browser. Push says it beat filters 2-4x more often than any other kit."
date: 2026-12-01
order: 192
image: /assets/images/experimental/dom-mirroring-phishing-domdiffer-aitm.png
image_alt: "DOM mirroring phishing explained, the AiTM technique used by the DOMDIFFER and BlueKit kits"
tags: [DOM mirroring phishing, DOMDIFFER, AiTM phishing, browser-in-the-middle, BlueKit, passkeys, phishing detection]
tldr:
  - "DOM mirroring is an adversary-in-the-middle phishing technique: the attacker's own browser signs in to the real site and streams the page's HTML structure to the victim, who types into a working copy."
  - "Push Security says the DOM mirroring kit DOMDIFFER had the highest breakthrough rate from August to October 2026, two to four times the next kit, mostly via fake calendar event lures."
  - "Because the session starts in the attacker's browser, there is no stolen cookie to replay, and both Push and Netcraft say Device Bound Session Credentials do not protect against it."
  - "Enforced passkeys stop all four AiTM classes, but only where weaker sign-in methods are removed. Kits now swap to device code phishing or remote access tools when one path is closed."
faq:
  - q: "What is DOM mirroring phishing?"
    a: "DOM mirroring phishing is an adversary-in-the-middle technique where the attacker's browser loads the real sign-in page and sends its HTML structure to the victim's browser, which rebuilds a working copy. The victim's typing and clicks are relayed back, so the real sign-in happens in the attacker's browser."
  - q: "What is the DOMDIFFER phishing kit?"
    a: "DOMDIFFER is Push Security's name for an AiTM phishing kit that targets corporate Google and Microsoft accounts. Push first saw it in February 2026, believes it grew out of the NakedPages kit, and says it ranked first by breakthrough rate from August to October 2026."
  - q: "How is DOM mirroring different from Evilginx?"
    a: "Evilginx is a reverse proxy: the victim's own browser runs the vendor's real page on the attacker's domain, and the attacker later replays the stolen session cookie. In DOM mirroring the sign-in runs in the attacker's browser from the start, so there is no cookie to move and no browser fingerprint mismatch."
  - q: "Do passkeys stop DOM mirroring phishing?"
    a: "Yes, where they are enforced. A passkey response is bound to the site that requested it, so it does not work through a relay. Push warns that accounts still allowing a password and one-time code can be downgraded, and that passkeys do not stop device code phishing."
  - q: "Does Device Bound Session Credentials (DBSC) protect against browser-in-the-middle attacks?"
    a: "No. Push and Netcraft both say DBSC cannot protect against browser-in-the-middle, because the session is created on the attacker's device and is bound to that device. Push also says Entra Token Protection covers native apps, not browser cookies."
  - q: "What is the difference between DOM mirroring and pixel streaming?"
    a: "Pixel streaming sends the victim a video or image of the attacker's remote browser, which can look laggy or blurred. DOM mirroring sends the page's real markup, which the victim's browser draws natively, so it looks and behaves like the genuine page."
  - q: "How can defenders detect DOMDIFFER?"
    a: "Push documents a bare eight-character URL token on the landing page, a client that loads socket.io-client.js, domdiffer.js and index.js, and Socket.IO events such as domchanges and updateBrowserUrl. Netcraft adds WebSocket traffic on login-like pages and rrweb used outside normal analytics."
  - q: "Is browser-in-the-middle phishing new?"
    a: "No. The researcher mrd0x described browser-in-the-middle in 2022, and the open-source EvilPuppetJS proof of concept mirrored pages with diffDOM in September 2023. What changed in 2026 is that criminal kits use the approach at scale."
---

The most successful phishing kit of late 2026 does not fake Google's sign-in page. It shows the victim the real one, rebuilt live from a browser the attacker controls. Push Security says this kit, which it calls DOMDIFFER, got past email, web and safe-browsing filters two to four times as often as any other kit it tracked from August to October 2026.

In short: DOM mirroring phishing is an adversary-in-the-middle (AiTM) technique in which the attacker's browser performs the real sign-in and streams the page's structure to the victim, so MFA is satisfied and the session is born on the attacker's machine. Enforced passkeys stop it; cookie-binding controls do not.

* TOC
{:toc}

## What is DOM mirroring phishing?

DOM mirroring phishing is a way of relaying a login through an attacker's browser while showing the victim a fully working copy of the real page. The DOM, or Document Object Model, is the tree of elements a browser builds from a web page; mirroring it means copying that tree to another browser and keeping it in sync.

Push Security's VP of research, Luke Jennings, set out the mechanism in an 18 November 2026 post. The attacker's browser loads the genuine sign-in page, turns its DOM into data, sends a copy to the victim, then sends every change as it happens. The victim's browser rebuilds the page with the vendor's own scripts removed. Whatever the victim types goes back to the attacker's browser, which enters it on the real site.

The result looks like the real page because it is built from the real page's markup. It is not a screenshot, a video or a hand-made clone.

<figure>
  <img src="/assets/images/experimental/dom-mirroring-phishing-domdiffer-aitm-how-it-works.svg" alt="Six-stage flow of a DOM mirroring phishing attack from lure to session in the attacker's browser" width="1200" height="675" loading="lazy">
  <figcaption>The victim never touches the real sign-in page: a remote browser does, and the session starts there. Data: Push Security, Netcraft, Joe Security.</figcaption>
</figure>

## Why does AiTM phishing keep evolving?

AiTM phishing exists to beat multi-factor authentication. A kit sits between the victim and the real service, relays the password and second factor as they are typed, and keeps the session the service hands out at the end. MFA codes and push approvals do not help, because the victim completes them in real time for the attacker.

The classic tool was a reverse proxy such as Evilginx, released in 2017. Services fought back by checking the browser itself. Push says Google now blocks sign-ins it cannot distinguish from a man-in-the-middle attack, using browser telemetry that a proxy or relay script cannot fake. Push's DOMDIFFER profile adds that simple reverse proxying of Google's sign-in is no longer possible.

The attacker's answer was to run a real browser at the back end. A real browser produces genuine telemetry, copes with new sign-in steps and redesigns without site-specific code, and works against any brand. The remaining question was how to show that remote browser to the victim. DOM mirroring is the answer that is winning.

## What are the four classes of AiTM phishing kits?

Push groups current AiTM kits into four classes by how the sign-in page reaches the victim. Vendors use many other labels for the same mechanisms, including browser-in-the-middle (BitM), real-time phishing panels and synchronous relay, which is why reports on the same kit can sound different.

| Class | What the victim's browser gets | Who completes the sign-in | Examples Push names | Push's view of prevalence |
|---|---|---|---|---|
| Reverse proxy | Vendor's real page on the attacker's domain | Victim's browser, via the proxy | Evilginx, NakedPages, VoidProxy | Classic AiTM |
| Replica page | The kit's own copy of the page | Kit backend, script or human operator | Sneaky 2FA, Mamba 2FA, Tycoon 2FA | Most common today |
| Pixel streaming | Video frames of a remote browser | Attacker's browser | Laurseraph (before its switch) | Rarest |
| DOM mirroring | Rebuilt HTML from a remote browser | Attacker's browser | DOMDIFFER, BlueKit, PhantomDOM | Newest, fastest growing |

<figure>
  <img src="/assets/images/experimental/dom-mirroring-phishing-domdiffer-aitm-four-classes.svg" alt="The four AiTM phishing kit classes: reverse proxy, replica page, pixel streaming and DOM mirroring" width="1200" height="675" loading="lazy">
  <figcaption>DOM mirroring combines the realism of a reverse proxy with the authenticity of a remote browser. Classification: Push Security.</figcaption>
</figure>

Browser-in-the-browser (BitB), a fake pop-up window with a drawn-on address bar, is a separate trick. Push describes it as a change to how the page is presented, not to how the sign-in is relayed, and any class can use it.

### Why attackers prefer mirroring to pixel streaming

Pixel streaming was the original BitM idea, which the researcher mrd0x wrote about in 2022. Its weakness is that the victim sees a picture, with lag and blur. Push notes that Laurseraph, a pixel-streaming kit aimed at Google accounts, has since switched to DOM mirroring.

A mirror is real HTML drawn by the victim's own browser. It also keeps the vendor's scripts off the phishing domain, where a reverse proxy would let them run and possibly notice something is wrong. And it is cheap: Push says it can be assembled from browser automation and open-source libraries such as rrweb and diffDOM.

## What is DOMDIFFER?

DOMDIFFER is the name Push Security gives to an AiTM kit targeting corporate Google and Microsoft accounts. It has not been linked to a known phishing-as-a-service brand. Push first saw it in February 2026, just before a first wave in March, and says it went quiet in April and May before returning over the summer.

Push believes DOMDIFFER grew out of NakedPages, an older reverse-proxy kit. Its stated reasons are overlapping domain infrastructure, similar phishing URL structures and a reused anti-bot gate template. Push's charts of new hostnames per month show DOMDIFFER becoming the dominant strain of the family from March 2026.

### How DOMDIFFER handles Google and Microsoft differently

The kit uses two methods. For Microsoft sign-ins, Push says it still relies on a fairly standard reverse proxy, possibly built on Evilginx, and the traffic follows the same requests as a genuine Microsoft login. For Google, it uses DOM mirroring over a WebSocket to a remote browser instance.

The name comes from a file. The client loads `domdiffer.js`, which Push identifies as a renamed copy of diffDOM, an open-source library for calculating and applying differences between DOM trees. Patches arrive in `domchanges` events; other server events reset the page, pre-fill the email field, update the visible URL with the browser history API, and redirect the victim at the end.

### What a live DOMDIFFER-style session looks like

Joe Security published a sandbox analysis of a Google phishing kit with the same three client files: a Socket.IO client, a diffDOM build named `domdiffer.js`, and a custom `index.js`. Push lists that analysis as third-party research on DOMDIFFER.

Joe Security's capture showed a Cloudflare Turnstile gate first. After it was passed, the server set three cookies with a three-minute lifetime and returned a loader that decrypted itself inside the browser. The reconstructed session held 90 protocol records, 74 of them application events, flowing in both directions.

Two details stand out for defenders. The email address left the victim's browser as it was being typed, before any form was submitted. And click and submit handlers blocked normal browser navigation, so every step was decided by the backend, not by the page.

<figure>
  <img src="/assets/images/experimental/dom-mirroring-phishing-domdiffer-aitm-key-numbers.svg" alt="Key figures on DOMDIFFER and BlueKit, including breakthrough rate and hostnames per week" width="1200" height="675" loading="lazy">
  <figcaption>Small numbers, big effect: one kit led for three straight months while being rebuilt from free libraries. Data: Push Security, Netcraft, Joe Security.</figcaption>
</figure>

## How does BlueKit compare with DOMDIFFER?

BlueKit is the clearest independent confirmation that DOM mirroring is a trend, not one vendor's finding. Netcraft researcher Harry Everett reported on 25 June 2026 that the phishing-as-a-service platform, first documented by Varonis Threat Labs, was operational at scale, with about 70 hostnames detected in one week.

Netcraft calls the technique browser-in-the-middle; Push files BlueKit under DOM mirroring. They describe the same mechanism. BlueKit loads the real login page, such as Microsoft's, in an attacker browser and streams the live DOM to the victim with rrweb, a widely used open-source session-replay library, over a WebSocket. Images, fonts and stylesheets are fetched through a proxy endpoint on the kit's own infrastructure.

| | DOMDIFFER | BlueKit |
|---|---|---|
| Named and reported by | Push Security | Netcraft (first seen by Varonis) |
| Mirroring library | diffDOM, renamed `domdiffer.js` | rrweb |
| Main targets | Corporate Google; Microsoft via reverse proxy | Microsoft logins shown in Netcraft's report |
| Gate before the page | Anti-bot gate; Turnstile in Joe Security's sample | Custom CAPTCHA, fingerprinting, WebRTC IP check |
| Operator view | Not described | Live session view in the admin panel |

### BlueKit's anti-analysis layer

Netcraft lists the checks that run before any phishing content appears: random CSS filter values on every visit to defeat screenshot hashing, an obfuscated script over 1 MB that is rotated, a custom CAPTCHA that can imitate the target brand or Cloudflare, and fingerprinting of RAM, CPU count, screen and headless indicators. A WebRTC check compares the visitor's public IP as seen by a STUN server with the IP the kit sees, to spot analysts behind a proxy.

## Is DOM mirroring new?

Not as an idea. Push points to EvilPuppetJS, a red team proof of concept published on GitHub in September 2023 under the MIT licence. Its README describes streaming HTML from a Puppeteer-controlled browser to a target browser and letting the target control it remotely, and it lists diffDOM issues among its known problems. The GitHub API shows about 90 stars and no pushes since September 2023.

That is the same library DOMDIFFER uses three years later. It fits a pattern seen across offensive tooling: research tools show what is possible, and criminal kits adopt the idea once defences close the older routes. Our breakdown of [AdaptixC2 moving from red teams into real intrusions](/experimental/adaptixc2-c2-framework-ransomware-detection/) shows the same path for C2 frameworks.

<figure>
  <img src="/assets/images/experimental/dom-mirroring-phishing-domdiffer-aitm-timeline.svg" alt="Timeline from Evilginx in 2017 to DOMDIFFER ranking first in late 2026" width="1200" height="675" loading="lazy">
  <figcaption>The technique existed as a proof of concept in 2023; criminal use at scale arrived in 2026. Data: Push Security, Netcraft, GitHub API.</figcaption>
</figure>

## Who is affected?

Any organisation whose staff sign in to Google Workspace or Microsoft 365 through a browser with phishable methods: passwords plus SMS codes, authenticator codes or push approvals. Push says most DOMDIFFER detections came from fake calendar event lures, and it showed one attack that began with a fake Google Voice voicemail notice.

Delivery is not limited to email. Push says half of the attacks it sees never touch email, arriving instead through search ads, chat, social media, calendar invites or QR codes. That matters for the people who look at mail gateway statistics and see little: a kit with a high breakthrough rate is one the upstream controls are missing.

To check exposure, list which users and apps can still sign in without a phishing-resistant method, and which accounts allow a fallback to a password and one-time code.

## Why do common session protections fail?

Because the session never moves. In a reverse-proxy attack, the attacker steals the victim's session cookie and loads it into a different browser later, and that fingerprint mismatch is a detection signal. Netcraft points out that in BlueKit the session is created and used in the same attacker browser from the start, leaving no such signal.

Both vendors reach the same conclusion on Device Bound Session Credentials (DBSC), a browser feature that ties a session cookie to the device that received it. Netcraft says DBSC cannot protect against browser-in-the-middle. Push adds that DBSC simply binds the session to the attacker's device, and that Entra Token Protection binds tokens for native apps, not browsers.

Netcraft does note one structural cost for the attacker: the remote browser is itself exposed to the target site's fingerprinting and risk checks, so an anomalous attacker browser may trigger lockouts or extra challenges. Push says many kits route sign-ins through residential proxies to look like ordinary home connections.

## How do you detect DOM mirroring phishing?

Detection has to happen in the browser, in proxy and DNS logs, or in identity logs after the fact. None of the sources publishes MITRE ATT&CK mappings. Our own mapping is T1566.002 (Spearphishing Link) for delivery, T1557 (Adversary-in-the-Middle) for the relay and T1078 (Valid Accounts) for what follows.

### Network and proxy signals

- Requests for `/socket.io-client.js`, `/domdiffer.js` and `/index.js` from the same newly seen domain (Push, Joe Security).
- Landing URLs carrying a bare eight-character token as the only parameter, mixed case for the Microsoft path and lower-case hex for Google (Push).
- WebSocket traffic carrying encrypted or binary data on a page that looks like a login, and image, font or CSS requests served from a proxy endpoint rather than the real vendor (Netcraft).
- rrweb loaded on a page outside a known product analytics context. Netcraft stresses that rrweb on its own is not an indicator of compromise.

### Page and identity signals

- Socket.IO events named `domchanges`, `domreset`, `inputchange` and `updateBrowserUrl` in browser telemetry (Push).
- Sign-ins that complete from residential proxy ranges or new hosting infrastructure shortly after a user visits an unfamiliar domain.
- Users reporting a sign-in page that felt slightly slow to respond; Netcraft calls the added latency a possible signal.

Joe Security's published sample domain is `salemilaw[.]com`. For current indicators, use the vendors' pages listed under Sources rather than a static list.

## How do you defend against DOM mirroring phishing?

1. **Enforce passkeys or other FIDO2 methods for browser sign-ins.** Push says they stop all four AiTM classes, because the browser binds the response to the site that asked for it.
2. **Remove the fallbacks.** If an account still accepts a password plus one-time code, a kit can downgrade the sign-in. Phishing-resistant methods only help where weaker ones are gone.
3. **Close the other payloads.** Push saw the same fake event pages send Google users to an AiTM kit and Microsoft users to device code phishing. Restrict the device code flow to the users and devices that need it.
4. **Do not count DBSC or token binding as AiTM protection.** Treat them as defences against cookie theft by malware, not against a relay.
5. **Watch the identity provider, not only the mail gateway.** Alert on new sign-ins and new MFA registrations that follow a visit to a newly registered or rarely seen domain.
6. **Train for calendar and voicemail lures.** These were the main DOMDIFFER delivery routes Push described. Our guide to [Com group vishing attacks](/experimental/com-vishing-attacks-bling-libra-unit-42/) covers the phone-based side of the same session-theft goal.

For the related trend of kits that rewrite themselves until they reach the inbox, see our piece on the [TheMailer AI phishing kit](/experimental/themailer-ai-phishing-kit-inbox-loop/). For consent-based token theft that passkeys also do not stop, see [BluePhishing](/experimental/bluephishing-entra-agent-id-consent-phishing/).

## What is still unknown?

- **Breakthrough rate is Push's own metric.** It counts attacks that reached users of Push's product and got past upstream controls. No independent source has measured it, and the 2-4x figure should be read as a vendor measurement.
- **Who runs DOMDIFFER.** Push has not tied it to a named service or actor, and the link to NakedPages is Push's assessment from infrastructure and template overlap.
- **The rest of the top five.** Push said it would name the other four kits in a 2 December 2026 webinar; those names were not public when this article was written.
- **Naming.** Netcraft says browser-in-the-middle, Push says DOM mirroring, and other vendors use their own terms. Push also lists 3D+ and CorsProxy as DOM mirroring kits; we could not open independent reports on them.
- **PhantomDOM.** Push says a Microsoft 365 DOM mirroring kit by that name was reported on 5 November 2026. We could not reach the original report, so we have not described it further.

## The bottom line

DOM mirroring takes MFA relaying to its logical end: the attacker's browser does the whole sign-in, the victim only supplies the input, and there is no stolen cookie for defences to catch. The fix is not a new detection product but finishing the passkey rollout and removing every fallback a kit can downgrade to. Until then, expect kits like DOMDIFFER and BlueKit to keep reaching inboxes, calendars and chats that filters already cleared.

## Sources

- [Push Security: From reverse proxies to DOM mirroring, the evolution of AiTM attacks in 2026](https://pushsecurity.com/blog/aitm-phishing-dom-mirroring)
- [Push Security threat intelligence: DOMDIFFER](https://pushsecurity.com/threat-intelligence/domdiffer)
- [The Hacker News (Push Security contributed article): Most Wanted, the phishing kits getting past security controls](https://thehackernews.com/2026/11/most-wanted-phishing-kits-and.html)
- [Netcraft: Bluekit phishing-as-a-service, browser-in-the-middle evolved](https://www.netcraft.com/blog/bluekit-phishing-as-a-service-threat)
- [Joe Security: Google phishing kit, when phishing becomes a real-time remote browser](https://www.joesecurity.org/blog/2909557602925734728)
- [GitHub: nexon33/EvilPuppetJS](https://github.com/nexon33/EvilPuppetJS)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
