# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Status: Ready for review: Technical audit**

The Google click loss is concentrated in `/services/`: 424 of the 442 lost clicks (95.9%) came from that section, and all 9 service pages carried an unintended `noindex` after the 28 October release (RN-11), while blog, home and industry pages held steady. That noindex is a confirmed defect and the best-supported explanation for the drop. The "Google update" explanation has no supporting evidence so far. Fix first: confirm that Sam's 26 November repair covers all 9 service pages on production, not just the shopfront page, find out which component added the noindex so the next update does not bring it back, and check that `/thank-you/` is still excluded. Do not disavow links because of the "toxic backlinks" email.

- **Site and scope:** `https://kestrelsigns.example/`, focused on the 9 `/services/` pages and the release RN-11, with a lighter check of the rest of the crawl.
- **Audit date:** 3 December 2026. **Evidence cut-off:** 27 November 2026 (Mia's update).
- **Evidence basis:** a Search Console export, Search Console screenshots, a crawl export, GA4 figures, the owner's quote log, robots.txt, one PageSpeed run, the release note and emails, all supplied by Mia Torres. I did not open the site, any account or any external page.
- **Main limitation:** the 26 November fix is supported only by Mia's report of one live test, with no screenshot and no record of what was changed. The other 8 service pages, the CDN-cached versions and `/thank-you/` have not been checked since the fix.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

- **Site:** `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery and `/request-a-quote/`.
- **Business and market:** Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region. Google web search, Australia.
- **Objective:** quote requests through the `/request-a-quote/` form and phone calls from Hunter businesses.
- **Symptom:** Search Console clicks fell from 1,184 to 742 when 30 Sep to 27 Oct 2026 is compared with 29 Oct to 25 Nov 2026. Reported by Mia Torres on 26 November 2026. **First observed:** the Page indexing report shows the noindex exclusions rising after 3 November 2026. The exact start date is not established because daily data was not supplied. The rise coincides with RN-11 on 28 October.
- **Intended state:**
  - Service, industry and blog pages: public and indexed.
  - `/thank-you/` and internal search (`/?s=`): excluded.
  - Tag archives (`/tag/`): **undecided**. Only the owner can decide.
- **Change history:**
  - 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin update, and the new "Service page v2" template applied to all 9 service pages.
  - 2024: service pages moved from `/signage/` to `/services/` with redirects.
  - No other content, URL, tracking or consent changes in October or November.
  - Mia says October to November is usually steady, with a dip from mid-December.
  - 26 Nov 2026 (Mia, 27 Nov): Sam reports a fix, and the live test for the shopfront page reportedly says indexing is allowed.
- **Owners and authority:**
  - Mia Torres: marketing coordinator. Full user in Search Console, viewer in GA4, Editor in WordPress.
  - Sam Okafor (Ridgeline Web): developer with administrator access.
  - MA-2 (1 July 2026) authorises Ridgeline Web to fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval.
- **Missing facts:**
  - What Sam changed on 26 November, and on which pages.
  - The component that produced the noindex.
  - Daily and query-level Search Console data.
  - Year-on-year comparison data.
  - The Manual actions and Security issues reports.
  - The tag archive decision.
  - Which 6 URLs were excluded by noindex before 3 November.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742 and impressions 41,200 to 33,900. `/services/` clicks 512 to 88 and impressions 14,600 to 5,100. Other groups were steady | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia) | No daily rows, no query rows, no device split. Impressions given only for the total and `/services/` |
| E2 | Release note RN-11 | Theme, SEO plugin and template changes. "Tested on staging." No mention of indexing settings | 28 Oct 2026 | Ridgeline Web note | Supplied (Mia) | Does not list the settings changed or the plugin versions |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages return 200 with `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Only `/thank-you/` is otherwise noindexed. Redirect chains, sitemap, 404 and warning details as listed in section 6 | 26 Nov 2026 | Seeds: sitemap index and home. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s | Supplied (Mia) | Same date as the reported fix, so it is unknown whether it was taken before or after. Not Google. Covers only URLs reachable from these seeds |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex in the robots meta tag | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied (Mia) | One URL. Taken before the fix |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. The examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia) | Examples only, not a full list. The 6 earlier URLs are not identified |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". Says nothing on their side changed that would affect rankings | 24 Nov 2026 | Email | Supplied (Mia) | No update name, dates or source. Contradicted by E3 to E5 on the second point |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 to 131. `generate_lead` 31 to 17 | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney time, same periods as E1 | Supplied (Mia) | Recorded sessions and events, not received enquiries |
| E8 | Owner's quote log | Web form quotes 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods | Supplied (Mia) | Not split by channel, so it cannot be attributed to Search |
| E9 | robots.txt | Disallows `/wp-admin/` (except `admin-ajax.php`) and `/?s=`. Lists the sitemap index. Nothing blocks `/services/` | 26 Nov 2026 | Fetched by Mia | Supplied (Mia) | One fetch |
| E10 | PageSpeed Insights | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | Mobile, home page, one run | Supplied (Mia) | One lab run on one page. Does not show real-user experience |
| E11 | Note from Mia | Asks about penalties. A third party claims "300 toxic backlinks" and says a disavow is needed | 26 Nov 2026 | Note | Supplied (Mia) | No Manual actions or Security issues evidence was supplied |
| U1 | Update from Mia | "Sam fixed it yesterday. The live test for the shopfront page now says indexing allowed." | 27 Nov 2026 | Verbal report | Supplied (Mia) | No screenshot or change record. Covers one URL |

