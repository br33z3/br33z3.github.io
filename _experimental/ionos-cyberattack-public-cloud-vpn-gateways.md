---
title: "Ionos Cyberattack: Why Every VPN Key Should Be Rotated"
short_title: "Ionos Cyberattack"
description: "Ionos cyberattack: the host confirmed unauthorised access to its Public Cloud after a 4-day VPN Gateway outage across 5 countries. What is known and what to rotate."
date: 2026-12-02
order: 234
image: /assets/images/experimental/ionos-cyberattack-public-cloud-vpn-gateways.png
image_alt: "Ionos cyberattack on the Public Cloud taking VPN gateways and Kubernetes control planes offline"
tags: [Ionos cyberattack, IONOS Cloud, cloud security, VPN security, Kubernetes security, incident response]
tldr:
  - "Ionos confirmed on 2 December 2026, in a statement to heise online, that its security systems detected unauthorised access to its Public Cloud. It has not said how the attackers got in or whether customer data was taken."
  - "The visible damage started on 29 November 2026 at 09:28 UTC, when the IONOS Cloud VPN Gateway service went down. Four days later it was still listed as a major outage with no recovery time."
  - "Managed Kubernetes control planes, provisioning of VPN and NAT gateways and load balancers, cloud servers, VPS and the Cloud Panel were also disrupted at sites in Germany, France, the UK, Spain and the US."
  - "Unconfirmed reports say admin credentials were downloaded on 24 October and customer VPN pre-shared keys were taken. Until Ionos says otherwise, customers should rotate PSKs, API tokens and console access."
faq:
  - q: "Was Ionos hacked?"
    a: "Yes. On 2 December 2026 Ionos told heise online that its security systems identified unauthorised access to its Public Cloud, that it restricted some services as a precaution, and that it is in contact with the responsible security authorities."
  - q: "Why is the Ionos VPN Gateway down?"
    a: "The IONOS Cloud VPN Gateway service has been unavailable since 29 November 2026. Ionos has now confirmed a cyberattack on its Public Cloud, and heise reports the outages were caused at least in part by that attack. Ionos has given no recovery time."
  - q: "Which Ionos services are affected by the cyberattack?"
    a: "The status pages list the VPN Gateway service, Managed Kubernetes control planes, provisioning of VPN and NAT gateways and load balancers, cloud servers, VPS, the Cloud Panel and internal customer support tools. Running workloads were reported as unaffected."
  - q: "Was customer data stolen in the Ionos cyberattack?"
    a: "Ionos has not said. Anonymous reader reports to heise claim attackers took over identity management and stole customer VPN pre-shared keys, but Ionos has confirmed neither claim."
  - q: "Should I change my Ionos VPN pre-shared key?"
    a: "Yes. German outlets it-daily and blogspan advise customers to replace the pre-shared keys of their VPN connections once the gateways return, even without confirmed compromise, because a stolen PSK could let someone impersonate one end of a tunnel."
  - q: "When did the Ionos attack start?"
    a: "The first visible symptom was the VPN Gateway outage on 29 November 2026. According to it-daily, the outlet wirtschaft tv reported on 30 November that admin credentials were downloaded on 24 October and the access was detected on 26 November. Ionos has not confirmed those dates."
  - q: "Do Ionos customers have to report the incident under GDPR?"
    a: "Possibly. Ionos acts as a data processor for many customers. If Ionos notifies a customer of a personal data breach, that customer, as controller, generally has 72 hours to report it to its supervisory authority."
---

For four days, companies that link their offices to IONOS Cloud over site-to-site VPN had no tunnel unless they built a replacement themselves. On 2 December 2026, Ionos finally said why: its security systems had detected unauthorised access to its Public Cloud.

In short: the Ionos cyberattack is a confirmed intrusion into the Public Cloud of Ionos, the German hosting and cloud provider owned by United Internet. It knocked out the VPN Gateway service, Kubernetes control planes and parts of the cloud server and VPS platform at sites in five countries, and it has not yet been explained.

