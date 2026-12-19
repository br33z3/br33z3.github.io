---
title: "Quest Diagnostics Data Breach: 2.45 Million, 9 Days Inside"
short_title: "Quest Data Breach"
description: "The Quest Diagnostics data breach hit 2.45 million people: an intruder had 9 days in the Quanum LSM portal, with access to SSNs, test results and plan IDs."
date: 2026-12-19
order: 510
image: /assets/images/experimental/quest-diagnostics-data-breach-2-45-million-quanum.png
image_alt: "Quest Diagnostics data breach through the Quanum LSM portal affecting 2.45 million people"
tags: [Quest Diagnostics data breach, Quanum LSM, healthcare data breach, HIPAA breach notification, SEC 8-K, medical identity theft]
tldr:
  - "On 18 December 2026 Quest Diagnostics said it is notifying about 2.45 million people that their data was exposed in the October breach of its Quanum Lab Services Manager (LSM) portal."
  - "An unauthorized party could reach patient information from 12 to 21 October 2026. Quest found the access on 21 October and says it restored the system and reset passwords by 23 October."
  - "Exposed data varies by person and can include name, contact details, date of birth, Social Security number, tests ordered, diagnosis codes, results and health plan IDs. Card, bank and driver's license data were not involved."
  - "Quest says it has no evidence the data was misused or published. It has not said how the attacker got in or who it was. Letters started going out on 18 December with free Kroll identity monitoring."
faq:
  - q: "Is the Quest Diagnostics data breach letter real?"
    a: "Quest says it began mailing notification letters on 18 December 2026 to affected people with a valid mailing address. Its official notice is at questdiagnostics.com/links/quanum-notice and its dedicated call center number is (844) 971-8703."
  - q: "How many people were affected by the Quest Diagnostics data breach?"
    a: "Quest's Form 8-K filed on 18 December 2026 says it is notifying approximately 2.45 million individuals. One news report rounded this to 2.5 million; the filing itself says 2.45 million."
  - q: "What is Quanum LSM?"
    a: "Quanum Lab Services Manager (LSM) is a Quest web platform that some healthcare clients use to place lab test orders and to receive and look up results. It is the only system Quest says the attacker accessed."
  - q: "What data was stolen in the Quest Diagnostics breach?"
    a: "Quest says the information varied by person and may include name, contact information, gender, date of birth, Social Security number, tests ordered, diagnosis codes, test results, and health plan name or group and member IDs. Financial data and driver's license numbers were not involved."
  - q: "When did the Quest Diagnostics breach happen?"
    a: "Quest says access to patient information began on 12 October 2026. It identified the intrusion on 21 October, disclosed it in an SEC filing dated 22 October, and says the system was restored by 23 October."
  - q: "Was my data exposed if my doctor uses Epic or Cerner?"
    a: "Possibly. Quest says direct EMR interfaces such as Epic and Cerner were not compromised, but patient data sits in a repository that could be reached through Quanum LSM, so patients of practices that never used LSM may still be affected."
  - q: "Who hacked Quest Diagnostics?"
    a: "Quest has not named an attacker, and the filings and news reports reviewed for this article do not name a group or mention ransomware. Quest says it notified federal law enforcement."
  - q: "What should I do if I got a Quest breach letter?"
    a: "Enroll in the free Kroll identity monitoring described in the letter, consider a credit freeze because Social Security numbers were involved, check insurer statements for care you never received, and treat calls or emails about the breach with suspicion."
---

For nine days in October, someone inside Quest Diagnostics' Quanum LSM portal could read patient records: Social Security numbers, test results, diagnosis codes. On 18 December 2026, Quest put a number on it: about 2.45 million people.

In short: the Quest Diagnostics data breach is an intrusion into Quanum Lab Services Manager (LSM), the web portal that some doctors' offices use to order tests from Quest and read results. Quest first disclosed it in an SEC Form 8-K dated 22 October 2026, with no victim count. The new development, first reported on 18 December 2026 in a second Form 8-K and on Quest's own breach notice page, is the scale: Quest is notifying approximately 2.45 million individuals, and letters started going out that day.

* TOC
{:toc}

## What is the Quest Diagnostics data breach?

The Quest Diagnostics data breach is unauthorized access to patient information through the Quanum LSM system between 12 and 21 October 2026. Quest says the attacker reached demographic data, Social Security numbers, test information and health plan identifiers, which varied from person to person.

Quest is one of the largest clinical laboratories in the United States. BleepingComputer reports that it serves one in three US adults each year and earns more than $11 billion a year. That reach is why a breach of one ordering portal touches millions of people who have never heard of Quanum.

