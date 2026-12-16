---
title: "FSB Centre 16: UK Blames Russia for a Power Plant Hack"
short_title: "FSB Centre 16"
description: "FSB Centre 16 was almost certainly behind a June 2026 attack that knocked out a small UK power generator, Britain says. Who the unit is and what to check."
date: 2026-12-16
order: 438
image: /assets/images/experimental/fsb-centre-16-uk-power-plant-cyberattack.png
image_alt: "FSB Centre 16, the Russian unit the UK blames for a June 2026 attack on a British power generator"
tags: [FSB Centre 16, Static Tundra, Berserk Bear, Russia, energy sector, critical infrastructure, threat intelligence]
tldr:
  - "On 14 December 2026 the UK government said Russia's FSB 'almost certainly' carried out a cyberattack on a target in the British energy sector in June 2026. It called it the first known attack of its kind by the Russian state against the UK."
  - "The Telegraph reported that a small power generator was knocked offline, and the Financial Times reported it was a small gas-fired peaker plant. The government has not named the victim, the malware, the entry point or how long the outage lasted."
  - "The same day the Foreign Office sanctioned FSB Centre 16. The sanctions notice lists nine aliases, including Berserk Bear, Static Tundra, Ghost Blizzard, Turla and Snake."
  - "No indicators have been published. Energy operators should act on the July 2026 allied guidance on Centre 16 router targeting: weak SNMP, Cisco Smart Install and unmanaged edge devices."
faq:
  - q: "What is FSB Centre 16?"
    a: "FSB Centre 16 is a unit of Russia's Federal Security Service. The UK sanctions notice names it the Centre for Radio-Electronic Intelligence by Means of Communication (TsRRSS), also called the 16th Centre of the FSB, with an address on Pechatnikov Lane in Moscow."
  - q: "What did the UK say Russia attacked in June 2026?"
    a: "Downing Street said the FSB almost certainly carried out an offensive cyberattack against a target in Britain's energy sector in June 2026. The Telegraph reported a small power generator was incapacitated, and the Financial Times said it was a small gas-fired peaker plant. Officials have not named it."
  - q: "Did the UK power plant attack cause blackouts?"
    a: "No. The government said the impact was limited and at no point threatened UK energy supply. Energy Minister Michael Shanks told Parliament the same, and the Telegraph reported the plant was below the 100 MW size at which outages must be publicly declared."
  - q: "What other names does FSB Centre 16 go by?"
    a: "The UK sanctions notice of 14 December 2026 lists Berserk Bear, Dragonfly, Energetic Bear, Ghost Blizzard, Snake, Static Tundra, Turla, Unit 71330 and Venomous Bear as aliases. Security vendors usually treat Turla and Berserk Bear as separate clusters, so the UK list groups them under one parent unit."
  - q: "What sanctions did the UK impose on FSB Centre 16?"
    a: "An asset freeze and a director disqualification sanction under the Cyber (Sanctions) (EU Exit) Regulations 2020, with unique ID CYB0130. No individuals were named in this designation."
  - q: "Is FSB Centre 16 linked to the Poland grid attack?"
    a: "The UK says so. Downing Street said the same unit was behind the December 2025 operation against Poland's energy system, which the UK says failed but could have left about 500,000 people without power. ESET and Dragos instead attributed the Polish wiper activity to Sandworm with moderate confidence."
  - q: "Has the UK published indicators of compromise for the June attack?"
    a: "No. As of 16 December 2026 the government has not published the malware, the entry point, the affected systems or any indicators, and it is unclear whether a technical advisory will follow."
  - q: "What did Russia say about the UK accusation?"
    a: "Kremlin spokesman Dmitry Peskov rejected the accusations as groundless, according to AP and Interfax as reported by the Irish Times."
---

A Russian intelligence unit switched off a British power generator in June, and the public heard about it six months later. On 14 December 2026 the UK government said Russia's FSB almost certainly carried out the attack, named the unit as FSB Centre 16, and sanctioned it the same morning.

FSB Centre 16 is the signals intelligence and hacking arm of Russia's Federal Security Service, known in industry reporting as Berserk Bear, Energetic Bear, Dragonfly, Static Tundra and Ghost Blizzard. The UK says it attacked a small target in the British energy sector in June 2026 with limited impact, the first known attack of its kind by the Russian state against the UK. The story was first made public on 14 December 2026 by the Prime Minister's Office, with the Telegraph reporting the same day that a small power generator had been knocked offline.