This article sets out what Ionos has confirmed, what is only reported, which services and locations are affected, and what IONOS Cloud customers should rotate now. The answer to the headline is simple: when a provider cannot say whether your tunnel keys were taken, you treat them as taken.

* TOC
{:toc}

## What happened in the Ionos cyberattack?

Ionos confirmed the incident in a statement to heise online that arrived on Wednesday afternoon, 2 December 2026. The company said its security systems identified unauthorised access to its Public Cloud, that it immediately restricted some services to protect customers and internal systems, that it informed customers according to the impact on them, and that it is in close contact with the responsible security authorities.

It declined to give details while the investigation continues. It did not name the authorities, describe how the attackers got in, or say whether customer data left its network.

heise reports that Ionos locations in Germany, France, the United Kingdom, Spain and the United States are affected, and concludes that the outages were caused at least in part by the attack.

### How the story first became public

The first public sign was a status page entry. At 09:28 UTC on Sunday, 29 November 2026, the IONOS Cloud status page reported a disruption of the VPN Gateway service, saying customer VPN tunnels and connections might be disrupted. According to heise, reader emails suggesting a cyberattack started arriving a day later.

Also on 30 November, the portal wirtschaft tv reported an incident citing industry sources, as summarised by it-daily. heise put the reader reports to Ionos at the start of the week, and the confirmation followed on 2 December. That makes this story four days old at most when this article was written.

## Ionos cyberattack timeline

The status pages never use the word "attack". They describe technical disruptions. Reading them alongside the press coverage gives this sequence (status page times are in UTC):

| Date and time | Event | Source |
|---|---|---|
| 24 October 2026 | Admin credentials for cloud infrastructure reportedly downloaded (unconfirmed) | wirtschaft tv via it-daily |
| 26 November 2026 | Unauthorised access reportedly detected (unconfirmed) | wirtschaft tv via it-daily |
| 27 November, 17:06 | IONOS Cloud phone support listed as unavailable | status.ionos.cloud |
| 29 November, 09:28 | VPN Gateway service disruption opened | status.ionos.cloud |
| 29 November, 16:29 | Ionos publishes instructions for self-managed VPN gateways | status.ionos.cloud |
| 30 November, 06:43 | Managed Kubernetes control plane API servers unavailable | status.ionos.cloud |
| 30 November, 11:38 | Provisioning of VPN and NAT gateways and load balancers affected | status.ionos.cloud |
| 30 November, afternoon | Cloud servers, VPS and Cloud Panel disruption on the consumer status page | blogspan, heise |
| 1 December, 12:09 | Kubernetes control planes reported available again, under monitoring | status.ionos.cloud |
| 2 December, 11:58 | Kubernetes status set back to degraded | status.ionos.cloud |
| 2 December, afternoon | Ionos confirms unauthorised access to its Public Cloud | heise |

<figure>
  <img src="/assets/images/experimental/ionos-cyberattack-public-cloud-vpn-gateways-timeline.svg" alt="Timeline of the Ionos cyberattack from reported credential theft on 24 October to confirmation on 2 December" width="1200" height="675" loading="lazy">
  <figcaption>The visible outage began on 29 November, but unconfirmed reports place the first access more than a month earlier. Data: status.ionos.cloud, heise, it-daily.</figcaption>
</figure>

blogspan notes that the phone hotline outage on 27 November cannot be tied to the incident from public information. It is listed here because it is the earliest open entry, not because it is proven to be related.

## Which Ionos services are affected?

The VPN Gateway service is the most serious casualty. On 2 December it was still shown as a major outage on the IONOS Cloud status page, with no recovery time. Ionos told customers there was no reliable information on when it would return and recommended falling back to self-managed VPN gateways.

### What is a VPN gateway and a pre-shared key?