### What is Quanum LSM?

Quanum Lab Services Manager is a Quest platform that certain clients use to place test orders and to receive and look up results, according to both of Quest's SEC filings. In practice, the clients are healthcare providers: clinics and practices that send blood work and other samples to Quest.

### Is this the same breach Quest disclosed in October?

Yes. This is not a second incident. Quest disclosed the intrusion on 22 October 2026 and said then that an unauthorized party had accessed certain patient records, while the full scope was still under investigation. What changed on 18 December is that Quest finished the review, counted the people involved and began mailing letters.

## Quest Diagnostics breach timeline

Quest's notice page, updated at 4:00 pm Eastern on 18 December 2026, gives the clearest timeline. The attacker was able to access patient information from 12 October until Quest identified the activity on 21 October. Quest says it ended the access and had remediated and restored the system by 23 October.

<figure>
  <img src="/assets/images/experimental/quest-diagnostics-data-breach-2-45-million-quanum-timeline.svg" alt="Timeline of the Quest Quanum LSM breach from first access on 12 October to letters on 18 December 2026" width="1200" height="675" loading="lazy">
  <figcaption>The attacker had nine days of access; Quest needed 58 more days to count and notify the people affected. Data: Quest Diagnostics notice and SEC filings.</figcaption>
</figure>

| Date | Event | Source |
|---|---|---|
| 12 Oct 2026 | Unauthorized access to patient information begins | Quest notice |
| 21 Oct 2026 | Quest identifies the intrusion | Quest notice, 8-K |
| 22 Oct 2026 | First Form 8-K: patient records accessed, scope unknown | SEC filing |
| 22 Oct 2026 | Quest pauses LSM, offers paper and eLabs ordering | Cyber Press |
| 23 Oct 2026 | LSM remediated and restored, passwords reset | Quest notice |
| 18 Dec 2026 | Second 8-K: about 2.45 million people; letters mailed | SEC filing, Quest notice |
| 18 Dec 2026 | Reports filed with HHS OCR and state attorneys general | Quest provider FAQ |

### How did Quest respond in October?

Cyber Press, summarising Quest's 22 October incident update, reports that Quest paused access to Quanum LSM after confirming the intrusion. It also temporarily restricted two other systems, Essential Insights and LabHQ, as a precaution, and said no data had been accessed in them.

Doctors were not left without a way to order tests. Practices connected through their own lab information system or electronic medical record kept working. Quanum LSM users were offered paper requisitions and Quest's separate Quanum eLabs platform, and could request results by eFax or customer service.

## How many people were affected?

Quest's 18 December Form 8-K says the company is notifying approximately 2.45 million individuals by direct mail, as required by law. It is also posting substitute notice on its website and notifying regulators.

<figure>
  <img src="/assets/images/experimental/quest-diagnostics-data-breach-2-45-million-quanum-key-numbers.svg" alt="Four key numbers from the Quest Diagnostics breach: 2.45 million people, 9 days, 58 days, 0 misuse" width="1200" height="675" loading="lazy">
  <figcaption>Quest's own figures: a short intrusion, a large exposure, and no misuse seen so far. Data: Quest Diagnostics notice and Form 8-K.</figcaption>
</figure>

One small discrepancy is worth knowing about. BleepingComputer's report says in one sentence that the hacker accessed data for 2.5 million people, but quotes the filing's 2.45 million in the next. The filing is the authority: 2.45 million.

## What data was exposed?

Quest says the information involved varied by individual. Not every person had every field exposed. The possible categories are:

| Category | Examples Quest lists |
|---|---|
| Demographics | Name, contact information, gender, date of birth |
| Identity | Social Security number |
| Test information | Tests ordered, diagnosis codes, results |
| Insurance | Health plan name, group or member ID numbers |
| Not involved | Credit card or bank details, driver's license numbers |

The combination is what makes this serious. A Social Security number next to a date of birth supports financial identity theft. Insurance member IDs next to diagnosis codes support medical identity theft, which means someone billing care or prescriptions to your health plan.

### Has the data been leaked or sold?

Quest says it has no evidence or indication that the information remains with any unauthorized person, or that it was misused, sold, offered for sale or published. The October coverage by Cyber Press noted that Quest had confirmed access to records but had not established the extent of any data removal. Neither filing says the data was copied out.

## How did the attacker get in?

Quest has not said. Neither 8-K, nor the notice page, nor the FAQs describe the initial access method, the attacker's identity or any malware. Quest does say it reset user passwords as part of the cleanup, which is a standard step after a portal intrusion but does not by itself show that stolen passwords were the way in.