This article covers what Britain has confirmed, what it has not, who FSB Centre 16 is, how the case compares with the 2025 attack on Poland's grid, and what energy operators should check now.

* TOC
{:toc}

## What did the UK announce on 14 December 2026?

Downing Street said Russia's FSB "almost certainly" carried out an offensive cyberattack against a target in Britain's energy sector in June 2026. The statement called it the first known attack of its kind by the Russian state against the UK, and said the impact was limited and never threatened energy supply.

Prime Minister Andy Burnham, speaking on his way to the G20 summit in Miami, said he was almost certain the FSB was responsible and that the UK would respond robustly. According to Al Jazeera, the finding followed a six-month investigation by UK intelligence agencies, none of which was named.

The same day the Foreign, Commonwealth and Development Office added FSB Centre 16 to the UK sanctions list. The government also said it had briefed energy sector chief executives on how to protect their systems.

### How sure is the UK?

"Almost certainly" is a formal term in UK intelligence language. Tech Times notes that on the UK probability yardstick it means roughly 95 per cent or more. It is a strong judgement, but the evidence behind it has not been published.

The Irish Times headline used a weaker phrase, "highly likely", while its body text quoted Burnham's "almost certain". The official statement, as quoted by Al Jazeera and AFP, uses "almost certainly".

## What was attacked?

The government has not named the victim. Two newspapers have reported more than officials would say on the record.

The Telegraph reported on 14 December that a small power generator was incapacitated in June. Officials would not say what kind of plant it was, how long it was down or the exact date, citing national security. The paper noted that the plant was below the 100 MW size at which outages must be declared publicly, and that it was not a nuclear site.

The Financial Times, in a report republished by the Irish Times, said the target was one of Britain's small gas-fired "peaker" plants, citing people familiar with the matter. A peaker plant is a power station that runs only at times of high demand, so losing one for a period rarely affects supply.

<figure>
  <img src="/assets/images/experimental/fsb-centre-16-uk-power-plant-cyberattack-key-numbers.svg" alt="Four figures: six months to attribution, nine aliases, 100 MW threshold, 500,000 Poles at risk" width="1200" height="675" loading="lazy">
  <figcaption>The plant was small enough to escape public outage reporting, and the attribution came six months after the attack. Data: UK Sanctions Notice, Telegraph, AP.</figcaption>
</figure>

### What did ministers say?

Energy Minister Michael Shanks told Parliament the impact was limited and posed no threat to security of supply, and called the attack a worrying escalation by the Kremlin, according to the Telegraph. Security Minister Dan Jarvis described it to the BBC as a small-scale target and said Britain must prepare for more Russian attacks on national infrastructure.

After the June incident the government wrote to energy executives, issued advice and ran a joint exercise with the National Energy System Operator (NESO), the Telegraph reported.

## Who is FSB Centre 16?

FSB Centre 16 is a unit of Russia's Federal Security Service that the UK sanctions notice calls the Centre for Radio-Electronic Intelligence by Means of Communication, abbreviated TsRRSS. Al Jazeera describes it as a unit dedicated to electronic communications and technical penetration.

It has been publicly linked to hacking for years:

- In 2022 the US offered a reward of up to 10 million dollars for information on three coders it says work for Centre 16, according to Al Jazeera. Picus Security notes a March 2022 US indictment naming three Centre 16 officers.
- In 2023 Canada, the UK and the US said they had neutralised Centre 16 malware that had targeted computers in embassies and government offices in 50 countries over several years, Al Jazeera reported. That malware was Snake, which we covered alongside its operators in our article on the [ShadowWraith backdoor used by Turla](/experimental/shadowwraith-backdoor-secret-blizzard-turla/).
- In July 2026 the UK and EU attributed the December 2025 attack on Poland's energy system to Centre 16 and announced sanctions.

### What aliases does the UK list for FSB Centre 16?

The sanctions notice of 14 December 2026 is the most complete official alias list so far. It names Berserk Bear, Dragonfly, Energetic Bear, Ghost Blizzard, Snake, Static Tundra, Turla, Unit 71330 and Venomous Bear.