A VPN gateway is the managed endpoint that terminates encrypted tunnels between a customer's own network and its cloud network. In a site-to-site setup, the office router talks to the cloud gateway, and servers on both sides reach each other as if they were on one network.

A pre-shared key (PSK) is a secret string both ends of an IPsec tunnel know in advance and use to prove who they are. Anyone who holds the PSK and can reach the right address may be able to pose as one end of the tunnel.

### Managed Kubernetes and provisioning

On 30 November, Ionos said the Managed Kubernetes control plane API servers were unavailable. Workloads kept running, but customers could not change their clusters, and automation that scales node pools or checks cluster status could fail.

A control plane is the management layer of a Kubernetes cluster. Its API server is where every change, from deploying an application to adding a node, is requested. Losing it freezes a cluster in its current state.

On the status page read for this article, Managed Kubernetes was marked as degraded in most locations, and provisioning was degraded in 11 locations: DE/FKB, DE/FRA, DE/FRA/2, DE/TXL, ES/VIT, FR/PAR, GB/BHX, GB/LHR, US/EWR, US/LAS and US/MCI.

<figure>
  <img src="/assets/images/experimental/ionos-cyberattack-public-cloud-vpn-gateways-impact.svg" alt="Key figures of the IONOS Cloud attack: five countries, eleven degraded locations, four days of outage" width="1200" height="675" loading="lazy">
  <figcaption>The outage spans every IONOS Cloud region; the 33-day figure is a press report Ionos has not confirmed. Data: status.ionos.cloud, heise, it-daily.</figcaption>
</figure>

### Cloud servers, VPS and the Cloud Panel

The consumer-facing status page added a "technical disruption" for cloud servers, VPS and the Cloud Panel on 30 November. The Cloud Panel is where customers turn servers on and off and open a virtual console.

One heise reader said the shutdown and restart buttons were disabled and the server did not respond to input through the remote console. From 2 December, Ionos also listed restrictions on internal customer support tools, warning that support might not be able to answer every account question.

## What is confirmed and what is only reported?

This incident is full of claims that sound specific but have not been confirmed. Keeping them apart matters, because they lead to different decisions.

| Claim | Status | Who says it |
|---|---|---|
| Unauthorised access to the Public Cloud | Confirmed | Ionos, to heise |
| Services restricted as a precaution | Confirmed | Ionos, to heise |
| Authorities involved | Confirmed, not named | Ionos, to heise |
| Sites in DE, FR, UK, ES and US affected | Reported | heise |
| Admin credentials downloaded on 24 October | Unconfirmed | wirtschaft tv, via it-daily |
| Detection on 26 November, 33 days later | Unconfirmed | wirtschaft tv, via it-daily |
| Identity management taken over | Unconfirmed | Anonymous heise readers |
| Customer VPN PSKs stolen | Unconfirmed, not confirmed by Ionos | Anonymous heise readers |
| Customer Kubernetes projects affected | Unconfirmed | heise readers; the service remains disrupted |
| Customer data stolen | Unknown | Ionos has not commented |

heise also reports that more than one insider described pressure from management to stay quiet. That is a claim about internal culture, not about the attack, and it has not been verified.

### Why the identity management claim matters

Identity management (IDM) is the system that decides who can log in to what. If attackers controlled it, they could have created or reused administrator accounts across the platform. Shutting services down would then be a reasonable step while access is rebuilt, which would fit the pattern of broad restrictions. That is an inference, not a finding, and Ionos has not said so.

## Who is affected and how to check your exposure

Every IONOS Cloud customer who used the managed VPN Gateway, NAT gateways, load balancers or Managed Kubernetes in any of the affected locations should assume they are in scope. Customers of cloud servers and VPS through the Cloud Panel are affected by the service disruption, even if their data was not touched.

Ionos says it informed customers according to the impact on them. If you received such a notice, it is the most specific information you will get, so read it carefully and keep it.

