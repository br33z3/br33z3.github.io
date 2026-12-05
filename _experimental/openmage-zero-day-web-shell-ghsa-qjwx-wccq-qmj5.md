---
title: "OpenMage Zero-Day: 1 Web Shell, 16 Security Fixes"
short_title: "OpenMage Zero-Day"
description: "OpenMage zero-day GHSA-qjwx-wccq-qmj5 let attackers drop a web shell on a 20.19.1 store via the media API. Fixed in 20.19.4 and 20.18.6 with 15 other bugs."
date: 2026-12-05
order: 303
image: /assets/images/experimental/openmage-zero-day-web-shell-ghsa-qjwx-wccq-qmj5.png
image_alt: "OpenMage zero-day GHSA-qjwx-wccq-qmj5: a media API write that ended in a web shell"
tags: [OpenMage, Magento 1, GHSA-qjwx-wccq-qmj5, web shell, e-commerce security, vulnerability management, path traversal]
tldr:
  - "GHSA-qjwx-wccq-qmj5 is a path traversal and unchecked file write in the legacy product media API update() method of OpenMage LTS, the community-maintained Magento 1 fork. It was published on 3 December 2026."
  - "The maintainers say the flaw was used in the wild: an attacker used a separate SQL injection to plant a malicious gallery row, then a JSON-RPC call wrote a web shell into the web root of a store running 20.19.1."
  - "Affected: 20.18.5 and earlier, 20.19.0 to 20.19.3, and 21.0.0-beta1 to beta6. Fixed: 20.18.6, 20.19.4 and 21.0.0-beta7, which also fix 15 other security issues."
  - "Upgrade now. If you cannot, remove Media > Update from API roles or block the legacy API endpoints, stop PHP running under media/, and search the gallery table and web root for planted files."
faq:
  - q: "What is the OpenMage zero-day?"
    a: "It is GHSA-qjwx-wccq-qmj5, a flaw in the legacy product media API update() method of OpenMage LTS. The method writes caller-supplied content to a path built from a stored gallery file name without keeping it inside the media directory or checking that it is an image, which can give remote code execution. Maintainers say it was used against a live store before the fix."
  - q: "Which OpenMage versions are affected by GHSA-qjwx-wccq-qmj5?"
    a: "OpenMage LTS 20.18.5 and earlier, 20.19.0 through 20.19.3, and 21.0.0-beta1 through 21.0.0-beta6. The fixed versions are 20.18.6, 20.19.4 and 21.0.0-beta7, all released on 3 December 2026."
  - q: "Does the OpenMage zero-day have a CVE?"
    a: "Not yet. The advisory lists no CVE identifier, and the 20.19.4 release notes say a CVE has been requested. Track it by its GitHub advisory ID, GHSA-qjwx-wccq-qmj5."
  - q: "Can an unauthenticated attacker exploit the OpenMage media API flaw?"
    a: "Not on its own. The attacker needs an API account whose role includes Catalog > Product > Media > Update, plus a separate way to write a malicious row into the product gallery table, such as a SQL injection, a compromised database account or a malicious module."
  - q: "Is Magento 2 affected by GHSA-qjwx-wccq-qmj5?"
    a: "No. The advisory is for the openmage/magento-lts package, the community continuation of Magento 1. GBHackers notes that it is unrelated to recent Magento 2 flaws."
  - q: "How do I check if my OpenMage store was compromised?"
    a: "Run the advisory's query for gallery values containing two dots in the catalog_product_entity_media_gallery table, look for PHP files you did not create in the store root and media folders, and review legacy API logs for catalog_product_attribute_media.update calls. Preserve evidence before cleaning up."
  - q: "What is the CVSS score of the OpenMage zero-day?"
    a: "The maintainers rate it Medium 6.6 because the malicious gallery row needs a separate database write. They say a store where such a write is possible, for example through an unpatched SQL injection, should treat it as High 7.2."
  - q: "What else did OpenMage 20.19.4 fix?"
    a: "It fixes 16 security issues in total, including a guest-reachable inline translation flaw rated 8.0, a URL cross-site scripting flaw rated 8.0, a sales API SQL injection rated 7.2 that lets an order-reading API role hijack other API sessions, and a sendmail argument flaw that lets restricted admin roles run code."
