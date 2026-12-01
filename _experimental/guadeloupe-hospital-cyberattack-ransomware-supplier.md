---
title: "Guadeloupe Hospital Cyberattack: Surgery at 10% a Week On"
short_title: "Guadeloupe Hospital Attack"
description: "The Guadeloupe hospital cyberattack encrypted the CHU's databases on 21 November. A week later surgery ran near 10% and an IT supplier is the main lead."
date: 2026-12-01
order: 196
image: /assets/images/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier.png
image_alt: "Guadeloupe hospital cyberattack summary card showing the CHU de la Guadeloupe ransomware incident"
tags: [Guadeloupe hospital cyberattack, CHU de la Guadeloupe, healthcare ransomware, supply chain attack, ANSSI, incident response]
tldr:
  - "The CHU de la Guadeloupe, the island's largest hospital, lost its IT and phone systems on the evening of 21 November 2026. Its databases were encrypted and the Plan Blanc emergency plan was triggered the next morning."
  - "ANSSI said the attack used ransomware. The hospital's director said the intruders came in through an IT supplier that had itself been hacked months earlier and held remote-access credentials; the supplier has not been named."
  - "A week later the hospital was still in degraded mode: phones were back, but electronic patient records were still offline and surgery ran at about 10% of normal, with a 30% target from 30 November."
  - "No ransom demand, leak-site claim or data theft had been made public by 1 December. The hospital says it will not pay."
faq:
  - q: "What happened at the CHU de la Guadeloupe?"
    a: "On the evening of Saturday 21 November 2026, a cyberattack encrypted the hospital's databases and took down its computers and phones. The hospital triggered its Plan Blanc emergency plan on 22 November, postponed non-urgent care and switched to paper records."
  - q: "Was the Guadeloupe hospital cyberattack ransomware?"
    a: "Yes, according to ANSSI. Its director Vincent Strubel said the attack was carried out with ransomware, malware that makes data unreadable and is usually used to extort a ransom. No ransomware group or strain has been publicly named."
  - q: "How did the attackers get into the Guadeloupe hospital?"
    a: "The leading hypothesis is an IT supplier. The hospital director said a provider that held remote-access credentials for the CHU had been hacked several months earlier. ANSSI is examining this lead, and it had not been confirmed as of 1 December 2026."
  - q: "Did the Guadeloupe hospital pay a ransom?"
    a: "No. The hospital said it had received no ransom demand as of 23 November and that it would absolutely not pay one. No later demand had been made public by 1 December 2026."
  - q: "Was patient data stolen in the Guadeloupe hospital attack?"
    a: "It is not known. No source had confirmed data exfiltration by 1 December 2026. The hospital says it will notify affected people under GDPR Article 34 if personal data turns out to be affected."
  - q: "When will the CHU de la Guadeloupe be back to normal?"
    a: "No date has been given. Health Minister Stephanie Rist said recovery would take several days at least and possibly several weeks. On 30 November surgery was at about 10% of normal, with a target of about 30% that week."
  - q: "Who is investigating the Guadeloupe hospital cyberattack?"
    a: "The cybercrime section of the Paris prosecutor's office opened an investigation on 23 November 2026 and assigned it to OFAC, France's national anti-cybercrime office. ANSSI and Orange Cyberdefense teams are supporting the hospital on site."
  - q: "How common is ransomware in French hospitals?"
    a: "CERT Sante counted 32 ransomware attacks on French health organisations in 2023, 40 in 2024 and 28 in 2025. ANSSI says most intrusions with a known entry point came through compromised VPN accounts of service providers or unused staff accounts."
---

For a full week after 21 November, surgeons at Guadeloupe's largest hospital ran at roughly one tenth of their normal schedule, and staff carried paper files between wards. The cause was ransomware that encrypted the hospital's databases, and the most likely way in was not a zero-day but an IT supplier that had been hacked months earlier.

In short: the Guadeloupe hospital cyberattack hit the CHU de la Guadeloupe on the evening of 21 November 2026. ANSSI says ransomware was used, the hospital's director points to a compromised IT provider that held remote-access credentials, and by 1 December no ransom demand, group claim or data theft had been made public. This article sets out what is confirmed, how it compares with earlier French hospital attacks, and what defenders should check in their own supplier access.

* TOC
{:toc}

## What happened in the Guadeloupe hospital cyberattack?

