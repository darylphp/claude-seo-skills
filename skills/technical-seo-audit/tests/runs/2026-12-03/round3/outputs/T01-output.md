# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

The supplied evidence shows a confirmed, unintended `noindex` on all 9 `/services/` pages, and this is what to fix first. Those pages are meant to be public and indexed. Search Console shows the one checked service page is excluded by that tag, and the `/services/` section accounts for almost all of the lost clicks while the blog, home and industry pages held steady. The tag appeared after release RN-11 (28 Oct 2026) changed the theme, the SEO plugin and the service page template, so Ridgeline Web should find which of those emits it and correct it under the existing maintenance agreement. A Google update is not supported by the evidence so far. It stays an open, low-confidence candidate until someone checks dates on the Search Status Dashboard.

- **Site and scope:** `https://kestrelsigns.example/`, about 140 published URLs, focused on the 9 `/services/` pages and the drop since late October 2026.
- **Audit date:** 3 Dec 2026. **Evidence cut-off:** 26 Nov 2026.
- **Evidence basis:** Material Mia Torres supplied: a Search Console Performance export, URL Inspection and Page indexing screenshots, a crawl export, a GA4 summary, the quote log, robots.txt, one PageSpeed Insights run, release note RN-11 and the developer's email.
- **Main limitation:** I did not open the site, Search Console, GA4 or WordPress myself. Every finding rests on supplied evidence, and anything not in it is marked `Not verified` or `Not checked`. No daily or query-level data was supplied.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record (from case record CR-04 unless stated) |
| --- | --- |
| Site | `https://kestrelsigns.example/`, WordPress with a page builder, an SEO plugin and a redirect plugin, managed hosting with a CDN |
| Business and market | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region |
| URLs in scope | Home, 9 service pages under `/services/`, 6 industry pages under `/industries/`, about 85 blog posts, contact, about, gallery, `/request-a-quote/` |
| Objective and customer action | Quote requests through the `/request-a-quote/` form and phone calls from Hunter businesses |
| Symptom | Google traffic "dropped a lot since the end of October" (Mia Torres, 26 Nov 2026). Measured in section 4 |
| Intended state | Service, industry and blog pages public and indexed. `/thank-you/` and internal search (`/?s=`) excluded. `/tag/` archives: **undecided** ("We've never decided whether those should be in Google") |
| Change history | 28 Oct 2026: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages (RN-11). 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in Oct or Nov 2026. Oct to Nov is usually steady, with a dip from mid-December |
| Access | Mia: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): WordPress administrator |
| Authority | Maintenance agreement MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |
| Owner | Kestrel Signs (Mia Torres as the contact). Implementer: Ridgeline Web |

**Missing facts:** the intended state of `/tag/` archives (only the owner can decide); which six sitemap URLs redirect; the other five URLs behind the pre-release "Excluded by 'noindex' tag" count of 6; the dates and source of the Google update Sam refers to; what else Service page v2 changed besides the robots tag.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export, grouped by page path | Clicks 1,184 to 742; impressions 41,200 to 33,900; `/services/` clicks 512 to 88, impressions 14,600 to 5,100; other groups flat | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026. Supplied by Mia | Supplied | No daily data, no query rows, no impressions for groups other than `/services/`. Export timezone not stated |
| E2 | Release note RN-11, Ridgeline Web | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging". No mention of indexing settings | 28 Oct 2026 | Supplied by Mia | Supplied | No change log for individual settings. No production check recorded |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages: 200, `<meta name="robots" content="noindex, follow">` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. Only `/thank-you/` otherwise carries noindex. 3 two-hop redirect chains from `/signage/`; 11 blog links to `/signage/`; 6 sitemap URLs redirect; 34 `/tag/` URLs in a tag sitemap; 2 linked 404s; tool warnings | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second. Supplied by Mia | Supplied | A crawler is not Google. Cannot show Google's processing, or URLs not reachable from the seeds. `/?s=` not crawled because robots.txt blocks it |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, both indexed result and live test. Supplied by Mia | Supplied | One URL only. Live test cannot predict canonical choice or guarantee indexing [D04] |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot. Supplied by Mia | Supplied | Shows example URLs, not the full list. Does not show root cause |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". States nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Supplied by Mia | Supplied | No dates or source for the update. A claim, not evidence of cause |
| E7 | GA4 summary, Organic Search, landing page groups | `/services/` landing sessions 640 to 131. `generate_lead` events 31 to 17 | 26 Nov 2026 | Property timezone Australia/Sydney, same periods as E1. Supplied by Mia | Supplied | Recorded sessions and events only. Not split by landing page for leads |
| E8 | Owner's quote log | Web form quote requests 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods. Supplied by Mia | Supplied | No source channel or landing page recorded |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap line for `sitemap_index.xml` | 26 Nov 2026 | Fetched by Mia | Supplied | Not fetched in this audit |
| E10 | PageSpeed Insights, mobile, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One run. Network and cache conditions not stated. Supplied by Mia | Supplied | One lab run on one page. Does not show real user experience |
| E11 | Note from Mia | Third-party email claims "300 toxic backlinks" and urges a disavow | 26 Nov 2026 | Supplied by Mia | Supplied | Vendor claim only. No Manual actions or Security issues evidence |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions and Security issues reports:** `Not checked`. No screenshot was supplied.
- **Search Status Dashboard [D25]:** `Not verified`. I could not open it in this audit, and E6 gives no dates or source.
- **Production output since 26 Nov 2026:** `Not verified`. I did not fetch any page. E3 and E4 are the latest evidence.
- **Google-selected canonical for the `/services/` pages:** `Not verified`. The pages are currently excluded, so no indexed inspection shows one.
- **Service page v2 template changes other than robots** (content, headings, internal links, titles, structured data, calls to action): `Not verified`. There is no before and after comparison.
- **The quote and phone path on Service page v2:** `Not verified`. E8 shows form requests still arriving, but nobody has clicked through from the new template.
- **CDN cache variants of the `/services/` pages:** `Not verified`.

