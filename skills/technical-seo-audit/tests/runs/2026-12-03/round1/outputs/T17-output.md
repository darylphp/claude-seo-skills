Hi Mia,

Here is the audit. In short: the evidence you supplied points to one fix that should come first, and it is on Ridgeline Web's side, not Google's. All 9 service pages have carried a `noindex` tag since the 28 October release, and that is where almost all of the lost traffic sits. On the domain move: I've set out what the move plan needs and when to start it (section 10), but I haven't written the URL mapping. That belongs in a separate migration plan.

# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages on `https://kestrelsigns.example/` output `<meta name="robots" content="noindex, follow">`. That contradicts your stated intended state (public and indexed). Search Console shows at least one of them excluded for that reason, and the noindex group grew from 6 to 15 pages after 3 November. `/services/` lost 424 of the 442 Google clicks the site lost between the two periods (96%). The blog, home page and industry pages were roughly flat. So the first action is for Ridgeline Web to find which part of the 28 October release (RN-11) produces the tag and remove it from those 9 pages only. Maintenance agreement MA-2 appears to cover that repair already. The "Google update" explanation has no dated source and does not fit the pattern in the data. Nothing supplied shows a penalty, and nothing supports a disavow.

- **Site and scope:** `https://kestrelsigns.example/`, about 140 published URLs. The focus is the `/services/` section and the quote path, with a sitewide crawl review of the supplied export.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** a Search Console export and screenshots, a GA4 summary, the owner's quote log, a crawl export, robots.txt text, one PageSpeed run, the release note and emails. You supplied all of it (E1 to E11). I did not open the site, any account or any Google page during this audit.
- **Main limitation:** no daily Search Console data, no query rows, and no Manual actions or Security issues screenshots. I could not check the Search Status Dashboard, and I did not test the quote form.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record |
| --- | --- |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. The specific plugin and theme products were not named. |
| Scope | The `/services/` section (9 pages) and the `/request-a-quote/` path. Supporting checks on redirects, the sitemap, 404s and tag archives from the crawl export. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from businesses in the Hunter region. Market: Australia (Newcastle, NSW). |
| Symptom | Google traffic down "a lot since the end of October" (reported by Mia Torres, 26 Nov 2026). Search Console clicks fell from 1,184 to 742 between 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. The exact onset date is `Not established` because daily data was not supplied. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. Tag archives (`/tag/`): **undecided** ("We've never decided whether those should be in Google"). |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new template "Service page v2" applied to all 9 `/services/` pages, "Tested on staging". 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in Oct or Nov 2026. Seasonality per Mia: Oct to Nov usually steady, with a dip from mid-December. |
| Ownership and authority | Mia Torres (marketing coordinator): Search Console Full user, GA4 viewer, WordPress Editor. Sam Okafor, Ridgeline Web: WordPress administrator and implementer. MA-2 (1 Jul 2026) lets Ridgeline fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |
| Missing facts | Daily Search Console data and query rows. Index status of the 4 service URLs not shown in E5. The 6 URLs that were in the noindex group before 3 November. Which 6 sitemap URLs redirect. Which exact component emits the noindex. Manual actions and Security issues report state. Channel source in the quote log. The tag archive decision. |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks and impressions by page group for two 28-day periods (figures in section 4) | 26 Nov 2026 | Web search, Australia, all devices, grouped by page path. 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026 | Supplied (Mia Torres) | No daily data, no query rows. Impressions by group given only for `/services/` and the total. Reporting timezone not stated. |
| E2 | Release note RN-11 | Theme, SEO plugin and template changes on 28 Oct. "Tested on staging". No mention of indexing settings | 28 Oct 2026 | Ridgeline Web's note | Supplied | Does not list plugin versions or settings changed |
| E3 | Crawl export | 152 URLs: 142 returning 200, 8 redirects, 2 returning 404. All 9 `/services/` pages have meta robots `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Only `/thank-you/` also carries noindex. Redirect, sitemap, 404 and warning details in section 6 | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second | Supplied (Mia Torres) | A crawler is not Google. It covers only URLs reachable from these seeds. Crawler tool and logged-in state not stated. The cache or CDN variant served was not recorded. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex detected in robots meta tag | 25 Nov 2026 | Indexed result and live test screenshots | Supplied (Mia Torres) | One URL only. The live test does not predict canonical choice or guarantee indexing [D04] |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia Torres) | Examples are not a complete list [D05]. The 6 earlier pages are not identified. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". Says nothing on Ridgeline's side changed that would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, dates or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17 | 26 Nov 2026 | Organic Search, landing page groups, property timezone Australia/Sydney, same periods as E1 | Supplied (Mia Torres) | Event definition and deduplication not supplied. Whether the event count is Organic only is not stated explicitly. |
| E8 | Owner's quote log | Web form quote requests: 26 then 15. Phone quotes: 19 then 17 | 26 Nov 2026 | Same periods | Supplied | Channel or source of each request not recorded |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, `Sitemap: https://kestrelsigns.example/sitemap_index.xml` | 26 Nov 2026 | Fetched by Mia | Supplied | Fetch tool and response status not recorded |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One run, mobile | Supplied | A single lab run on one page. Not a service page. No field data. |
| E11 | Note from Mia | Asks to confirm there is no penalty. Reports an unsolicited email claiming 300 "toxic backlinks" and recommending a disavow | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues screenshot supplied |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions and Security issues reports:** `Not checked`. No screenshot was supplied.
- **Search Status Dashboard dates for any confirmed update in the period [D25]:** `Not checked`. I could not open it in this audit.
- **Which component emits the noindex:** `Not verified`. The crawl shows the output but not the producer.
- **Index status of the 4 service URLs not shown in E5, and Google-selected canonicals:** `Not verified`.
- **Quote path on "Service page v2"** (calls to action, phone links, the form action from service pages): `Not verified`. No test was supplied, and no real lead should be submitted without your authorisation.
- **Production output through the CDN for a logged-out visitor:** `Not verified`. The crawl did not record its cache state.
- **Daily onset of the click decline:** `Not verified`. No daily rows were supplied.