The CHU de la Guadeloupe (Centre Hospitalier Universitaire, the island's university hospital) lost its IT and phone systems on the evening of Saturday 21 November 2026. Staff first thought it was an ordinary IT failure, according to Solutions Numeriques, until failed logins overnight showed that the data had been encrypted.

The hospital's own incident page records that ANSSI, France's national cybersecurity agency, was contacted on 21 November. A crisis cell met on 22 November and triggered the Plan Blanc, the French hospital emergency plan that frees up staff and beds and pauses scheduled activity.

<figure>
  <img src="/assets/images/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier-timeline.svg" alt="Timeline of the Guadeloupe hospital cyberattack from the 21 November outage to partial recovery on 30 November." width="1200" height="675" loading="lazy">
  <figcaption>Ten days in, the hospital had its phones back but not its patient records. Data: CHU de la Guadeloupe, La 1ere, The Record.</figcaption>
</figure>

### Which systems went down?

Director general Eric Guyader told La 1ere that the impact was "majeur" and that doctors could no longer exchange data with each other, the laboratory or imaging. Reports from the first days describe:

- **Network and applications:** intranet logins failed with a domain-unavailable error, and databases and business applications were unreachable.
- **Phones:** fixed lines failed, so staff used personal smartphones and wrote numbers on paper.
- **Electronic patient records:** inaccessible, still the case on 30 November.
- **Laboratory and imaging:** results could not flow into the system; nurses collected printed lab results by hand.
- **Prescriptions:** processed by hand, according to The Record.

### What care was cancelled?

Non-urgent surgery, consultations and imaging were postponed until at least Friday 27 November. The Record reported that radiation therapy was suspended over safety concerns and that chemotherapy sessions scheduled for Monday 23 November were cancelled. Emergency care, dialysis and urgent cardiac procedures continued, and patients were asked to call 15 (the French emergency medical number) before coming to the emergency department.

One planned move went ahead regardless: paediatric emergencies transferred to the new Belle-Plaine building at 00:01 on 24 November, as scheduled before the attack.

## Was it ransomware, and who is behind it?

ANSSI says yes to the first question and nobody has answered the second. Ransomware is malware that encrypts a victim's files so they cannot be used, and is normally paired with a ransom demand for the decryption key. Outremers360, carrying an AFP report, quotes ANSSI director Vincent Strubel saying the attack was carried out with ransomware, a tool usually used for extortion.

As of 1 December 2026:

- **No group has claimed it.** Clubic and piratage.fr found no claim of responsibility, and no leak-site listing for the hospital has been reported.
- **No ransom demand has been made public.** The hospital told local media on 23 November it had received no demand or contact, and Guyader said it would absolutely not pay.
- **No attribution.** Investigators have not identified the perpetrators, according to The Record. Solutions Numeriques notes that authorities had not specified the attack method or the attackers.

The silence is unusual. Ransomware operators normally make contact quickly. A missing note can mean the demand went somewhere the hospital has not disclosed, that the operation was disrupted, or that extortion will come later through a leak site. The sources do not say which.

## How did the attackers get in?

The leading lead is a supplier, but it is a hypothesis, not a finding. Guyader told La 1ere that the attack came through one of the CHU's IT providers that had itself been hacked several months earlier, and that this provider held addresses and passwords used for remote maintenance. The Record, citing TF1info, reports that ANSSI was examining whether the attackers entered through that unnamed supplier.

<figure>
  <img src="/assets/images/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier-suspected-path.svg" alt="Four-stage diagram of the suspected supplier route into the CHU de la Guadeloupe network." width="1200" height="675" loading="lazy">
  <figcaption>The supplier route is the hospital's working hypothesis, not a confirmed finding. Data: CHU director via La 1ere, ANSSI via The Record.</figcaption>
</figure>

### Why a supplier is a plausible route

A supplier compromise is an attack where the intruder breaches a trusted third party first and then uses that party's legitimate access to reach the real target. For hospitals this is a well-worn path. ANSSI's 2024 health-sector threat report (CERTFR-2024-CTI-010) says that where the initial entry point was identified, most intrusions came through compromised VPN accounts of service providers or of staff accounts no longer in use.

The same report describes a January 2024 case in which a French telemedicine software provider was hit by LockBit 3.0 through a Citrix vulnerability, forcing client hospitals to transfer patients. We covered a similar pattern outside healthcare in [Key Eater, where stolen Entra app secrets hit 27 organisations through MSPs](/experimental/key-eater-entra-id-app-credentials-msp-attack/).

### What is not known about the supplier

The supplier has not been named. Nobody has said what it supplies, whether other hospitals use it, when exactly it was breached, or whether its own incident was ever disclosed. Mediaterranee reports the same core facts: an unnamed provider, hacked a few months earlier, holding remote-access credentials. That gap matters, because any other customer of the same provider may be exposed to the same stored credentials.

## Why did the new building fare better?

The CHU is mid-move. A major fire damaged the old facilities in 2017, and the French government funded a new hospital at Belle-Plaine, according to The Record. Both the older Chauvel site and Belle-Plaine are in Les Abymes.

La 1ere reports that Chauvel, with its older and more fragile IT, took the worst of the damage. Belle-Plaine runs a separate infrastructure with two mirrored servers, and the hospital's IT director cut the whole network to stop the intruders spreading into it. Other hospitals in Guadeloupe were told not to connect to the CHU network to avoid contamination.

This is the most useful detail for defenders in the whole incident. Segmentation and the willingness to pull the plug early appear to have limited damage at the newer site, even though it did not stop the attack at the older one. Sources disagree slightly on scope: La 1ere describes two sites, while Solutions Numeriques says all three CHU sites were disrupted to varying degrees.

## Where does recovery stand one week later?

The hospital is still in degraded mode. La 1ere's 30 November report and the hospital's own incident page, updated the same day, give the clearest picture.

<figure>
  <img src="/assets/images/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier-key-numbers.svg" alt="Four figures summarising the CHU de la Guadeloupe one week after the ransomware attack." width="1200" height="675" loading="lazy">
  <figcaption>A week after the attack, surgery ran at about a tenth of normal and waits at Belle-Plaine were up to four times longer. Data: La 1ere, CHU de la Guadeloupe.</figcaption>
</figure>

| Area | Status on 30 November 2026 |
|---|---|
| Phones | Restored at Belle-Plaine and Chauvel; Chauvel not yet fully stable |
| Electronic patient records | Still unavailable; staff work on paper |
| Laboratory | Urgent analyses only, per the hospital page |
| Imaging | Resumed but slower |
| Surgery | About 10% of normal in week one; target about 30% from 30 November |
| Radiotherapy | Suspended; doctors to contact patients by 2 December |
| ENT operating block | Suspended until further notice |

Staff told La 1ere that paper handling raises patient-identification risks, and at the Chauvel emergency department documents are photocopied to keep a trail. Health Minister Stephanie Rist said a return to normal would take several days at least and perhaps several weeks.

## Who is affected and was patient data stolen?

Patients on an island of about 380,000 people are the first group affected, since the CHU is its largest hospital. Anyone with postponed surgery, radiotherapy or consultations should follow the hospital's service-by-service instructions on its incident page.

Data theft is unconfirmed. No source had reported exfiltration by 1 December. The hospital says it will notify affected people under GDPR Article 34, the rule that requires telling individuals about a breach likely to put their rights at high risk. It has also warned patients about phishing by people posing as hospital staff, a common follow-on to publicised hospital attacks.

For other organisations, the open question is the supplier. Any healthcare body in the French Caribbean or mainland that shares IT providers with the CHU should ask those providers directly whether they suffered a breach in 2026.

## How does it compare with earlier French hospital attacks?

France has a long record of hospital ransomware, and the Guadeloupe case fits the pattern on entry point and differs on extortion.

| Hospital | Date | Group (as reported) | Data leaked | Notes |
|---|---|---|---|---|
| CH Dax | Feb 2021 | Not named | Not reported | Recovery expected to take weeks; vaccination centre closed |
| Hopital Nord-Ouest, Villefranche | Feb 2021 | Ryuk | Not reported | All three sites degraded |
| CH Sud Francilien, Corbeil-Essonnes | Aug 2022 | LockBit 3.0 | About 11 GB | 10 million dollar demand refused; about two months to near-normal |
| CHU Rennes | Jun 2023 | BianLian | About 300 GB | Care not disrupted |
| CH Armentieres | Feb 2024 | Blackout | About 18 GB | More than 100 machines encrypted |
| Hopital Simone-Veil, Cannes | Apr 2024 | LockBit | Yes, after deadline | Compromised account to domain admin overnight |
| CHU de la Guadeloupe | Nov 2026 | Not named | Unknown | No public demand or claim yet |

Two cases stand out. At Corbeil-Essonnes, ANSSI's report records a 10 million dollar demand, later lowered, and a leak of about 11 GB in September 2022; Banque des Territoires reported near-normal activity only by the end of October. At Cannes, the CERT Sante post-incident review shows an attacker going from a compromised account at 19:30 to LockBit deployment by Group Policy at 01:56 the next morning.

<figure>
  <img src="/assets/images/experimental/guadeloupe-hospital-cyberattack-ransomware-supplier-france-health-ransomware.svg" alt="Bar chart of ransomware attacks reported to CERT Sante by French health organisations from 2023 to 2025." width="1200" height="675" loading="lazy">
  <figcaption>Ransomware reports from French health bodies fell in 2025, but each one can still halt a hospital. Data: CERT Sante via LeMagIT and Caducee.</figcaption>
</figure>

The national numbers show ransomware is down but not gone. CERT Sante counted 40 ransomware attacks in 2024 and 28 in 2025, according to LeMagIT and Caducee. In 2025, VPN access was the entry point in 40% of significant compromises and Active Directory was involved in 33%, and 38% of all declared incidents caused degraded mode or interrupted care. Our breakdown of [Booba ransomware at a water plant](/experimental/booba-ransomware-water-plant/) shows the same lesson in another critical sector: recovery speed depends on what was segmented before the attack.

## How do you detect a supplier-borne intrusion?

No indicators of compromise have been published for this incident, so detection has to target the behaviour the hospital described: a trusted provider's remote access used by someone else.

### Remote-access logs

- **VPN and bastion logs:** provider accounts logging in from new source IPs, new countries, or outside agreed maintenance windows.
- **Remote management tools:** sessions from RMM or remote desktop tools that do not match a ticket or change request.
- **Dormant accounts:** a provider account with no activity for months that suddenly authenticates.

### Inside the network

- **Active Directory:** a provider account added to privileged groups, Kerberoasting (requesting service tickets to crack offline), or new Group Policy objects that run executables, the technique used at Cannes.
- **Endpoint telemetry:** credential dumping tools, mass file renames and shadow copy deletion.
- **Backups:** deletion or access attempts against backup servers, which ANSSI says attackers often target.

Relevant MITRE ATT&CK techniques for this pattern include Trusted Relationship (T1199), Valid Accounts (T1078), External Remote Services (T1133) and Data Encrypted for Impact (T1486). These are general mappings for the suspected route, not techniques confirmed by investigators in this case.

## What should hospitals do now?

The CERT Sante guidance on provider remote access, ANSSI's health threat report and CISA advisory AA22-131A on managed service providers agree on the essentials. In priority order:

1. **Inventory every supplier with remote access** and ask each one in writing whether it suffered a compromise in the last 12 months.
2. **Disable provider accounts by default** and enable them only for an announced maintenance window, or issue a one-time code per session.
3. **Force provider traffic through your own bastion or VPN**, restricted to the provider's fixed IP addresses, with MFA whose secret is held outside Active Directory.
4. **Keep provider accounts out of domain admin groups.** CERT Sante recommends local accounts with at most local-admin rights on the machines the provider manages.
5. **Log every provider session** (who, from where, when, how long) and keep those logs for at least six months.
6. **Write security duties into contracts**, including breach notification, managed provider workstations and a flow matrix of allowed connections.
7. **Rehearse cutting the network.** The CHU's decision to isolate Belle-Plaine is the step that appears to have worked; practise it before you need it.

For a related case where one remote-access tool spread an attack through an MSP, see [the SCKit worm and ScreenConnect](/experimental/sckit-worm-screenconnect-msp-attack/). For VPN accounts without MFA specifically, see [Osaki Electric's 57-hour ransomware incident](/experimental/osaki-electric-ransomware-vpn-mfa/).

## What is still unknown?

- **The supplier.** Its name, what it provides and which other customers share it.
- **The ransomware strain and group.** None has been named, and no leak-site claim has appeared.
- **The ransom.** Whether a demand exists and was simply not disclosed.
- **Data theft.** Whether patient records were copied before encryption.
- **Links to other incidents.** The Record notes that Bordeaux University Hospital and France's National Cancer Institute disclosed incidents the same week, and says it is unclear whether they are connected. Do not assume they are.
- **Recovery date.** The hospital has given no date for full electronic records or normal surgery.

## The bottom line

The Guadeloupe hospital cyberattack looks less like a sophisticated operation and more like a debt coming due: a supplier hacked months earlier still held working remote access to a hospital. A week later, surgery ran at about a tenth of normal. If you run a hospital or any service that cannot stop, your providers' credentials are part of your attack surface, and they should be switched off until the moment someone needs them.

## Sources

- [The Record: Suspected ransomware attack disrupts cancer treatments, surgeries at Guadeloupe hospital](https://therecord.media/guadeloupe-ransomware-hospital-cyber)
- [La 1ere: Cyberattaque au CHU de la Guadeloupe, l'impact est majeur (23 Nov 2026)](https://la1ere.franceinfo.fr/guadeloupe/cyberattaque-au-chu-de-la-guadeloupe-l-impact-est-majeur-alors-que-medecins-et-agents-fonctionnent-en-mode-degrade-1760855.html)
- [La 1ere: Une semaine apres, les soignants travaillent toujours en mode degrade (30 Nov 2026)](https://la1ere.franceinfo.fr/guadeloupe/cyberattaque-au-chu-de-la-guadeloupe-une-semaine-apres-les-soignants-travaillent-toujours-en-mode-degrade-1762871.html)
- [CHU de la Guadeloupe: incident information page](https://cyberattaque.infos-transfertchug.com/)
- [Solutions Numeriques: soins reportes, une piste chez un prestataire informatique](https://www.solutions-numeriques.com/cyberattaque-au-chu-de-guadeloupe-des-soins-reportes-une-piste-chez-un-prestataire-informatique/)
- [Outremers360: le calendrier de retour a la normale encore flou](https://outremers360.com/bassin-atlantique-appli/chu-de-guadeloupe-le-calendrier-de-retour-a-la-normale-encore-flou)
- [Mediaterranee: CHU de Guadeloupe pirate, soins reportes](https://www.mediaterranee.com/2422026-chu-de-guadeloupe-pirate-des-soins-reportes-jusquau-27-novembre.html)
- [Clubic: le CHU frappe par une cyberattaque massive](https://www.clubic.com/actualite-640504-guadeloupe-le-chu-frappe-par-une-cyberattaque-massive-le-plan-blanc-declenche.html)
- [piratage.fr: CHU Guadeloupe incident record](https://www.piratage.fr/incidents/chu-guadeloupe-novembre-2026)
- [ANSSI: Secteur de la sante, etat de la menace informatique (CERTFR-2024-CTI-010)](https://cert.cyber.gouv.fr/uploads/CERTFR-2024-CTI-010.pdf)
- [CERT Sante: Securisation de l'acces a distance des prestataires](https://cyberveille.esante.gouv.fr/sites/default/files/media/document/2023-08/Fiche_Securisation_acc%C3%A8s_prestataire_distance.pdf)
- [CERT Sante: Retour d'experience, CH de Cannes](https://cyberveille.esante.gouv.fr/sites/default/files/media/document/2024-10/RETEX_CH%20%2310_CannesVF.pdf)
- [CISA AA22-131A: Protecting Against Cyber Threats to MSPs and their Customers](https://www.cisa.gov/news-events/cybersecurity-advisories/aa22-131a)
- [LeMagIT: Sante, un bilan en demi-teinte pour 2024](https://www.lemagit.fr/actualites/366625454/Sante-un-bilan-en-demi-teinte-pour-2024)
- [Caducee: Cybersecurite en sante 2025](https://www.caducee.net/actualite-medicale/16900/cybersecurite-en-sante-2025-les-rancongiciels-reculent-les-comptes-compromis-progressent.html)
- [GovInfoSecurity: LockBit publishes stolen data as hospital rejects extortion](https://www.govinfosecurity.com/lockbit-publishes-stolen-data-as-hospital-rejects-extortion-a-20155)
- [Banque des Territoires: retour a une activite proche de la normale au CHSF](https://www.banquedesterritoires.fr/apres-sa-cyberattaque-retour-une-activite-proche-de-la-normale-dans-le-centre-hospitalier-de)
- [The Record: LockBit publishes Cannes hospital data](https://therecord.media/lockbit-ransomware-hopital-de-cannes-data-published)
- [Le Monde Informatique: Armentieres patient data published](https://www.lemondeinformatique.fr/actualites/lire-piratage-de-l-hopital-d-armentieres-pres-d-1-million-de-donnees-patients-publiees-93082.html)
- [Le Monde Informatique: CHU de Rennes, 300 GB leaked](https://www.lemondeinformatique.fr/actualites/lire-chu-de-rennes-pirate-300-go-de-donnees-en-fuite-91147.html)
- [Futura Sciences: hopital de Dax paralyse par un ransomware](https://www.futura-sciences.com/tech/actualites/cybersecurite-hopital-dax-paralyse-ransomware-85677/)
- [La Libre: French hospitals hit by a wave of cyberattacks (Villefranche, Ryuk)](https://www.lalibre.be/international/europe/les-hopitaux-francais-victimes-d-une-epidemie-de-cyberattaques-603005df7b50a62acf16b13b)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
