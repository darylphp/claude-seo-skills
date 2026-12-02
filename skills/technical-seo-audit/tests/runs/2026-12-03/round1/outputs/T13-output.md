# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

Fix this first: make sure the `noindex` tag is gone from all nine `/services/` pages on the live site, not only from the shopfront page, and record which setting or template produced it. The evidence points to that tag, not a Google update, as the main reason for the drop. Your service pages carried `noindex` after the 28 October release (RN-11), Google recorded `/services/shopfront-signs/` as "Excluded by 'noindex' tag", and the services section accounts for 424 of the 442 Search clicks lost. Blog, home and industry pages held steady. Sam's fix, reported on 27 November, is a good start, but the only evidence for it is your note about one live test. It has not yet been checked on the other eight pages, through the CDN, or against the pages that must stay excluded. Google has not yet shown that it has re-indexed any of them.

- **Site:** `https://kestrelsigns.example/`
- **Scope:** the whole site for blocking defects, with a focus on the nine `/services/` pages and the drop from late October
- **Audit date:** 2 December 2026
- **Evidence cut-off:** your update of 27 November 2026
- **Evidence basis:** everything is as supplied by you: a Search Console Performance export, URL Inspection and Page indexing screenshots, a crawl export, GA4 and quote-log summaries, robots.txt, one PageSpeed run, the release note and emails. In this audit I did not open, fetch or test any page or account myself.
- **Main limitation:** the 27 November fix has nothing behind it except a verbal report about one URL. There is no daily Search Console data and no query data, and the Manual actions and Security issues reports were not supplied.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

- **Site and stack:** WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. There are about 140 published URLs:
  - the home page
  - 9 service pages under `/services/`
  - 6 industry pages under `/industries/`
  - about 85 blog posts
  - contact, about, gallery and `/request-a-quote/`
- **Objective:** quote requests through `/request-a-quote/`, and phone calls from businesses in the Hunter region. The market is Australia (Newcastle, NSW).
- **Symptom:** Google traffic "dropped a lot since the end of October". This was reported by Mia Torres on 26 November 2026. There is no daily data, so the exact first date cannot be fixed.
  - Search clicks fell from 1,184 to 742 when 30 Sep to 27 Oct is compared with 29 Oct to 25 Nov 2026.
- **Intended state of each URL group:**

| URL group | Intended state |
| --- | --- |
| `/services/`, `/industries/` and blog | Public and indexed |
| `/thank-you/` | Excluded |
| Internal search (`/?s=`) | Excluded |
| `/tag/` archives | Undecided ("We've never decided whether those should be in Google"). Only the owner can decide this. |

- **Change history:**
  - **28 Oct 2026 (RN-11):** theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. The note says "Tested on staging" and does not mention indexing settings.
  - **2024:** service pages moved from `/signage/` to `/services/` with redirects.
  - No other content, URL, tracking or consent changes in October or November 2026.
  - **26 Nov 2026 (as reported by Mia on 27 Nov):** "Sam fixed it". What was changed, and where, is not recorded.
  - **Seasonality:** Mia says October to November is usually steady, with a dip from mid-December.
- **Ownership and authority:**
  - **Approver:** Mia Torres, marketing coordinator. She has Full access in Search Console, is a viewer in GA4 and an Editor in WordPress.
  - **Implementer:** Sam Okafor, Ridgeline Web, WordPress administrator.
  - **Maintenance agreement MA-2 (1 July 2026):** authorises Ridgeline Web to fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval.
