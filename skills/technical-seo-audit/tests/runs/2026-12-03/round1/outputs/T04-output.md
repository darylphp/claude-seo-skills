# Technical SEO Audit: fernhill-nursery.example launch defects

## 1. Status and conclusion

**Escalate first: Urgent defect**

Hana, don't roll back the whole site yet. The evidence you supplied shows three specific launch defects. Each one can be fixed on its own, and fixing them is less risky than a full rollback. The defect most likely behind the missing orders is the checkout: the checkout button sends customers to the staging server, which refuses them with a 401. Separately, the live site tells search engines not to index the pages (an `x-robots-tag: noindex, nofollow` header) and blocks crawling of the whole site (`Disallow: /` in robots.txt). Brightline Dev should fix the checkout first and the two search controls in one release straight after, under the authority its agreement already gives it for launch defects. A full rollback only makes sense if those repairs can't be made and verified quickly. Section 5 sets out the conditions for one.

- Site: `https://fernhill-nursery.example/`. Scope: the redesigned site launched 24 Nov 2026 (same URLs), with the home page, `/plants/monstera-deliciosa/` and the checkout path as the inspected examples.
- Audit date: 2 Dec 2026. Evidence cut-off: 26 Nov 2026.
- Evidence basis: supplied material only (developer terminal output, the robots.txt content, a screen recording, shop order records and the agreement terms). I didn't open or fetch any page, account or file myself.
- Main limitation: the evidence is six days old. Whether production still shows these defects today is `Not verified`, so Brightline should confirm the current state before changing anything. No Search Console, analytics or server data was supplied.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority. Brightline Dev's standing authority to fix launch defects is recorded against each action in section 8.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site and scope | `https://fernhill-nursery.example/`, a full redesign live from 24 Nov 2026 with unchanged URLs. Examples: home page, `/plants/monstera-deliciosa/`, the checkout button and its destination. CMS, e-commerce platform, hosting and CDN: not supplied. |
| Objective and customer action | Online plant sales. The customer action that matters is completing a web order through checkout. Market: not supplied. |
| Symptom | Zero web orders from 24 to 26 Nov 2026, against 9 to 17 a day over the previous four weeks. Hana reported it on 26 Nov. |
| Intended state | Home and product pages: public and indexed (inference: this is an online shop and the URLs were kept, but Hana hasn't stated it outright, so please confirm). Checkout: working on the production host. Staging host: private behind authentication. |
| Change history | Redesign launched 24 Nov 2026 by Brightline Dev. Plugin, platform, payment, tracking, campaign or stock changes in the period: not supplied. |
| Ownership and authority | Hana Lee owns the site and the business. Brightline Dev builds and implements. Brightline's agreement lets it fix launch defects without separate approval; everything else needs Hana's approval (U-E5). |
| Missing facts | Platform and hosting stack; the exact launch time on 24 Nov; whether 26 Nov was a complete day in the order records; whether there are other order channels; the full robots.txt file; current production state after 26 Nov; Search Console access. |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| U-E1 | Brightline Dev terminal output | Home page and `/plants/monstera-deliciosa/` both return `HTTP/2 200` with `x-robots-tag: noindex, nofollow` | 26 Nov 2026 | Command, user agent, location and cache state not stated | Supplied | Two URLs only. Doesn't show what Google received or what Google has recorded. |
| U-E2 | Live robots.txt content | Contains `User-agent: *` and `Disallow: /` | 26 Nov 2026 | How it was retrieved not stated | Supplied | It isn't clear whether the full file was supplied. Any more specific group (for example `User-agent: Googlebot`) is `Not verified`. |
| U-E3 | Screen recording | Checkout button posts to `https://staging.fernhill-nursery.example/checkout/`, which returns 401 | 26 Nov 2026 | Device, browser, cart contents and entry point not stated | Supplied | One recorded session. Other devices, entry points and payment methods `Not verified`. |
| U-E4 | Shop order records | 0 web orders 24 to 26 Nov; 9 to 17 a day in the previous four weeks | 26 Nov 2026 | System, timezone and whether 26 Nov was complete not stated | Supplied | Daily figures for the baseline not supplied, only the range. |
| U-E5 | Brightline Dev agreement terms | Brightline can fix launch defects without separate approval; Hana approves anything else | Not stated | As described by Hana | Supplied | Exact wording of "launch defect" not supplied. |

Checks that were needed but are `Not verified` or `Not checked`:

- Current production headers, robots.txt and checkout behaviour after 26 Nov: `Not verified` (no newer evidence).
- Meta robots and canonical in source and rendered HTML: `Not verified` (no page source supplied).
- Scope of the `x-robots-tag` header beyond the two sampled URLs: `Not verified`.
- XML sitemap content, including any staging URLs: `Not verified`.
- Other staging references in production (asset URLs, canonicals, payment callbacks, order notification emails): `Not verified`.
- Payment gateway mode and order attempts in gateway or server logs: `Not verified`.
- Search Console URL Inspection (indexed result and live test), Page indexing, robots.txt and Performance reports: `Not checked` (no access or exports supplied).
- Manual actions and Security issues reports: `Not checked`. Nothing in the evidence suggests either.

## 4. Measurement check

| Measure | Before | After | Change | Source |
| --- | --- | --- | --- | --- |
| Web orders per day | 9 to 17 (previous four weeks) | 0 (24 to 26 Nov) | Down by 9 to 17 a day, which is 100% | U-E4, Supplied |
| Search Console impressions and clicks | Not available | Not available | Not available | None supplied |
| Sessions, checkout events | Not available | Not available | Not available | None supplied |
| Orders through other channels | Not available | Not available | Not available | None supplied |

Measurement notes:

- The comparison isn't of equal-length periods: three days against a four-week daily range. Launch day (24 Nov) may have been partly on the old site, and 26 Nov may be incomplete. Even so, a run of zeros against a baseline that never dropped below 9 a day is a large change and worth acting on.
- One check is still worth doing: confirm that web orders from the new site are recorded in the same system as before. The checkout recording supports the zero figure, so this doesn't change the urgent action, but it would rule out a recording gap hiding orders that did go through.
- With no search or analytics data, I can't say how much search traffic changed. The search findings below rest on the directives themselves, not on any traffic movement.

## 5. Urgent defects

### U1. Checkout sends customers to the staging server (main purchase path broken)

- **Evidence:** U-E3 (Supplied). The checkout button posts to `https://staging.fernhill-nursery.example/checkout/`, which returns 401. A customer following that path can't complete an order. Confidence in the defect: High for the recorded path. Whether every device and entry point is affected is `Not verified`.
- **Owner:** Brightline Dev, under its existing authority to fix launch defects (U-E5).
- **Containment and repair:** point the checkout action back to the production checkout. That means finding the producer of the staging URL first: an environment or base-URL setting, the e-commerce platform's store URL, a template form action or a script. Change that producer rather than patching one button. In the same pass, check production for any other staging references (payment callbacks or webhooks, order notification emails, asset and API URLs, canonicals, sitemap entries) and for test or sandbox payment keys. Until the fix is verified, Hana may choose to tell customers about another way to order if the business has one. That is her call.
- **What not to do:** don't remove the password protection from staging to make checkout "work". Orders would land on staging and staging would become public. Don't take the site offline with noindex or robots.txt rules while this is fixed (Google guidance [D30]: pausing a site with noindex or robots.txt rules removes URLs from Search; keep the site online with reduced functionality instead). Don't place a real paid order to test without Hana's authorisation.
- **Production acceptance check:** on the production host, logged out and with caches cleared, the checkout button on a product page, the cart and the mobile view all go to the production checkout and return 200. A test order that Hana authorises (test mode or a real low-value order she agrees to refund) appears in the production shop records, and the order confirmation reaches both the customer and the shop.
- **Must stay unaffected:** the staging host still returns 401 to the public; existing product, cart and account pages still work; payment security and consent features stay on.

### U2. Site-wide crawl block and noindex on public pages

- **Evidence:** U-E2 (Supplied): `User-agent: *` with `Disallow: /` blocks crawling of the whole host for any crawler that follows that group. U-E1 (Supplied): the home page and a product page return `x-robots-tag: noindex, nofollow`. Confidence in the defect: High for the robots.txt rule and for the two sampled URLs. Whether the header is site-wide is `Not verified`. Because the same header appears on two different templates, it was probably set at server, host or site level (Inference, Medium).
- **Why both need fixing together (Google guidance [D07, D08]):** robots.txt controls crawling, and noindex only works if Google can crawl the page to see it. If Brightline removed `Disallow: /` and left the header in place, Google could recrawl the pages, see noindex and drop them from Search. If it removed the header and left the block, Google couldn't recrawl to see the change. Ship both changes in one release, or remove the header first.
- **Owner:** Brightline Dev, under its existing authority to fix launch defects (U-E5). This looks like staging configuration that reached production (Inference, Medium). Section 5 of the inspection method treats that as a launch check.
- **Containment and repair:** find each producer before changing output. For the header: a server or CDN rule, a hosting "staging" or "discourage indexing" flag, or a CMS or SEO plugin setting. For robots.txt: a physical file, a CMS-generated file or a host rule. Restore the intended production robots.txt (any deliberate exclusions, such as cart or account pages, should stay) and remove the header from pages meant to be indexed.
- **What not to do:** don't remove noindex with JavaScript only (Google guidance [D11]: Google may skip rendering when noindex is in the original response). Don't request indexing while either control is still live. Don't toggle the settings back and forth. Don't install an "instant indexing" plugin or use the Indexing API ([D29]: only for JobPosting and BroadcastEvent pages).
- **Production acceptance check:** on the production host, robots.txt no longer contains a site-wide `Disallow: /` for `User-agent: *` or Googlebot. The home page, a category page, `/plants/monstera-deliciosa/` and at least one other product page return 200 with no `x-robots-tag` noindex or nofollow, and no meta robots noindex in source or rendered HTML. Once live, Hana or Brightline can run a Search Console URL Inspection live test on the home page and the Monstera page, and check the robots.txt report. A passing live test shows Google can fetch the page and indexing is allowed. It doesn't guarantee indexing (Google guidance [D04]).
- **Must stay unaffected:** the staging host stays behind authentication (robots.txt isn't privacy protection for staging, Google guidance [D07]); deliberate exclusions such as cart, checkout and account pages keep their intended state.

### On rolling back the whole site

A rollback isn't the smallest justified action on this evidence. Every defect found has a specific producer that can be fixed on its own, and the agreement covers those fixes without further approval. A full rollback appears to fall outside "fixing launch defects", so it would need Hana's approval. If the scoped fixes can't be delivered and verified promptly, Hana can reconsider a rollback, but only on these conditions:

- a verified backup or recovery point of the previous site exists;
- Brightline has checked compatibility with current hosting, plugins and payment setup;
- any orders, customer accounts, stock or content changes made since 24 Nov are protected before a database restore;
- the restored site is checked against the same acceptance checks as above, since a rollback isn't proof that the old state was clean.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Customer path | Checkout button (recorded session) | Posts to `staging.fernhill-nursery.example/checkout/`, which returns 401 | Posts to the production checkout and completes an order | Supplied (U-E3). High for the recorded path; other entry points and devices not verified | Producer not identified. Candidates: environment or base-URL setting, e-commerce store URL, template form action, script |
| F2 | Crawl control | `/robots.txt` (whole host) | `User-agent: *` / `Disallow: /` | Crawling allowed for public pages; only deliberate exclusions blocked | Supplied (U-E2). High | Producer not identified. Candidates: physical file, CMS-generated file, host rule |
| F3 | Indexing control | Home page and `/plants/monstera-deliciosa/` (sample of 2, chosen by Brightline) | `HTTP/2 200` with `x-robots-tag: noindex, nofollow` | 200 with no noindex or nofollow | Supplied (U-E1). High for the 2 URLs; site-wide scope is an inference (Medium) | Producer not identified. Candidates: server or CDN header rule, hosting staging flag, CMS or SEO plugin setting |
| F4 | Release configuration | Production configuration and output | F1 to F3 all match common staging settings | No staging settings or URLs in production | Inference from F1 to F3. Medium | Producer not identified |
| F5 | Data handling | Checkout POST to staging | Customer checkout submissions were sent to the staging host. What data they carried, and whether staging logged it, is unknown | Customer data goes only to production systems | Inference from U-E3. Low to Medium on whether any personal data was retained | Producer not identified |
| F6 | Staging access | `staging.fernhill-nursery.example` | Returns 401 | Private behind authentication | Supplied (U-E3). High | Expected behaviour. No action |

## 7. Explanations for the symptom

The symptom is zero web orders from 24 to 26 Nov 2026.

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Checkout posts to staging and fails (F1) | Recorded session shows the failure on the purchase path itself; the order drop is total, which fits a blocked path | Only one session recorded; other entry points and payment methods untested | High that it blocks orders on the recorded path | Not established; could be most or all of it if every checkout route is affected | Brightline reproduces checkout from product, cart and mobile on production, and checks gateway and server logs for failed checkout attempts since 24 Nov |
| Search controls cut organic traffic (F2, F3) | Both directives are live in the supplied evidence | They don't stop customers who are already on the site from buying, and they don't affect direct, email or paid visitors. Zero orders from every channel can't be explained by search visibility alone. | Low as a cause of the zero orders | Not established; likely small in this window (Inference), but the risk to search visibility remains while they stay live | Search Console Performance export for comparable periods; URL Inspection indexed result for key pages |
| Orders taken but not recorded (new site writes elsewhere or notifications broken) | Staging references may extend to order storage or emails (F4) | The recording shows the checkout failing before an order could be created | Low, untested | Not established | Compare the shop records with the payment gateway for 24 to 26 Nov |
| Payment configuration (sandbox or staging keys) | Possible part of the same staging leak (F4) | No direct evidence | Untested | Not established | Brightline checks the gateway mode and keys in production |
| Demand, seasonality or campaign change | None supplied | A fall from 9 to 17 a day to zero across three days doesn't fit ordinary demand change | Unsupported | Not established | Sessions and add-to-cart events, if analytics is available |

No Google update is named as a cause: there is no evidence pointing to one, and timing alone wouldn't support it.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | Urgent | Fix: point checkout to the production checkout at its producer | Producer not identified; Brightline Dev | Existing: Brightline agreement covers launch-defect fixes (U-E5). Test order needs Hana's authorisation | Confirm current state first; keep the previous config for recovery; run alongside A4 | As in U1: production checkout returns 200 from product, cart and mobile; authorised test order appears in shop records and the confirmation is received | Proposed | Web orders per day in shop records; review 48 hours after verification and again after 7 days against the 9 to 17 a day baseline |
| A2 | F3 | Urgent | Fix: remove the noindex, nofollow header from public pages at its producer | Producer not identified; Brightline Dev | Existing: Brightline agreement (U-E5) | Release with A3 or before it, never after; keep the previous config; confirm intended exclusions with Hana | As in U2: home, category and two product pages return 200 with no noindex in headers, source or rendered HTML | Proposed | URL Inspection indexed result for home and Monstera pages; Page indexing report; review after 2 weeks |
| A3 | F2 | Urgent | Fix: restore the production robots.txt | Producer not identified; Brightline Dev | Existing: Brightline agreement (U-E5) | Release with A2 or after it; keep a copy of the current file; keep deliberate exclusions | As in U2: no site-wide `Disallow: /` for `*` or Googlebot; intended exclusions unchanged; Search Console robots.txt report shows the new file | Proposed | Search Console Performance clicks and impressions for web search against the four weeks before 24 Nov; review after 2 weeks, earlier if pages show as excluded |
| A4 | F4 | Investigate | Investigate: search production configuration, database and output for the staging hostname and test keys | Producer not identified; Brightline Dev | Existing for fixing what it finds (U-E5) | Part of the A1 release check | No staging hostname in production HTML, headers, sitemap, emails, callbacks or settings; payment gateway in live mode | Proposed | None beyond A1 to A3 |
| A5 | F5 | Investigate | Investigate: what checkout data reached the staging host and whether it was stored or logged | Producer not identified; Brightline Dev with Hana | Hana decides on any customer follow-up or privacy steps | Keep the logs as evidence; keep any personal data out of reports | Written note from Brightline on what data was sent and retained, and how it was handled | Proposed | Not applicable |

No-action decisions:

- **F6 Staging returns 401.** This is expected and correct. Keep the authentication on staging; robots.txt is not a substitute for it.
- **Full-site rollback.** Not recommended now, for the reasons in section 5. Hana can reconsider if A1 to A3 can't be delivered and verified promptly.
- **Requesting indexing.** Not needed. If used at all, use it only on the home page and a few key pages after A2 and A3 are verified. It is optional, has a daily limit and doesn't guarantee indexing (Google guidance [D04]).

## 9. Developer handoffs

```text
Action ID and URL, template or pattern: A1. Checkout button on production (product page, cart, mobile)
Reproducible problem and current output: As of 26 Nov 2026 (U-E3), the checkout button posts to https://staging.fernhill-nursery.example/checkout/, which returns 401. No web orders recorded 24 to 26 Nov.
Intended output and affected scope: Every checkout entry point posts to the production checkout and creates an order in production records. Scope across devices and entry points to be confirmed.
Producer to change (or how to find it): Not identified. Check the environment or base-URL configuration, the e-commerce store URL setting, the checkout template form action and any checkout scripts. Search production config and database for "staging.fernhill-nursery.example" (A4).
Approved or authorised change, and restrictions: Covered by Brightline's launch-defect agreement (U-E5). Don't remove staging authentication. Real test orders only with Hana's authorisation.
Cases that must pass: Product page to checkout, cart to checkout, mobile checkout, logged-out and logged-in where accounts exist; authorised test order appears in shop records; confirmation email received by customer and shop.
Cases that must stay unaffected: Staging still returns 401 publicly; payment security and consent features; existing cart and account functions.
Recovery method: Keep the current configuration export before changing it; revert if any must-pass case fails.
Who verifies production, and how: Brightline tests on production with caches cleared and sends Hana a screen recording; Hana confirms the test order in shop records.
```

```text
Action ID and URL, template or pattern: A2. x-robots-tag header on public pages (seen on / and /plants/monstera-deliciosa/)
Reproducible problem and current output: As of 26 Nov 2026 (U-E1), HTTP/2 200 with x-robots-tag: noindex, nofollow.
Intended output and affected scope: Public pages return 200 with no noindex or nofollow in headers, meta robots or rendered output. Check how far the header reaches (all templates, assets, sitemap).
Producer to change (or how to find it): Not identified. Check server and CDN header rules, the hosting environment's staging or "discourage indexing" flag, and CMS or SEO plugin settings. The header appears on two templates, so a site-level setting is likely.
Approved or authorised change, and restrictions: Covered by Brightline's launch-defect agreement (U-E5). Release with A3 or before it. Don't use JavaScript to remove noindex.
Cases that must pass: Home, a category page, /plants/monstera-deliciosa/ and one other product page: 200, no noindex or nofollow in headers, source or rendered HTML.
Cases that must stay unaffected: Cart, checkout, account and other pages Hana confirms should stay excluded; staging host stays private.
Recovery method: Keep the previous header rule or setting on record; revert if intended exclusions change.
Who verifies production, and how: Brightline captures headers and source for the must-pass URLs after release; Hana or Brightline runs a URL Inspection live test on the home and Monstera pages.
```

```text
Action ID and URL, template or pattern: A3. https://fernhill-nursery.example/robots.txt
Reproducible problem and current output: As of 26 Nov 2026 (U-E2), User-agent: * with Disallow: /.
Intended output and affected scope: Crawling allowed for public pages, with only deliberate exclusions blocked. Whole host affected.
Producer to change (or how to find it): Not identified. Check for a physical file, a CMS-generated robots.txt and any host or CDN rule serving it.
Approved or authorised change, and restrictions: Covered by Brightline's launch-defect agreement (U-E5). Release with A2 or after it, never before. Don't return a 503 for robots.txt.
Cases that must pass: robots.txt returns 200; no site-wide Disallow for * or Googlebot; public pages are not matched by any Disallow rule.
Cases that must stay unaffected: Deliberate exclusions confirmed by Hana; any sitemap reference.
Recovery method: Keep a copy of the current file and of the pre-launch file if available.
Who verifies production, and how: Brightline fetches the live file after release; Search Console robots.txt report checked where access exists.
```

## 10. Open items and routes

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Current production state after 26 Nov | Fresh headers, robots.txt and a checkout recording | Brightline Dev |
| Intended index state of the public pages and any deliberate exclusions | Written confirmation | Hana |
| Whether all checkout routes fail | Tests from product, cart and mobile; gateway and server logs since 24 Nov | Brightline Dev |
| Producers of F1 to F3 | Configuration review on the hosting stack | Brightline Dev |
| Reach of the noindex header | Header capture across templates, or a crawl of production | Brightline Dev |
| What Google has recorded | URL Inspection indexed result for home and Monstera pages; Page indexing report | Hana or whoever holds Search Console access |
| Search traffic change | Performance export, web search, for the four weeks before 24 Nov and the period since | Search Console owner |
| Whether 24 and 26 Nov were complete days, and whether recording changed | Order records with timestamps; gateway comparison | Hana, Brightline |
| Customer data sent to staging | Staging request logs and a note on retention | Brightline Dev |

Handoffs:

- **Measurement:** confirm web orders from the new site are recorded in the same system, and that any analytics or conversion tracking survived the launch. Needs access to the shop and analytics configuration.
- **Privacy or data handling (A5):** Hana decides whether any customer follow-up or notification is needed once Brightline reports what reached staging.
- **Release process:** a pre-launch checklist that covers robots.txt, indexing headers, staging hostnames and a test order would catch this class of defect next time. Brightline and Hana to agree it.

Work state of every action: A1 to A5 are **Proposed**. Nothing in the evidence shows any action approved for a specific change (beyond the standing launch-defect agreement), implemented, technically verified, reprocessed by Google or outcome reviewed.
