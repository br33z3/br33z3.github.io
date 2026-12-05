---
title: "Black October: Cyber Firms Turn Away Hack Victims"
short_title: "Black October Survey"
description: "Black October: a Reuters survey of 16 firms found October breaches up 30% to 100%, and Sygnia turned away as many victims in one day as in six months."
date: 2026-12-05
order: 293
image: /assets/images/experimental/black-october-cyber-firms-turn-away-hack-victims.png
image_alt: "Black October survey showing incident response firms turning away hack victims as AI-powered attacks surged"
tags: [Black October, incident response, offensive AI, agentic AI, Sygnia, ransomware, cyber resilience]
tldr:
  - "A Reuters survey of 16 incident response, technology and insurance firms, published on 30 November 2026, found most saw a sharp rise in breaches in October, with many putting it at 30% to 100%."
  - "Sygnia CEO Guy Segal told Reuters that on 29 October alone his firm rejected as many victims as it had from January to June 2026."
  - "Not everyone agrees on the scale: Rapid7 said severe incidents stayed level, and Sophos and Huntress reported flat October incident counts."
  - "The practical lesson: if responders are full, the help you have arranged in advance is the only help you can count on. Retainers, ready logs and rehearsed containment matter more than ever."
faq:
  - q: "What is Black October in cybersecurity?"
    a: "Black October is the name the security community gave to October 2026, after a run of high-profile breaches attributed to AI tools. Reuters reported the term on 30 November 2026, and Wiz had earlier used it for a cluster of incidents against AI developer platforms."
  - q: "Why are cyber firms turning away hack victims?"
    a: "According to a Reuters survey of 16 firms, incident response teams ran out of capacity after a sharp rise in breaches in October 2026. Sygnia said it turned away an Asian client, an American ransomware victim, a crypto company and several European firms on a single day."
  - q: "How much did cyberattacks increase in October 2026?"
    a: "Many firms in the Reuters survey put the increase at 30% to 100%. Kroll reported a 72% rise on a year earlier, LevelBlue 60%, Rapid7 41% and Booz Allen Hamilton 27%, while Sophos and Huntress said their incident counts were flat."
  - q: "Are AI agents behind the surge in cyberattacks?"
    a: "Experts quoted by Reuters credit freely available agentic AI tools with sharply raising attackers' effectiveness. The survey does not name specific tools or prove AI was used in each case, and Rapid7 said the rise was mostly in lower-level intrusions."
  - q: "What did the ransomware gang say about being too busy?"
    a: "Sygnia's CEO told Reuters that a US victim tried to pay a ransom and the gang replied that it was too busy and would return when it had capacity. That account comes from Sygnia and has not been independently confirmed."
  - q: "What should a company do if incident responders are fully booked?"
    a: "Arrange an incident response retainer before you need it, keep identity, cloud and endpoint logs ready to share, and pre-approve containment steps. The Canadian Centre for Cyber Security advises practising for incidents that unfold within hours rather than days."
  - q: "Is the Reuters Black October survey the first report of this?"
    a: "No. City AM reported on 11 November 2026 that Kroll's teams were near capacity, and Wiz reported a threefold rise in incident requests on 23 November. Reuters on 30 November called its survey the first global account of how breaches escalated in October."
---

On 29 October 2026, one incident response firm said no to as many hacked companies in a single day as it had in the first half of the year. A month later, a Reuters survey of 16 security firms suggests that was not a one-off: most saw a sharp rise in breaches in October, and some of the people you would call in an emergency are now too busy to pick up.

In short: Black October is the security industry's name for October 2026, when, according to a Reuters survey published on 30 November 2026, breaches rose 30% to 100% at many incident response firms and some, including Israel-based Sygnia, began turning hack victims away. The capacity problem itself was first reported earlier, by City AM on 11 November 2026 (quoting Kroll), and Wiz reported a threefold rise in incident requests on 23 November. What is new in the Reuters report is the first cross-industry set of numbers, and a clear signal that the strain is spreading beyond one or two firms.