---

An online store running OpenMage LTS 20.19.1 was found with a web shell in its document root, and the way in was a product image API that never checked where it was writing. The maintainers patched it on 3 December 2026, together with 15 other security bugs, and said plainly that the chain had already been used in the wild.

The OpenMage zero-day, tracked as GitHub advisory GHSA-qjwx-wccq-qmj5, is a path traversal and unchecked file write in the legacy product media API `update()` method of OpenMage LTS (the `openmage/magento-lts` package), the community-maintained fork of Magento 1. It affects OpenMage LTS 20.18.5 and earlier, 20.19.0 to 20.19.3 and 21.0.0-beta1 to beta6, and is fixed in 20.18.6, 20.19.4 and 21.0.0-beta7. It was first made public on 3 December 2026 in the OpenMage GitHub advisory, credited to reporter hirale, and covered by GBHackers and Hunter Strategy on 4 December.

* TOC
{:toc}

## What is the OpenMage zero-day GHSA-qjwx-wccq-qmj5?

GHSA-qjwx-wccq-qmj5 is a flaw in `Mage_Catalog_Model_Product_Attribute_Media_Api::update()`, the method that replaces an existing product image through the legacy SOAP, SOAP v2, XML-RPC and JSON-RPC APIs. The method builds a file path from the image's stored gallery file name and writes the new content there. It did not confine that path to the product media directory, and it did not check that the content was really an image.

The advisory maps it to two weaknesses. Path traversal (CWE-22) means a file name containing `..` segments can climb out of the intended folder. Unrestricted upload of a dangerous file type (CWE-434) means a script can be stored as if it were a picture. Together they give an arbitrary file write, and arbitrary code execution once the file lands in a folder where PHP runs.

### Key facts at a glance

| Item | Detail |
|---|---|
| Advisory | GHSA-qjwx-wccq-qmj5 (no CVE yet; requested) |
| Product | OpenMage LTS (`openmage/magento-lts`), Magento 1 fork |
| Affected | 20.18.5 and earlier; 20.19.0 to 20.19.3; 21.0.0-beta1 to beta6 |
| Fixed | 20.18.6, 20.19.4, 21.0.0-beta7 (3 December 2026) |
| Component | Legacy product media API, `catalog_product_attribute_media.update` |
| Weakness | CWE-22 path traversal, CWE-434 unrestricted upload |
| Severity | Medium 6.6; High 7.2 where a separate database write is possible |
| Reporter | hirale (also wrote the fix) |
| Exploited | Yes, against one store on 20.19.1, per the maintainers |
| CISA KEV | Not listed, per Hunter Strategy |

<figure>
  <img src="/assets/images/experimental/openmage-zero-day-web-shell-ghsa-qjwx-wccq-qmj5-key-numbers.svg" alt="Four headline figures: 16 security issues, 1 hacked store, CVSS 6.6 rising to 7.2, 3 fixed lines." width="1200" height="675" loading="lazy">
  <figcaption>One confirmed victim, but the same release closes 16 holes across three supported version lines. Data: OpenMage advisories and release notes.</figcaption>
</figure>

## What is OpenMage LTS and who still runs it?

OpenMage LTS is the community-run continuation of the Magento 1 open-source e-commerce platform. Its GitHub repository, created in 2014, describes itself as the official OpenMage LTS codebase and a way to migrate from Magento Community Edition. As of 5 December 2026 the repository had 939 stars and 469 forks, according to the GitHub API.

Stores that never moved to Magento 2 often run OpenMage to keep receiving security fixes. That makes it a small but valuable target: every install holds customer data, admin sessions and checkout pages. None of the sources give a count of stores on the affected versions, and GBHackers notes the disclosure does not say whether other merchants were targeted.

## How did the attack on the 20.19.1 store work?

According to the advisory, the observed attack chained two flaws. A SQL injection somewhere else in the store was used to plant a product gallery row whose value stepped outside the media directory. Then a JSON-RPC call to the media `update` method wrote a web shell to that location. A web shell is a small script placed on a web server that lets an attacker run commands through ordinary HTTP requests.