Questions to answer for your own environment:

- Which of your sites connect to IONOS Cloud through a managed VPN Gateway, and where else is each PSK stored (router configs, password managers, old emails or tickets)?
- Which API tokens, service accounts and Cloud Console users exist, and which have admin rights?
- Which Kubernetes clusters run in IONOS Cloud, and which credentials sit in their Secrets or kubeconfig files?
- Did you build a self-managed VPN gateway as a workaround, and is it hardened and logged?

blogspan's author, who runs a small IT company, points out that the cloud VPN is often treated as something that just runs, and nobody remembers where the key is stored. That is exactly the gap this incident exposes.

## How to detect misuse after the Ionos attack

Ionos has published no indicators of compromise, attacker infrastructure or ATT&CK techniques. Detection therefore has to be built around what an attacker could do with the assets that reportedly were at risk.

### Log sources to review

1. **VPN peer logs on your own side.** Check IKE and IPsec logs on the office routers and firewalls that terminate IONOS tunnels. Look for negotiations from unexpected peer addresses, repeated failed phase 1 attempts and tunnels that came up during the outage window when the Ionos gateway was supposed to be down.
2. **Cloud API and console audit logs.** Review logins and API calls to your IONOS Cloud contract from 24 October onward, the earliest date in the unconfirmed reports. Focus on new users, new tokens, changed permissions and new resources.
3. **Kubernetes audit logs.** If you export them, look for reads of Secrets, new service accounts, new role bindings and pods you did not deploy.
4. **Downstream systems.** Credentials stored in the cloud are used elsewhere. Check databases, Git hosting, container registries and object storage for logins from unknown addresses.

### ATT&CK techniques to hunt for

The following mapping is our own reading of the reported claims, not something Ionos or the press published:

| Reported risk | MITRE ATT&CK technique | What to hunt |
|---|---|---|
| Stolen admin credentials | T1078 Valid Accounts | Admin logins from new locations or at odd hours |
| Stolen PSKs used to join tunnels | T1133 External Remote Services | Unexpected VPN peers and tunnel setups |
| Credentials read from configs or Secrets | T1552 Unsecured Credentials | Secret reads and config exports |
| Changes to cloud accounts | T1098 Account Manipulation | New keys, roles or users on your contract |

## How to mitigate: what IONOS Cloud customers should do now

German outlets it-daily and blogspan both advise customers to replace VPN pre-shared keys once the gateways are restored, even without confirmed compromise, and to renew API tokens and Cloud Console access. In priority order:

1. **Inventory first.** List every tunnel, PSK, API token, service account and kubeconfig tied to IONOS Cloud, and where each copy is stored.
2. **Rotate VPN pre-shared keys** on both ends of every tunnel when the managed gateway returns. Use long random keys, and consider certificate-based authentication where your equipment supports it.
3. **Revoke and reissue API tokens** and review Cloud Console users. Remove accounts nobody needs and enforce multi-factor authentication.
4. **Rotate Kubernetes credentials.** Issue new kubeconfig files and rotate every credential stored in cluster Secrets at the system that issued it.
5. **Harden the workaround.** If you built a self-managed VPN gateway, patch it, restrict who can reach it and send its logs to your SIEM. A rushed workaround can outlive the outage.
6. **Review logs from 24 October onward** using the sources above.
7. **Check your GDPR duties.** Ionos is a data processor for many customers. If it notifies you of a personal data breach, the 72-hour clock to report to the supervisory authority runs at your end, as blogspan and it-daily point out.

<figure>
  <img src="/assets/images/experimental/ionos-cyberattack-public-cloud-vpn-gateways-response.svg" alt="Six ordered response steps for IONOS Cloud customers, from key inventory to GDPR review" width="1200" height="675" loading="lazy">
  <figcaption>Rotation only works if you know where every key lives, so the inventory comes first. Guidance as reported by it-daily and blogspan.</figcaption>