<figure>
  <img src="/assets/images/experimental/quest-diagnostics-data-breach-2-45-million-quanum-how-it-worked.svg" alt="Diagram showing how access to Quanum LSM reached a shared patient data repository" width="1200" height="675" loading="lazy">
  <figcaption>The portal was the door, but the data behind it was shared, which is why patients of non-LSM practices may be affected. Data: Quest provider FAQ.</figcaption>
</figure>

### Why patients of Epic and Cerner practices may be affected

The most important detail is in Quest's provider FAQ. Quest says direct EMR interfaces such as Epic and Cerner were not compromised, and that the access happened only within Quanum LSM. But it adds that the underlying patient data sits in a repository that was accessible from Quanum LSM.

In plain terms, a clinic that never used Quanum LSM cannot assume its patients are safe. The portal was the entry point, and the data store behind it held records from more than LSM users. The letters, not the ordering channel your doctor uses, are what tell you whether you were affected.

### Is this related to the PHP vulnerabilities?

Quest says no. Its FAQ addresses the question directly, noting that federal officials had been urging PHP users to patch, and states that its investigation found the incident is not related to a PHP issue. For background on those flaws, see this site's coverage of the [December 2026 PHP vulnerability fixes](/experimental/php-vulnerability-december-2026-mod-php-critical-cves/).

## Did Quest notify people on time?

Under the HIPAA Breach Notification Rule, a covered entity must notify affected individuals without unreasonable delay and no later than 60 days after discovering a breach, according to HHS. Quest identified the intrusion on 21 October and mailed letters on 18 December: 58 days later, inside the outer limit.

HHS also requires substitute notice when a covered entity lacks current contact details for 10 or more people, either on its website for at least 90 days or through major media, plus a toll-free number active for at least 90 days. Quest's website notice and its (844) 971-8703 call center fit that requirement. Breaches affecting more than 500 residents of a state also require notice to prominent media there.

Note that "inside 60 days" is the legal ceiling, not the target. The rule asks for notice without unreasonable delay, so 58 days is compliant on the deadline, not automatically fast.

## How does it compare with other breaches?

Quest has been here before. In June 2019, its Form 8-K reported that the billing collections vendor American Medical Collection Agency (AMCA) had an unauthorized user in its system from 1 August 2018 to 30 March 2019, and that about 11.9 million Quest patients' information was on that system. That data included financial details, medical information and Social Security numbers, but Quest said lab test results were never sent to AMCA.

<figure>
  <img src="/assets/images/experimental/quest-diagnostics-data-breach-2-45-million-quanum-size-comparison.svg" alt="Bar chart comparing people affected by the Quest 2026 breach with Abbott, the 2019 AMCA breach and HMRC" width="1200" height="675" loading="lazy">
  <figcaption>Smaller than Quest's 2019 vendor breach, but this time the data includes test results and came from Quest's own system. Data: Quest 8-K filings; Abbott and HMRC per this site.</figcaption>
</figure>

| | Quest Quanum LSM, 2026 | Quest via AMCA, 2019 | Abbott / Exact Sciences, 2026 |
|---|---|---|---|
| Whose system | Quest's own portal | Billing vendor | Abbott cancer diagnostics unit |
| Access window | 12-21 Oct 2026 | Aug 2018 to Mar 2019 | From about 19 Jun 2026 |
| People | About 2.45 million | About 11.9 million | 14.5 million (tracker count) |
| Test results exposed | Yes, for some | No, per Quest | Medical information listed |
| Financial data | No | Yes | Yes |
| Attacker named | No | No | ShinyHunters claimed it |

The Abbott column comes from this site's article on the [Abbott data breach at Exact Sciences](/experimental/abbott-data-breach-14-5-million-exact-sciences/), which also took months from discovery to letters. For a breach where the victims were never told at all, compare the [HMRC data breach of 8.5 million records](/experimental/hmrc-data-breach-8-5-million-weblogic/). And the [Deloitte payroll breach](/experimental/deloitte-data-breach-payroll-81-days/) shows a similar disclosure gap of about 80 days for employee data.

The 2026 incident is smaller than 2019, but it is different in kind: the attacker reached Quest's own platform, and test results and diagnosis codes were in scope.

## Who is affected and how to check exposure

Affected people are patients whose records were reachable through Quanum LSM, not only patients of practices that used it. Quest says people with a valid mailing address on file will get a letter, and it began mailing them on 18 December 2026.