<figure>
  <img src="/assets/images/experimental/openmage-zero-day-web-shell-ghsa-qjwx-wccq-qmj5-attack-chain.svg" alt="Four-stage chain from a SQL injection to a planted gallery row, a media API update and a web shell." width="1200" height="675" loading="lazy">
  <figcaption>The media API flaw was the last step, not the first: the attacker already had a database write and an API role. Data: OpenMage advisory GHSA-qjwx-wccq-qmj5.</figcaption>
</figure>

### Why the path check failed

In OpenMage, the gallery file name sent to `update()` is accepted only if it matches an existing gallery row for that product. That sounds safe, but the row itself was never re-checked for `..` segments before being joined to the media base path. If an attacker can put a malicious value into the gallery table, the API trusts it.

OpenMage had added a write boundary to `Varien_Io_File::write()` under an earlier advisory, GHSA-gc76-8qvx-h92g. The new advisory explains why that did not help: the boundary is whatever directory the code opens, and `update()` opened the parent directory of the path after the traversal had already been applied.

### Why the content check failed

The declared MIME type was only compared with a static list of image types. The bytes themselves were never inspected. The sister method `create()` passes uploads through OpenMage's image validator, which re-encodes them, but `update()` skipped that step, so a script labelled as a PNG was stored byte for byte.

### What the attacker needed

| Requirement | Why it matters |
|---|---|
| API account with Catalog > Product > Media > Update | Only this role can call the vulnerable method |
| Legacy API exposed (SOAP, XML-RPC, JSON-RPC) | The flaw is only reachable through these adapters |
| A separate database write | Normal admin, API and import paths already reject a traversing gallery value |
| A PHP-executing target folder | Turns the file write into code execution |

The advisory lists three ways to get that database write: a SQL injection elsewhere, a compromised database account, or a malicious module. In the observed case it was a SQL injection.

## Why is it rated only 6.6 if it was exploited?

The maintainers score it Medium 6.6 with high attack complexity, because the traversing gallery row needs a database write that no normal save path allows. They also say a store where that write is available, for example through an unpatched SQL injection, should treat it as High 7.2.

That is an honest score, but it can mislead a patch queue sorted by CVSS. The one confirmed victim had exactly that extra foothold. Severity scores describe a bug in isolation; attackers chain bugs. GBHackers and the advisory also point out a lesser impact that needs no database foothold: a holder of the media update role can overwrite any existing product image with arbitrary content.

## What else did OpenMage 20.19.4 fix?

The media flaw was one of 16 security issues fixed in the same release. According to the 20.19.4 release notes, 10 have CVE identifiers requested and 6 are published as GitHub advisories only. The same fixes ship in 20.18.6, a security-only patch release, and in 21.0.0-beta7.

<figure>
  <img src="/assets/images/experimental/openmage-zero-day-web-shell-ghsa-qjwx-wccq-qmj5-cvss-scores.svg" alt="Bar chart of CVSS scores for six OpenMage advisories, from 8.0 for two XSS flaws to 6.5." width="1200" height="675" loading="lazy">
  <figcaption>The exploited bug is not the highest-scored one in the release, so patch the whole set. Data: OpenMage 20.19.4 release notes.</figcaption>
</figure>

### The issues to care about most

- **Inline translation XSS (GHSA-mgm5-f8r8-wf8m, 8.0).** When inline translation is on and no developer IP restriction is set, a guest can save translations without logging in. Some admin templates print those strings inside JavaScript unescaped, so the script runs when an administrator opens a product.
- **URL path parameter XSS (GHSA-3p6w-8ppw-569c, 8.0).** Unencoded route parameters allow cross-site scripting against administrators and shoppers through a crafted link.
- **Sales API SQL injection (GHSA-f33f-mg8g-75p9, 7.2).** An API role that may read orders, invoices, shipments or credit memos can run SQL through a filter key name. The advisory says this gives a blind read of the whole database, including other API users' live session IDs. It is a regression of a fix from 2021 (CVE-2021-21427).
- **Sendmail argument flaw (GHSA-27rq-c2g4-8rmr, 6.6).** A restricted admin can save an email address containing a tab character, which becomes extra arguments to Sendmail and can write a file under the web root. It affects 20.19.x; the notes say 20.15.0 to 20.18.5 ignored the relevant setting.
- **Encryption key exposure (GHSA-r6pv-74j5-r6h8 and GHSA-86q2-h4f7-v62q, 4.9 each).** Restricted roles can read the store's encryption key through the email template editor or the block and config allow-lists.