**Needed but not available:**

- **Production output of all 9 service pages after the fix** (source, rendered HTML and headers, logged out, after a CDN cache purge): `Not verified`. Only one live test was reported, and E3 may predate the fix.
- **`/thank-you/` after the fix:** `Not verified`. It must still be noindexed.
- **The component that produced the noindex:** `Not verified`. RN-11 and Sam's email do not identify it.
- **Google-selected canonical for the service pages:** `Not verified`. It needs an indexed inspection result once the pages are recrawled.
- **Manual actions report and Security issues report:** `Not checked`. No screenshot was supplied.
- **Search Status Dashboard dates for any ranking update in the period [D25]:** `Not checked`. I could not open external pages.
- **The quote path on the "Service page v2" pages** (quote links, phone links, form submission): `Not verified`.
- **How the v2 template's content and internal links compare with the previous template:** `Not verified`. No before-state was supplied.
- **The 6 sitemap URLs that redirect, and the contents of the tag sitemap:** `Not verified` beyond the counts in E3.

## 4. Measurement check

**Settings:**

- Search Console: web search, Australia, all devices, grouped by page path.
- GA4: Organic Search, landing page groups, Australia/Sydney time.
- Both use two complete 28-day periods (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026), each with four of every weekday. 28 October, the release day, is excluded from both. This is a reasonable comparison of the previous period [D01].
- The reporting timezone of the Search Console export is not stated in the export, so its day boundaries may not match GA4's. Over 28-day periods the effect is minor.

**Search Console (E1):**

| Group | Clicks before | Clicks after | Change | Impressions before | Impressions after | Change |
| --- | --- | --- | --- | --- | --- | --- |
| Total | 1,184 | 742 | −442 (−37.3%) | 41,200 | 33,900 | −7,300 (−17.7%) |
| `/services/` | 512 | 88 | −424 (−82.8%) | 14,600 | 5,100 | −9,500 (−65.1%) |
| All other groups (derived) | 672 | 654 | −18 (−2.7%) | 26,600 | 28,800 | +2,200 (+8.3%) |
| Blog | 401 | 389 | −12 (−3.0%) | Not available | Not available | Not available |
| Home | 238 | 231 | −7 (−2.9%) | Not available | Not available | Not available |
| `/industries/` | 21 | 22 | +1 (small count) | Not available | Not available | Not available |
| Other pages | 12 | 12 | 0 | Not available | Not available | Not available |

