---
title: "Akira Ransomware Takedown: 300 Servers, One Arrest"
short_title: "Akira Takedown"
description: "Akira ransomware takedown: 12 countries seized or disrupted 300+ servers in Operation Dystopia. What police hit, what Akira still has and how to defend."
date: 2026-12-14
order: 400
image: /assets/images/experimental/akira-ransomware-takedown-operation-dystopia.png
image_alt: "Akira ransomware takedown summary card showing Operation Dystopia, 300 servers seized and one arrest"
tags: [Akira ransomware, Operation Dystopia, law enforcement takedown, bulletproof hosting, Europol, ransomware]
tldr:
  - "On 14 December 2026 the US Justice Department, Europol and Eurojust announced Operation Dystopia, a 12-country action against the Akira ransomware group carried out on 9 December."
  - "More than 300 servers and domains were seized or disrupted, more than 750 servers were imaged, and one suspect accused of running Akira's bulletproof hosting was arrested in Romania."
  - "Eurojust counts more than 12,000 victims worldwide and over EUR 355 million in losses; the DOJ says US victims paid roughly $400 million and counts at least 1,830 US attacks."
  - "The core group, which Europol believes is likely based in Russia, was not arrested, so defenders should keep treating Akira as active: patch VPN appliances, enforce phishing-resistant MFA and keep offline backups."
faq:
  - q: "Was Akira ransomware taken down?"
    a: "Partly. On 9 December 2026 police in 12 countries seized or disrupted more than 300 servers and domains and arrested one suspect in Romania, but the leaders of the group were not arrested and Europol believes they are likely based in Russia. Treat the group as able to rebuild."
  - q: "What is Operation Dystopia?"
    a: "Operation Dystopia is the name the FBI uses for the international case against the Akira ransomware group. The results were announced on 14 December 2026 by the US Justice Department, Europol and Eurojust."
  - q: "Who was arrested in the Akira ransomware takedown?"
    a: "One suspect was arrested in Romania. Europol says he ran the bulletproof hosting service that Akira rented its infrastructure from; The Next Web, citing Romanian prosecutors, reports he is a 25-year-old Ukrainian. The DOJ and Europol did not publish his name."
  - q: "How many victims did Akira ransomware have?"
    a: "Eurojust says more than 12,000 victims worldwide with losses above EUR 355 million. The US Justice Department counts at least 1,830 confirmed attacks in the United States and says US victims paid roughly $400 million."
  - q: "How does Akira ransomware get into networks?"
    a: "CISA advisory AA24-109A says Akira most often enters through VPN services without multifactor authentication, frequently by exploiting known Cisco and SonicWall flaws, and also uses stolen credentials, password spraying, RDP and spearphishing."
  - q: "Is there an Akira ransomware decryptor after the takedown?"
    a: "None of the official releases from the DOJ, Europol or Eurojust announced a decryptor. Victims should report the incident to law enforcement, which Eurojust explicitly asks all victims to do."
  - q: "Is Akira related to Conti?"
    a: "The DOJ says unsealed court documents list earlier brands used in Akira ransom notes, including Conti, Karakurt, Royal, TommyLeaks and SchoolBoys Ransomware. CyberScoop also reports the group may have connections to Conti."
---

Police in 12 countries took more than 300 servers and domains away from one of the most prolific ransomware groups of the last three years, and the only person they arrested was the man accused of renting it the servers. That is the shape of the Akira ransomware takedown announced on 14 December 2026.

In short: Akira is a ransomware group that has hit more than 12,000 victims since 2023, and Operation Dystopia, run on 9 December 2026 by agencies from 12 countries with Europol and Eurojust, seized or disrupted over 300 servers and domains, imaged more than 750 servers, seized over EUR 3 million and arrested one suspect in Romania. The results were first made public on 14 December 2026, in a US Justice Department press release and in statements from Europol and Eurojust. The group's leaders were not arrested.

* TOC
{:toc}

## What is Akira ransomware?

Akira is a ransomware group that steals data, encrypts systems and then demands payment to unlock files and keep the stolen data private. This is called double extortion: the victim pays twice over, once for the decryption key and once for silence.

Sources disagree slightly on when it started. Europol and most news reports say March 2023. The DOJ, citing unsealed court documents, says Akira "emerged around April 2023".

### How big is Akira?

Very big. The numbers below come from three official sources, and they measure different things.

| Source | Figure | What it measures |
|---|---|---|
| Eurojust (14 Dec 2026) | 12,000+ | Victims worldwide |
| Eurojust | EUR 355 million+ | Losses worldwide |
| Eurojust | EUR 224 million+ | Ransoms since September 2025 |
| US DOJ (14 Dec 2026) | 1,830+ | Confirmed attacks in the US |
| US DOJ | ~$400 million | Ransom paid by US victims, FBI estimate |
| CISA AA24-109A (Nov 2025) | ~$244 million | Proceeds claimed as of late September 2025 |

