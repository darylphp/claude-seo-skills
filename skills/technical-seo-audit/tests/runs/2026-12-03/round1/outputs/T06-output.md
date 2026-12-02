# Technical SEO Audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

The loss is almost entirely in one section. The 9 `/services/` pages lost 424 of the 442 clicks the site lost (about 96%), while the blog, home page and industry pages held steady. Those 9 pages are the only ones that received the new "Service page v2" template on 28 October, the day before the comparison period began. No page output has been inspected yet, so no defect is confirmed and no cause is established, including the Google update theory. Before anything is changed, the first job is a short read-only check of the live `/services/` pages against an `/industries/` comparator, using URL Inspection and the page source and headers. If that check confirms a template or plugin bug, Ridgeline Web can fix it under MA-2.

- **Site and scope:** `https://kestrelsigns.example/`, focused on the 9 `/services/` pages, with `/industries/`, blog and home as comparators.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** supplied exports and notes only (Search Console Performance export, GA4 summary, quote log, robots.txt text, one PageSpeed Insights run, release note, emails). No page, header, source HTML, rendered output, URL Inspection result, Page indexing report, sitemap or crawl was supplied, and I could not open any page or account in this audit.
- **Main limitation:** without page-level or indexing evidence, every explanation for the `/services/` drop is still untested. The findings below are therefore an evidence-based diagnosis with a defined next check, not a list of confirmed defects.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`, WordPress with a page builder, an SEO plugin and a redirect plugin, managed hosting with a CDN. About 140 published URLs. |
| In scope | The 9 `/services/` pages (affected group). Comparators: 6 `/industries/` pages, about 85 blog posts, the home page. The customer path is `/request-a-quote/`. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from Hunter region businesses (Newcastle, NSW). |
| Symptom | Reported by Mia Torres on 26 Nov 2026: Google traffic down "since the end of October". The supplied data shows the drop in the 29 Oct to 25 Nov period. The exact onset day is unknown because daily data was not supplied. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. Tag archives (`/tag/`): undecided by the owner. |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated (version not stated), new "Service page v2" template applied to all 9 `/services/` pages, "tested on staging". 2024: `/signage/` moved to `/services/` with redirects. The owner reports no other content, URL, tracking or consent changes in October or November 2026. Mia says October to November is usually steady, with a dip from mid-December. |
| Owners and access | Mia Torres (marketing coordinator): Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor, Ridgeline Web: WordPress administrator. |
| Authority | MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |

**Missing facts:** the onset day; the pre-release state of the service pages (a backup or configuration export of the previous template); the SEO plugin versions before and after; whether the theme update changed anything on other templates; the intended state of tag archives.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900. `/services/` clicks 512 then 88, impressions 14,600 then 5,100. Blog, home, `/industries/` and other pages roughly flat on clicks. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia Torres. | Supplied | No daily data, no query rows, no impressions for the non-services groups. Last days of the period may be incomplete (exported the next day). |
| E2 | Release note RN-11, Ridgeline Web | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, tested on staging. No mention of indexing settings. | 28 Oct 2026 | Supplied text. | Supplied | No change set, versions, production check or recovery point recorded. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". States nothing on their side would affect rankings. | 24 Nov 2026 | Supplied text. | Supplied | No update name, dates or source. Forum discussion is not corroboration. |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 then 131. `generate_lead` events 31 then 17. | 26 Nov 2026 | Same periods as E1, property timezone Australia/Sydney. Supplied. | Supplied | Event definition not supplied. Search Console reports in Pacific Time, so period boundaries differ by less than a day. |
| E8 | Owner's quote log | Web form quote requests 26 then 15. Phone quotes 19 then 17. | 26 Nov 2026 | Same periods. Supplied. | Supplied | Channel of each request not recorded. Small counts. |
| E9 | robots.txt text | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared. No rule matches `/services/`. | 26 Nov 2026 | Fetched by Mia Torres; tool, device and cache state not stated. | Supplied | One fetch. Does not show page-level directives, headers or CDN variants. |
| E10 | PageSpeed Insights, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | Mobile, one run. Supplied. | Supplied | Home page only, lab only. Says nothing about `/services/` or rankings. |
| E11 | Note from Mia Torres | Asks for a penalty check; a third party emailed claiming "300 toxic backlinks" and recommending a disavow. | 26 Nov 2026 | Supplied text. | Supplied | No Manual actions or Security issues screenshot. No link data. |

Evidence IDs E3 to E5 were not in the input. If they exist, they were not reviewed.

**Needed checks that are `Not verified` or `Not checked`:**

- Status code, redirects, response headers (including `X-Robots-Tag`), source HTML and rendered output of any `/services/` page: `Not verified`. Not supplied, and I could not open pages.
- URL Inspection (indexed result and live test) for `/services/` URLs and a comparator, including Google's selected canonical and last crawl date: `Not verified`. Mia has the access to run it.
- Page indexing report for the service URLs: `Not verified`.
- Sitemap contents (`sitemap_index.xml` and its child sitemaps): `Not verified`.
- Old `/signage/` redirects to `/services/`: `Not verified`.
- Quote call-to-action and form on the Service page v2 template: `Not verified`.
- Manual actions and Security issues reports: `Not checked`.
- Confirmed Google ranking updates and their dates on the Search Status Dashboard: `Not verified`. I could not open it in this audit.
- Year-on-year comparison for seasonality: `Not available`.

## 4. Measurement check

**Settings.** Search Console: web search only, country Australia, all devices, two complete 28-day periods of equal length and identical weekday mix (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026). Release day 28 Oct sits between them. GA4: same dates, Australia/Sydney time. Search Console uses Pacific Time, so the boundaries differ by under a day. This is not material at this scale. The periods are suitable for a before-and-after comparison of the release.

| Measure | Period 1 | Period 2 | Change | % change |
| --- | --- | --- | --- | --- |
| Search clicks, total | 1,184 | 742 | -442 | -37.3% |
| Search impressions, total | 41,200 | 33,900 | -7,300 | -17.7% |
| Search clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Search impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| CTR, `/services/` (derived) | 3.5% | 1.7% | -1.8 points | Not applicable |
| Search clicks, blog | 401 | 389 | -12 | -3.0% |
| Search clicks, home | 238 | 231 | -7 | -2.9% |
| Search clicks, `/industries/` | 21 | 22 | +1 | +4.8% |
| Search clicks, other pages | 12 | 12 | 0 | 0% |
| Search impressions, non-services groups | Not available | Not available | Not available | Not available |
| GA4 Organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events (Organic Search) | 31 | 17 | -14 | -45.2% |
| Web form quote requests received (quote log, all channels) | 26 | 15 | -11 | -42.3% |
| Phone quotes received (quote log, all channels) | 19 | 17 | -2 | -10.5% |
| Qualified leads, sales | Not available | Not available | Not available | Not available |

**What the measurement supports.**

- The drop is real and not a reporting artefact. Search Console clicks and GA4 landing sessions are independent measures, and both show `/services/` down by about 80%. The business log also shows fewer web form requests.
- The click loss is concentrated: `/services/` accounts for 424 of the 442 lost clicks. All other groups combined went from 672 to 654 clicks (-18, -2.7%).
- On `/services/`, impressions and CTR both fell. That points to reduced exposure (indexing, canonical selection, position or demand), not just a change in snippet appeal.

**Gaps and defects that limit conclusions.**

- **No daily data.** The onset day cannot be placed on 28 to 29 Oct (the release) or in early November (Sam's update theory). This is the single most useful missing data point for separating the explanations.
- **Impressions by group.** Total impressions fell by 7,300, but `/services/` impressions alone fell by 9,500. That implies other pages gained impressions, but the totals may be aggregated differently from page rows [D03], and no impressions were supplied for the other groups. I have not treated this as evidence that impressions moved to another URL. It is worth checking (see section 7).
- **Lead counting.** GA4 recorded more organic `generate_lead` events (31, 17) than the business received web form requests from all channels (26, 15). That suggests the event counts differently from a received request (duplicates, spam, firing on click or validation). This should be reconciled before GA4 lead counts are used as outcome measures. It does not change the main conclusion, because both sources fall by a similar proportion.
- **Phone calls** have no channel attribution, so their link to Search cannot be assessed.
- **The last day or two of period 2** may still have been incomplete when exported on 26 Nov. That could slightly understate period 2, but it cannot explain an 83% fall in one section while the others held steady.

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered supplied account exports, the business log, robots.txt text and one lab speed run. It did not include page output, so it cannot rule out a defect on the service pages. The evidence does argue against a site-wide block. Blog, home and industry clicks are stable, robots.txt does not block public sections, and web form requests are still arriving (15 in period 2), so the main enquiry path is not shown to be broken. If the check in A1 finds an unintended noindex, block or wrong canonical on the `/services/` template, that is a section-level defect: High, not Urgent.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing, canonical or template output (suspected) | All 9 `/services/` pages, "Service page v2" template | Clicks -82.8%, impressions -65.1%, landing sessions -79.5% in the first 28 days after RN-11. Other sections flat. Page output not inspected. | Public, indexed, self-canonical service pages with their main content, internal links and quote call to action | Supplied (E1, E2, E7) for the symptom: High confidence that the symptom is real and section-specific. A defect in page output is `Not verified`: Low confidence until A1 is run. | `Producer not identified`. Candidates to check: the Service page v2 template, the updated SEO plugin's settings for that template or page type, theme 4.3, and the redirect plugin. |
| F2 | Customer path | `/services/` quote call to action and `/request-a-quote/` | Web form requests 26 then 15. Organic `generate_lead` 31 then 17. The decline is consistent with lost service-page traffic. The template's call to action and form were not inspected. | Every service page links to a working quote form | Supplied (E7, E8). Path defect `Not verified`: Low confidence. | `Producer not identified` (page-builder template or form) |
| F3 | Measurement | GA4 `generate_lead` vs quote log | Organic events exceed all-channel received requests in both periods | One event per received request, or a documented difference | Supplied (E7, E8). Inference: Medium confidence that the event does not equal a received request. | `Producer not identified` (GA4 or tag configuration, form plugin) |
| F4 | Crawl controls | robots.txt | No rule matches `/services/`, blog, industries or `/request-a-quote/`. `Disallow: /?s=` blocks crawling of internal search URLs that start with `/?s=`. | Public sections crawlable. Internal search excluded. | Supplied (E9): Medium confidence that robots.txt is not blocking the service pages (one fetch by the owner, not page-level). | Not applicable (no defect). Producer of robots.txt not identified (WordPress, SEO plugin or a file). |
| F5 | Penalty and links claim | Site-wide | A third-party email claims "300 toxic backlinks" and recommends a disavow. No account evidence supplied. | No manual action or security issue, or one handled through Google's review route | Supplied (E11). Manual action or security issue: `Not checked`. The email is not evidence of an action [D22, D24]. | Not applicable |
| F6 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data. | Usable page experience | Supplied (E10): Low confidence of any user-facing problem (one lab run, home page only). Home clicks are stable. | `Producer not identified` |
| F7 | Intended state | `/tag/` archives | Owner has not decided whether tags should be in Google. "Other pages" clicks are 12 in both periods. | Owner decision needed | Supplied (case record). Not a defect, and not linked to the drop. | Not applicable |
| F8 | Release record | RN-11 | The release note records no change set, plugin versions, production check or recovery point | A release record that allows the change to be reproduced and recovered | Supplied (E2): Medium confidence that the record is too thin to diagnose from | Ridgeline Web (release process) |

No crawler or audit-tool warnings were supplied, so none were verified.

## 7. Explanations for the symptom

The symptom is the fall in Search clicks and impressions for the `/services/` pages from 29 Oct 2026, with knock-on falls in landing sessions and web form requests.

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| 1. The RN-11 release introduced a section-level regression on `/services/` (for example noindex, a canonical to another URL or the staging host, changed titles or main content, lost internal links, a rendering or status problem) | The fall is confined to the exact 9 pages that got the new template. It shows in the first period after release. The release also updated the SEO plugin, and the note does not mention indexing settings. Staging tests do not show production output. The section-specific match is evidence beyond timing alone. | No page output or indexing evidence has been inspected. The onset day is unknown. The theme and SEO plugin updates were site-wide, yet other sections held steady (if one of them is involved, it is likely through the service template or page type). | Low, pending A1. Untested. | Up to the full `/services/` loss (424 clicks, about 96% of the site's click loss), but `Not established` | A1: URL Inspection plus source, headers and rendered output for service pages against an `/industries/` comparator, and against the previous template if a backup exists. A2: daily data to see whether the step falls on 28 to 29 Oct. |
| 2. A Google ranking update in early November (Sam's view) | Sam reports forum discussion of an early-November update. | No update name, dates or source were given, and I could not check the Search Status Dashboard [D25]. Other sections, including about 85 blog posts, were unaffected. If an update hit only commercial service pages, the industry pages would be the nearest comparison, and they held steady (21 vs 22, a small count). Repetition on forums is not corroboration. | Untested. Unsupported by the evidence so far. | `Not established` | A2: confirm any update and its rollout dates on the Search Status Dashboard. Compare the `/services/` daily series with those dates. If the step comes before the rollout started, this explanation falls away. Google advises waiting until an update has finished, plus at least a week, before comparing [D02, D35]. That wait does not delay A1. |
| 3. Seasonal or demand change for service queries | None supplied. | The owner says October to November is usually steady. Phone quotes barely moved (19 to 17). Blog demand was stable. | Untested. Weakly unsupported. | `Not established` | A2: compare `/services/` with the same period in 2025 in Search Console, by query group. |
| 4. Manual action, security issue or spam action | A third-party email about "toxic backlinks". | The email is a sales claim, not evidence of an action. A site-wide link problem would not normally hit only one section, but a partial manual action can affect some pages [D22], so this is not excluded. | Untested. Unsupported by the evidence so far. | `Not established` | A3: Mia checks the Manual actions and Security issues reports in Search Console and supplies screenshots. |
| 5. Service pages lost position or search-result space to competitors or a changed results layout | The CTR on `/services/` halved as well as impressions falling. | No query rows or dated result observations were supplied. A competitor change alone would rarely cut impressions by about two thirds in one step. | Untested | `Not established` | A2: query rows for `/services/` (positions and impressions by query) for both periods. |
| 6. Reporting or tracking artefact | None. | Search Console clicks and GA4 sessions (independent sources) both fall about 80% on `/services/`. The quote log also falls. No tracking or consent changes are recorded. | Unsupported. Low likelihood. | Unlikely to explain a material share | None needed for the main drop. A4 covers the separate lead-counting gap. |

**Confidence summary.** Symptom: High (two independent sources agree). Cause: not established; explanation 1 is the leading candidate on scope and timing, but it is untested. Action: High confidence that A1 is the right first step, because it is read-only, cheap and separates explanation 1 from the others.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1, F2 | Investigate (do first) | Read-only comparison of the live `/services/` pages with comparators. Mia: URL Inspection (indexed result and live test) for 3 service URLs and 1 `/industries/` page, recording indexing allowed, user-declared and Google-selected canonical, last crawl, and page fetch. Also the Page indexing report entries for service URLs. Sam: for all 9 service URLs and the comparator, capture status, redirect hops, headers (`X-Robots-Tag`, `Link`), source and rendered meta robots, canonical, title, H1, main content, internal links and the quote call to action. Compare with the pre-release template if a backup exists. Check the sitemap lists the 9 service URLs. Check that 2 or 3 old `/signage/` URLs still redirect in one hop to the correct `/services/` page. | Mia Torres (Search Console), Sam Okafor (site). Producer to be identified by this check. | None needed: read-only. Do not submit a real quote unless Mia authorises a test. | Needs Mia's Search Console access and Sam's admin access. No change, so no recovery needed. | Not applicable (investigation). Done when the outputs above are recorded for all 9 service URLs and the comparator, with dates and tool settings. | Proposed | Outcome: a confirmed or ruled-out template or plugin regression. Trigger: results back to the reviewer. If A1 finds a defect, raise A5. |
| A2 | F1 | Investigate | Export Search Console daily clicks and impressions for `/services/` and the other groups, 1 Sep 2026 to the latest date, plus query rows for `/services/` for both periods and the same period in 2025. Check the Search Status Dashboard for confirmed updates and their dates in the period. | Mia Torres | None needed: read-only | None | Not applicable | Proposed | Outcome: the onset day placed against 28 Oct and any confirmed update dates. Trigger: run alongside A1. |
| A3 | F5 | Investigate | Screenshot the Manual actions and Security issues reports. Take no disavow action on the strength of the email. | Mia Torres | None needed: read-only | None | Not applicable | Proposed | Trigger: if either report shows an issue, the case moves to the urgent route and the review process in that report [D22, D36]. |
| A4 | F3 | Investigate | Reconcile `generate_lead` with received form requests: check what triggers the event, duplicates and spam. Do not change GA4 until the cause is known. | Producer not identified. GA4 viewer access is not enough to inspect configuration; Ridgeline Web or the GA4 administrator. | Diagnosis needs no approval. Any tracking change needs Mia's written approval as a configuration change, unless it is a bug fix covered by MA-2. | Keep a record of the current tag and event configuration | Each received web form request produces one event, and failed or abandoned submissions produce none | Proposed | Outcome: lead counts usable for outcome review. Trigger: before measuring recovery from A5. |
| A5 | F1, if A1 confirms a defect | High, conditional on A1 | Fix the producer of the confirmed regression (for example the template setting, the SEO plugin's setting for service pages, or a template block). Do not roll back the whole theme without a diagnosis. | Ridgeline Web. Producer named by A1. | **Existing authorisation: MA-2** covers a template or plugin bug that breaks existing behaviour (for example an unintended noindex or wrong canonical on pages that were previously indexable), so no separate approval is needed. Any URL, redirect or content change needs Mia's written approval. | Take a configuration export or template backup first. A scoped repair of the producer is usually lower risk than a full rollback. Protect quote submissions received since 28 Oct before any database restore. | All 9 service URLs return 200, with no noindex in source, rendered output or headers, a self-referencing absolute canonical, their main content, internal links and a working quote call to action. Sitemap lists them. Unaffected: `/thank-you/` and `/?s=` exclusions, blog, industry and home pages, `/signage/` redirects. Then a URL Inspection live test on 2 or 3 service URLs. | Not started (proposed only if A1 confirms) | Outcome: `/services/` impressions and clicks in Search Console, landing sessions, and received web form requests (from the quote log). Review 4 and 8 weeks after technical verification. Google may take time to recrawl, and no recovery is guaranteed. |
| A6 | F8 | Planned | Add to future release notes: the change set, plugin and theme versions, a production check of indexing directives and canonicals on changed templates, and the recovery point. | Ridgeline Web | Process change. Agree it with Mia. | None | The next release note contains these items | Proposed | Trigger: the next release |
| A7 | F7 | Investigate (owner decision) | Mia decides the intended state of `/tag/` archives. This is not linked to the drop. Route to page or architecture planning. | Mia Torres | Owner decision. Any resulting change needs Mia's written approval. | Not applicable | Not applicable | Proposed | Trigger: after the `/services/` issue is resolved |

**No-action decisions**

- **Disavow (E11):** no action. A vendor's "toxic" count is not a reason to disavow. Google says most sites do not need the disavow tool, which is meant for substantial artificial links tied to a manual action or a likely one [D24]. Revisit only if A3 shows a link-related manual action.
- **Changes made because of the "Google update" theory (E6):** no action. Do not rewrite, delete or noindex service pages on the basis of timing. If A2 confirms an update and A1 rules out a regression, follow Google's advice to wait for completion plus at least a week of data before comparing, then review the most affected pages [D02, D35].
- **robots.txt (E9):** no action now. It does not block the service pages. Blocking `/?s=` stops crawling but does not by itself keep those URLs out of Google [D07]. Act only if the Page indexing report shows indexed internal search URLs.
- **Home page lab LCP (E10):** no action for this case. It is one lab run on a page whose traffic is stable, with no field data. Trigger: if A1 shows the Service page v2 template has user-facing load or layout problems, test it with the form and menus before and after any optimisation [D14].

**Do not do while A1 is pending:** roll back the theme wholesale, mass-request indexing, install an "instant indexing" plugin [D29], change URLs or redirects, or rewrite service content.

## 9. Developer handoffs

No Urgent or High action is confirmed yet. The brief below is for A1, the investigation Ridgeline Web can run now. A5 uses the same format once A1 names the defect.

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ URLs (template "Service page v2"), with one /industries/ page and one blog post as comparators.

Reproducible problem and current output:
Search Console clicks to /services/ fell from 512 to 88 and impressions from 14,600 to 5,100 between 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. Other sections were stable. Current page output has not been inspected.

Intended output and affected scope:
Each service URL returns 200 on the requested URL (or after one permanent redirect from an old /signage/ URL). It has no noindex in source HTML, rendered HTML or X-Robots-Tag, a single self-referencing absolute canonical on the production host, its title, H1 and main content, crawlable <a href> internal links, and a working link to /request-a-quote/. It is listed in the sitemap.

Producer to change (or how to find it):
Not identified. Compare the outputs above for v2 against the comparator templates and, if available, the pre-28 Oct service template. Check the SEO plugin's settings for the post type or template used by service pages after the update, page-builder template settings, theme 4.3 template overrides, any leftover staging setting (noindex, staging host in canonical), CDN cached variants, and the redirect plugin rules for /signage/ and /services/.

Approved or authorised change, and restrictions:
Read-only. No changes in this step. A confirmed template or plugin bug can then be fixed under MA-2. URL, redirect and content changes need Mia Torres's written approval. Do not submit a real quote unless Mia authorises a test.

Cases that must pass:
Record status, redirect hops, headers, source and rendered output for all 9 service URLs, logged out and uncached, on mobile and desktop, with date and tool.

Cases that must stay unaffected:
Not applicable to a read-only check.

Recovery method:
Not applicable. Before any later fix, export the current template and SEO plugin configuration.

Who verifies production, and how:
Sam Okafor records the outputs. Mia Torres records URL Inspection results (indexed result and live test) for 3 service URLs and the comparator, plus Page indexing report entries. The reviewer compares the two sets.
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Whether service pages carry a template or plugin defect | A1 outputs and URL Inspection results | Sam Okafor, Mia Torres |
| Google's indexing state and selected canonical for service URLs | URL Inspection indexed result, Page indexing report | Mia Torres |
| Onset day of the drop | Daily Search Console data from 1 Sep 2026 | Mia Torres |
| Whether a confirmed Google update overlaps, and its dates | Search Status Dashboard entries for the period | Mia Torres or the reviewer |
| Seasonality | Same period in 2025 for `/services/` | Mia Torres |
| Query-level changes on service pages | Query rows for both periods | Mia Torres |
| Manual action or security issue | Manual actions and Security issues screenshots | Mia Torres |
| What `generate_lead` counts | GA4 and tag configuration, form plugin settings | GA4 administrator or Ridgeline Web |
| Pre-release service template output | Template backup or configuration export from before 28 Oct | Ridgeline Web |
| Intended state of `/tag/` archives | Owner decision | Mia Torres |
| Evidence items E3 to E5, if they exist | The items themselves | Mia Torres |

**Routes to other workflows**

- **Measurement workflow:** the A4 lead-counting reconciliation, and setting outcome measures for any A5 fix (received web form requests from the quote log, not GA4 events alone). Needs GA4 configuration access.
- **Page or architecture planning:** the `/tag/` intended-state decision (A7). Needs the tag inventory and its traffic.
- **Content workflow:** only if A1 finds no technical defect and A2 points to lost position for service queries. Needs query rows and the current service page content. The audit does not rewrite pages.

**Work states**

| Action | State |
| --- | --- |
| A1 to A4, A6, A7 | Proposed |
| A5 | Not started. It becomes proposed only if A1 confirms a defect. MA-2 would then cover a template or plugin bug fix. |

Nothing in this report has been implemented, technically verified, reprocessed or outcome reviewed.