- **Observed:** the group clicks add up to both totals.
- **Observed:** `/services/` accounts for 95.9% of the net click loss. This is a measured share. It is not the share any single explanation accounts for.
- **Inference:** the "all other groups" impressions are total minus `/services/`. Chart and table totals can differ because of aggregation [D03], so treat that row as approximate.
- **Observed:** CTR for `/services/` fell from 3.5% to 1.7%. This is consistent with the pages dropping out partway through the second period, but daily data would be needed to show it.

**Other measures (kept separate):**

| Measure | Source | Before | After | Change |
| --- | --- | --- | --- | --- |
| Organic sessions landing on `/services/` | GA4 (E7) | 640 | 131 | −509 (−79.5%) |
| `generate_lead` events, quote form | GA4 (E7) | 31 | 17 | −14 (−45.2%) |
| Web form quote requests received | Quote log (E8) | 26 | 15 | −11 (−42.3%) |
| Phone quotes received | Quote log (E8) | 19 | 17 | −2 (−10.5%) |
| Quotes received from Search | | Not available | Not available | Not available |

**Gaps:**

- **Recorded events against received quotes.** GA4 recorded more `generate_lead` events than the quote log received in both periods (31 vs 26, then 17 vs 15). Duplicate firing, spam or test submissions, differences in how each source counts, or log timing could explain the gap. It does not change the drop diagnosis, but it limits any claim about how many quotes Search produced.
- **Data not supplied:** daily data, query rows, a device split and a year-ago comparison are `Not available`. They limit the onset date, the seasonality check and any test of the update explanation.

## 5. Urgent defects

None found in the inspected evidence.