CISA says Akira mainly targets small and medium-sized businesses, with a notable focus on education and critical sectors. The DOJ says US victims include school districts, hospitals, financial institutions and critical infrastructure.

### Who is behind Akira?

Europol believes the group is likely based in Russia. Eurojust describes it as operating much like a corporate enterprise, and Europol says it hires and vets its members, with negotiators who apply psychological pressure to push ransom demands up.

According to the DOJ, unsealed court documents list brands that earlier Akira ransom notes used: Conti, Karakurt, Royal, TommyLeaks and SchoolBoys Ransomware. CyberScoop notes Akira is also tracked under vendor names such as Storm-1567, Howling Scorpius, Punk Spider and Gold Sahara; these are different security companies' labels for the same activity.

## What happened in the Akira ransomware takedown?

The action day was 9 December 2026. The results were announced five days later, on Monday 14 December, by the DOJ, Europol and Eurojust.

<figure>
  <img src="/assets/images/experimental/akira-ransomware-takedown-operation-dystopia-timeline.svg" alt="Timeline of Akira ransomware from its 2023 appearance to the December 2026 takedown" width="1200" height="675" loading="lazy">
  <figcaption>Akira ran for more than three and a half years before the coordinated action. Data: US DOJ, Eurojust, CISA.</figcaption>
</figure>

### Who took part?

Eurojust lists authorities from 12 countries: Sweden, Finland, France, Germany, Italy, the Netherlands, Poland, Romania, Switzerland, the United Kingdom, the United States and Japan. The Next Web reported 13 countries, so counts differ slightly between outlets; this article uses the Eurojust list.

The case began at Eurojust three years ago on the initiative of Swedish authorities. Eurojust set up a joint investigation team (a formal agreement letting prosecutors from several countries share evidence directly) and calls it one of the largest in its history. Europol ran a virtual command post in The Hague and sent four experts to Romania.

Private companies also contributed intelligence. CyberScoop and The Next Web name Bitdefender, Intel 471, Group-IB and Qintel.

### What was seized?

<figure>
  <img src="/assets/images/experimental/akira-ransomware-takedown-operation-dystopia-by-the-numbers.svg" alt="Four headline figures from Operation Dystopia: servers seized, servers imaged, victims and money seized" width="1200" height="675" loading="lazy">
  <figcaption>The infrastructure numbers are large, but the arrest count is one. Data: Eurojust, US DOJ.</figcaption>
</figure>

- More than 300 servers and domains seized or disrupted.
- More than 750 servers forensically imaged, meaning investigators copied their contents for evidence.
- More than 600 abuse notifications sent to hosting and internet providers.
- More than EUR 3 million in cryptocurrency and fiat currency seized (Eurojust). The DOJ separately says about $3 million in ransom payments held in USDT, a dollar-pegged stablecoin, was seized under warrants filed in the Southern District of Ohio and the District of Idaho.

### Who was arrested?

One person, in Romania. Europol says he ran a bulletproof hosting service, a provider that rents servers to criminals and ignores abuse complaints, and that Akira rented its infrastructure through it. According to CyberScoop, that service spanned hundreds of servers in 25 countries.

The Next Web, citing Romanian prosecutors, reports he is a 25-year-old Ukrainian arrested in Chiajna, outside Bucharest, and that a court ordered him held pending extradition to Switzerland. The DOJ and Europol did not name him, and the DOJ did not say whether he faces US charges.

### Why is it called Operation Dystopia?

That is the FBI's name for the case. The FBI's Brett Leatherman said it shows "we can impose real cost on cyber criminals". The Next Web reports police also put up an Operation Dystopia website telling group members their data is being examined.

## How does an Akira ransomware attack work?

CISA advisory AA24-109A, first published in April 2024 and updated on 13 November 2025, is the most detailed public description. The steps below are conceptual, for defenders.

<figure>
  <img src="/assets/images/experimental/akira-ransomware-takedown-operation-dystopia-attack-chain.svg" alt="Seven stages of a typical Akira ransomware intrusion from VPN access to hypervisor encryption" width="1200" height="675" loading="lazy">
  <figcaption>Most Akira intrusions start at a VPN without MFA and end with encrypted virtual machines. Data: CISA AA24-109A.</figcaption>
</figure>

### Initial access

The main door is a VPN service without multifactor authentication. CISA lists known flaws Akira has used, including Cisco CVE-2020-3259 and CVE-2023-20269, and in the 2025 update CVE-2020-3580, CVE-2023-28252, CVE-2024-37085, the Veeam flaws CVE-2023-27532 and CVE-2024-40711, and SonicWall CVE-2024-40766. Stolen credentials, password spraying, exposed RDP and spearphishing are also listed.