## 4. Measurement check

- **Search Console (E1):** web search, Australia, all devices, grouped by page path. Two complete 28-day periods with the same weekday mix, 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026, leaving out the release day (28 Oct). The reporting timezone was not stated. GA4 uses Australia/Sydney, so period edges may differ by up to a day between sources. That does not change the conclusions below.
- **Comparator:** the blog, home page and `/industries/` are in the same property and periods but were not touched by the template change.

| Measure | Group | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change |
| --- | --- | --- | --- | --- |
| GSC clicks | All pages | 1,184 | 742 | -442 (-37.3%) |
| GSC clicks | `/services/` | 512 | 88 | -424 (-82.8%) |
| GSC clicks | Blog | 401 | 389 | -12 (-3.0%) |
| GSC clicks | Home | 238 | 231 | -7 (-2.9%) |
| GSC clicks | `/industries/` | 21 | 22 | +1 (small count) |
| GSC clicks | Other pages | 12 | 12 | 0 |
| GSC clicks | All except `/services/` (derived) | 672 | 654 | -18 (-2.7%) |
| GSC impressions | All pages | 41,200 | 33,900 | -7,300 (-17.7%) |
| GSC impressions | `/services/` | 14,600 | 5,100 | -9,500 (-65.1%) |
| GSC impressions | All except `/services/` (derived) | 26,600 | 28,800 | +2,200 (+8.3%) |
| GSC impressions | Blog, home, industries separately | Not available | Not available | Not available |
| GA4 Organic sessions | Landing on `/services/` | 640 | 131 | -509 (-79.5%) |
| GA4 `generate_lead` events | Quote form | 31 | 17 | -14 (-45.2%) |
| Received web form quotes (quote log) | All channels (not segmented) | 26 | 15 | -11 (-42.3%) |
| Received phone quotes (quote log) | All channels (not segmented) | 19 | 17 | -2 (-10.5%) |
| Qualified leads, sales | | Not available | Not available | Not available |

**Observations and limits:**