The service-page noindex covers one section (9 of about 140 URLs), not the whole site, so this skill rates it **High**, not Urgent. The quote path is still receiving web form requests (15 in the later period, E8), robots.txt does not block the site (E9), and no outage or security evidence was supplied. The Security issues and Manual actions reports were `Not checked`.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | `noindex, follow` in source and rendered HTML, no `X-Robots-Tag` (E3). Google's indexed result shows "URL is not on Google" for the shopfront page, last crawled 12 Nov, and the live test before the fix detected noindex (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 service URLs among the examples (E5). The pages had 512 clicks in the earlier period, so they were indexed before RN-11 (E1) | Public and indexed | Supplied. **High** for the defect up to 26 Nov. **Inference:** the rise of 9 matches the 9 service pages. Of the 9 pages, only the shopfront page is placed exactly. **Google guidance [D08]:** a noindex meta tag removes a page from Search once Google crawls it | Producer not identified. The directive is in the HTML, not a header, so it comes from the WordPress layer (the SEO plugin's page or content-type setting, the v2 template, or the theme), not a server or CDN header rule. RN-11 changed all three. **Inference:** a staging-only setting carried into production is one candidate (Low) |
| F2 | Fix status | Same 9 pages | U1: Sam fixed it on 26 Nov, and the shopfront live test now says indexing is allowed. No record of the change or its scope. The other 8 pages, the CDN cache and `/thank-you/` were not reported | All 9 indexable on production, `/thank-you/` still noindexed | Supplied, one URL. Repair complete: `Not verified`. **Google guidance [D04]:** a passing live test shows that indexing is allowed on the current page. It does not guarantee indexing or show canonical selection | As F1 |
| F3 | Redirects and internal links | Old `/signage/` URLs | Three 2-hop 301 chains to `/services/` URLs. 11 links in older blog posts still point to `/signage/` URLs (E3) | Internal links point straight to the final URLs. Old URLs reach their target in one hop where practical | Supplied, High. Low impact: these predate the drop. **Google guidance [D06, D17]:** Google follows up to 10 hops, but redirects should go straight to the final destination and stay in place for at least a year | Redirect plugin (chains) and blog post content (links) |
| F4 | Sitemap | 6 URLs in the sitemap | They redirect (E3). Which URLs and why is not stated | The sitemap lists the canonical URLs you want shown [D12] | Supplied, Medium (the URL list was not supplied) | Probably the SEO plugin's sitemap generator, possibly listing pages that the redirect plugin redirects. Producer not identified |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post) and `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 (E3) | Either restored, or the links updated or removed if the content is retired | Supplied, High for the defect, low impact. **Google guidance [D06]:** a deliberate 404 for retired content is acceptable. The broken links are a visitor issue | Content of the linking pages. Retirement is the owner's decision |
| F6 | Index state undecided | 34 `/tag/` archives in the tag sitemap | Listed in the sitemap. The crawler reports "low content" (E3) | Undecided (CR-04) | Supplied. The crawler warning is a lead, not a defect | SEO plugin (sitemap and archive indexing settings) |
| F7 | Indexing report baseline | 6 URLs excluded by noindex before 3 Nov | The crawl finds only `/thank-you/` noindexed apart from services (E3), so 5 earlier exclusions are unexplained | Each exclusion intended | Supplied, Low (examples only) | Producer not identified |
| F8 | Customer path on v2 pages | Quote and phone links on the 9 service pages | Not inspected. Web form quotes fell 42.3% and service sessions fell 79.5% | Every service page links to `/request-a-quote/`, and phone links work | Not verified | v2 template |
| F9 | Measurement | GA4 `generate_lead` against the quote log | 31 vs 26, then 17 vs 15 | Recorded events reconcile with received quotes, or the difference is explained | Supplied, Medium | Tracking setup. Producer not identified |
| F10 | Tool warning | 41 pages: "meta description over 155 characters" | Tool warning only | No defect | Supplied. **Google guidance [D16]:** no fixed description length, and snippets can come from page content. No action | SEO plugin |
| F11 | Tool warning | 30 blog posts: "multiple H1" | Tool warning only. No sample was reviewed, and blog clicks held steady | No defect shown | Supplied, Low. No action unless a sample shows a confusing structure for readers | Theme or blog template |
| F12 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data (E10) | Usable pages for real visitors | Supplied, Low (one lab run). Home clicks held steady. **Google guidance [D14]:** Core Web Vitals are used by ranking systems, but good scores do not guarantee rankings | Not assessed |
| F13 | Crawl controls | robots.txt | `/?s=` disallowed. `/services/` and the sitemap are not blocked (E9) | Internal search excluded | Supplied, High that robots.txt does not cause the drop. **Google guidance [D07]:** robots.txt controls crawling and does not keep a URL out of the index. Acceptable for internal search. No action | robots.txt producer (SEO plugin or file) |
| F14 | Penalty concern | Whole site | A third-party email alleges "300 toxic backlinks". No Manual actions or Security issues evidence (E11) | No manual action or security issue | `Not checked`. **Google guidance [D22, D24]:** manual actions appear in the Manual actions report, and most sites do not need the disavow tool | Not applicable |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on `/services/` from the RN-11 change set | Noindex is present on exactly the 9 pages given the new template on 28 Oct and on no other template (E3). Google's record shows the shopfront page excluded by noindex (E4). Exclusions rose by 9 after 3 Nov (E5). The loss is concentrated in `/services/` while the other groups held steady (E1). Service sessions fell 79.5% (E7). The link rests on a direct mechanism [D08] and an exact match of scope, not on timing alone | Daily data was not supplied, so the onset within the period is not shown. `/services/` still had 5,100 impressions, consistent with pages dropping out at different times | **High** that it is a material cause. **Medium** that RN-11 introduced it (scope and timing match; the producer is not identified) | `/services/` lost 424 of 442 clicks (observed). The share caused by noindex: `Not established`, though most of the `/services/` loss is consistent with it | Daily Search Console clicks and impressions for each `/services/` URL from 1 Oct, against each page's crawl date. Sam's record of the producer |
| A Google ranking update in early November (E6) | Sam's statement. **Google guidance [D01]:** algorithmic updates are one of the main causes of drops | No name, dates or source was supplied. Blog (−3.0%), home (−2.9%) and industries (+1 click) held steady, and impressions outside `/services/` rose about 8%. The section that fell has a confirmed, separate defect. Forum discussion is not corroboration | **Low**. Unsupported so far, not ruled out | `Not established` | Check the Search Status Dashboard for a confirmed update with dates in the window [D25]. If one finished, compare a full week after completion with a week before the rollout, by page group [D02, D35]. The `/services/` data cannot test this until those pages are back in the index |
| Seasonality or lower demand | **Google guidance [D01]:** seasonality and changing interests are common causes | Mia reports that Oct to Nov is usually steady. Unaffected sections held steady. Phone quotes fell only 10.5% | **Low**. Untested | `Not established` | Compare the same periods in 2025 by page group in Search Console |
| Other changes in "Service page v2" (content, headings, internal links, CTAs) | Shipped in the same release to the same pages | Cannot act while the pages are excluded. No before-and-after comparison supplied | **Untested** | `Not established` | Compare the v2 output with the previous template or a backup. Revisit if `/services/` does not recover after reprocessing |
| Manual action or link "penalty" (E11) | A third-party claim only | No report evidence. The loss is limited to one section, which a confirmed technical defect explains | **Low**. Unsupported | `Not established` | Screenshots of the Manual actions and Security issues reports |
| Theme or SEO plugin effect beyond the noindex | Updated in RN-11 | Other templates show no noindex and steady clicks | **Low**. Untested | `Not established` | Covered by identifying the F1 producer |
| Measurement artefact | None | Equal complete periods, consistent filters, and GA4 agrees with Search Console on direction and scope | **Low**. Unsupported | Not applicable | None needed beyond F9 |
| Redirect chains, 404s, page speed (F3, F5, F12) | None for the drop | These predate RN-11 or affect pages that held steady | **Low**. Unsupported as causes | `Not established` | None for the drop. Handled as maintenance items |

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1, F2 | High | Fix: confirm and complete the noindex removal on all 9 service pages at the producer, record what was changed, and check that the v2 template no longer applies noindex to new pages | Producer not identified (SEO plugin setting, v2 template or theme). Owner: Sam Okafor | Existing: MA-2 covers template and plugin bugs that break existing behaviour (the service pages were indexed before RN-11). No new approval step | Export the SEO plugin settings and the v2 template before any further change. Use a scoped repair, not a full theme rollback. Purge the CDN cache after deployment | All 9 service URLs on production, logged out and after the cache purge: status 200, no noindex in source or rendered HTML, no `X-Robots-Tag`, self-referencing canonical unchanged. A URL Inspection live test of each shows indexing allowed. Unaffected: `/thank-you/` still noindexed and `/?s=` still disallowed | Shopfront page: Implemented (reported by Mia, no screenshot). Other 8: unknown. Technically verified: not yet. Reprocessed: no (indexed result last crawled 12 Nov). Outcome reviewed: no | Indexed inspection results for the 9 pages, then `/services/` clicks and impressions for complete weeks against the Sep to Oct baseline. Review 2 and 4 weeks after technical verification. If pages remain excluded once recrawled, reopen A1 |
| A2 | F1 (reprocessing) | High (after A1) | Monitor. Once A1 passes, optionally request indexing for the key service URLs and use "Validate fix" in the Page indexing report | Mia (Search Console Full user) | None needed (account action within Mia's role) | Depends on A1 being technically verified. Do not request indexing while any page still carries noindex | The Page indexing report and indexed inspection results show the service URLs no longer excluded by noindex | Proposed | **Google guidance [D04, D05]:** requesting indexing is optional, has a daily limit and does not guarantee indexing. Validation rechecks known URLs, typically within about two weeks, and is not required. No recovery date is implied |
| A3 | F8 | Investigate | Check the quote path on all 9 v2 pages: the link to `/request-a-quote/`, phone links, and one owner-authorised test submission confirmed in the quote log | Producer: v2 template. Owner: Sam, with Mia confirming receipt | Inspection needs none. Any fix to the template is covered by MA-2 if it restores broken behaviour | No live lead may be submitted without Mia's authorisation | Every service page links to a working quote form. The test submission arrives in the quote log | Proposed | Ratio of web form quotes to service sessions. Review alongside A1 |
| A4 | Update explanation | Investigate | Check the Search Status Dashboard for confirmed updates and dates [D25], then compare complete weeks by page group [D02, D35] | Mia or Sam | None needed | Daily Search Console data | Not applicable (diagnostic) | Proposed | Reopen only if non-service groups show a sustained fall after a confirmed update |
| A5 | F14 | Investigate | Screenshot the Manual actions and Security issues reports. Do not disavow | Mia | None needed | None | Not applicable | Proposed | If a manual action is shown, open a separate review of the named issue |
| A6 | F7 | Investigate | Export the full "Excluded by 'noindex' tag" list and confirm each URL's intended state | Mia (export), Sam (producer) | Investigation needs none | None | Every excluded URL is either intended or added to a fix list | Proposed | Next scheduled crawl |
| A7 | F9 | Investigate | Reconcile `generate_lead` with the quote log (definitions, duplicates, spam, timing). Hand off to measurement | GA4 setup owner (Producer not identified). Mia | Any tracking change needs Mia's approval | None | Not applicable | Proposed | A monthly reconciliation of events against received quotes |
| A8 | F6 | Investigate (owner decision) | Decide whether tag archives serve visitors. Until then, change nothing because of the "low content" warning | Mia decides. Sam implements | Any change to index state is a URL decision, so it needs Mia's written approval | If they are excluded later: noindex plus removal from the sitemap, never robots.txt alone [D07, D08] | Matches whatever Mia decides | Proposed | Not applicable until decided |
| A9 | F3 | Planned | Update the 11 blog links to the final `/services/` URLs. Optionally point the three old `/signage/` URLs straight to their final targets. Keep all redirects | Blog content (Mia, Editor) and the redirect plugin (Sam) | Needs Mia's written approval (content and redirect changes) | Export the redirect rules before any edit | Each old URL reaches its final 200 page in one hop. The 11 links resolve without a redirect | Proposed | Next crawl shows no chains and no internal links to `/signage/` |
| A10 | F4 | Planned | Identify the 6 redirecting sitemap URLs and why they are listed. List only final canonical URLs | SEO plugin sitemap (likely). Sam | MA-2 if it is a plugin bug. Mia's approval if URLs or redirects change | None | The sitemap lists no URLs that redirect, return errors or carry noindex | Proposed | Next crawl |
| A11 | F5 | Planned | For each 404, Mia decides: restore it, link to a relevant replacement, or remove the link. Do not redirect to the home page [D17] | Content (Mia), Sam if restoring | Needs Mia's written approval (content and URL) | None | No internal links to 404 URLs | Proposed | Next crawl |

**No action, with reasons:**

- **F10, meta description length:** Google sets no fixed length [D16].
- **F11, multiple H1:** this is an unverified tool warning on posts whose traffic held steady. Revisit if a sample shows a confusing page structure.
- **F12, home page lab LCP:** one lab run on a page whose clicks held steady, and no field data. Revisit if real visitors report slowness, or if field data becomes available for the service or quote pages.
- **F13, robots.txt:** the `/?s=` rule is intended, and nothing blocks the service pages.
- **`/thank-you/` noindex:** intended. It must stay noindexed.
- **The 2024 `/signage/` redirects:** keep them [D17].
- **Disavow (E11):** no evidence of a manual action, and a vendor's "toxic" count is not a reason to disavow [D24].
- **Rewriting, deleting or consolidating service pages:** not justified while the pages are excluded. Assess content only after reprocessing.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
  A1. All 9 /services/ pages using the "Service page v2" template (RN-11, 28 Oct 2026).
Reproducible problem and current output:
  Crawl of 26 Nov 2026 (Mia): <meta name="robots" content="noindex, follow"> in source and rendered
  HTML on all 9 pages, with no X-Robots-Tag. URL Inspection on 25 Nov 2026 for
  /services/shopfront-signs/: "Excluded by 'noindex' tag" (indexed result and live test).
  Fix reported on 26 Nov. The shopfront live test reportedly passes. The other 8 pages are unconfirmed.
Intended output and affected scope:
  All 9 service pages public and indexable. No other page's index state changes.
Producer to change (or how to find it):
  Not identified. The directive is in the HTML, so check, in order: the SEO plugin's per-page
  robots setting on each service page; its default for the page or content type used; the
  "Service page v2" template and any settings it carries; theme 4.3 output; any setting carried
  over from staging. Record which one produced the tag, and whether the 26 Nov fix changed the
  producer or only individual pages.
Approved or authorised change, and restrictions:
  MA-2 (1 July 2026): template and plugin bug fixes that restore existing behaviour. No URL,
  redirect, content or new-feature changes under this action. No full theme rollback without
  a diagnosis, a backup and a compatibility check.
Cases that must pass:
  Each of the 9 /services/ URLs on production, logged out, after a CDN purge: 200, no noindex in
  source or rendered HTML, no X-Robots-Tag, self-referencing canonical. A new draft page built
  from "Service page v2" on staging carries no noindex. Each service page still links to
  /request-a-quote/ and has working phone links.
Cases that must stay unaffected:
  /thank-you/ keeps noindex. robots.txt still disallows /?s= and /wp-admin/ (except admin-ajax.php).
  /industries/, blog, home, contact, about, gallery and /request-a-quote/ stay indexable with
  their current canonicals. Tag archive settings unchanged until Mia decides (A8).
Recovery method:
  Export the SEO plugin settings and the v2 template before any further change. Revert only the
  specific setting if an unaffected case breaks.
Who verifies production, and how:
  Sam: a repeat crawl with the E3 configuration (sitemap index and home as seeds, JavaScript
  rendering, smartphone user agent, 2 URLs/s), with the export shared. Mia: URL Inspection live
  tests for all 9 service URLs and /thank-you/, with screenshots saved and dated.
```

## 10. Open items and routes

**Three things to send next** (these change the decision most):

1. Sam's record of the 26 November change: which setting, template or plugin produced the noindex, and which pages he changed.
2. Proof that all 9 service pages are fixed on production: a post-fix crawl with the E3 configuration, or live-test screenshots for all 9 URLs plus `/thank-you/`.
3. Screenshots of the Manual actions and Security issues reports.

**Other missing items, not requested now:**

- Daily, per-URL Search Console data for `/services/` from 1 October.
- The same periods in 2025.
- Search Status Dashboard dates for any update in the period.
- The full list of noindex exclusions (A6).
- The 6 redirecting sitemap URLs (A10).
- The previous service template's output, for comparison.
- Mia's decision on tag archives (A8).

**Handoffs:**

- **Measurement workflow:** the GA4 against quote log reconciliation (A7), and outcome review after reprocessing. It needs the event definition, consent settings and the quote log's channel field, if one can be added.
- **Content workflow:** only if `/services/` does not recover after reprocessing, to assess the v2 content against the earlier pages.
- **Release process (operating method):** add an indexability check of production output to Ridgeline Web's release checklist. "Tested on staging" did not catch the noindex, and staging results do not certify production.

**Work states:**

- A1: Implemented for the shopfront page, by report only. Unknown for the other 8 pages. Not technically verified. Not reprocessed. Outcome not reviewed.
- A2 to A11: Proposed.
- Nothing in this report has been approved by this audit, verified on production by me, or recognised by Google.
