---
title: "WebRTC Skimmer: Lowe's and UserWay Hit in Two Days"
short_title: "WebRTC Skimmer"
description: "A WebRTC skimmer sat in a Lowe's CDN file for 9.5 hours, then the same operator altered UserWay's widget. How it works, who was hit and how to detect it."
date: 2026-12-18
order: 478
image: /assets/images/experimental/webrtc-skimmer-lowes-userway-magecart.png
image_alt: "WebRTC skimmer campaign that hit a Lowe's CDN file and the UserWay accessibility widget in December 2026"
tags: [WebRTC skimmer, Magecart, Lowe's, UserWay, supply chain attack, card skimming, Content Security Policy]
tldr:
  - "On 15 December 2026 a JavaScript file on Lowe's own CDN was changed to load a card skimmer on lowes.com checkout pages. Report URI says it was live for about 9.5 hours, and it stole card and contact data in a test order."
  - "The skimmer sent stolen data over an encrypted WebRTC data channel instead of a normal web request, which most Content Security Policy rules and Network-tab checks do not see."
  - "On 17 December the same operator, according to Report URI, changed UserWay's widget.js, a file loaded by an estimated 300,000 sites, to load skimmers built for up to 16 named shops."
  - "Neither Lowe's nor UserWay had published a statement at the time of writing, and no one knows yet how many real customers lost card data."
faq:
  - q: "What is a WebRTC skimmer?"
    a: "A WebRTC skimmer is malicious JavaScript on a checkout page that steals card details and sends them out through a WebRTC data channel, the browser feature built for video calls and peer-to-peer data. Because the data does not travel in an ordinary HTTP request, many web security controls never see it."
  - q: "Was Lowe's hacked?"
    a: "Report URI found that a React script on Lowe's CDN, lowescdn.com, was modified at 09:53 UTC on 15 December 2026 to load a skimmer on lowes.com checkout pages, and restored at 19:29 UTC. Lowe's had not commented publicly when TechTarget asked, so how the file was changed is unknown."
  - q: "Was my card stolen if I shopped at Lowe's online?"
    a: "Report URI advises treating any card order placed on lowes.com between about 09:53 UTC on 15 December and 01:48 UTC on 16 December 2026 as exposed. Contact your card issuer, watch statements, and be wary of messages that use your Lowe's order details."
  - q: "What happened to the UserWay widget?"
    a: "On 17 December 2026 cdn.userway.org/widget.js was changed to load a second script from an Amazon S3 bucket named userway-static. That script delivered skimmers written for a list of target shops. Report URI says a clean file was restored at 14:34:21 UTC the same day."
  - q: "Are the Lowe's and UserWay attacks linked?"
    a: "Report URI says yes: both used the same loader, a control host on the same parent domain, bigbullmarketing.com, and the same RSA encryption key. Reflectiz says the UserWay code resembles the jsDelivr loaders it found but has not established that the same attacker ran both."
  - q: "Does Content Security Policy stop WebRTC skimmers?"
    a: "Not by itself. Sansec and Guardio both note that CSP rules such as connect-src govern fetch, XHR and WebSocket traffic, not WebRTC peer connections. A strict script-src without unsafe-eval still helps, because it can stop the skimmer code from loading or running at all."
  - q: "How do I check if my site loaded the skimmer?"
    a: "Search page captures and script inventories for requests to topadi.com, bigbullmarketing.com subdomains, userway-static.s3.amazonaws.com and unknown cdn.jsdelivr.net/gh/ paths, and look for RTCPeerConnection activity on checkout pages. The full indicator lists are in the Report URI, Reflectiz and Guardio reports."
---

For nine and a half hours on 15 December 2026, anyone who paid by card on lowes.com may have handed their details to a criminal. The skimmer did not come from a third-party ad or plugin. It came from a React file on Lowe's own CDN, and it sent the stolen data out through WebRTC, the same browser feature that powers video calls.

In short: a WebRTC skimmer is card-stealing JavaScript that exfiltrates data over a WebRTC data channel instead of a normal web request. Report URI's Scott Helme first reported the Lowe's case on 16 December 2026, then tied the same operator to a compromise of the UserWay accessibility widget on 17 December. Reflectiz separately found WebRTC skimmer loaders on jsDelivr on 16 December.

* TOC
{:toc}

## What happened at Lowe's?

A JavaScript bundle on Lowe's CDN, `www.lowescdn.com/mfe/frw_comm_deps/latest/react@18.3.1.js`, was modified to load a skimmer. Report URI says the file is used by the cart and checkout pages, and the only change was one added function, wrapped so any error would be swallowed silently.

BreachNews reports that the file grew by just 316 characters. That function added a script tag pointing at a loader on `topadi.com`, a domain registered on 7 December.

Report URI did not just read the code. It placed a test order with a test card on the live Lowe's checkout and watched the skimmer fire, which is stronger evidence than a static code sample.

### How long was the Lowe's skimmer live?

Using the file's Last-Modified header, Report URI dates the change to 09:53:27 UTC on 15 December. It reported the problem to Lowe's and Akamai at 18:46 UTC, and the file was restored at 19:29:34 UTC.

The fix was not instant everywhere. Some CDN edge servers kept serving the infected copy until 01:25 UTC on 16 December, and the last one stopped by 01:48. The file was also served with a one-year browser cache lifetime, so a shopper's browser could have kept the bad copy longer.

<figure>
  <img src="/assets/images/experimental/webrtc-skimmer-lowes-userway-magecart-timeline.svg" alt="Timeline from the topadi.com registration on 7 December to the UserWay widget restore on 17 December." width="1200" height="675" loading="lazy">
  <figcaption>The operator registered its loader domain on 7 December and hit two major script sources within 48 hours (data: Report URI, Reflectiz).</figcaption>
</figure>

## What is a WebRTC skimmer?

WebRTC (Web Real-Time Communication) is a browser API that lets a page open direct audio, video or data connections to another machine. A data channel is the part of WebRTC that carries arbitrary bytes rather than media.

A Magecart skimmer is JavaScript injected into a shop's checkout that copies payment details as the buyer types them. The name comes from early attacks on Magento shopping carts and is now used for any client-side card skimming.

Put the two together and you get a skimmer whose stolen data never appears as an ordinary HTTP request. TechTarget notes that this keeps the traffic out of the browser's Network tab, which is where many people and tools look first.

### Is this the first WebRTC skimmer?

No. Sansec reported what it called the first WebRTC skimmer it had seen in March 2026, on the store of an unnamed car maker. Guardio Labs documented a larger WebRTC campaign, which it named PaperCut, on 22 November 2026, affecting about 80 US newspaper checkout pages through a shared payment form.

What is new in December is the targets. Instead of a niche plugin, the operator changed a file on a Fortune 100 retailer's own CDN and then a widget that BuiltWith estimates runs on about 300,000 live sites.

## How did the skimmer work, step by step?

Report URI's analysis describes a chain with a clear purpose at each step: stay invisible on normal pages, wake up only at checkout, and keep the stolen data off the usual inspection paths.

<figure>
  <img src="/assets/images/experimental/webrtc-skimmer-lowes-userway-magecart-attack-chain.svg" alt="Six-stage WebRTC skimmer chain from a tampered Lowe's React file to encrypted card data leaving over WebRTC." width="1200" height="675" loading="lazy">
  <figcaption>Each stage hides from a different control: the loader checks the page, and the theft rides a WebRTC data channel (data: Report URI).</figcaption>
</figure>

1. **The trusted file loads the loader.** The modified React file adds a script from `topadi.com`.
2. **The loader checks where it is.** The roughly 42 KB loader, which Report URI says is called "quickfetch", only returns its real content when the request comes from a Lowe's checkout page.
3. **It finds a relay.** The loader asks `lowes.bigbullmarketing.com` for a list of TURN relays. TURN servers forward WebRTC traffic when a direct connection is not possible, and the kit forces all traffic through them.
4. **The skimmer arrives over WebRTC.** The actual card-stealing code is sent in chunks over a data channel, checked with a SHA-256 hash and run with `eval`.
5. **It reads the form.** The skimmer collects card number, expiry date and CVV, plus name, address, phone and email from the shipping, billing and contact forms.
6. **It sends on Place Order.** When the buyer clicks Place Order, the data is encrypted with an embedded RSA public key and sent back over the data channel.

Report URI adds a detail that matters for defenders: one of the relays the kit uses is Cloudflare's legitimate public TURN service. Blocking it outright would break real applications, so it is not a useful indicator on its own.

## What happened to the UserWay widget?

UserWay sells an accessibility overlay that sites add with a small script, `cdn.userway.org/widget.js`. On 17 December 2026 that bootstrap file grew from 1,738 to 2,036 bytes, according to Report URI. The added code loaded a second script from `userway-static.s3.amazonaws.com`, an S3 bucket named to look like UserWay's.

Report URI says the larger UserWay files behind the bootstrap were protected by Subresource Integrity (SRI), a hash check that makes the browser refuse a changed file. The bootstrap itself was not, because it changes with each release, so that one unprotected file was enough.

### Which sites did the UserWay skimmer target?

The second-stage script carried a hard-coded target list. Report URI counted 9, then 10, 14 and finally 16 targets across successive builds on 17 December. It describes them by type: a footwear chain, a workwear brand, a wine retailer, an optics maker, car-parts and electronics retailers, a gym chain, a jobs site, a property-records site and a creator platform.

Each skimmer was written for one specific checkout. Report URI says the version for the jobs site also takes a national identity number. It confirmed that four of the ten early targets actually loaded the compromised script.

A bug widened the net. Report URI says sites not on the list fell through to a mode that watched every page, and its crawls saw the loader contacting a personal finance publisher, a link shortener and dozens of independent pharmacies.

Reflectiz, which also analysed the widget, describes a list of nine domains (eight in the US, one in Israel) in the build it saw, and says it has not established what the second stage collected. Its dataset contains 654 sites loading UserWay.

<figure>
  <img src="/assets/images/experimental/webrtc-skimmer-lowes-userway-magecart-numbers.svg" alt="Four key figures: 9.5 hours live at Lowe's, 80 plus loader domains, 16 UserWay targets, 300K UserWay sites." width="1200" height="675" loading="lazy">
  <figcaption>A small, targeted target list sat behind a script with very wide reach (data: Report URI, Reflectiz, BuiltWith estimate).</figcaption>
</figure>

## Who is behind the WebRTC skimmer campaign?

No source names a person or group. Report URI links the Lowe's and UserWay attacks to one operator because they share the same loader, the same RSA key and control hosts on the same parent domain, `bigbullmarketing.com`. It also says the operator holds more than 80 throwaway six-letter .com loader domains registered in early December.

The jsDelivr activity is less certain. Guardio's Yuval Barkan told The Hacker News that it is the same operator as PaperCut. Reflectiz, which found it, says it has not established whether the same people ran both. BreachNews reports that no researcher has tied the jsDelivr loaders to Lowe's or UserWay.

Report URI also describes two earlier probes by the Lowe's and UserWay operator: on 15 December, five UserWay customers had a language setting pointing to a loader file, and on 16 December one of 11,531 customer settings files at another accessibility overlay vendor was changed.

## How do the December waves compare?

The table below lines up the WebRTC skimmer reports by when they were first published. Only the Lowe's and UserWay rows are linked to each other by a researcher with shared infrastructure.

| Wave | First reported | Script source abused | Scale | Card theft confirmed? |
|---|---|---|---|---|
| Sansec car maker | March 2026 (Sansec) | Store compromise | 1 store | Skimmer recovered |
| PaperCut | 22 Nov 2026 (Guardio) | Shared newspaper payment form, jsDelivr | About 80 checkout sites | Stealer code analysed by Guardio |
| jsDelivr loaders | 16 Dec 2026 (Reflectiz) | Fake Vue, jQuery, Bootstrap files on jsDelivr | 8 sites | Not established |
| Lowe's CDN | 16 Dec 2026 (Report URI) | Lowe's own React file | 1 Fortune 100 retailer | Reproduced with a test card |
| UserWay widget | 17 Dec 2026 (Report URI, Reflectiz) | Vendor widget bootstrap | Up to 16 named targets | Not established |

<figure>
  <img src="/assets/images/experimental/webrtc-skimmer-lowes-userway-magecart-waves.svg" alt="Bar chart comparing sites targeted in each WebRTC skimmer wave, from 80 in PaperCut to 1 at Lowe's." width="1200" height="675" loading="lazy">
  <figcaption>The waves moved from many small sites to fewer, larger script sources with far more visitors (data: Guardio, Reflectiz, Report URI).</figcaption>
</figure>

The pattern also echoes November's Optimizely incident, where one compromised vendor script reached 178 brands; see our breakdown of the [Optimizely supply chain attack](/experimental/optimjack-optimizely-supply-chain-attack/). Report URI also reported on 7 December a separate Magento kit that edits a store's Content Security Policy instead of deleting it, found on 62 stores.

## Why does CSP miss WebRTC skimmers?

Content Security Policy (CSP) is a header that tells the browser which sources a page may load scripts from and send data to. Sansec explains that directives such as connect-src cover fetch, XHR and WebSocket, but not RTCPeerConnection, the WebRTC API. Chrome has an experimental `webrtc` directive, which Sansec notes is not standardised.

That does not make CSP useless. A strict script-src that blocks unknown hosts and drops `unsafe-eval` can stop the loader from loading or the skimmer from running. Report URI's own write-up shows that Lowe's React file loaded without SRI, so the browser had no way to notice that it had changed.

## Who is affected and how do I check exposure?

**Shoppers.** Report URI advises treating any card order on lowes.com placed while the file was modified, from about 09:53 UTC on 15 December to 01:48 UTC on 16 December, as exposed. Contact the card issuer, watch statements, and distrust follow-up messages using Lowe's details. Lowe's had not responded to TechTarget's questions at publication.

**Sites using UserWay.** Report URI lists exposure windows on 17 December of 09:28 to 10:33 and 11:15 to 11:33 UTC, but its own timeline shows the loader live again from 14:15 until the 14:34 restore. Check all three windows. BreachNews reports UserWay's status page later showed the widget as offline on all sites, with no reason given.

**Sites loading libraries from jsDelivr.** Check for files under `cdn.jsdelivr.net/gh/` that come from GitHub accounts you do not recognise, especially on the `@main` branch. Reflectiz says GitHub removed the five accounts it found on 16 December.

## How to detect a WebRTC skimmer

None of the reports publish MITRE ATT&CK mappings for this campaign, so the useful signals are behavioural and network-level. Most come from Reflectiz and Report URI.

### Browser and page signals

- RTCPeerConnection created on a checkout or payment page where your site has no video or chat feature.
- Data received over WebRTC being passed to `eval`, and a global object named `ChatSDK` (Reflectiz, jsDelivr loaders).
- A selector watching the security-code field, such as `#tCvv`, in a third-party library file.
- Image tags with an added `onload` handler that loads JavaScript (Reflectiz).
- A first-party file whose hash changes without a deploy, or an outbound script request to a host you never added.

### Network and log signals

- Requests to `topadi.com`, any `bigbullmarketing.com` subdomain or `userway-static.s3.amazonaws.com`.
- WebRTC traffic on UDP port 40000 from payment pages (Guardio and Reflectiz).
- CSP violation reports that suddenly stop, which Report URI's 7 December research shows can mean an attacker edited the policy.

The full indicator lists, including hashes and relay domains, are in the [Report URI Lowe's post](https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/), the [Report URI UserWay post](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/) and the [Reflectiz jsDelivr report](https://www.reflectiz.com/blog/webrtc-skimmer-github-jsdelivr/).

## What should defenders do?

1. **Add SRI to every static script**, including files on your own CDN. Report URI's first recommendation for Lowe's was exactly this, and SRI is what protected UserWay's larger files.
2. **Treat versioned URLs as immutable.** After tampering, purge the CDN and publish the fix under a new URL, because a one-year cache can keep the bad copy alive.
3. **Tighten CSP.** Use explicit script-src and connect-src lists, remove `unsafe-eval` and inline handlers, and make sure reports go somewhere monitored.
4. **Monitor payment-page scripts.** PCI DSS requirements 6.4.3 and 11.6.1 already ask for a script inventory and change detection on payment pages; both Report URI and Reflectiz point to them.
5. **Inspect WebRTC on checkout.** Reflectiz suggests reviewing connections with `chrome://webrtc-internals` and flagging any data channel on a payment page.
6. **Use hosted payment fields** where possible, so card data is typed into a payment provider's frame. Our [Cleverbridge breach analysis](/experimental/cleverbridge-data-breach-cvv-codes/) shows what is at stake when card data sits in reach of attackers.
7. **Review third-party widgets.** Ask vendors such as UserWay for remediation details, and pin or self-host widget code where the vendor allows it.

## What is still unknown?

- **How Lowe's file was changed.** No source says whether this was a stolen CDN credential, a build pipeline compromise or something else.
- **How many real customers were hit.** Helme told TechTarget the number cannot be known from outside the browser.
- **When the UserWay change began.** Report URI dates it to 03:37 UTC on 17 December and found a clean copy at 23:47 UTC on 16 December. Reflectiz says it first saw the payload at 23:53 UTC on 16 December. The sources have not reconciled this.
- **When UserWay fixed it.** Report URI says a clean file was back at 14:34 UTC; the UserWay status page logged an outage later that day.
- **Whether the jsDelivr wave is the same operator.** Guardio says yes, Reflectiz says not established.

## The bottom line

The December WebRTC skimmer campaign shows that the dangerous script is often one you already trust: your own CDN file or a widget you added years ago. Stolen card data sent over WebRTC slips past controls built for HTTP, so the defences that worked here are the boring ones: SRI on every script, strict CSP, and alerts when a payment-page file changes.

## Sources

- [Report URI: Magecart Hits the Fortune 100, Lowe's Infected with a Payment Card Skimmer (16 Dec 2026)](https://blog.report-uri.com/magecart-hits-the-fortune-100-lowes-infected-with-a-payment-card-skimmer/)
- [Report URI: Magecart Supply Chain Attack, UserWay Accessibility Widget Compromised (17 Dec 2026)](https://blog.report-uri.com/magecart-supply-chain-attack-userway-accessibility-widget-compromised/)
- [Report URI: Attackers Aren't Removing Your CSP, They're Editing It (7 Dec 2026)](https://blog.report-uri.com/attackers-arent-removing-your-csp-theyre-editing-it/)
- [Reflectiz: WebRTC skimmer loaders on GitHub and jsDelivr (16 Dec 2026)](https://www.reflectiz.com/blog/webrtc-skimmer-github-jsdelivr/)
- [Reflectiz: UserWay widget compromised with a WebRTC skimmer (17 Dec 2026)](https://www.reflectiz.com/blog/userway-widget-compromised-webrtc-skimmer/)
- [Guardio Labs: PaperCut, 80 US newspaper websites served a credit card stealer (22 Nov 2026)](https://guard.io/labs/papercut---80-us-newspaper-websites-served-a-credit-card-stealer)
- [Sansec: Novel WebRTC skimmer (March 2026)](https://sansec.io/research/webrtc-skimmer)
- [TechTarget: Lowe's website hack shows Magecart still alive and skimming (17 Dec 2026)](https://www.techtarget.com/news/lowes-website-hack-shows-magecart-still-alive-and-skimming/886240/)
- [The Hacker News: Hackers Abuse jsDelivr and Lowe's CDNs to Deploy WebRTC Payment Card Skimmers (17 Dec 2026)](https://thehackernews.com/2026/12/hackers-abuse-jsdelivr-and-lowes-cdns.html)
- [BreachNews: Payment card skimmers planted in Lowe's CDN file and UserWay's widget (17 Dec 2026)](https://breachnews.com/cyber-attacks/lowes-userway-magecart-payment-card-skimmers/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