Several of these reward exactly the kind of foothold the media flaw needs. A SQL injection that hands out database writes is the missing first step of the observed chain. Whether the in-the-wild attacker used GHSA-f33f-mg8g-75p9 or another injection is not stated in any source.

<figure>
  <img src="/assets/images/experimental/openmage-zero-day-web-shell-ghsa-qjwx-wccq-qmj5-timeline.svg" alt="Timeline from the 2021 SQL injection fix to the December 2026 OpenMage advisories and press coverage." width="1200" height="675" loading="lazy">
  <figcaption>A 2021 SQL injection fix quietly regressed, and two releases shipped within three days in December 2026. Data: OpenMage releases and advisories, GBHackers.</figcaption>
</figure>

## How does it compare with earlier OpenMage media fixes?

This is not the first time the product image code has been hardened. The advisory says an earlier commit, titled as preventing path traversal in product image APIs, changed only `create()`. Two earlier advisories, GHSA-5fmm-3f76-87r8 and GHSA-j438-x735-h6j8, covered other image paths, and none covered this write.

| Check | `create()` before the fix | `update()` before the fix | `update()` after 20.19.4 |
|---|---|---|---|
| Path confined to product media folder | Yes | No | Yes |
| Image extension required | Yes | No | Yes |
| Content validated and re-encoded | Yes | No | Yes |
| Rejects `..` in file names | Yes | No | Yes |

The pattern is familiar from other e-commerce bugs on this site. The [CubeCart referer-header RCE](/experimental/cubecart-vulnerability-ghsa-86w8-pwv3-4vph-rce/) and the [WP Rocket flaw exploited six days after its fix](/experimental/wp-rocket-cve-2026-125812-rce-exploited/) both show how quickly attackers turn a store's file-handling mistakes into a shell. Fixing one entry point while a sibling method keeps the old behaviour is a classic source of follow-up bugs.

## Who is affected and how do you check exposure?

You are exposed to the zero-day if all of these hold:

1. You run OpenMage LTS 20.18.5 or earlier, 20.19.0 to 20.19.3, or a 21.0.0 beta up to beta6.
2. The legacy API is reachable (`api.php` or the `/api/soap`, `/api/v2_soap`, `/api/xmlrpc` or `/api/jsonrpc` paths).
3. At least one API role holds Catalog > Product > Media > Update.

Check your version in `composer.lock` or the admin footer, list API roles and their resources under System > Web Services, and test from outside whether the legacy API paths answer. Stores on 20.15.0 to 20.18.5 are not affected by the sendmail flaw but are affected by the media flaw.

## How do you detect exploitation?

The advisory, GBHackers and Hunter Strategy agree on the places to look. No source publishes IP addresses, domains or file hashes for the observed attack.

### Database

Search the gallery table for values that leave the media folder. The advisory's own query looks for gallery values containing two dots in `catalog_product_entity_media_gallery`. Any hit is suspicious, because normal save paths already reject such values.

Also follow the release notes' wider checklist: look for unexpected rows in `core_translate` if inline translation was ever enabled without an IP restriction, and clear `api_session` and rotate API keys if a restricted SOAP or XML-RPC role held order, invoice, shipment or credit memo access.

### Web server and files

- Search the store root and `media/` for PHP files you did not deploy, and compare against a clean copy of your release.
- Review web server logs for POST requests to the legacy API endpoints, especially `catalog_product_attribute_media.update` calls, and for requests to newly created `.php` files.
- Note any API user logging in from unfamiliar addresses.

### Mapping to MITRE ATT&CK

The sources do not publish an ATT&CK mapping. Based on the described chain, the closest techniques are T1190 (Exploit Public-Facing Application) for the SQL injection and API abuse, and T1505.003 (Server Software Component: Web Shell) for the persistence. Treat this mapping as this article's reading, not the vendor's.