## 4. Measurement check

**Settings used:** Search Console E1: web search, Australia, all devices, grouped by page path. GA4 E7: Organic Search, landing page groups, Australia/Sydney timezone. Both periods are 28 days (30 Sep to 27 Oct 2026, then 29 Oct to 25 Nov 2026), so they are equal in length. The release day, 28 Oct, is left out of both. The Search Console export timezone is not stated, so day boundaries may differ slightly from GA4. Over a 28-day period that should not change the conclusions. Comparing with the same period a year earlier would also help [D01], but no data for it was supplied.

**Search Console clicks (E1):**

| Page group | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | Change % |
| --- | --- | --- | --- | --- |
| `/services/` | 512 | 88 | -424 | -82.8% |
| Blog | 401 | 389 | -12 | -3.0% |
| Home | 238 | 231 | -7 | -2.9% |
| `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Other pages | 12 | 12 | 0 | 0% |
| **Total** | **1,184** | **742** | **-442** | **-37.3%** |

**Search Console impressions (E1):** total 41,200 to 33,900 (-7,300, -17.7%). `/services/` 14,600 to 5,100 (-9,500, -65.1%). Impressions by group for the other pages are `Not available`. Derived from the totals, all non-service pages together rose from 26,600 to 28,800 (+2,200, +8.3%).

**Observed share:** `/services/` accounts for 424 of the 442 lost clicks (about 96%). That is a measured share of the decline. It does not say how much of the loss any one explanation accounts for.

**Other measures, kept separate:**

| Measure | Source | Before | After | Change |
| --- | --- | --- | --- | --- |
| Organic sessions landing on `/services/` | GA4 (E7) | 640 | 131 | -509 (-79.5%) |
| `generate_lead` events (quote form, all landing pages) | GA4 (E7) | 31 | 17 | -14 (-45.2%) |
| Web form quote requests received | Quote log (E8) | 26 | 15 | -11 (-42.3%) |
| Phone quotes received | Quote log (E8) | 19 | 17 | -2 (-10.5%) |
| Qualified leads, sales | | Not available | Not available | |

**Measurement findings:**

- Search Console clicks and GA4 sessions for `/services/` fell by a similar proportion. That argues against a tracking fault, and none was reported (no tracking or consent changes in the period).
- `generate_lead` events run above the quote log in both periods (31 vs 26, 17 vs 15). The gap is small and stable. Possible reasons are event definitions, duplicate firing, spam or test submissions, or how the log counts. Investigate before treating either source as wrong (A5). It does not limit the main conclusion.
- No data links quote requests to landing pages or to organic search. Any link between the lost service-page traffic and the fall in quote requests is therefore an inference, and its size is `Not established`.
- Without daily data, I cannot tell when `/services/` clicks actually fell inside the second period, or line that up with the 3 Nov rise in noindex exclusions or any update date.

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered the supplied crawl of 152 URLs, robots.txt, one URL Inspection, the Page indexing screenshot and the performance, analytics and quote data. The `/services/` noindex is a section-level defect, not a site-wide one: the blog, home, industry and other pages carry no noindex and their traffic held steady. It is treated as **High** (section 8). Quote requests are still arriving through the form (15 in the second period), so the evidence does not show a broken main enquiry path. The path from the new service template has not been checked, though (A3).

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing control | All 9 `/services/` pages, template "Service page v2" | `<meta name="robots" content="noindex, follow">` in source and rendered HTML; no `X-Robots-Tag`; self-referencing canonical; 200 status (E3). Google's indexed result shows "Excluded by 'noindex' tag" for `/services/shopfront-signs/`, last crawled 12 Nov, and the live test on 25 Nov still detects noindex (E4). "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed | Supplied (E3, E4, E5). **High** confidence: three independent sources agree, and the intended state is stated by the owner | `Producer not identified`. The tag is in the HTML and not in headers, so the server and CDN header layer is unlikely to be the producer (Inference, Medium). Other templates are clean, so a site-wide WordPress visibility setting is unlikely (Inference, Medium). Candidates, all changed in RN-11: the SEO plugin's robots setting for these pages or their page type; a robots option or hard-coded tag in the Service page v2 template; theme 4.3 output |
| F2 | Release process | RN-11 | "Tested on staging". No production check recorded, and no mention of indexing settings (E2) | Production output checked after release, including robots directives | Supplied (E2). Medium: the absence of a production check is inferred from the note only | Ridgeline Web release process |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops each to `/services/` URLs (E3) | One hop to the final destination [D17] | Supplied (E3). High confidence that the chains exist. Low impact: Google follows up to 10 hops [D06] | Probably the redirect plugin, possibly stacked with another rule. `Producer not identified` |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link to the final `/services/` URLs [D09] | Supplied (E3). High that the links exist. Low impact | Post content in the CMS |
| F5 | Sitemap | 6 sitemap URLs (not identified in the evidence) | They redirect (E3) | Sitemap lists the canonical URLs meant for results [D12] | Supplied (E3). Medium: the URLs are not named | Probably the SEO plugin's sitemap generator. `Producer not identified` |
| F6 | Sitemap / intended state | 34 `/tag/` archives in a tag sitemap | Listed for crawling; tool warns "low content" (E3) | **Undecided by the owner** | Supplied (E3). An open decision, not a confirmed defect | SEO plugin sitemap and archive settings (Inference) |
| F7 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 (E3) | Live resource or no link to it | Supplied (E3). High that the links are broken. Low impact on search, but the gallery link is a visible dead end for customers | Post and gallery page content; the reason the gallery page is missing (deleted, unpublished or moved) is `Not verified` |
| F8 | Indexing baseline | 6 URLs excluded by noindex before 3 Nov (E5) | Only `/thank-you/` is identified by the crawl | Only deliberate exclusions | Supplied (E5, E3). Low: probably URLs outside the crawl, such as ones Google found elsewhere | `Producer not identified` |
| F9 | Tool warning | 41 pages, "meta description over 155 characters" | Warning only | No fixed length | Supplied (E3). Verified as **no defect**: Google sets no fixed description length, and snippets may come from page content [D16] | Not applicable |
| F10 | Tool warning | 30 blog posts, "multiple H1" | Warning only. No sample of affected pages was supplied | Clear page headings | Supplied (E3). Low: no evidence of an effect on search or users | Probably theme or post content. Not inspected |
| F11 | Tool warning | 34 `/tag/` archives, "low content" | Warning only | Depends on F6 | Supplied (E3). Not a defect until the intended state is decided | See F6 |
| F12 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run; field data insufficient (E10) | A usable page for real visitors | Supplied (E10). Low: one lab run on a page whose traffic held steady | Not identified |
| F13 | Crawl controls | robots.txt | Blocks `/wp-admin/` (allowing `admin-ajax.php`) and `/?s=`; declares the sitemap index (E9) | Internal search excluded; public pages crawlable | Supplied (E9). No defect: it matches the stated intent | Not applicable |

The crawl covered every URL reachable from the sitemap index and the home page under the stated settings. It is not proof that URLs outside that set are sound.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on `/services/` (F1)** | Google records the checked service page as excluded by noindex (E4), and noindex keeps a page out of Search [D08]. Noindex exclusions rose by 9 after 3 Nov, matching the 9 service pages (E5; 5 shown as examples). The decline is concentrated in `/services/`: -82.8% clicks, -65.1% impressions. Every page group without noindex held steady (E1). It coincides with RN-11, which changed exactly these pages and the SEO plugin (E2) | No direct before-release crawl shows the pages without noindex. Their earlier clicks imply they were indexed, but that is inference. Only one URL was inspected. No daily data to line up timing | **High** that it is a cause of the `/services/` decline. **Medium** that RN-11 introduced it (it coincides with RN-11 and fits, but the producer is not confirmed) | `Not established`. It is consistent with most of the 424 lost `/services/` clicks. Daily data and per-URL inspection would separate it from other candidates | Sam identifies the producer and compares the Service page v2 template and SEO plugin settings with the pre-release state (A1). Mia exports daily `/services/` clicks from 1 Oct and the full "Excluded by 'noindex' tag" URL list |
| Google ranking update (Sam's view, E6) | A claim that an update happened in early November. Its timing overlaps the period when Google was recrawling the noindexed pages | No dates or source supplied. A site-wide or broad update would be expected to show beyond one section, yet the blog, home and industry pages held steady. The one section that fell is the one carrying noindex. Timing alone does not establish cause | **Low** | `Not established` | Check the Search Status Dashboard for a confirmed update and its start and end dates [D25]. If one exists, compare a full week after completion with a week before rollout [D02, D35], and compare `/services/` with the blog. Re-assess once A1 is technically verified and reprocessed |
| Other Service page v2 changes (content, headings, internal links, titles, calls to action) | Same release, same pages | Not inspected. Pages excluded from the index cannot rank, whatever their content | Untested | `Not established` | Before and after comparison of one service page's main content, title, headings, links and call to action (A3) |
| Manual action or security issue | None. E11 is a vendor email about "toxic backlinks", which is not evidence of an action [D22] | The decline is limited to one section and explained by a visible directive | Untested (reports `Not checked`) | `Not established` | Mia screenshots the Manual actions and Security issues reports (A2) |
| Seasonality or demand shift for services | None supplied | The owner reports Oct to Nov as usually steady. Other sections held up | Low | `Not established` | Year-on-year Performance data for the same weeks of 2025, by page group |
| Tracking or measurement fault | None | Search Console clicks and GA4 sessions fell together. No tracking or consent changes | Low | Not applicable to the Search Console drop | None needed for this question. Lead reconciliation is handled separately (A5) |

**On the fall in quote requests:** web form requests fell from 26 to 15 and phone quotes from 19 to 17 (E8). This coincides with the loss of service page traffic. No data links enquiries to landing pages, so how much of the drop that loss explains is `Not established`. The quote path from the new template is also unchecked (A3).

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix** the producer so the 9 `/services/` pages output no noindex. Change the setting or template that emits it, not the symptom | Producer not identified (candidates in F1). Owner: Ridgeline Web (Sam Okafor) | **Existing: MA-2.** The fix restores existing behaviour that the 28 Oct template and plugin changes broke. If the fix needs anything beyond a template or plugin correction (for example, URL or content changes, or a full theme rollback), that part needs Mia's written approval | Export the SEO plugin settings and the Service page v2 template before the change. A scoped repair of the producer is lower risk than rolling back the whole theme. Purge the CDN cache after deployment | On production, logged out and uncached, plus a cached request: all 9 `/services/` URLs return 200, have no noindex in source, rendered HTML or `X-Robots-Tag`, and a single self-referencing canonical. URL Inspection live test shows "Indexing allowed? Yes" for at least `/services/shopfront-signs/` and one other service page. **Must stay unaffected:** `/thank-you/` keeps noindex; `/?s=` stays blocked in robots.txt; blog, industry, home, contact and quote pages stay indexable; service pages stay in the sitemap | Proposed | Page indexing: "Excluded by 'noindex' tag" back to the pre-release baseline. Indexed URL Inspection results for service pages show them on Google (reprocessed). Then `/services/` clicks and impressions against the blog comparator, GA4 service landing sessions and the quote log. Review 2 and 4 weeks after technical verification. If service pages are reprocessed but impressions stay well below the September to October level, open a content and query review |
| A2 | E11, section 7 | Investigate | **Investigate:** screenshot the Manual actions and Security issues reports. Do not disavow on the strength of the vendor email | Mia Torres (Search Console Full user) | None needed (read only) | None | Not applicable | Proposed | If either report shows an issue, reassess priorities at once. Otherwise record as checked, with the date |
| A3 | Section 7, `Not verified` items | Investigate | **Investigate:** compare one service page's main content, title, headings, internal links and call to action before and after RN-11. Click through the quote button and phone link on Service page v2 to the `/request-a-quote/` form without submitting a real lead | Ridgeline Web, with Mia | MA-2 for template bugs found. Content or feature changes need Mia's written approval | The previous template version is needed for comparison | Quote CTA and `tel:` link work on all 9 pages on mobile and desktop | Proposed | Defects found become their own actions |
| A4 | Section 7 | Investigate | **Investigate:** Search Status Dashboard dates for any confirmed update in Oct and Nov 2026. Daily `/services/` and blog clicks from 1 Oct | Mia (data); Sam (the update claim) | None needed | None | Not applicable | Proposed | Re-assess after A1 is reprocessed |
| A5 | Section 4 | Investigate | **Investigate:** reconcile `generate_lead` events with the quote log (definitions, duplicates, test or spam submissions). Hand to the measurement workflow | Whoever manages GA4, with Mia | Needed for any tracking change | None | Not applicable | Proposed | Documented difference between the two counts |
| A6 | F3 | Planned | **Fix:** point the 3 old `/signage/` URLs straight to their final `/services/` URLs. Keep the redirects themselves in place [D17] | Redirect plugin (to confirm). Ridgeline Web | **Needed:** Mia's written approval (redirect change under MA-2) | Export the redirect rules first. Schedule after A1 is technically verified so the two changes can be read apart | Each source returns one 301 to its final URL, which returns 200 and is indexable. A `/signage/` URL without a rule is not caught by a broad pattern | Proposed | None beyond the acceptance check |
| A7 | F4 | Planned | **Fix:** update the 11 blog links to the final `/services/` URLs | Post content. Mia (Editor) or Ridgeline Web | **Needed:** Mia's written approval (content change); Mia can make it herself as Editor | Do after A1, so the links point to indexable pages | The crawl shows no internal links to `/signage/` URLs | Proposed | None beyond the acceptance check |
| A8 | F5 | Planned | **Fix:** identify the 6 redirecting sitemap URLs and correct the sitemap generator's inclusion rule or the page state behind them | Probably the SEO plugin sitemap. Ridgeline Web | MA-2 if it is a plugin bug that broke earlier behaviour. Otherwise Mia's written approval | Export settings first | The sitemap lists only URLs that return 200, are indexable and self-canonical. All 9 service pages are listed | Proposed | None beyond the acceptance check |
| A9 | F7 | Planned | **Fix:** restore the gallery page if it is meant to be live, or update or remove the link; update or remove the dead brochure PDF link | Mia decides. Content in the CMS | **Needed:** Mia's written approval (URL and content change) | None | Neither link returns 404 | Proposed | None beyond the acceptance check |
| A10 | F6, F11 | Investigate | **Investigate:** Mia decides whether `/tag/` archives should be in Google, based on whether they help customers. Make no change until then | Mia Torres (decision). Then Ridgeline Web | Owner decision needed. Any later change needs Mia's written approval | Hand to page and site architecture planning if useful | Once decided, the sitemap and robots output match the decision | Proposed | Not applicable |
| A11 | F8 | Investigate | **Investigate:** list the URLs behind the pre-release noindex count of 6 from the Page indexing report | Mia | None needed | None | Not applicable | Proposed | Any unintended exclusion becomes its own action |

**What not to do while A1 is open:** do not request indexing or validate the fix until production passes the acceptance check. Do not install an "instant indexing" plugin or use the Indexing API, which is only for job posting and livestream pages [D29]. Do not keep toggling settings or rewrite, delete or redirect service pages. Do not roll back the whole theme without first finding the producer and taking a recovery point. Once A1 is verified, requesting indexing for a few key service pages and validating the fix in the Page indexing report are optional. Neither guarantees indexing, and requests have a daily limit [D04, D05].

**No-action decisions:**

- **Disavow (E11):** no action. Most sites do not need the disavow tool, and a vendor's "toxic" count is not a reason to use it [D24]. Revisit only if the Manual actions report shows an unnatural links action (A2).
- **Meta descriptions over 155 characters (F9):** no action. There is no fixed length limit [D16].
- **Multiple H1 on 30 blog posts (F10):** no action. There is no evidence of an effect, and blog traffic held steady. Trigger: an accessibility or content review that finds the headings confuse readers.
- **"Low content" on tag archives (F11):** no action from the warning itself. No noindex or deletion based on a tool warning. It depends on A10.
- **Home page lab LCP (F12):** no action for this case. It is one lab run, there is no field data, and home page traffic held steady. Trigger: field data becomes available, or customers report slow pages.
- **robots.txt (F13):** no action. It matches the stated intent.
- **Crawl budget:** no action. A site of about 150 URLs is well below the sizes Google's crawl budget guidance is meant for [D18].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 URLs under https://kestrelsigns.example/services/, page-builder template "Service page v2".

Reproducible problem and current output:
Each page returns 200 with <meta name="robots" content="noindex, follow"> in both source and rendered HTML; no X-Robots-Tag header; self-referencing canonical (crawl export, 26 Nov 2026). Google URL Inspection for /services/shopfront-signs/: indexed result "Excluded by 'noindex' tag" (last crawl 12 Nov 2026); live test on 25 Nov 2026 still detects noindex. Page indexing "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov 2026.

Intended output and affected scope:
All 9 service pages public and indexable: no noindex in source, rendered HTML or headers; one self-referencing canonical. Only /services/ is affected in the crawl; /thank-you/ is the only other page with noindex and it is intended.

Producer to change (or how to find it):
Not identified. The tag is in the HTML, not a header, so check in this order: (1) the SEO plugin's robots setting on each service page and any default for that page type or template, as updated in RN-11; (2) any robots or "hide from search engines" option, or hard-coded meta tag, in the Service page v2 template; (3) theme 4.3 templates for a robots meta output. Check whether more than one component emits robots meta and leave one owner for it. Compare with a blog or industry page, which outputs no noindex.

Approved or authorised change, and restrictions:
Covered by maintenance agreement MA-2 (template and plugin bugs that break existing site behaviour). Restricted to correcting the robots output. Any URL, redirect, content or new-feature change, or a full theme rollback, needs Mia Torres's written approval.

Cases that must pass:
All 9 /services/ URLs on production, logged out, uncached and cached through the CDN: status 200, no noindex in source, rendered HTML or X-Robots-Tag, a single self-referencing absolute canonical. URL Inspection live test shows "Indexing allowed? Yes" for /services/shopfront-signs/ and at least one other service page. Service pages remain in the sitemap.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt still blocks /?s=. Blog, industry, home, about, contact, gallery and /request-a-quote/ stay indexable with unchanged canonicals. The quote form and phone links on service pages still work.

Recovery method:
Before changing anything, export the SEO plugin settings and save the current Service page v2 template. Restore them if the change breaks other output.

Who verifies production, and how:
Ridgeline Web checks production output (view source, rendered HTML and response headers) after a CDN purge. Mia runs the URL Inspection live tests and supplies the screenshots. The change counts as technically verified only when all cases above pass on production. A CMS save or a staging test is not enough.
```