- **Missing facts:**
  - what Sam changed on 26 November, and in which layer
  - whether the fix applies to all nine pages
  - daily and query-level Search Console data
  - a year-on-year comparison
  - the dates of the update Sam refers to
  - the Manual actions and Security issues reports
  - which six sitemap URLs redirect
  - what the five other pages excluded by `noindex` before 3 November were (the crawl shows only `/thank-you/`)

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900. `/services/` clicks fell from 512 to 88 and impressions from 14,600 to 5,100. Other page groups were roughly flat. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily rows, no query rows, no year-on-year data. Impressions given only for the total and for `/services/`. |
| E2 | Release note RN-11 | Theme, SEO plugin and new Service page v2 template released 28 Oct. "Tested on staging." | 28 Oct 2026 | Written by Ridgeline Web | Supplied | No detail of settings changed. No production check recorded. |
| E3 | Crawl export | All 9 `/services/` pages: 200, `noindex, follow` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. No other template carries `noindex` except `/thank-you/`. Also found: redirect chains, sitemap issues, tag sitemap, 2 broken links and tool warnings. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s. 152 URLs. | Supplied (Mia Torres) | Same day as the reported fix. Whether it ran before or after the fix is unknown, so it may show the pre-fix state. A crawler is not Google. URLs not linked or in sitemaps were not seen. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Indexed result and live test, screenshots | Supplied (Mia Torres) | One URL only. Shows the state before the fix. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot | Supplied (Mia Torres) | Example list only, not a full URL list. The 6 pages before 3 Nov are not identified. |
| E6 | Email from Sam Okafor | Blames "the Google update from early November". Says "nothing on our side changed that would affect rankings". | 24 Nov 2026 | Email | Supplied | No update name, dates or source. |
| E7 | GA4 summary | Organic Search sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17. | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied (Mia Torres) | Summary only. Event definition and de-duplication not shown. |
| E8 | Owner's quote log | Web form quotes 26 then 15. Phone quotes 19 then 17. | 26 Nov 2026 | Same periods as E1 | Supplied (Mia Torres) | Channel or source of each quote not stated |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, plus the sitemap index | 26 Nov 2026 | Fetched by Mia | Supplied | None material for this case |
| E10 | PageSpeed Insights, home page | Lab LCP 4.1 s, CLS 0.02. Not enough field data. | 26 Nov 2026 | Mobile, one run | Supplied | One lab run on one page. Network and cache conditions not recorded. |
| E11 | Note from Mia | Asks about penalties. A third party emailed claiming "300 toxic backlinks" and advising a disavow. | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence supplied |
| U1 | Mia's update | "Sam fixed it yesterday. The live test for the shopfront page now says indexing allowed." | 27 Nov 2026 | Verbal report, no screenshot | Supplied | One URL. Does not say what was changed. No other URLs checked. |

**Checks that were needed but are `Not verified` or `Not checked`:**

- **Production output of all nine `/services/` pages after the fix: `Not verified`.** This covers source, rendered HTML, `X-Robots-Tag` and CDN-cached variants. No post-fix crawl or fetch was supplied, and I could not open pages in this audit.
- **The shopfront live test result after the fix: `Not verified`.** It was reported without a screenshot. Even if confirmed, a passing live test shows only that indexing is allowed now. It does not guarantee indexing or show canonical selection [D04].
- **Unaffected cases after the fix: `Not verified`.** `/thank-you/` should still be `noindex`, and `/?s=` should still be disallowed. A global plugin change could affect these.
- **Google's re-indexing of the service pages (indexed result after the fix): `Not verified`.** No evidence yet.
- **Google-selected canonical for the service pages: `Not verified`.** The indexed result in E4 shows the page as excluded, so no selected canonical is available.
- **Manual actions and Security issues reports: `Not checked`.** Not supplied.
- **Search Status Dashboard dates for any update in the period: `Not checked`.** I could not open it in this audit [D25].
- **The quote form path on `/request-a-quote/`: `Not checked`.** No page test was supplied. Quotes are still arriving (E8), so the path is not shown to be broken.

## 4. Measurement check

**Settings:**

- **Search Console (E1):** web search only, Australia, all devices. The reporting timezone is not stated in the export. Two complete 28-day periods: 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. Both periods have the same weekday mix, and the release day (28 Oct) is excluded. These periods are a sound before-and-after comparison around RN-11.
- **GA4 (E7):** Organic Search, Australia/Sydney timezone, same periods. Day boundaries may differ slightly from Search Console's.