## How do you fix and mitigate it?

1. **Upgrade** to 20.19.4, 20.18.6 or 21.0.0-beta7. Read the release notes first: the patch changes API filter, attribute, bundle and email behaviour that some extensions rely on.
2. **Hunt before you clean.** Run the gallery query, look for unknown PHP files and preserve logs and copies of anything suspicious, as GBHackers advises.
3. **If you cannot upgrade today,** remove Media > Update from every API role that does not need it, or block `api.php` and the legacy API paths at the web server if you do not use them.
4. **Stop PHP from running under `media/`.** OpenMage ships an Apache `.htaccess` rule for this; Nginx needs an equivalent rule in the site configuration.
5. **Rotate secrets if any finding turns up.** Follow the workarounds in GHSA-r6pv-74j5-r6h8 and GHSA-86q2-h4f7-v62q to rotate the encryption key and stored credentials, and rotate API keys.
6. **Review who holds restricted admin and API roles.** Several of the 16 fixes turn a "limited" role into code execution or key theft.

For broader patch-cycle context, the recent [Acronis cPanel plugin vulnerability](/experimental/acronis-cpanel-plugin-vulnerability-cve-2026-87887/) is another case this week where hosting-side software was exploited before many owners had patched.

## What is still unknown?

- **Which SQL injection was used.** The advisory says only that a SQL injection seeded the gallery row on a 20.19.1 store. It does not say whether it was the sales API regression fixed in the same release, a third-party module or something else.
- **How many stores were hit.** Only one compromised store is described. GBHackers notes the disclosure does not say whether others were targeted, and no source estimates the number of exposed installs.
- **Who did it and when.** No actor, date or indicators are published.
- **CVE assignment.** The release notes say CVEs were requested for 10 issues, including this one. One threat-intelligence page lists a CVE number in its keywords, but no primary source confirms it, so this article does not repeat it.
- **Severity framing.** Hunter Strategy describes the 7.2 rating as applying to stores with a separate SQL injection; the advisory frames it more broadly as any store where such a database write is available.

## The bottom line

The OpenMage zero-day is a medium-rated bug that still ended in a web shell, because the attacker brought the missing piece: a SQL injection that let them plant a poisoned image path. Upgrade to 20.19.4 or 20.18.6, which also closes the sales API SQL injection and 14 other issues, then hunt your gallery table and web root before assuming you are clean. If you run a legacy API you do not use, turn it off.

## Sources

- [OpenMage advisory GHSA-qjwx-wccq-qmj5: legacy product media API update() writes to an unchecked path](https://github.com/OpenMage/magento-lts/security/advisories/GHSA-qjwx-wccq-qmj5)
- [OpenMage LTS v20.19.4 release notes](https://github.com/OpenMage/magento-lts/releases/tag/v20.19.4)
- [OpenMage advisory GHSA-f33f-mg8g-75p9: SQL injection through sales list API filter keys](https://github.com/OpenMage/magento-lts/security/advisories/GHSA-f33f-mg8g-75p9)
- [OpenMage advisory GHSA-27rq-c2g4-8rmr: mail sender settings pass extra arguments to sendmail](https://github.com/OpenMage/magento-lts/security/advisories/GHSA-27rq-c2g4-8rmr)
- [OpenMage advisory GHSA-mgm5-f8r8-wf8m: inline translation lets a guest save translations that run script](https://github.com/OpenMage/magento-lts/security/advisories/GHSA-mgm5-f8r8-wf8m)
- [GBHackers: OpenMage Magento zero-day vulnerability actively exploited to deploy web shells](https://gbhackers.com/openmage-magento-zero-day-vulnerability/)
- [Hunter Strategy: RMM, EHR, e-commerce and backup under attack](https://blog.hunterstrategy.net/rmm-ehr-e-commerce-and-backup-under-attack-four-exploited-platforms-plus-deepseeks-new-release-rules/)
- [GitHub API: OpenMage/magento-lts repository data](https://api.github.com/repos/OpenMage/magento-lts)

*This article is written for defenders and authorised security testers. Only test systems you own or have written permission to assess.*