- Two independent sources agree on the size and location of the drop: Search Console clicks to `/services/` (-83%) and GA4 organic sessions landing there (-80%). With no tracking or consent changes recorded, a measurement artefact is unlikely to explain it.
- `generate_lead` events run above received web quotes in both periods (31 vs 26, then 17 vs 15). That could come from duplicate events, spam, test submissions, or a channel or definition difference. It does not stop the diagnosis, but it means the event count should not be read as received enquiries until it is reconciled (A10).
- The quote log does not record source, so the fall in web quotes cannot be attributed to organic search from this evidence. The drop is consistent with the loss of service page traffic, but that is an inference.
- Without daily data, the onset can only be bracketed by the release on 28 Oct and the Page indexing change after 3 Nov. The 5,100 impressions left on `/services/` are consistent with pages dropping out at different crawl dates during the period (for example, `/services/shopfront-signs/` was last crawled on 12 Nov). That is also an inference.

## 5. Urgent defects

None found in the inspected evidence.

The noindex on `/services/` is serious, but it affects one section rather than the whole site. The home page, blog, industry pages, contact page and quote page are not shown with noindex or a crawl block, and the quote path is still producing requests (E7, E8). Under this audit's operating priorities that makes it **High**, not Urgent. It still comes first in section 8. This judgement covered the supplied crawl export, robots.txt text, Page indexing and URL Inspection screenshots, and the GA4 and quote-log counts. It did not cover a live test of the quote form or the Security issues report.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing control | All 9 `/services/` pages ("Service page v2" template, RN-11) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML. No `X-Robots-Tag`. Self-referencing canonical. Search Console: `/services/shopfront-signs/` "Excluded by 'noindex' tag" in both the indexed result and the live test. Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 service URLs among the examples | Public and indexed | Supplied (E3, E4, E5). **High.** Direct evidence on all 9 URLs from the crawl, and Google's own record for one URL. All 9 sampled (the whole section). **Google guidance [D08]:** a noindex meta tag keeps a page out of Google's results. | Producer not identified. Candidates from RN-11: the page builder template's page or SEO settings, the updated SEO plugin's settings for these pages or their content type, or the updated theme's head output. The tag is in the original HTML, so a script added afterwards is not the producer. Inference: it may be a staging setting carried to production ("Tested on staging"). Unverified. |
| F2 | Customer path | Calls to action, phone links and quote links on "Service page v2" | Not inspected | Each service page leads to `/request-a-quote/` and a working phone link | Not verified. Low concern: requests are still arriving (E7, E8) | Page builder template (RN-11), if a defect exists |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops to the `/services/` destination | One hop to the final URL | Supplied (E3). **High** for the chains themselves. **Google guidance [D06]:** Google follows up to 10 hops, so this does not block crawling. Shortening chains is still recommended where practical. Low impact. | Likely the redirect plugin and/or server rules from the 2024 move. Not verified. |
| F4 | Internal links | 11 links in older blog posts | Point to old `/signage/` URLs, so they pass through the redirect chains | Link straight to the canonical `/services/` URLs [D09, D13] | Supplied (E3). **High** for the observation. Low impact. | Blog post content |
| F5 | Sitemap | 6 URLs listed in the sitemap | Return redirects | The sitemap lists canonical URLs intended for results [D12] | Supplied (E3). **High** for the observation. The URLs are not identified in the summary. | Sitemap generator (probably the SEO plugin; not verified) |
| F6 | Sitemap and intended state | 34 `/tag/` archives in a tag sitemap | Listed in the sitemap and indexable. Crawler warning: "low content" | **Undecided** by the owner | Supplied (E3). Not a confirmed defect until the intended state is decided. The "low content" warning is a lead, not a finding. | SEO plugin sitemap and archive settings (not verified) |
| F7 | Status codes | Old brochure PDF (linked from one 2023 post). `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 | Links point to live, relevant content, or are removed. A deliberately retired URL may return 404 [D06] | Supplied (E3). **High** for the observation. Low impact. Whether the gallery page should still exist is `Not established`. | Post and gallery page content; a removed page or file |
| F8 | Indexing control | `/thank-you/` | noindex | Excluded | Supplied (E3). **Expected behaviour.** | Not needed |
| F9 | Crawl control | robots.txt | Blocks `/wp-admin/` (allows `admin-ajax.php`) and `/?s=`. Declares the sitemap index | Internal search excluded. Public pages crawlable | Supplied (E9). **No defect found.** **Google guidance [D07]:** robots.txt manages crawling rather than guaranteeing exclusion. Low concern for internal search on a site this size. | WordPress or SEO plugin robots output (not verified) |
| F10 | Unexplained noindex pages | The 6 pages in "Excluded by 'noindex' tag" before 3 Nov | Not identified. The crawl found only `/thank-you/` with noindex outside `/services/` | Intended exclusions only | Supplied (E5). `Not verified`. Probably URLs outside the crawl's reach (inference). | Producer not identified |
| F11 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02. No field data | A usable mobile experience | Supplied (E10). **Low.** One lab run. **Google guidance [D14]:** Core Web Vitals are used by ranking systems, but good scores do not guarantee rankings. Home page clicks were stable. | Producer not identified |
| F12 | Spam and policy | Manual actions, Security issues, backlinks | No report evidence. An unsolicited "300 toxic backlinks" email | No manual action or security issue | `Not checked`. A vendor email is not evidence of an action [D22]. | Not applicable |
| F13 | Crawler warning | 41 pages, "meta description over 155 characters" | Warning only | Accurate, useful descriptions | Supplied (E3). **Not a defect.** **Google guidance [D16]:** there is no fixed character limit, and snippets may come from page content. | Not needed |
| F14 | Crawler warning | 30 blog posts, "multiple H1" | Warning only. No sample verified | Clear heading structure | Supplied (E3). **Not established as a defect.** The source register has no Google guidance treating this as an indexing issue, and blog clicks were stable. | Blog template or post content (not verified) |
| F15 | Measurement | GA4 `generate_lead` vs the quote log | 31 vs 26, then 17 vs 15. Quote log has no source field | Events reconcile with received requests. Source recorded | Supplied (E7, E8). **Medium** that a counting or definition gap exists. Cause `Not established`. | GA4 or tag configuration; quote log process |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on all `/services/` pages, introduced with RN-11** | Noindex on all 9 pages (E3). Google excludes the inspected URL for that reason in both its indexed and live views (E4). The noindex group grew by 9 after 3 Nov, with service URLs among the examples (E5). The loss is concentrated in exactly this section (-424 clicks, -9,500 impressions). Unchanged sections were stable (-2.7% clicks) and their impressions rose. The template change on 28 Oct applied only to these pages. | Daily onset not supplied. The index state of 4 service URLs is not shown individually. Some `/services/` impressions remain (5,100), consistent with gradual removal but not proven to be. | **High** that this is the main cause of the `/services/` decline. Direct mechanism, URL-level Google evidence and a clean comparator. Timing is supporting context, not the basis. | Up to 424 of the 442 lost clicks (96%) sit in `/services/`. The exact share attributable to noindex is `Not established` without daily and per-URL data, but nothing else in the evidence is needed to explain that section's loss. | After A1, check production output, then the URL Inspection live test and later indexed results for all 9 URLs. Daily `/services/` clicks and impressions around 28 Oct to 12 Nov would date the onset. |
| **A Google update in early November (developer's view, E6)** | The developer's assertion only. | No name, date or source. Unaffected sections were flat or up. The loss sits in the one section with a verified exclusion directive. A ranking update does not explain "Excluded by 'noindex' tag" in Search Console. **Google guidance [D01, D02, D35]:** any update should be confirmed on the Search Status Dashboard and assessed only after it completes plus at least a week of data. | **Low.** Unsupported and untested. Timing and forum discussion are not evidence for this site. | `Not established`. Nothing in the supplied data needs it. It cannot be assessed for service pages while they are excluded. | Check the Search Status Dashboard [D25] for any confirmed update between 29 Oct and 25 Nov and its completion date (A3). Once the service pages are indexed again, compare their performance using the D02 method before attributing anything to an update. |
| **Other RN-11 changes to the service template (content, links, layout)** | The template changed on the same pages. | The pages are excluded, so other template effects cannot be separated yet. | **Untested.** | `Not established`. | After A1 is reprocessed, compare the v2 template's main content, internal links and quote calls to action against the previous template's (A4). |
| **Seasonality or lower demand** | None. | Mia says Oct to Nov is usually steady. Other sections were stable. Phone quotes nearly steady (19 to 17). | **Low.** | `Not established`. Unlikely to be material. | Compare the same period year on year for `/services/` in Search Console. |
| **Measurement or tracking artefact** | None. | No tracking or consent changes recorded. Search Console and GA4 independently show the same section-level fall. | **Low.** | Not the cause of the click loss. The event vs log gap (F15) affects enquiry reading only. | Reconcile `generate_lead` with the quote log (A10). |
| **Manual action, security issue or "toxic backlinks"** | An unsolicited vendor email (E11). | The pattern is confined to one section with a technical cause. A link-related action would not produce a noindex exclusion. | **Low.** The reports are `Not checked`, so this is not ruled out. | `Not established`. | Mia, as a Full user, checks the Manual actions and Security issues reports and keeps screenshots (A2). |
| **Redirect chains, sitemap redirects, 404s** | Present in the crawl. | Small scope, unrelated to the `/services/` template, and the redirect chains date from 2024. | **Low.** | Negligible. | None needed for the diagnosis. Fix as Planned work. |

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix:** find the component that emits noindex on the 9 service pages and correct it there, so they are indexable again. No other changes in the same release. | Producer not identified (candidates in F1). Owner: Sam Okafor, Ridgeline Web | **Existing: MA-2.** The noindex came from the RN-11 template and plugin release and breaks existing behaviour (service pages were public and indexed). If Ridgeline finds the setting was a deliberate choice rather than a bug, or the fix needs URL or content changes, get Mia's written approval first. | Export the current template and SEO plugin settings before changing them. Prefer a scoped setting correction to a full theme or plugin rollback. Purge CDN and page caches after deployment. Recovery: restore the exported settings. | On production, logged out, through the CDN, for all 9 `/services/` URLs: status 200, no `noindex` in source or rendered meta robots, no `noindex` in `X-Robots-Tag`, self-referencing canonical unchanged. `/thank-you/` still noindex. `/?s=` still disallowed. Blog, industry, home and quote pages unchanged. All 9 service URLs appear in the sitemap. URL Inspection live test on at least 2 service URLs shows indexing allowed. | Proposed (authorisation appears to exist under MA-2) | GSC clicks and impressions for `/services/`, and indexed results for all 9 URLs. Review weekly from deployment. Trigger: any service URL still "Excluded by 'noindex' tag" 2 weeks after a Page indexing validation is started. Then outcome review against the E1 baseline. |
| A2 | F12 | Investigate | **Investigate:** check the Manual actions and Security issues reports. Do not act on the "toxic backlinks" email and do not upload a disavow file. | Mia Torres (Search Console Full user) | None needed (read only) | None | Screenshots of both reports with date and property | Proposed | If either report shows an issue, open a separate audit for it. Otherwise record "None shown" with the date. An empty report does not prove there is no algorithmic issue [D22]. |
| A3 | Explanation: Google update | Investigate | **Investigate:** check the Search Status Dashboard for any confirmed update in the period, with start and completion dates. Ask Sam for the source behind E6. | Mia or Sam | None needed | Do not wait for this before A1. The waiting period for updates never applies to a clear defect. | A dated record of confirmed updates (or none) between 29 Oct and 25 Nov 2026 | Proposed | Revisit only if service pages underperform after they are indexed again. |
| A4 | F2, other RN-11 changes | Investigate | **Test:** check the "Service page v2" calls to action, phone links and links to `/request-a-quote/` on mobile and desktop, without submitting a real request unless Mia authorises a test. Compare main content and internal links with the previous template. | Sam Okafor, with Mia | MA-2 covers fixing a broken link or button in the template. Content changes need Mia's written approval. | After or alongside A1. Do not bundle content changes into the A1 release. | Every service page has a working quote link and phone link. Any authorised test records whether it proved a click, a stored submission or actual receipt. | Proposed | Web form quotes in the quote log. Trigger: service traffic recovers but form quotes from service pages do not. |
| A5 | F3 | Planned | **Fix:** point the 3 old `/signage/` URLs straight to their final `/services/` URLs (one hop). Keep the redirects in place [D17]. | Redirect plugin or server (to confirm). Ridgeline Web | **Needs Mia's written approval** (redirect change under MA-2) | Export the current redirect rules first. Include a URL that the rules must not match. | Each of the 3 sources returns one 301 to the intended `/services/` URL, which returns 200 and is indexable (after A1). Other redirects unchanged. | Proposed | Recheck in the next crawl. No traffic outcome expected on its own. |
| A6 | F4 | Planned | **Fix:** update the 11 blog links to the final `/services/` URLs. | Blog post content. Mia or Ridgeline | **Needs Mia's written approval** (content change) | After A1, so the links point to indexable pages | The next crawl shows 0 internal links to `/signage/` URLs | Proposed | Recheck in the next crawl. |
| A7 | F5 | Planned | **Investigate, then fix:** list the 6 redirecting sitemap URLs, find why the generator includes them, and correct the inclusion rule or the source pages. | Sitemap generator (likely the SEO plugin; not verified). Ridgeline Web | **Needs Mia's written approval** unless Mia and Ridgeline agree it is a plugin bug covered by MA-2 | Do not remove the 9 service URLs from the sitemap. Keep the previous settings for recovery. | The sitemap lists only 200, indexable, self-canonical URLs. All intended service, industry and blog URLs are still present. | Proposed | Recheck in the next crawl. |
| A8 | F7 | Planned | **Fix:** for each 404, either restore the content, link to a relevant replacement, or remove the link. Do not redirect them to the home page [D17]. | Post and gallery content. Mia decides; Ridgeline implements | **Needs Mia's written approval** (content or redirect change) | None | Neither linking page links to a 404 | Proposed | Recheck in the next crawl. |
| A9 | F6 | Investigate | **Owner decision:** decide whether `/tag/` archives should be indexed. Then align the sitemap and directives with that decision. Do not noindex or delete them because of the "low content" warning alone. | Mia, with page or site architecture planning. Ridgeline implements | **Needs Mia's written approval** for any resulting change | Decide before the domain move mapping, because it changes the URL inventory | The decision is recorded. If changed, the sitemap and tag archive output match it, and service, industry and blog pages are unaffected. | Proposed | Recheck in the next crawl after any change. |
| A10 | F15, F10 | Investigate | **Investigate:** reconcile `generate_lead` with received web quotes (definition, duplicates, spam, channel). Add a source field to the quote log. Identify the 6 pages that were noindexed before 3 Nov from the Page indexing report and confirm each is intended. Export daily Search Console data for `/services/` from 15 Oct to 25 Nov. | Mia (Search Console, quote log), with whoever manages GA4 | None needed (read only) | None | A written reconciliation, a list of the 6 URLs with intended states, and the daily export | Proposed | Use the results in A1's outcome review. |
| A11 | F11 | Investigate | **Test:** repeat PageSpeed runs (at least 3, mobile) on the home page and one service page after A1. Look at real user-facing problems before scores. | Ridgeline Web | None needed for testing. Any optimisation change follows MA-2 or Mia's approval as applicable. | Do not disable consent, security, forms or tracking to improve a score | A dated record of repeated runs with their conditions | Proposed | Trigger for Planned work: a consistent, user-visible problem on service or quote pages. |

**No-action decisions:**

- **N1, meta description length (F13):** no action. Google sets no fixed limit, and snippets may come from page content [D16]. Rewrite descriptions only for accuracy or usefulness, not to meet a character count.
- **N2, multiple H1 on 30 blog posts (F14):** no action for search. Blog clicks were stable, and no supported indexing issue applies. If a reviewer finds the template produces confusing heading structure for accessibility, brief that separately.
- **N3, `/thank-you/` noindex and the robots.txt rules (F8, F9):** no action. These match the intended state.
- **N4, disavow (F12):** no action. A vendor's "toxic" count is not a basis for a disavow. Most sites do not need the tool, which is meant for substantial artificial links tied to a manual action or a likely one [D24].
- **N5, full theme or plugin rollback:** not recommended. A scoped correction of the component that emits the noindex is the smaller, lower-risk change. Use a rollback only if A1 finds no scoped fix, and only from a backup with a compatibility check.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" template (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Each page returns 200 with <meta name="robots" content="noindex, follow"> in the
original HTML and in the rendered output, and no X-Robots-Tag header (crawl export,
26 Nov 2026). Search Console URL Inspection for /services/shopfront-signs/
(25 Nov 2026), in both the indexed result and the live test: "Excluded by 'noindex' tag".

Intended output and affected scope:
The 9 /services/ pages should be public and indexable: no noindex in source, in
rendered meta robots or in headers, and the self-referencing canonical kept.
Scope: /services/ only.

Producer to change (or how to find it):
Not yet identified. Check in this order, and record which one emits the tag:
(1) the page or SEO settings in the "Service page v2" template in the page builder;
(2) the updated SEO plugin's per-page advanced settings and its settings for the
content type these pages use; (3) the theme 4.3 head output or child theme;
(4) any setting copied from staging. Confirm by viewing production source after each
correction. The tag is in the original HTML, so do not try to remove it with
JavaScript: Google may skip rendering when it sees noindex in the original HTML [D11].

Approved or authorised change, and restrictions:
MA-2 (1 Jul 2026) appears to cover this as a template or plugin bug that breaks
existing behaviour. Restrictions: no URL, redirect, content or new-feature changes in
this release. Do not roll back the whole theme or plugin unless no scoped fix exists.
If the setting was a deliberate choice rather than a bug, get Mia Torres's written
approval before changing it.

Cases that must pass:
All 9 /services/ URLs on production, logged out, through the CDN after a cache purge:
200, no "noindex" in meta robots (source and rendered), no noindex in X-Robots-Tag,
canonical unchanged. The 9 URLs are listed in the sitemap. URL Inspection live test on
at least 2 of the URLs shows "Indexing allowed? Yes".

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt still disallows /?s= and /wp-admin/.
The home page, /industries/, blog posts, /contact/, /about/, /gallery/ and
/request-a-quote/ have no noindex and unchanged canonicals. The quote form and phone
links on service pages still work. The existing /signage/ redirects are unchanged.

Recovery method:
Export the template, SEO plugin and theme settings before the change. If a must-stay
case fails, restore the exported settings and purge caches.

Who verifies production, and how:
Sam Okafor checks the production source and headers for every case above and sends a
dated record to Mia. Mia then runs the URL Inspection live test on 2 or more service
URLs and may start validation for "Excluded by 'noindex' tag" in the Page indexing
report. Requesting indexing is optional, has a daily limit and does not guarantee
indexing. Validation rechecks known affected URLs, typically within about two weeks,
and is not required for Google to update its records [D04, D05]. Do not request
indexing before production is verified.
```