</figure>

Rotation costs a few hours. As blogspan puts it in substance, a compromised tunnel into the company network costs far more.

## How does the Ionos attack compare with other cloud breaches?

The Ionos incident is the latest in a run of attacks on the management layer of cloud platforms in November 2026. Two we have covered make useful comparisons: the [Rackspace Spot breach that exposed customer Kubernetes Secrets](/experimental/rackspace-spot-breach-kubernetes-secrets-shutdown/) and the [Air Force Cloud One breach that reached the control plane](/experimental/air-force-cloud-one-breach-control-plane/).

| | Ionos Public Cloud | Rackspace Spot | Air Force Cloud One |
|---|---|---|---|
| First public | 29 Nov 2026 (outage) | Mid-November 2026 | 27 Nov 2026 (Reuters) |
| Entry point | Not disclosed | Leaked credential via an observability system | Reportedly a software flaw |
| Layer hit | Public Cloud, VPN, Kubernetes control plane | Customer Kubernetes organisations | Platform control plane |
| Provider response | Services restricted, authorities informed | Tokens revoked, platform shut down | Updates frozen, admin rights cut |
| Customer data stolen? | Not stated | Secrets may have been read | Not confirmed |

The common thread is that the attacker targets the layer customers cannot see or log themselves. In each case, customers learned about the incident from outages or press reports before they had a full explanation from the provider.

There is also a difference. Rackspace published indicators and a concrete time window. Ionos, at the time of writing, has published neither, which leaves customers to assume the worst.

## Open questions

Several basic facts are still missing, and the sources do not agree on everything.

- **How did the attackers get in?** Ionos has given no entry point. The credential download on 24 October comes from a single industry-source report.
- **When did it start?** The press reports put first access at 24 October and detection at 26 November. The status page shows the first disruption on 29 November. Ionos has confirmed none of these as attack dates.
- **Were customer VPN keys or data taken?** Reader reports say PSKs were stolen; Ionos has not confirmed it. heise says it is unclear whether customer data was affected.
- **Who is behind it?** No group has claimed the attack, and no source names a suspect.
- **When will VPN gateways return?** There is no timeline. Ionos even scheduled Managed Kubernetes and API maintenance for 8 and 9 December, posted on 26 November, so further short disruptions are expected.

## Why this matters for a "sovereign" cloud

Ionos markets itself as a European, sovereign alternative to US hyperscalers, with many businesses and public bodies as customers. The incident also comes during a restructuring: United Internet announced 450 job cuts at IONOS in September, according to blogspan, and former SAP board member Thomas Saueressig becomes CEO on 1 April 2027.

None of that explains the attack. It does explain why customers and regulators will expect a full account. For other recent cases where silence from the provider was the main problem, see our report on the [pCloud Pass breach, the third password manager hit in November](/experimental/pcloud-pass-breach-password-manager-attack/).

## The bottom line

Ionos has confirmed an attack on its Public Cloud but not how it happened, how long it lasted or what was taken. The VPN Gateway service has been down since 29 November, and unconfirmed reports say attackers held admin credentials for a month and took customer VPN keys. Until Ionos proves otherwise, IONOS Cloud customers should rotate every PSK, token and cluster credential and check their logs back to 24 October.

## Sources

- [heise online: Cyberattack disrupts Ionos cloud VPS and other services](https://www.heise.de/en/news/Cyberattack-disrupts-Ionos-cloud-VPS-and-other-services-11546297.html)
- [it-daily: Unbefugter Zugriff: Ionos bestätigt Angriff auf Public Cloud](https://www.it-daily.net/shortnews/ionos-angriff-public-cloud)
- [blogspan: Ionos bestätigt einen Angriff auf seine Public Cloud](https://www.blogspan.net/ionos-cloud-angriff-vpn-gateways/)
- [IONOS Cloud status page](https://status.ionos.cloud/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