### Persistence and credential theft

Once inside, operators create new domain accounts, Kerberoast service accounts (request service tickets and crack them offline) and dump credentials from LSASS memory with tools such as Mimikatz and LaZagne.

### Discovery and remote access

CISA names AdFind, SoftPerfect NetScan, Advanced IP Scanner and nltest for mapping the network. For staying in, the advisory lists AnyDesk, LogMeIn, Ngrok, Cloudflare Tunnel, SystemBC and Cobalt Strike. Security tools are disabled in some cases through vulnerable drivers, a technique called bring your own vulnerable driver.

### Exfiltration and encryption

Data is archived with WinRAR or 7-Zip and moved out with Rclone, WinSCP or FileZilla, in some incidents within just over two hours of access. The encryptor combines ChaCha20 with RSA and renames files with extensions such as .akira, .powerranges (the Rust-based Megazord variant) and, for Akira_v2, .akiranew and .aki. Shadow copies are deleted first.

Akira also hits hypervisors. CISA says a Linux variant targeted VMware ESXi from April 2023, and in June 2025 the group encrypted Nutanix AHV virtual machine disks for the first time.

## Who is affected, and how do you check exposure?

Anyone running an internet-facing VPN or firewall appliance that lacks MFA or is behind on patches is in Akira's target set. Check exposure in this order:

1. List every remote access appliance (Cisco ASA and FTD, SonicWall, others) and confirm it is patched against the CVEs above.
2. Confirm every VPN account requires MFA, including service and legacy local accounts.
3. Check Veeam Backup and Replication servers for CVE-2023-27532 and CVE-2024-40711, because Akira goes after backups.
4. Check whether ESXi, Hyper-V or Nutanix management interfaces are reachable from the user network.

The takedown also produced victim alerts. The DOJ says notifications sent since November 2025 reached more than 1,650 victims worldwide, over 1,000 of them in the US, and let dozens avoid encryption entirely. Eurojust credits Germany with those 1,650-plus notifications, so the sources describe the scope differently.

## How do you detect Akira ransomware?

Detection works best early, before exfiltration. Focus on these log sources and behaviours:

- **VPN and firewall logs:** logins without MFA, password spraying patterns, successful logins from new hosting-provider IP ranges.
- **Active Directory:** new domain accounts created outside change control (CISA notes an account named itadm), bursts of Kerberos service ticket requests (Kerberoasting).
- **Endpoint telemetry:** AdFind, NetScan or Advanced IP Scanner on servers, access to LSASS memory, AnyDesk or Ngrok installed by an administrator account, new vulnerable drivers loaded.
- **Network:** large outbound transfers by Rclone, WinSCP or FileZilla, especially to cloud storage such as MEGA.
- **Impact signals:** vssadmin or PowerShell deleting shadow copies, files renamed to .akira or .akiranew, ransom notes named fn.txt or akira_readme.txt.

### ATT&CK techniques from the CISA advisory

| Stage | Techniques |
|---|---|
| Initial access | T1190 exploit public-facing application, T1133 external remote services, T1078 valid accounts, T1566 phishing |
| Credential access | T1003.001 LSASS memory, T1110.003 password spraying |
| Persistence | T1136.002 domain account |
| Discovery | T1046 network service discovery, T1087.002 domain account discovery, T1482 domain trust discovery |
| Command and control | T1219 remote access software, T1572 protocol tunneling |
| Exfiltration | T1567.002 exfiltration to cloud storage, T1048 alternative protocol |
| Impact | T1486 data encrypted for impact, T1490 inhibit system recovery, T1657 financial theft |

The full indicator list is in the CISA advisory linked in the sources; it is not copied here.

## How do you protect against Akira ransomware?

CISA's top three mitigations come first; the rest follow from the attack chain above.

1. Patch known exploited vulnerabilities, starting with VPN, firewall and backup appliances.
2. Enforce phishing-resistant MFA on every remote access path.
3. Keep offline, tested backups of critical data, and keep backup servers off the main domain.
4. Separate hypervisor management networks from user networks and restrict who can reach them.
5. Alert on new domain admin accounts and on remote access tools installed outside change control.
6. Restrict outbound traffic from servers so bulk uploads to cloud storage stand out.
7. If you are hit, report it. Eurojust calls on all victims to come forward and notes that fewer than 20 percent do. The Next Web reports authorities warn that paying does not guarantee deletion of stolen data.

For a closer look at one tool that ransomware affiliates use after getting in, see our [AdaptixC2 detection guide](/experimental/adaptixc2-c2-framework-ransomware-detection/).