That list is worth reading closely. Security vendors normally track two very different groups here: an energy and infrastructure intrusion set (Berserk Bear, Energetic Bear, Dragonfly, Ghost Blizzard, Static Tundra) and an espionage group (Turla, Snake, Venomous Bear). The UK has placed both under one parent unit. That does not mean the same operators ran both campaigns; it means the UK treats Centre 16 as the organisation responsible for both.

| Names on the UK notice | What public reporting links them to |
|---|---|
| Static Tundra | Cisco Talos name for the router and network device campaign |
| Berserk Bear, Energetic Bear, Dragonfly, Ghost Blizzard | Energy and infrastructure intrusions, including Havex and Dragonfly campaigns from 2012 onward |
| Turla, Snake, Venomous Bear | Long-running espionage, including the Snake implant disrupted in 2023 |
| Unit 71330 | Listed by the UK as an alias of Centre 16 itself |

## How did FSB Centre 16 attack the power plant?

Nobody has said. The UK has not published the malware, the initial access route, the affected systems or any indicators of compromise, and Tech Times points out it is unclear whether a technical advisory will follow.

What is public is how Centre 16 has broken into infrastructure networks before. On 13 July 2026 the US National Security Agency, CISA, the FBI and partner agencies from 12 countries published joint advisory AA26-194A on router hygiene, which attributes a decade-long campaign to Centre 16, according to Picus Security's summary. The Telegraph reports that the UK's National Cyber Security Centre (NCSC) joined that warning about FSB targeting of poorly configured networking devices in the energy sector.

### The router playbook in plain terms

SNMP (Simple Network Management Protocol) is the protocol used to monitor and configure network devices; a community string is the password it uses. According to Picus's summary of the advisory and Cisco Talos research, the group works like this:

1. It scans the internet for devices that still answer SNMP with default or weak community strings.
2. It sends an SNMP request that makes the device copy its running configuration to an attacker server over TFTP.
3. The configuration contains local passwords and other SNMP strings, which the group reuses to log in.
4. It then creates local accounts, enables Telnet, weakens logging and builds GRE tunnels to keep access.

The group also exploits CVE-2018-0171, a remote code execution flaw in Cisco Smart Install on TCP port 4786 that Cisco patched in March 2018, and the older CVE-2008-4128 on end-of-life devices. The FBI warned about exploitation of CVE-2018-0171 by this actor in August 2025.

<figure>
  <img src="/assets/images/experimental/fsb-centre-16-uk-power-plant-cyberattack-router-technique.svg" alt="Four-stage chain: SNMP scanning, configuration copy over TFTP, credential reuse and persistence on routers" width="1200" height="675" loading="lazy">
  <figcaption>The public Centre 16 playbook needs no zero-day, only old protocols left open. Data: joint advisory AA26-194A as summarised by Picus; Cisco Talos.</figcaption>
</figure>

None of this is confirmed as the route into the British plant. It is the best public evidence of how this unit reaches energy networks, and it is what the UK government has pointed operators to.

## How does it compare with the Poland grid attack?

The UK explicitly tied the June attack to the operation against Poland's energy system on 29 December 2025. Poland's national CERT published a detailed report on 30 January 2026, and The Hacker News summarised it the next day.

According to CERT Polska, attackers hit more than 30 wind and solar farms, a manufacturing company and a large combined heat and power (CHP) plant supplying almost half a million customers. The attacks had a purely destructive goal. At the renewable sites they disrupted communication with the distribution operator without stopping electricity production; at the CHP plant the wiper failed to detonate.

### What went wrong for Poland's defenders

- Access to the CHP plant came through a FortiGate SSL-VPN portal with static accounts and no two-factor authentication.
- Attackers had been stealing data from the plant since March 2025, months before the destructive phase.
- A wiper ESET named DynoWiper ran directly on HMI computers. HMIs (human-machine interfaces) are the screens operators use to control industrial equipment.
- Remote terminal units, relays and serial servers at substations used default credentials, outdated firmware or exposed web interfaces, according to a Hitachi Energy advisory cited by The Hacker News.