If you have had lab work done through Quest and want to know whether you are on the list:

1. Watch your mail over the coming weeks for a letter from Quest describing the Quanum LSM incident.
2. If you do not receive one but are worried, call Quest's dedicated line at (844) 971-8703, Monday to Friday, 8:00 a.m. to 5:30 p.m. Central Time.
3. Use only the phone number and website printed on the letter or on questdiagnostics.com, never a number from an unexpected email or text.

## Detection guidance for healthcare organisations

Quest has published no indicators of compromise and no MITRE ATT&CK techniques for this incident, so there is nothing specific to hunt for. What clinics and practices can do is check their own side of the connection to any lab portal.

### Log sources to review

- **Portal account lists**: export every user your practice has on Quanum LSM or any similar vendor portal, and remove former staff and shared logins.
- **Portal audit logs**: ask the vendor for login and record-lookup history for your organisation's accounts covering 12 to 21 October 2026. Look for lookups of patients your staff never treated, logins at unusual hours, and bulk result views.
- **Identity provider logs**: if portal access is federated through your single sign-on, check for impossible-travel sign-ins and new MFA devices around those dates.
- **Help desk tickets**: password reset requests for portal accounts in October that staff do not remember making.

### Behaviours that should raise an alert

- One account viewing far more patient results per hour than a person could read.
- Sign-ins from hosting providers or anonymising networks to a clinical portal.
- Access to patients outside the practice's normal referral area or specialty.

## What should defenders and patients do now?

For organisations, in priority order:

1. **Treat lab and imaging portals as third-party risk.** Add them to your vendor inventory with the data they hold and who has access.
2. **Require MFA on every clinical vendor portal** your staff use, and ask vendors to confirm it is enforced, not optional.
3. **Run a quarterly access review** of portal accounts and remove leavers the day they leave.
4. **Ask your lab vendor** whether your patients' records sat in the repository reachable from the breached system, and get it in writing for your own HIPAA records.
5. **Prepare front-desk staff** for patient calls and for scam calls that cite the breach.

For patients whose data was involved:

1. **Enroll in the Kroll monitoring** using the code in the letter.
2. **Freeze your credit** at the three bureaus, because Social Security numbers were in scope.
3. **Read every explanation of benefits** from your insurer and dispute care you never received.
4. **Expect phishing** that mentions Quest, test results or the breach, and verify through official numbers only.

## What we still do not know

- **The way in.** Quest has not disclosed how the attacker gained access to Quanum LSM.
- **The attacker.** No filing or report reviewed for this article names an actor, and none mentions ransomware or an extortion demand.
- **Exfiltration.** Quest describes access to patient information and says it has no evidence of misuse. Whether records were copied in bulk is not stated.
- **The full state breakdown.** State attorney general filings may later show per-state counts; none were reviewed here.
- **Lawsuits and regulators.** Quest's filing lists government investigations and lawsuits as risks. Whether HHS OCR opens an investigation is not yet known.

## The bottom line

The Quest Diagnostics data breach was short, nine days, but it reached Social Security numbers, test results and insurance IDs for about 2.45 million people through a single ordering portal. The detail that matters most is that the data behind the portal was shared, so patients of practices that never used Quanum LSM can still be on the list. Read the letter if one arrives, freeze your credit, and watch your insurance statements.

## Sources

- [Quest Diagnostics: Notice of Quanum LSM Data Breach (updated 18 December 2026)](https://www.questdiagnostics.com/links/quanum-notice)
- [Quest Diagnostics Form 8-K, signed 18 December 2026](https://www.sec.gov/Archives/edgar/data/0001022079/000094787126001111/ss7181133_8k.htm)
- [Quest Diagnostics Form 8-K, signed 22 October 2026](https://www.sec.gov/Archives/edgar/data/0001022079/000094787126000941/ss6979200_8k.htm)
- [Quest Diagnostics Form 8-K on the AMCA incident, June 2019](https://www.sec.gov/Archives/edgar/data/1022079/000094787119000415/ss138857_8k.htm)
- [BleepingComputer: Quest Diagnostics breach exposes health data of 2.45 million patients](https://www.bleepingcomputer.com/news/security/quest-diagnostics-breach-exposes-health-data-of-245-million-patients/)
- [Cyber Press: Quest Diagnostics confirms cyberattack exposing patient records in Quanum system](https://cyberpress.org/quest-diagnostics-confirms-cyberattack/)
- [HHS: HIPAA Breach Notification Rule](https://www.hhs.gov/hipaa/for-professionals/breach-notification/index.html)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