## How does this compare with other ransomware takedowns?

<figure>
  <img src="/assets/images/experimental/akira-ransomware-takedown-operation-dystopia-ransom-figures.svg" alt="Bar chart comparing Akira ransom totals published by Eurojust, the US DOJ and CISA" width="1200" height="675" loading="lazy">
  <figcaption>Three agencies, three totals: the figures use different currencies, dates and scopes, so none should be quoted alone. Data: Eurojust, US DOJ, CISA.</figcaption>
</figure>

Help Net Security reported a German police action against the Chaos ransomware gang in the same article as the Akira news. Lower Saxony investigators tie Chaos to the crew behind Royal and BlackSuit. We covered it in [Chaos ransomware seized: the gang behind BlackSuit and Royal](/experimental/chaos-ransomware-takedown-blacksuit-royal/).

| | Akira (Operation Dystopia) | Chaos (Lower Saxony action) |
|---|---|---|
| Reported | 14 December 2026 | In the same Help Net Security report |
| Led by | Europol, Eurojust, US DOJ and FBI | Lower Saxony police and its cybercrime unit |
| Main target | Hosting infrastructure, 300+ servers and domains | Tor leak and extortion sites |
| Arrests | 1, the alleged hosting provider in Romania | 4 in a separate Ukrainian investigation |
| Victims cited | 12,000+ worldwide (Eurojust) | 670+ (German authorities) |
| Core operators | Not arrested, likely in Russia | Not stated |

The pattern is the same in both: infrastructure and middlemen are reachable, the people at the top are not. The difference is target choice. Going after the hosting provider rather than only the leak site hits a service that other crime groups also used, which Europol says was the case here.

For context on how Akira ranked among active groups earlier this year, see our [Q3 2026 ransomware reports breakdown](/experimental/q3-2026-ransomware-reports-qilin-gentlemen/).

## What is still unknown?

- **Whether the leak site is down.** The Next Web, citing BleepingComputer, said Akira's data leak site was still online on 14 December. BreachNews, citing German press, reported the chat and negotiation site was seized. Both can be true, but no official release settles it.
- **Whether a decryptor exists.** None of the official releases mention one.
- **The Royal question.** The DOJ lists Royal among Akira's earlier brands. German investigators tie Chaos to the crew behind Royal and BlackSuit. The sources do not explain how both claims fit together.
- **Charges.** The DOJ says court documents allege computer fraud, wire fraud, extortion and money laundering, but names no individual defendant for Akira. These are allegations.
- **The real victim count.** With fewer than one in five victims reporting, the 12,000 figure is likely a floor.

## What happens next?

Losing its hosting forces a group to rebuild somewhere else, and Akira's own brand history shows these crews are used to changing names. Lower Saxony's LKA president warned in the same week that carrying on under a new name after a takedown will not protect a gang. Defenders should expect Akira either to reappear on new infrastructure or to resurface under another brand. The seized servers, 750 of them imaged, are also likely to feed further arrests and victim notifications over the coming months.

## The bottom line

Operation Dystopia took away Akira's servers, some of its money and the person accused of hosting it, but not the people who ran it. Defenders should read this as a pause, not an ending: the group's favourite entry point, a VPN without MFA, is still open in thousands of networks. Patch the edge, enforce MFA and protect your backups as if Akira will be back, because the people behind it are still free.

## Sources

- [US Department of Justice: U.S. and Foreign Partners Disrupt One of the World's Largest Ransomware Networks (14 Dec 2026)](https://www.justice.gov/opa/pr/us-and-foreign-partners-disrupt-one-worlds-largest-ransomware-networks)
- [Eurojust: Targeted action against Akira, a global ransomware threat (14 Dec 2026)](https://www.eurojust.europa.eu/news/targeted-action-against-akira-global-ransomware-threat)
- [CISA: #StopRansomware: Akira Ransomware, AA24-109A (updated 13 Nov 2025)](https://www.cisa.gov/news-events/cybersecurity-advisories/aa24-109a)
- [Help Net Security: Police disrupt over 300 servers and domains used by Akira ransomware](https://www.helpnetsecurity.com/2026/12/14/akira-ransomware-takedown-europol/)
- [CyberScoop: Akira ransomware gang's infrastructure seized in 12-country crackdown](https://cyberscoop.com/akira-ransomware-gangs-infrastructure-seized-in-12-country-crackdown/)
- [The Next Web: Police hit 300+ Akira ransomware servers and arrest a suspect in Romania](https://thenextweb.com/news/akira-ransomware-takedown-europol-romania-arrest)
- [BreachNews: Akira ransomware takedown, Operation Dystopia](https://breachnews.com/ransomware/akira-ransomware-takedown-operation-dystopia/)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