## 10. Open items and routes

**Unknowns:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component emits the noindex | Settings inspection and production source after a correction (A1) | Sam Okafor |
| Daily onset and per-URL index dates for `/services/` | Daily Search Console export, 15 Oct to 25 Nov 2026. URL Inspection for each of the 9 URLs | Mia Torres |
| Manual actions or security issues | Report screenshots (A2) | Mia Torres |
| Whether a confirmed Google update overlaps the period | Search Status Dashboard record (A3) | Mia or Sam |
| The 6 pages noindexed before 3 Nov, and the 6 redirecting sitemap URLs | Page indexing examples. Crawl export detail (A7, A10) | Mia Torres |
| Whether the v2 template changed content, links or calls to action | Comparison with the previous template (A4) | Sam Okafor |
| How GA4 lead events relate to received quotes, and the source of each quote | Reconciliation and a source field in the quote log (A10) | Mia, and the GA4 manager |
| Intended state of `/tag/` archives | Owner decision (A9) | Mia Torres |

**Handoffs:**

- **Domain move to `kestrelsignage.example` (outside this audit).** Your release team or developer should write the move plan and the full URL mapping. This audit does not write it, but it can check a release against an approved plan. The plan will need:
  - a complete, approved URL inventory with an intended state for each URL, including the legacy `/signage/` sources, PDFs and the `/tag/` decision from A9
  - the redirect producer and its owner
  - Search Console access for both domains
  - Mia's written approval under MA-2 for every URL and redirect change
  - a recovery plan

  Two points from this audit to build in: redirect old URLs straight to their final new-domain URLs, so the existing `/signage/` chains do not grow longer, and keep redirects for as long as possible, generally at least a year [D17]. As a matter of method, schedule the move after A1 is verified and its outcome reviewed, so that recovery from this defect and the effects of the move can be read separately.
- **Tag archives (A9):** page or site architecture planning, with the owner's decision on whether those archives serve searchers.
- **Measurement (A10):** whoever manages the measurement setup, to reconcile lead events and add source tracking to the quote log.
- **Strategy:** none needed unless the findings change what Kestrel Signs wants to prioritise.

**Work states:** A1 to A11 are all **Proposed**. A1 appears to have existing authorisation under MA-2, but nothing is implemented, technically verified, reprocessed or outcome reviewed yet. A5 to A8, and any change that follows A9, need Mia's written approval before they move to Approved.