* TOC
{:toc}

## What is Black October?

Black October is the label the cybersecurity community gave to October 2026 after a run of high-profile breaches attributed to AI tools, as reported by Reuters reporter Raphael Satter. Reuters said the community had been talking about it for weeks before its survey appeared.

The name was already in use. Wiz Research had published a post called "Black October for AI Developer Platforms" linking nine disclosed incidents. In its 23 November follow-up, Wiz said another twenty related incidents had since been disclosed by vendors, and that disclosed incidents had more than tripled. We covered the technical side of those cases in [our breakdown of Wiz's Kubernetes AI agent attack findings](/experimental/kubernetes-ai-agent-attacks-wiz-artex-harvester-eks/).

Reuters tied the month to two headline events: the 29 October theft from Binance, which Reuters put at $6 billion (see [how the Binance hack began with a fake job interview](/experimental/binance-hack-6-3-billion-fake-job-interview/)), and European governments taking websites offline on 21 October after researchers used AI to find long-hidden PHP vulnerabilities.

### What is incident response, and why does capacity matter?

Incident response (IR) is the work of containing a breach, finding out what the attacker did and getting systems back safely. Most companies do not keep a full IR team in-house; they call a specialist firm such as Sygnia, Kroll or Mandiant when something goes wrong.

That model only works if the specialist has people free. An IR retainer is a contract that reserves a firm's time in advance, usually with agreed response times. Without one, you are a walk-in customer, and in a crunch walk-ins wait.

## What did the Reuters survey find?

Reuters surveyed 16 incident response, technology and insurance firms using data and interviews from the United States, Israel, Europe and Japan. Most reported dramatic increases in breaches in October, and many put the rise at 30% to 100%, measured either against October 2025 or against the rest of 2026.

Reuters described this as the first global account of how breaches escalated in October. Some firms had already talked publicly about turning work away or published sector-specific numbers, but no one had put them side by side.

<figure>
  <img src="/assets/images/experimental/black-october-cyber-firms-turn-away-hack-victims-october-increase.svg" alt="Bar chart of October 2026 incident increases at Kroll, LevelBlue, Rapid7, Booz Allen Hamilton, Sophos and Huntress" width="1200" height="675" loading="lazy">
  <figcaption>Firms disagree sharply: Kroll saw a 72% rise while Sophos and Huntress saw none. Data: Reuters survey, 30 November 2026.</figcaption>
</figure>

### The numbers, firm by firm

| Firm | What it reported to Reuters | Compared with |
|---|---|---|
| Sygnia | October attacks triple the prior year | Prior year |
| Kroll | Incidents up 72% | Same period last year |
| LevelBlue | Incidents up 60% | Same period last year |
| Booz Allen Hamilton | Incidents up 27% | Same period last year |
| Rapid7 | Incident count up 41%, but severe incidents level | October 2025 |
| Arctic Wolf, eSentire, Veeam | Incidents or critical cases up around two-thirds | October 2025 or comparable periods |
| Cisco | October volume more than double its 2026 average | Rest of 2026 |
| GuidePoint Security | Fivefold rise in calls from regular customers for IR | Not stated |
| SentinelOne | More incidents and requests than at any time in its history | Company history |
| Sophos | Incident count flat; billable hours up 23% | October 2025 |
| Huntress | Incident count flat | October 2025 |
| Palo Alto Networks | No figures; described an acute industry capacity crunch | Not stated |

Two things stand out. First, the comparison baselines differ, so the percentages are not strictly comparable. Second, the spread is wide: some firms doubled, others saw nothing. That matters for the open questions below.

<figure>
  <img src="/assets/images/experimental/black-october-cyber-firms-turn-away-hack-victims-demand-multipliers.svg" alt="Four headline figures: 16 firms surveyed, threefold Wiz requests, fivefold GuidePoint calls, Cisco volume doubled" width="1200" height="675" loading="lazy">
  <figcaption>The multipliers, not the percentages, show why responders ran out of people. Data: Reuters survey and Wiz blog, 23 November 2026.</figcaption>
</figure>

## Why are cyber firms turning away hack victims?

Because they ran out of people. Sygnia CEO Guy Segal told Reuters that when an Asian client reported a breach on 29 October, his firm had already hit its limit. The same day, an American company said a cybercrime gang was demanding a ransom, a cryptocurrency company reported a breach, and several European companies called. Sygnia turned all of them away.

Segal's own comparison is the most quoted line of the story: on that single day, he said, Sygnia rejected as many victim companies as it had from January to June.

Others described the same pressure in different words. Palo Alto Networks' chief product and technology officer Lee Klarich told Reuters that defence work normally comes in waves, but that this time it is "not really ebbing." Veeam executive Raymond Umerley said the incident response community "is being taxed right now", and described tired faces on video calls. NTT's chief cybersecurity strategist Mihoko Matsubara said attacks in Japan have been skyrocketing and her colleagues are exhausted.

### Even a ransomware gang said it was too busy

The strangest detail also comes from Segal. He told Reuters that one US victim gave in and tried to pay its attackers. The gang replied that it was too busy and would come back when it had capacity.

This is a single, second-hand account from one firm, and nobody has published the message itself. It is still a useful signal: if criminal groups are running more intrusions than they can handle, the bottleneck has moved from breaking in to everything that comes after.

## Was this reported before? A short timeline

The Reuters survey is a new development, but the strain it describes was visible earlier. Here is the order in which the pieces became public.

<figure>
  <img src="/assets/images/experimental/black-october-cyber-firms-turn-away-hack-victims-timeline.svg" alt="Timeline from Canada's 26 October agentic AI bulletin to the 30 November Reuters survey of 16 firms" width="1200" height="675" loading="lazy">
  <figcaption>Warnings about speed came first; reports of exhausted responders followed within weeks. Data: Reuters, Canadian Centre for Cyber Security, City AM, Wiz.</figcaption>
</figure>

- **26 October 2026:** The Canadian Centre for Cyber Security's bulletin on agentic AI (last modified on that date) said Storm-0940 used the ARTEX framework against hundreds of organisations, in some cases going from target selection to privileged cloud access in under three hours.
- **29 October 2026:** Sygnia's day of rejections, per Segal.
- **3 November 2026:** The UK NCSC published its annual review, warning that hostile AI use is highly likely to increase the scale and efficiency of ransomware, social engineering and exploitation within two years.
- **11 November 2026:** City AM quoted Brent Tomlinson, president of Kroll's risk advisory business, saying top IR shops were almost full and his team was working around the clock. He told the paper he had never seen that before.
- **23 November 2026:** Wiz said its incident response team (CIRT) had seen a threefold increase in engagement requests, which it described as part of an industry trend of overwhelming IR demand.
- **30 November 2026:** Reuters published the 16-firm survey.

## Are AI agents really behind it?

The experts Reuters spoke to credit freely available agentic AI tools, meaning AI models that run long, multi-step operations with little human input, with dramatically raising hackers' effectiveness. Reuters did not name specific tools.

Other sources do. The Canadian bulletin names ARTEX and Storm-0940, and Wiz's November post names ARTEX, Cairn, CyberStrikeAI, HexStrike and Hermes as frameworks it has seen in attacks. For background on these tools, see [what the ARTEX framework is](/experimental/artex-framework-why-so-popular/) and [the five AI attack frameworks CISA has named](/experimental/agentic-offensive-frameworks-cisa-alert/).

### It is not magic: the dissenting numbers

The honest reading of the survey is that the surge is real but uneven, and not all of it is high-end. Three data points push back on the most dramatic version of the story:

- **Rapid7** reported a 41% rise in October incidents but described it as part of a year-long climb. Christiaan Beek, a Rapid7 vice-president, said lower-level intrusions spiked while severe incidents stayed level, and doubted that AI-boosted hackers are overwhelming defenders.
- **Sophos and Huntress** told Reuters their October incident counts were flat year on year, although Sophos said billable hours rose 23%, which suggests each case took more work.
- **Microsoft** vice-president Terrell Cox said the surge was broad but not universal, and that the world is "just waking up to this."

The Canadian Cyber Centre makes the same point from the attacker side: cyber attacks are not yet fully autonomous, and humans still choose targets and objectives. AI shortens the work in between.

## Who is affected?

Based on the Reuters reporting, three groups feel this most.

1. **Companies without a retainer.** Sygnia's rejected callers included an Asian client, a US ransomware victim, a crypto company and European businesses. Reuters did not say how firms decide whom to serve, but GuidePoint described its fivefold rise as coming from regular customers.
2. **Sectors already under pressure.** Reuters cited Japan through NTT, and earlier coverage pointed to retail and AI developer platforms. Canada's government is dealing with its own case; see [what we know about the NEXCOL breach](/experimental/canada-ai-cyberattack-nexcol-export-portal-breach/).
3. **Smaller organisations.** Nothing in the survey breaks results down by company size, but a firm with no internal security team has the fewest options if an outside responder cannot come.

### How to check your own exposure

Ask three questions this week. Do you have a signed IR retainer, and does it guarantee a response time? Does your cyber insurer have a panel of responders, and have you confirmed they can take you now? Could your own team contain a breach for the first 48 hours if nobody else could come?

## How do you detect an attack early enough to matter?

When outside help may be slow, early detection buys the time you need. The sources point to speed: Canada's bulletin describes privileged cloud access within three hours, and Wiz says its own detection rules for these campaigns are perishable because the tooling changes fast.

Focus on these log sources and behaviours:

- **Identity logs** (Microsoft Entra ID, Okta, Google Workspace): new sign-ins from hosting providers, new application consents, sudden token use from new locations. Microsoft's hunting advice for ARTEX is covered in [our ARTEX detection guide](/experimental/artex-detection-microsoft-hunting-guide/).
- **Cloud control plane** (AWS CloudTrail, Azure Activity, GCP Audit): bursts of enumeration calls, new access keys, and role changes outside change windows.
- **Internet-facing services and web servers**: very high request rates from a single source that walk through many paths, and new files appearing in web roots.
- **Endpoint telemetry**: new remote management tools, credential dumping attempts, and disabled security agents.

Wiz says it has published over 200 Black October indicators of compromise in its public wiz-research-iocs repository. Use the source link rather than copying a list that will age quickly.

## What should defenders do now?

The goal is to make sure you can act in the first hours on your own, and that outside help is already booked.

<figure>
  <img src="/assets/images/experimental/black-october-cyber-firms-turn-away-hack-victims-readiness.svg" alt="Five readiness steps: retainer, ready logs, rehearsed fast incidents, pre-approved containment and tested offline backups" width="1200" height="675" loading="lazy">
  <figcaption>When responders are full, preparation done in advance is the only help guaranteed to arrive. Based on Reuters reporting and Canadian Cyber Centre advice.</figcaption>
</figure>

1. **Sign or review an IR retainer.** Confirm guaranteed response times in writing and ask the firm how it handles overflow. Check your insurer's responder panel too.
2. **Have logs ready to hand over.** Retain identity, cloud, edge device and endpoint logs long enough to investigate, and know how to export them quickly.
3. **Rehearse fast incidents.** The Canadian Cyber Centre recommends practising for incidents that unfold within hours rather than days. Run a tabletop exercise that assumes no outside help for 48 hours.
4. **Pre-approve containment.** Decide now who may disable accounts, revoke tokens, isolate hosts or take a service offline, so nobody waits for a meeting.
5. **Test offline backups.** A restore you have practised is the one thing a backlogged responder or attacker cannot delay.
6. **Patch internet-facing systems first.** Wiz lists stolen credentials and exposed services among the routes in the Black October cases, and those are fixes you control.

## How does Black October compare with earlier warnings?

| Source | Date | Main claim | Numbers |
|---|---|---|---|
| Canadian Centre for Cyber Security | Modified 26 Oct 2026 | Agentic AI is speeding up attacks | Target to privileged cloud access in under 3 hours |
| UK NCSC annual review | 3 Nov 2026 | AI will raise attack scale within two years | AI ransomware on UK critical infrastructure highly likely by 2028 |
| City AM (Kroll) | 11 Nov 2026 | Top IR firms near full capacity | No figures |
| Wiz Research | 23 Nov 2026 | Black October incidents more than tripled | 3x CIRT engagement requests, 20 more incidents |
| Reuters survey | 30 Nov 2026 | Firms turning away victims | 16 firms, 30% to 100% rises |

The government warnings were about what AI would do. The vendor and Reuters reports are about what it appears to be doing now: filling responders' calendars.

## Open questions

- **How much is really AI?** Reuters relied on experts' views, not forensic proof per incident. None of the firms published case-level data showing AI use.
- **Why do the numbers diverge so much?** Kroll saw +72% while Huntress and Sophos saw no change. Different customer bases and baselines probably explain part of it, but no source says so.
- **Which victims went without help?** Sygnia described who it turned away, but nobody reported what those companies did next.
- **Is it still rising?** The survey covers October. No source has published November figures yet.
- **The ransomware reply.** The "too busy" message rests on one CEO's account and has not been shown publicly.

## The bottom line

Black October is less a single attack than a capacity problem: a Reuters survey of 16 firms shows breach volumes rose fast enough in October 2026 that some responders began turning victims away. The scale is disputed and the role of AI is assumed rather than proven case by case. The lesson does not depend on either: if you cannot be sure someone will answer your call, your own preparation is the response plan.

## Sources

- [BNN Bloomberg (Reuters): Overwhelmed cyber firms turn away hack victims as AI-powered attacks surge](https://www.bnnbloomberg.ca/business/artificial-intelligence/2026/11/30/overwhelmed-cyber-firms-turn-away-hack-victims-as-ai-powered-attacks-surge/)
- [iTnews (Reuters): Overwhelmed cyber firms turn away hack victims](https://www.itnews.com.au/news/overwhelmed-cyber-firms-turn-away-hack-victims-630750)
- [Business Insurance (Reuters): Overwhelmed cyber firms turn away hack victims](https://www.businessinsurance.com/overwhelmed-cyber-firms-turn-away-hack-victims-as-ai-powered-attacks-surge/)
- [Digital Trends: AI-fueled hacks are leaving victims to fend for themselves](https://digitaltrends.com/computing/ai-fueled-hacks-are-getting-so-rampant-that-cybersecurity-firms-are-leaving-victims-to-fend-for-themselves)
- [City AM: Cyber response firms 'nearing capacity' as attacks grow](https://www.cityam.com/cyber-response-firms-nearing-capacity-as-attacks-grow/)
- [Wiz: Agentic Attacks in the Wild: ARTEX and Offensive AI Frameworks](https://www.wiz.io/blog/agentic-attacks-artex-offensive-ai-frameworks)
- [Canadian Centre for Cyber Security: Agentic artificial intelligence is accelerating cyber attacks](https://www.cyber.gc.ca/en/guidance/cyber-threat-bulletin-agentic-artificial-intelligence-accelerating-cyber-attacks)
- [UK NCSC: UK facing AI-powered attacks on critical infrastructure within two years](https://www.ncsc.gov.uk/news/cyber-chief-uk-facing-ai-powered-attacks-on-critical-infrastructure-in-two-years)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