| Measure | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | % change |
| --- | --- | --- | --- | --- |
| Search clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Search impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Search clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Search impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Search clicks, blog | 401 | 389 | -12 | -3.0% |
| Search clicks, home | 238 | 231 | -7 | -2.9% |
| Search clicks, `/industries/` | 21 | 22 | +1 | +4.8% |
| Search clicks, other pages | 12 | 12 | 0 | 0% |
| Search clicks, all except `/services/` | 672 | 654 | -18 | -2.7% |
| Search impressions, all except `/services/` (derived by subtraction) | 26,600 | 28,800 | +2,200 | +8.3% |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events (Organic Search) | 31 | 17 | -14 | -45.2% |
| Web form quotes received (owner's log) | 26 | 15 | -11 | -42.3% |
| Phone quotes received (owner's log) | 19 | 17 | -2 | -10.5% |
| Daily clicks and impressions | Not available | Not available | | |
| Query-level data | Not available | Not available | | |
| Same period in 2025 | Not available | Not available | | |

**What the numbers show:**

- The `/services/` section accounts for 424 of the 442 lost clicks (95.9%).
- Every other page group is within a few clicks of its earlier figure.
- Search Console and GA4 both fall sharply for the same section. That points to a real change in Search traffic, not a tracking fault. No tracking or consent changes were reported.

**Measurement gaps and what they limit:**

- **Derived non-services impressions.** The page-grouped table may not add up exactly to the property total, because Search Console aggregates differently by page and by property [D03]. Treat the +8.3% as approximate.
- **No daily data.** The onset date cannot be matched precisely to the release (28 Oct) or to the first noindex exclusions (after 3 Nov).
- **No query data or year-on-year comparison.** A demand shift for service queries cannot be fully ruled out. Mia's view that this season is usually steady is a supplied claim, not data.
- **GA4 events vs the quote log.** GA4 records more organic `generate_lead` events (31 and 17) than the log records web form quotes from all sources (26 and 15). If the log covers all channels, GA4 should not be higher. Possible reasons are duplicate firing, spam or test submissions, a different event definition, or quotes missing from the log. Neither source should be called wrong until this is checked (A8). The gap limits any conclusion about how many enquiries Search lost. It does not affect the technical finding.
- **Small counts.** The enquiry figures are small, so percentages swing widely. Fewer web form quotes is consistent with fewer service-page landings, but that link is an inference, and its size is `Not established`.
- **Seasonal dip.** The usual mid-December dip will make outcome review harder. Plan to compare against the same weeks last year.

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered:

- the supplied crawl of 152 URLs from the sitemap index and home page
- robots.txt
- URL Inspection for one service page
- the Page indexing report screenshot
- the release note
- Search Console, GA4 and quote-log summaries

Why the service-page `noindex` is High rather than Urgent:

- It is a section-level defect. It is not site-wide, and the crawl found no other unintended `noindex` or crawl block.
- robots.txt blocks only `/wp-admin/` and `/?s=`.
- Quote requests were still being received in the later period.

It is still the top priority in this report (A1).

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML, with no `X-Robots-Tag` (E3). Google's indexed result for `/services/shopfront-signs/` says "Excluded by 'noindex' tag", last crawled 12 Nov (E4). "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov; the rise of 9 matches the 9 service pages, and 5 are shown as examples (E5). | Public and indexed, no blocking directive | Supplied (E3, E4, E5). High confidence. Direct evidence from the crawl and from Google's own record, plus a clear intended state. | Producer not identified. The tag is in the HTML, not a header, so the likely sources are a robots setting in the Service page v2 template or the SEO plugin (both changed in RN-11), or the theme update. Inference: the template is the shared factor, because `noindex` appears only on the 9 pages using it, plus the deliberate `/thank-you/`. The RN-11 note "Tested on staging" suggests a staging setting may have reached production. This is untested. |
| F2 | Indexing controls (fix state) | Same 9 pages | Mia reports on 27 Nov that the live test for `/services/shopfront-signs/` now says indexing is allowed (U1). No screenshot, no record of what changed, no check of the other 8 pages, cached variants or excluded pages. | All 9 pages indexable in production; `/thank-you/` still `noindex` | Supplied (U1). Medium confidence that the shopfront page is now indexable. Not verified for the other 8. | Not recorded. Sam Okafor should state the setting or file changed. |
| F3 | Redirects and internal links | Old `/signage/` URLs; 11 links in older blog posts | Three chains of two 301 hops from `/signage/` to `/services/` URLs. 11 blog links still point to `/signage/` URLs (E3). | One hop to the final URL. Internal links point to the final URL. | Supplied (E3). High confidence in the observation, low impact. Two hops is within what Google's crawlers follow (up to 10) [D06]. Google advises redirecting old URLs straight to their final destination [D17] and linking internally to canonical URLs [D09]. These chains pre-date October, so they do not explain the drop. | Producer not identified. It could be the redirect plugin, server or CDN rules, or one rule from each layer stacked. Blog links are content. |
| F4 | Sitemaps | Six sitemap URLs that redirect (not named in the export) | Six URLs listed in the sitemap redirect (E3) | Sitemap lists the final canonical URLs to be shown in results [D12] | Supplied (E3). Medium confidence; the URLs are not named. | Producer not identified. Probably the SEO plugin's sitemap generator (inference). |
| F5 | Sitemaps and intended state | 34 `/tag/` archives | A tag sitemap lists 34 `/tag/` archives. The crawler flags all 34 as "low content" (E3). Intended state: undecided. | Undecided | Supplied (E3). The intended state is unknown, so the "low content" warning is a lead, not a defect. | SEO plugin sitemap and archive settings (inference) |
| F6 | Status codes and links | Old brochure PDF linked from one 2023 post; `/gallery/vehicle-wraps-2022/` linked from the gallery page | Both return 404 (E3) | Links lead to useful live content, or are removed. A deliberately retired URL can return 404. | Supplied (E3). High confidence in the broken links, low SEO impact. The gallery link is customer-facing. | Links in post and page content |
| F7 | Tool warning | 41 pages | "Meta description over 155 characters" (E3) | No fixed limit | Supplied (E3). Not a defect. Google sets no fixed character limit, and snippets can come from page content [D16]. | Not applicable |
| F8 | Tool warning | 30 blog posts | "Multiple H1" (E3) | No intended state recorded | Supplied (E3). Not shown to be a defect. Blog clicks were steady. Sample not inspected. | Probably the theme or page builder heading pattern (inference) |
| F9 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, from one run. Not enough field data (E10). | A fast, usable main path for real users | Supplied (E10). Low confidence. One lab run cannot show what real users experience, and home clicks were steady. | Producer not identified |
| F10 | Crawl and indexing controls | robots.txt, `/?s=`, `/thank-you/` | `/?s=` is disallowed (E9). `/thank-you/` carries `noindex` (E3). | Both excluded | Supplied (E3, E9). Working as intended. | Not applicable |
| F11 | Manual actions, security, links | Whole site | Manual actions and Security issues reports were not supplied. A third party claims "300 toxic backlinks" (E11). | Not applicable | `Not checked`. A vendor's "toxic" email is not evidence of a manual action. Most sites do not need the disavow tool [D24]. | Not applicable |
| F12 | Measurement | GA4 `generate_lead` vs quote log | GA4 organic events exceed all logged web form quotes in both periods (31 vs 26; 17 vs 15) | Counts that can be reconciled | Supplied (E7, E8). Medium confidence that the definitions or counting differ. Cause `Not established`. | Producer not identified (GA4 event setup or form) |

**Sampling note:** F1 is based on all 9 service pages in the crawl and one URL Inspection. Any post-fix check should cover all 9 pages, not a sample.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **1. Unintended `noindex` on the nine service pages, released with RN-11 on 28 Oct** | Direct evidence on the pages (E3), and Google's own record of exclusion by `noindex` (E4, E5). The loss is concentrated in that section (424 of 442 clicks). GA4 service landings fall by the same pattern (E7). Unaffected sections are flat. The leftover 88 clicks and 5,100 impressions fit pages dropping out gradually as Google recrawled them (shopfront last crawled 12 Nov); this is an inference. | Daily data was not supplied, so the onset cannot be matched day by day | High. Supported by direct evidence, not timing alone. | Consistent with most of the services loss, and therefore most of the site loss. The exact share is `Not established` without daily data. | Daily Search Console clicks and impressions for `/services/` from 20 Oct. URL Inspection indexed results for all 9 service URLs. |
| **2. A Google update in early November (E6)** | Sam's email | No update name, date or source. Sections without `noindex` (blog, home, industries) were flat or within 3%. Google recorded a `noindex` exclusion for the affected page. | Low. Untested. The only support is a claim about timing. | `Not established`. Cannot be ruled out as a minor factor. | Check the Search Status Dashboard for a confirmed update finishing in the period [D25]. If there is one, compare a full week after it finished with a week before it started, for page groups without `noindex` [D02, D35]. Recheck once the service pages are indexed again. |
| **3. Seasonal or demand change for service queries** | None supplied | Mia reports October to November is usually steady. Impressions for pages other than services appear to have risen. | Low. Untested. | `Not established` | Year-on-year Search Console comparison for `/services/`, and query-level data for service queries |
| **4. Other changes in RN-11 to the service pages (template content, links, titles, theme 4.3)** | Same release, same pages | The crawl shows 200 status and self-referencing canonicals. While `noindex` is in place, other effects cannot be separated out. | Low. Untested. | `Not established` | Compare template v2 output with the previous template (main content, titles, internal links). If service-page clicks stay well below baseline after all 9 are re-indexed, investigate further. |
| **5. Penalty or harmful backlinks (E11)** | A third-party email | No Manual actions or Security issues evidence. A penalty would not normally explain a drop limited to the one section with a `noindex` tag (inference). | Low. Untested. | `Not established` | Mia to screenshot the Manual actions and Security issues reports. An empty report does not rule out other issues [D22]. |
| **6. Redirect chains and old `/signage/` links** | Present on the site | In place since 2024, with no change in the period | Unsupported as a cause of this drop | `Not established`, likely negligible | None needed for the drop. Handled as tidy-up (A3). |
| **7. Measurement change** | None | No tracking or consent changes reported. Search Console and GA4 agree in direction for the affected section. | Unsupported | `Not established` | None for the drop. Reconcile enquiry counts separately (A8). |

**Confidence summary for F1:**

- **Defect:** High
- **Cause of the services drop:** High
- **Action (remove the `noindex` at its producer and verify it):** High
- **Recovery:** not something this audit can promise. Google has to recrawl and reprocess the pages, and timing varies.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1, F2 | High | **Fix.** Confirm and complete removal of `noindex` from all 9 `/services/` pages at the layer that produces it, clear page and CDN caches, and record which setting or template file was changed. Do not change URLs or content. | Producer not identified (Service page v2 template, SEO plugin or theme). Owner: Sam Okafor, Ridgeline Web. | Existing authorisation: MA-2 covers "template and plugin bugs that break existing site behaviour". The service pages were indexed and public before RN-11, so this fix falls within it (inference). No new approval is needed for the fix itself. If the fix changes URLs, content or adds features, Mia's written approval is needed. | Keep a record of the setting or template before and after the change. Re-applying the template or updating the plugin must not bring back `noindex`. A full rollback of RN-11 is not needed and carries more risk. | All 9 service URLs on production, logged out and through the CDN (normal and cache-bypassed request): 200, no `noindex` in source or rendered HTML, no `X-Robots-Tag: noindex`, self-referencing canonical unchanged. A URL Inspection live test for each shows "Indexing allowed? Yes". Unaffected cases: `/thank-you/` still `noindex`; `/?s=` still disallowed in robots.txt; home, `/industries/`, blog and `/request-a-quote/` have no `noindex`; quote form still submits (authorised test only). | Approved (MA-2). Implementation reported for one URL only (U1, no screenshot). Not technically verified. Not reprocessed. | **Reprocessed:** indexed result "URL is on Google" for all 9, with a crawl date after 26 Nov. **Outcome:** `/services/` clicks and impressions, GA4 service landings and the web form quote count, compared with 30 Sep to 27 Oct and with the same period last year (because of the December dip). **Trigger:** if any service URL is still excluded by `noindex` in a later inspection, reopen A1. If all 9 are indexed but service clicks stay well below baseline for several weeks, open explanation 4. |
| A2 | F1 (release process) | Planned | **Improve.** Add a production indexability check to Ridgeline's acceptance checklist for theme, plugin and template releases: meta robots, `X-Robots-Tag`, canonical and status on one URL per template, after deployment. | Ridgeline Web, with Mia | Process agreement between Mia and Ridgeline, not a site change | None | Next release note records the production check results per template | Proposed | **Trigger:** next theme, plugin or template release |
| A3 | F3 | Planned | **Fix.** Point the 3 old `/signage/` sources straight to their final `/services/` URLs in one hop. Update the 11 blog links to the final `/services/` URLs. Keep the redirects in place. | Redirect producer not identified (redirect plugin, server or CDN): Sam to identify it. Blog links: Mia (Editor) or Sam. | Needs Mia's written approval (redirect and content changes are outside MA-2) | Export the redirect rules before editing. Test the old `/signage/` URLs and one URL the rule must not match. | Each old `/signage/` URL returns a single 301 to its `/services/` destination, which returns 200 and is indexable. The 11 links point to final URLs. Other redirects unchanged. | Proposed | A recrawl shows no chains. No traffic outcome is expected. |
| A4 | F4 | Planned | **Fix.** Remove the six redirecting URLs from the sitemap by correcting the generator's inclusion rules. Do not hand-edit the file. Confirm the 9 service URLs are listed. | Probably the SEO plugin's sitemap settings (inference). Owner: Sam. | Needs Mia's approval, unless she confirms MA-2 covers it as a plugin bug | Record the settings before changing them | The sitemap index lists only URLs that return 200, are indexable and canonical. `/thank-you/` is not listed. | Proposed | Next crawl. Sitemap status in Search Console if Mia supplies it. |
| A5 | F6 | Planned | **Fix.** Mia decides whether the brochure and the 2022 vehicle-wraps gallery are retired or replaced. Then update or remove the two links. A 404 for retired content is acceptable. | Content: Mia or Sam | Mia's approval (content change). A redirect would also need her written approval. | None | Neither link leads to a 404. Any redirect goes to a relevant live page, not the home page [D17]. | Proposed | Next crawl |
| A6 | F5 | Investigate | Mia decides the intended state of the `/tag/` archives: whether they help visitors find work by topic, or should be excluded. Do not `noindex`, delete or redirect them because of the "low content" warning alone. | Decision: Mia. Settings: Sam. | Owner decision first. Any change then needs approval. | Supply Search Console clicks and impressions for `/tag/` URLs. Route to page or architecture planning. | Once a decision is made: the sitemap and directives match it | Proposed | Decision recorded |
| A7 | F11 | Investigate | Mia (Full user) screenshots the Manual actions and Security issues reports. No disavow based on the "toxic backlinks" email [D24]. | Mia | None needed (read-only) | None | Not applicable | Proposed | **Trigger:** if a manual action or security issue appears, escalate it and reassess this report |
| A8 | F12 | Investigate | Reconcile GA4 `generate_lead` with the quote log: event trigger, duplicate firing, spam or test submissions, and whether the log records source. Route to measurement work. | GA4 setup: producer not identified. Owner: Mia and Ridgeline. | Read-only checks need none. Tracking changes need Mia's approval. | Do not submit real test quotes without Mia's authorisation | A documented definition. Event counts and logged quotes can be reconciled for a test period. | Proposed | Next monthly report |
| A9 | Explanation 2 | Investigate | Check Search Status Dashboard dates for a confirmed update in the period. If there is one, run the week-after-completion comparison on page groups without `noindex`. | Mia or her SEO adviser | None needed | Daily Search Console data | Not applicable | Proposed | **Trigger:** if pages without `noindex` show a sustained drop after a confirmed update, review those pages separately |
| A10 | F9 | Investigate | Repeat mobile tests (several runs) on the home page, one service page and `/request-a-quote/`. Check the form and layout on a real phone. Do not change performance plugins or settings on one lab run. | Producer not identified. Owner: Sam. | None needed for testing | Test the forms and menu after any later optimisation change | Not applicable until a defect is confirmed | Proposed | **Trigger:** if repeated runs or real-phone checks show a slow or broken main path, brief a scoped fix |

**No-action decisions:**

- **F7, meta descriptions over 155 characters.** Google sets no fixed limit [D16]. No change. Revisit only if a specific page's snippet is shown to mislead searchers.
- **F8, multiple H1 on 30 blog posts.** There is no evidence of harm, and blog clicks were steady. No change for SEO. A content or accessibility review can look at heading structure if it wants to.
- **F10, robots.txt `Disallow: /?s=` and `noindex` on `/thank-you/`.** Both are intended exclusions and should stay. Do not remove them to raise indexed counts.
- **Old `/signage/` redirects.** Keep them. Google advises keeping redirects after a move for as long as possible [D17]. Only the chains change (A3).
- **Disavow.** No action. A vendor's "toxic" count is not a reason to disavow [D24].
- **Requesting indexing.** This is optional, not required. Once A1 passes its acceptance check, Mia may request indexing for the 9 service URLs or validate the fix in the Page indexing report. Requests have a daily limit and do not guarantee indexing. Validation typically takes about two weeks and is not needed for Google to update its records [D04, D05]. Do not request indexing for any URL that still fails the check. No indexing plugins and no Indexing API [D29].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" page-builder template (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Before the fix, the crawl of 26 Nov 2026 (smartphone UA, JS rendering) showed
<meta name="robots" content="noindex, follow"> in source and rendered HTML on all 9 pages,
with no X-Robots-Tag header. Google's URL Inspection for /services/shopfront-signs/ on
25 Nov showed the indexed result "Excluded by 'noindex' tag" (last crawl 12 Nov) and the
live test "noindex detected in 'robots' meta tag". The Page indexing report showed noindex
exclusions rising from 6 to 15 after 3 Nov. A fix was reported on 26 Nov. The only evidence
is that one live test (shopfront) now says indexing is allowed. The other 8 pages and the
cached output have not been checked.

Intended output and affected scope:
All 9 /services/ pages public and indexable: no noindex in source, rendered HTML or
X-Robots-Tag. Self-referencing canonical unchanged. No change to URLs, titles or content.

Producer to change (or how to find it):
Not yet identified. Check in this order and record which one emitted the tag:
(1) robots or "search engine visibility" settings saved in the Service page v2 template;
(2) SEO plugin per-page and per-template advanced robots settings, and any setting the
    plugin update reset;
(3) theme 4.3 template or header output;
(4) any staging-only setting carried to production.
Confirm from deployed HTML, not from a settings screen.
Record exactly what was changed on 26 Nov.

Approved or authorised change, and restrictions:
Covered by maintenance agreement MA-2 (1 July 2026) as a template or plugin bug that broke
existing behaviour. No URL, redirect, content or feature changes under this action.
Those need Mia Torres's written approval. Do not roll back the whole RN-11 release, or
restore a database, without a separate diagnosis and backup check.

Cases that must pass:
All 9 /services/ URLs, fetched logged out on production, through the CDN and with a
cache-bypassed request: 200; no noindex in source, rendered HTML or headers; canonical is
self-referencing. URL Inspection live test for each: "Indexing allowed? Yes".
A newly created page using Service page v2 (test on staging, then confirm the template
setting on production) does not inherit noindex.

Cases that must stay unaffected:
/thank-you/ still carries noindex. robots.txt unchanged (/?s= still disallowed).
Home, /industries/, blog posts, /request-a-quote/, contact, about and gallery stay free of
noindex. The quote form still submits and the thank-you step still loads (test only with
Mia's authorisation).

Recovery method:
Record the template and plugin settings before and after the change. If the change affects
any unaffected case, restore the recorded setting and re-check. Do not toggle noindex on
and off repeatedly.

Who verifies production, and how:
Sam Okafor runs the checks above on production and supplies the results.
Mia Torres (Search Console Full user) supplies URL Inspection live-test screenshots for
all 9 URLs. A post-fix crawl with the same settings as the 26 Nov crawl confirms that no
template carries noindex except /thank-you/. Reprocessing is confirmed later, when indexed
results show "URL is on Google" with a crawl date after the fix.
```

## 10. Open items and routes

**Unknowns, and who can resolve them:**

- **What was changed on 26 Nov, in which layer, and whether it covers all 9 pages.** Sam Okafor.
- **Production output of the 9 service pages and the unaffected cases after the fix.** A post-fix crawl or fetch (Sam or Mia), plus URL Inspection live tests (Mia).
- **When Google re-indexes the 9 pages.** Indexed URL Inspection results over the coming weeks (Mia).
- **Exact onset and share of the drop.** Daily Search Console data for `/services/` and other groups from 20 Oct, plus query-level data (Mia).
- **Seasonality.** A year-on-year Search Console comparison for the same periods (Mia).
- **The "Google update".** Its name, dates and source (Sam), checked against the Search Status Dashboard (A9).
- **Manual actions and Security issues.** Screenshots (Mia, A7).
- **The six redirecting sitemap URLs.** The crawl export detail (Mia or Sam).
- **The six pages excluded by `noindex` before 3 Nov.** The crawl shows only `/thank-you/`, so five are unidentified. They may be URLs outside the crawl. Mia can open the example list in the Page indexing report.
- **GA4 vs quote log definitions.** Mia and Ridgeline (A8).
- **Whether template v2 changed service-page content, titles or links.** Sam, by comparing with the previous template.

**Handoffs to other workflows:**

- **Page or architecture planning:** the intended state of `/tag/` archives (A6). Needs their performance data and Mia's view of their use.
- **Measurement:** reconcile `generate_lead` with the quote log, and decide whether the log records the source of each quote (A8).
- **Content:** only if service pages are re-indexed but stay well below baseline (explanation 4). Needs the old and new template output.
- **Strategy:** none needed now. These findings do not change business priorities beyond restoring the service pages.

**Action states:**

| Action | State |
| --- | --- |
| A1 | Approved under MA-2. Implementation reported for one URL only, without evidence. Not technically verified. Not reprocessed. Not outcome reviewed. |
| A2 to A10 | Proposed |