| | Poland, December 2025 | UK, June 2026 |
|---|---|---|
| Targets | 30+ wind and solar farms, a CHP plant, a manufacturer | One small power generator, reportedly a peaker plant |
| Effect | Communications lost, wiper failed at CHP plant | Generator incapacitated, supply not affected |
| Technical report | CERT Polska, 30 January 2026 | None published |
| Attributed to | Static Tundra by CERT Polska; Sandworm by ESET and Dragos | FSB Centre 16 by the UK government |
| Official blame | UK and EU, July 2026 | UK, 14 December 2026 |

### Not everyone agrees on Poland

CERT Polska tied the Polish activity to Static Tundra, which it links to FSB Centre 16. ESET and Dragos attributed the wiper activity to Sandworm, a unit of Russia's military intelligence (GRU), with moderate confidence. ESET said the preparatory stages may have been carried out by another group working with Sandworm. The UK's statement does not address this disagreement.

<figure>
  <img src="/assets/images/experimental/fsb-centre-16-uk-power-plant-cyberattack-timeline.svg" alt="Timeline from the Poland grid attack in December 2025 to the UK sanctions on FSB Centre 16" width="1200" height="675" loading="lazy">
  <figcaption>The UK attack sits between two public milestones: the July allied warning and the December sanctions. Data: CERT Polska, UK government, Telegraph, AP.</figcaption>
</figure>

## Why did the UK wait six months?

AP noted that Britain did not explain why it took six months to attribute the June attack. Al Jazeera describes a six-month investigation, and the announcement arrived together with the sanctions designation and a newly declassified intelligence assessment.

The context is broader than one plant. A declassified Joint Intelligence Committee assessment released alongside the statement said Russia does not want war with the West but is likely to intensify hybrid attacks in Europe in 2027, Al Jazeera reported. The UK has also had other energy-adjacent incidents this year: the Telegraph reported that Iran-affiliated hackers took a small UK power plant down for four days in July, while the Irish Times describes the same case as an attack on a UK company that Jarvis called "highly likely" Iranian. The two papers do not agree on what that target was.

For other attacks on UK infrastructure this month, see our coverage of the [UKAEA cyber attack on the fusion research lab](/experimental/ukaea-cyber-attack-fusion-lab-it-shutdown/), and for another threat to generation equipment, [TURNTAG, the ICS malware that hit Rockwell PLCs](/experimental/turntag-ics-malware-dragos-struvite-rockwell-plcs/).

## Who is affected and how do you check exposure?

The confirmed victim is one UK generator. The exposure is wider: any energy, water or industrial operator with internet-facing network devices that the July advisory describes.

Questions to answer this week:

- Do any routers, switches or firewalls respond to SNMP from the internet? Are any still using default or vendor community strings?
- Is Cisco Smart Install (TCP 4786) enabled anywhere, especially on older switches?
- Are any end-of-life network devices still in service at substations or generation sites?
- Do remote access gateways (SSL-VPN, FortiGate, similar) accept local static accounts without multi-factor authentication?
- Do HMIs, RTUs or serial device servers use default passwords or expose web interfaces?

## How do you detect FSB Centre 16 activity?

There are no published indicators for the June attack, so detection has to rely on behaviour described in the July advisory and the Poland reporting.

Log sources and behaviours to watch:

- **Network device logs and SNMP traps:** SNMP set requests, especially writes to configuration copy objects, and any TFTP transfer initiated by a router to an external address.
- **Configuration change monitoring:** new local accounts, Telnet suddenly enabled, logging or TACACS+ accounting reduced, new GRE tunnel interfaces.
- **Netflow at the edge:** inbound SNMP (UDP 161) or Smart Install (TCP 4786) from the internet; GRE traffic to unfamiliar hosts.
- **VPN authentication logs:** logins with static local accounts, logins from Tor exit nodes, and logins outside working hours, which CERT Polska saw in Poland.
- **OT and HMI hosts:** unexpected binaries or scripts on HMI computers and file shares, and mass file overwrites.

MITRE ATT&CK techniques cited in Picus's summary of the router campaign include Active Scanning (T1595), Network Device Configuration Dump (T1602.002), SNMP (MIB Dump) (T1602.001) and Proxy (T1090). Check the original advisory for the authoritative mapping.

## How to mitigate the risk

In order of impact:

1. **Close internet-facing management.** Block SNMP, Telnet, TFTP and Smart Install at the perimeter. Management interfaces belong on a separate management network.
2. **Fix SNMP.** Disable SNMP v1 and v2c where possible, move to SNMPv3 with authentication and encryption, and replace every default community string.
3. **Disable Cisco Smart Install** where it is not needed and patch CVE-2018-0171 on any device still exposed.
4. **Retire end-of-life network devices**, starting with those at generation sites and substations.
5. **Enforce MFA on every remote access path**, and remove static local VPN accounts.
6. **Change default credentials on OT equipment** (RTUs, relays, HMIs, serial servers) and update firmware.
7. **Back up device configurations offline** and compare them regularly to catch unauthorised changes.
8. **Rehearse loss of a site.** The NESO exercise the government ran is a model: assume a generator goes dark and test the response.

## What is still unknown

- The identity of the plant, its operator and the exact date of the attack.
- How long the generator was offline, and whether control systems or only IT systems were affected.
- How the attackers got in, and whether any malware was used.
- Which agency led the investigation; no source names the NCSC as lead.
- Why the UK alias list merges Turla and Berserk Bear, and whether that reflects new intelligence or an organisational view.
- Whether the UK will publish indicators, as CERT Polska did for Poland.

## The bottom line

The UK has, for the first time, publicly blamed the Russian state for a cyberattack that physically affected British energy infrastructure, and named FSB Centre 16 with a high level of confidence. The damage was small and the technical detail is almost absent. For defenders the practical lesson comes from the unit's known methods, not from this case: exposed SNMP, Smart Install and unmanaged edge devices are still the way in, and they are still fixable.

## Sources

- [UK Sanctions Notice: Cyber, 14 December 2026 (FCDO)](https://assets.publishing.service.gov.uk/media/6b1f89a8aa474bcabefc4704/Sanctions_Notice__Cyber__14_December_2026.pdf)
- [Al Jazeera: UK accuses Russia of cyberattack on energy sector this summer](https://www.aljazeera.com/news/2026/12/14/uk-accuses-russia-of-cyberattack-on-energy-sector)
- [Al Jazeera: UK accuses Russia of cyberattack on energy: Are they on the rise?](https://aljazeera.com/news/2026/12/16/uk-accuses-russia-of-cyberattack-on-energy-are-they-on-the-rise)
- [PBS NewsHour (AP): British leader says Russia was behind a cyberattack on the UK energy sector in June](https://www.pbs.org/newshour/world/british-leader-says-russia-was-behind-a-cyberattack-on-the-uk-energy-sector-in-june)
- [The Telegraph via Yahoo News: Russian cyber attack took power plant offline](https://www.yahoo.com/news/us/articles/russian-cyber-attack-took-power-161002549.html)
- [Irish Times (Financial Times): UK energy cyberattack in June highly likely an act of Russia's domestic intelligence service](https://www.irishtimes.com/world/uk/2026/12/14/uk-almost-certain-russia-behind-energy-cyberattack-in-june/)
- [The Daily Star (AFP): UK accuses Russia of cyberattack on energy sector](https://www.thedailystar.net/news/world/europe/news/uk-accuses-russia-cyberattack-energy-sector-4361116)
- [Kyiv Post: UK sanctions Russian FSB unit over cyberattacks on energy infrastructure](https://www.kyivpost.com/post/92902)
- [IBTimes UK: UK points finger at Russia over unprecedented cyberattack](https://www.ibtimes.co.uk/uk-sanctions-russian-fsb-unit-energy-cyberattack-1838551)
- [Tech Times: UK blames Russia for June cyberattack but publishes no malware or entry point](https://www.techtimes.com/articles/332585/20261215/uk-blames-russia-june-cyberattack-energy-sector-publishes-no-malware-entry-point.htm)
- [The Hacker News: CERT Polska details coordinated cyber attacks on 30+ wind and solar farms](https://thehackernews.com/2026/01/poland-attributes-december-cyber.html)
- [Picus Security: FSB Center 16, how Russian hackers exploit routers via SNMP and Cisco Smart Install](https://www.picussecurity.com/resource/blog/fsb-center-16-how-russian-hackers-exploit-routers-via-snmp-and-cisco-smart-install)
- [Wikipedia: 2025 cyberattack on the Polish power grid](https://en.wikipedia.org/wiki/2025_cyberattack_on_the_Polish_power_grid)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