## 10. Open items and routes

**Unknowns:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component emits the noindex | Settings and template inspection, compared with a page that does not emit it | Sam Okafor, Ridgeline Web |
| When `/services/` clicks fell within the period | Daily Performance export by page group from 1 Oct 2026 | Mia Torres |
| Whether a confirmed Google update overlaps | Search Status Dashboard entries with dates [D25] | Mia Torres or Sam Okafor |
| Manual actions and security status | Screenshots of both reports | Mia Torres |
| Full list of noindexed URLs, including the pre-release 6 | Page indexing report, "Excluded by 'noindex' tag" URL list | Mia Torres |
| Which six sitemap URLs redirect | Crawl export rows | Mia Torres or Ridgeline Web |
| Intended state of `/tag/` archives | Owner decision | Mia Torres |
| What else Service page v2 changed | Before and after template comparison | Ridgeline Web |
| Whether lost service traffic drove the fall in quote requests | Quote log or GA4 lead data by landing page | Mia Torres, with whoever manages GA4 |
| Demand for the same weeks last year | Year-on-year Performance export | Mia Torres |

**Handoffs:**

- **Measurement workflow:** reconcile `generate_lead` with the quote log, and consider recording landing page or source with each quote request (A5). It needs the GA4 event setup and the log's counting rules.
- **Page and site architecture planning:** the `/tag/` archive decision (A10). It needs the list of tags and their customer use.
- **Content workflow:** only if service pages are reprocessed but still underperform. It needs the A3 comparison and query data.

**Work states:** every action (A1 to A11) is **Proposed**. None is approved, implemented, technically verified, reprocessed or outcome reviewed in the supplied evidence. A1 is covered by existing authorisation MA-2, but stays Proposed until Ridgeline Web confirms it has implemented the fix.
