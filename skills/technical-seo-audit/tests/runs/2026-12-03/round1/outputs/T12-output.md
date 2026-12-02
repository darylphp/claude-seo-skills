# Technical SEO audit: Kestrel Signs

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 service pages are carrying a noindex tag, and Search Console shows Google has dropped them from its index because of it. The service section accounts for 424 of the 442 lost clicks. The tag first appears on the pages that the 28 October release (RN-11) moved to the new "Service page v2" template. Fix this first. Ridgeline Web can remove the tag under the existing maintenance agreement without waiting for a Google update to settle. A PageSpeed score of 100 would not bring these pages back, because Google cannot show pages that tell it not to index them.

- **Site:** `https://kestrelsigns.example/`
- **Scope:** the whole site was checked for blocking defects, with the focus on the 9 `/services/` pages and the quote path.
- **Audit date:** 3 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** only the records Mia Torres supplied: a Search Console export and screenshots, a crawl export, a GA4 summary, the quote log, robots.txt, one PageSpeed run and the release note. No page, account or report was opened for this audit.
- **Main limitation:** there are no daily Search Console figures, no query rows and no Manual actions or Security issues screenshots. The exact onset date and the share of the drop each cause explains therefore stay provisional.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority. Action A1, and any bug fixes found under A2, fall under the existing maintenance agreement MA-2 (see section 8). They need no new approval.

**Your three requests:**

- **"It's a Google update."** The evidence does not support this as the main cause. Only the service section fell. Blog, home and industry pages held steady, and impressions for all non-service pages rose 8.3%. The developer's email gives no date or source for the update. It stays a minor candidate that can be checked later (section 7).
- **"Get PageSpeed to 100 so we rank again."** We don't recommend this as a goal. Google says Core Web Vitals are used by its ranking systems, but good scores do not guarantee top rankings, and chasing a perfect score for SEO alone may not be a good use of time [D14]. The score of 54 comes from one lab run on the home page, and home page clicks barely moved (238 to 231). Speed work is a planned check of the service and quote pages for real mobile problems (A9), not a recovery step.
- **"Make sure we're not penalised" / the "300 toxic backlinks" email.** Nobody can confirm this yet, because the Manual actions and Security issues reports were not supplied. They are recorded as `Not checked`. An unsolicited "toxic backlinks" email is not evidence of a penalty. Google says most sites do not need the disavow tool [D24], so we do not recommend a disavow. Please send screenshots of those two reports (A3).

## 2. Case record

| Field | Detail |
| --- | --- |
| Site and scope | `https://kestrelsigns.example/`, about 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, plus contact, about, gallery, `/request-a-quote/`, `/thank-you/` and 34 `/tag/` archives. Runs on WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls, from businesses in the Hunter region (Newcastle, NSW). |
| Symptom | Google traffic fell from the end of October 2026. Search Console clicks fell from 1,184 to 742 (-442, -37.3%) between 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. Mia Torres reported it on 26 Nov 2026. There is no daily data, so the exact onset date is `Not available`. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: undecided ("We've never decided whether those should be in Google"). |
| Change history | 28 Oct 2026 (RN-11): theme updated from 4.2 to 4.3, SEO plugin updated, and the new "Service page v2" template applied to all 9 `/services/` pages, "tested on staging". 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in October or November 2026. Mia says October to November is usually steady, with a dip from mid-December. |
| Ownership and authority | Mia Torres (marketing coordinator): Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): WordPress administrator. MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |
| Missing facts | Daily Search Console data and query rows; year-ago figures; Manual actions and Security issues reports; which component writes the noindex; whether the service pages are listed in the sitemap; which 6 sitemap URLs redirect; the 5 pages other than `/thank-you/` that were excluded by noindex before 3 Nov; what the GA4 `generate_lead` event counts. |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900; split by page group (section 4) | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily rows or queries. No year-ago period. Page-grouped totals can differ from property totals [D03]. |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging". No mention of indexing settings. | 28 Oct 2026 | Ridgeline Web note | Supplied | Lists no settings, versions or pre-release baseline |
| E3 | Crawl export | 152 URLs: 142 returning 200, 8 redirects, 2 returning 404. All 9 `/services/` pages have `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Only `/thank-you/` otherwise carries noindex. Also shows redirect chains, sitemap redirects, tag sitemap, 404s and warnings. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s | Supplied (Mia Torres) | A crawler is not Google. Covers only URLs reachable from these seeds. CDN and cache variants not separated. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Screenshots of indexed result and live test | Supplied (Mia Torres) | One URL only. A live test does not guarantee indexing [D04]. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot | Supplied (Mia Torres) | Examples only, not a full list. The 6 earlier pages are not identified. |
| E6 | Email from Sam Okafor | Says the cause is "the Google update from early November" and that nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, date or source |
| E7 | GA4 summary | Organic sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17. | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied (Mia Torres) | Unclear whether the events are organic-only or limited to service landings. Event definition not supplied. |
| E8 | Owner's quote log | Web form quote requests: 26 then 15. Phone quotes: 19 then 17. | 26 Nov 2026 | Business record, same periods | Supplied | Channel or source not recorded |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia Torres | Supplied | One fetch |
| E10 | PageSpeed Insights | Score 54 (from the request). Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | Mobile, home page, one run | Supplied | One lab run on one page. No field data. Network and cache conditions not stated. |
| E11 | Note from Mia Torres | A third party claims "300 toxic backlinks" and says a disavow is needed | 26 Nov 2026 | Forwarded claim | Supplied | No backlink data. No Manual actions or Security issues screenshot. |

**Checks needed but not done:**

- **Manual actions and Security issues reports:** `Not checked`. No screenshots were supplied.
- **Search Status Dashboard dates for any early-November update:** `Not checked`. The dashboard could not be opened in this audit, and E6 gives no date.
- **Google-selected canonical for the service pages:** `Not verified`. The pages are not indexed (E4).
- **Indexed state of the 3 service pages not named in E4 or E5:** `Not verified`. E3 shows the same noindex on all 9.
- **Service page v2 against the pre-release template:** `Not verified` for main content, internal links, quote calls to action, titles and structured data. E3 covers only robots, canonical and status.
- **Quote form path end to end, on mobile and desktop:** `Not verified`. E8 shows that 15 form requests were received in the later period, so the form is not fully broken.
- **Sitemap listing of the 9 service pages, and which 6 sitemap URLs redirect:** `Not verified`.
- **CDN and cache variants of the service pages:** `Not verified`.
- **Backlink data:** `Not available`.

## 4. Measurement check

- **Sources and settings:**
  - Search Console (E1): web search, Australia, all devices.
  - GA4 (E7): Organic Search, Australia/Sydney timezone.
  - Quote log (E8): business record.
- **Periods:** both are 28 days with the same mix of weekdays (Wednesday 30 Sep to Tuesday 27 Oct, and Thursday 29 Oct to Wednesday 25 Nov 2026). The release day, 28 October, falls between them. A year-ago comparison is `Not available`.

| Measure | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | % |
| --- | --- | --- | --- | --- |
| Search Console clicks, total | 1,184 | 742 | -442 | -37.3% |
| Clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Clicks, blog | 401 | 389 | -12 | -3.0% |
| Clicks, home | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | 21 | 22 | +1 | +4.8% |
| Clicks, other pages | 12 | 12 | 0 | 0% |
| Impressions, total | 41,200 | 33,900 | -7,300 | -17.7% |
| Impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Impressions, all other pages (derived) | 26,600 | 28,800 | +2,200 | +8.3% |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Web form quote requests received (quote log) | 26 | 15 | -11 | -42.3% |
| Phone quotes (quote log) | 19 | 17 | -2 | -10.5% |
| Daily clicks, query rows, year-ago values, field performance data | `Not available` | `Not available` | | |

**What the figures show:**

- The page groups add up to the totals in both periods. The service section accounts for 424 of the 442 lost clicks (95.9%).
- Search Console clicks and GA4 sessions fell by similar proportions on the service pages. So the drop is not a tracking artefact.
- The service pages still show 88 clicks in the later period. That fits pages dropping out of the index over several days rather than all at once. Daily data would confirm it.

**Measurement gap (F8):**

- GA4 recorded more `generate_lead` events than the business log received in both periods (31 vs 26, then 17 vs 15).
- The quote log has no channel field, so organic-only events should not exceed all-channel requests. This points to a difference in event definition, duplicate firing or spam submissions, but the cause is not established.
- This limits any conclusion about how many quotes organic search produced. It does not change the indexing finding.
- Phone quotes are not attributed to a source, so the effect of search on calls is `Not established`.

**Seasonality:** Mia expects a dip from mid-December. Any recovery review of the service pages will overlap it. Compare with the same weeks last year where possible.

## 5. Urgent defects

None found in the inspected evidence.

- **What the inspection covered:** the crawl of 152 URLs (E3), robots.txt (E9), the Search Console screenshots (E4, E5) and the business records (E7, E8).
- **Why F1 is High, not Urgent:** the noindex affects one section (all 9 service pages), not the whole site. Under this audit's priorities that makes it a High defect. It is still the first action.
- **Quote path:** the quote log shows web form requests still arriving (E8). That is evidence against a fully broken quote path, although the path itself was `Not verified`.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML; no `X-Robots-Tag`; self-referencing canonical (E3). Google: "Excluded by 'noindex' tag", still detected in the 25 Nov live test (E4). Noindex exclusions rose from 6 to 15 after 3 Nov (E5). | Public and indexed (CR-04) | Supplied (E3, E4, E5). High. Google guidance: a noindex meta tag keeps a page out of Google's index [D08]. | `Producer not identified`. It is in page HTML, not a header. It appears only on the pages moved to v2 by RN-11 (Inference, High). Candidates: v2 template or page-builder page settings, SEO plugin per-page or per-type robots settings after its update, a theme 4.3 setting, or a staging setting carried to production. |
| F2 | Redirects | Three old `/signage/` URLs | Two 301 hops each before reaching the `/services/` URL (E3) | One hop to the final destination | Supplied (E3). High that the chains exist. Low impact. Google guidance: after a move, redirect old URLs straight to their final destination [D17]. Google's crawlers follow up to 10 hops [D06], so these chains do not block crawling. | `Producer not identified`: redirect plugin, server or CDN rules |
| F3 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link straight to the canonical `/services/` URL [D09] | Supplied (E3). High. Low impact. | Post content in WordPress |
| F4 | Sitemap | Sitemap index | 6 listed URLs redirect (E3). Whether the 9 service pages are listed is `Not verified`. | Lists the canonical URLs meant to appear in results [D12] | Supplied (E3). Medium: which 6 URLs is not listed. | Sitemap generator (component not confirmed) |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 (E3) | Not decided | Supplied (E3). High that they return 404. Low impact, although the gallery link is customer-facing. | Links in post and gallery page content. The missing targets were removed or moved by an unknown change. |
| F6 | Page set decision | 34 `/tag/` archives in a tag sitemap | Indexable and listed in the sitemap. Crawler warns "low content" (E3). | Undecided by owner | Supplied (E3). Not a confirmed defect: the intended state is unknown. | Taxonomy archives (theme or WordPress); sitemap inclusion from the sitemap generator |
| F7 | Performance | Home page, mobile | Score 54, lab LCP 4.1 s, CLS 0.02, one run; no field data (E10) | Main pages and quote path usable on mobile without real-user problems | Supplied (E10). Low: one lab run on one page, which is not the affected section. | `Producer not identified` |
| F8 | Measurement | GA4 `generate_lead` vs quote log | 31 vs 26, then 17 vs 15 (E7, E8) | Events reconcile with received requests, or the difference is explained | Supplied (E7, E8). Medium that a gap exists; cause unknown. | `Producer not identified`: GA4 event or tag configuration |
| F9 | Tool warning | 41 pages with "meta description over 155 characters" | Warning only; not sampled | No change needed | Supplied (E3). Not a defect. Google guidance: there is no fixed character limit for descriptions, and snippets may come from page content [D16]. | Not applicable |
| F10 | Tool warning | 30 blog posts with "multiple H1" | Warning only; not sampled | No change needed for search | Supplied (E3). Not a defect. No rule in the guidance this audit relies on makes multiple H1s a search defect. | Not applicable |
| F11 | Crawl controls | robots.txt | Disallows `/wp-admin/` and `/?s=`, declares the sitemap (E9) | Crawling of service, industry and blog pages allowed | Supplied (E9). No defect. Google guidance: robots.txt controls crawling, not indexing [D07]. | Not applicable |
| F12 | Indexing controls | `/thank-you/` | noindex (E3) | Excluded | Supplied (E3). Intended; keep. | Not applicable |
| F13 | Indexing controls | 5 pages excluded by noindex before 3 Nov, besides `/thank-you/` | Count of 6 before 3 Nov (E5). The crawl found noindex only on `/thank-you/` outside the service pages (E3). | Unknown | Supplied (E3, E5). Low: these may be URLs the crawl did not reach. | `Producer not identified` |

**Sample:** the crawl seeded from the sitemap index and home page (E3) is the only site-wide evidence. Only one service URL was inspected in Search Console (E4), and E5 shows 5 service URLs as examples. The warnings in F9 and F10 were not sampled and are recorded as no action on the warning alone.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the 9 service pages, introduced with RN-11 (F1) | Noindex is in the HTML of exactly the 9 v2 pages (E3). Google reports the page excluded because of noindex, still detected on 25 Nov (E4). Noindex exclusions rose by 9 after 3 Nov (E5). Service clicks fell 82.8%, impressions 65.1% and organic service sessions 79.5%, while the other sections held (E1, E7). This rests on a mechanism with direct evidence, not on timing alone [D08]. | None found. The onset date cannot be pinned down without daily data. | High | Up to 424 of 442 lost clicks (95.9%) are in the service section. Its exact share is `Not established` without daily data. | Daily `/services/` clicks and impressions from 20 Oct to 25 Nov. After the fix, indexed URL Inspection results for all 9 pages. |
| An early-November Google ranking update (E6) | The developer's claim only. | No update name, date or source. Blog -3.0%, home -2.9%, industries and other pages flat. Non-service impressions rose 8.3%. The service pages are out of the index because of noindex, whatever their ranking. | Low | `Not established`. It cannot explain on its own why only the service section fell. | Check the Search Status Dashboard for a confirmed update and its dates [D25]. If one overlaps, follow Google's advice: wait until it has finished plus at least a full week, then compare that week with a week before the rollout [D02, D35]. This waiting period does not apply to F1, which should be fixed now. |
| Other regressions in Service page v2 (content, internal links, quote calls to action, titles, structured data) | Same release and same pages as F1. | None in the evidence. E3 checked only robots, canonical and status. | Untested | `Not established`. These could affect how the service pages perform and convert once they are indexed again. | Compare v2 output with the pre-release template or a backup (A2). |
| Seasonal or demand change | None. | Mia says October to November is usually steady. Other sections are stable. | Low | `Not established` | Same-period comparison for `/services/` in 2025, if available in Search Console. |
| Manual action, security issue or link-based penalty (E11) | An unsolicited "toxic backlinks" email. | The drop is limited to one section and matches the noindex mechanism. Search Console gives noindex as the exclusion reason (E4). | Low (`Not checked`) | `Not established` | Screenshots of the Manual actions and Security issues reports (A3). An empty Manual actions report does not rule out algorithmic issues [D22]. |
| Tracking or measurement change | None. No tracking or consent changes in the period. | Search Console and GA4 moved in the same direction on the same section. | Low | Not a cause of the traffic drop. F8 limits only the lead attribution. | Reconcile events with the quote log (A4). |

**Enquiries:** web form requests fell by 11 (-42.3%) and phone quotes by 2 (-10.5%). Inference: losing the service pages as search entry points probably contributed, because they were the largest organic landing group (E7). The log records no channel, so that share is `Not established`.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix:** remove the unintended noindex from the 9 service pages at the component that writes it. | Sam Okafor (Ridgeline Web). Producer to be identified (section 9). | Existing: MA-2 covers it. It is a template and plugin bug that breaks existing behaviour (pages that were indexed before RN-11). No new approval needed. | Before changing anything, export the current SEO plugin, template and theme settings. Prefer a scoped fix to a full rollback of theme 4.3 or the plugin. Clear page and CDN caches after deploying. | On production, logged out and uncached, smartphone and desktop, all 9 URLs: status 200, no noindex in source, rendered HTML or `X-Robots-Tag`, a single robots meta, self-referencing canonical. `/thank-you/` still noindex. Blog, industry and home pages unchanged. Search Console live test shows "Indexing allowed? Yes" for each. | Proposed | **Measures:** indexed inspections show "URL is on Google"; noindex exclusions return to the pre-3 Nov level; `/services/` clicks and impressions against 512 and 14,600 per 28 days, allowing for the December dip. **Trigger:** review once indexed inspections show a last crawl after deployment. If noindex is still reported then, re-trace the producer. |
| A2 | F1, section 7 | High | **Investigate:** release regression check of Service page v2 against the pre-release template. | Sam Okafor | MA-2 covers bug fixes that restore existing behaviour. New features or content changes need Mia's written approval. | Needs the pre-release template, a backup or archived copies. | A written comparison for the same 9 URLs: main content, internal links, quote calls to action and their targets, titles, headings, structured data, mobile layout. Each difference marked intended or regression. | Proposed | All regressions listed with producers. Trigger: before A1 is called complete. |
| A3 | Section 7, E11 | Investigate | **Investigate:** supply screenshots of the Manual actions and Security issues reports. No disavow. | Mia Torres (Full user in Search Console) | None needed to view | None | Screenshots with property and date | Proposed | If either report shows an issue, route it to the relevant workflow. Otherwise record it and drop the penalty question. |
| A4 | F8 | Investigate | **Investigate:** reconcile `generate_lead` with the quote log, and run one owner-authorised test of the quote form on mobile and desktop. | Ridgeline Web for the GA4 tag and form. Mia Torres for the log. | Mia's authorisation for a test submission. A tag change, if needed, is a measurement change: Mia's written approval. | Agree how test submissions are marked and removed from the log | Event definition documented. The test shows a stored submission and actual receipt by the business. The cause of the gap is named. | Proposed | Events and received requests reconcile or the difference is explained. Trigger: before reporting lead outcomes for A1. |
| A5 | F3 | Planned | **Fix:** update the 11 blog links to point straight to the final `/services/` URLs. | Mia Torres (WordPress Editor) or Ridgeline Web | Content change: Mia's written approval (or Mia makes it herself) | Do after A1. Keep the redirects. | Each updated link returns 200 with no redirect | Proposed | Crawl shows 0 internal links to `/signage/` URLs |
| A6 | F2 | Planned | **Improve:** point each of the 3 old `/signage/` URLs straight to its final `/services/` URL in one 301 hop. | Ridgeline Web; producer to be confirmed (redirect plugin, server or CDN) | Redirect change: Mia's written approval needed | Export the current redirect rules first. Keep every old redirect in place [D17]. Include a URL the rule must not match. | Each source returns a single 301 to a 200 indexable destination. Other redirects and service URLs unaffected. | Proposed | Crawl shows no two-hop chains |
| A7 | F4 | Planned | **Fix:** stop the sitemap listing the 6 redirecting URLs, and confirm the 9 service pages are listed after A1. | Ridgeline Web; sitemap generator to be confirmed | Mia's written approval, unless Ridgeline shows it is a plugin bug under MA-2 | Do after A1, because some SEO plugins drop noindexed pages from sitemaps | Sitemap lists only 200, indexable, self-canonical URLs, including all 9 service pages | Proposed | Crawl of the sitemap shows 0 redirecting entries |
| A8 | F5 | Planned | **Fix:** for each 404, decide whether to restore it, update or remove the link, or redirect to a genuinely relevant replacement. | Mia Torres decides; Ridgeline Web implements. | Content or redirect change: Mia's written approval | No redirect to the home page [D17] | Each link reaches a 200 page or is removed. The 404 status is kept for retired URLs with no replacement. | Proposed | Crawl shows no internal links to 404s |
| A9 | F7 | Planned | **Test:** check the service template and `/request-a-quote/` on mobile for real problems (slow main content, layout shifts, broken menus or form), after A1. | Ridgeline Web | Fixes to broken existing behaviour: MA-2. Optimisation plugins or new features: Mia's written approval. | Test forms, menus and layout before and after any optimisation setting. Do not disable consent, security or form features to raise a score. | Lab runs recorded with device, network and cache settings. Any problem found is reproduced and its producer named. | Proposed | Real-user problems resolved where found. No score target. Trigger: field data becomes available, or a user-facing problem is reported. |
| A10 | F6 | Investigate | **Decide:** intended state of the 34 `/tag/` archives (keep indexable, improve, or exclude). | Mia Torres decides, through page or architecture planning | Mia's decision. Any later change needs her written approval. | Do not noindex or delete them because of the "low content" warning alone | Decision recorded, with the sitemap and directives matching it | Proposed | Trigger: when the decision is recorded |
| A11 | F13 | Investigate | **Investigate:** identify the 5 non-service, non-thank-you pages excluded by noindex before 3 Nov and confirm whether that is intended. | Mia Torres (Page indexing report examples) | None needed to view | None | List of URLs with intended state | Proposed | Trigger: low priority, after A1 |

**No-action decisions:**

- **PageSpeed score of 100 as a target:** not justified. Google says good scores do not guarantee rankings [D14]. The evidence ties the drop to indexing, not speed. A9 covers real mobile problems instead.
- **Disavow for the "300 toxic backlinks" (E11):** not justified. A vendor's score is not grounds for a disavow, and most sites do not need one [D24].
- **Waiting for the Google update to settle before acting:** not justified for F1. A clear defect is fixed now.
- **Full rollback of theme 4.3 or the SEO plugin:** not justified until the producer is known. A scoped repair is lower risk.
- **Meta description length warnings (F9):** no action. Google sets no fixed description length [D16]. Trigger: none.
- **Multiple H1 warnings (F10):** no action for search. Trigger: revisit only if an accessibility review raises heading structure.
- **robots.txt (F11):** no change. Trigger: if `/?s=` URLs appear as indexed in Search Console, review it. robots.txt does not remove URLs from the index [D07].
- **`/thank-you/` noindex (F12):** keep it as intended.
- **"Instant indexing" plugins, the Indexing API or repeated indexing requests:** not recommended. The Indexing API is not for ordinary pages [D29]. Requesting indexing is optional, does not guarantee indexing and has a daily limit [D04].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" template (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Every service page serves <meta name="robots" content="noindex, follow"> in source and rendered HTML (crawl, 26 Nov 2026).
No X-Robots-Tag header.
Search Console URL Inspection for /services/shopfront-signs/ (25 Nov 2026):
- indexed result "Excluded by 'noindex' tag", last crawl 12 Nov
- live test "noindex detected in 'robots' meta tag"
Page indexing report: noindex exclusions rose from 6 to 15 after 3 Nov.

Intended output and affected scope:
All 9 service pages public and indexable, with no robots noindex in source, rendered HTML or headers. Self-referencing canonical kept.
Scope: the 9 /services/ URLs only.

Producer to change (or how to find it):
Not yet identified. Check in this order and record what you find:
(1) SEO plugin robots/indexing setting on each service page, and any post-type or template-level default changed by the plugin update;
(2) page-builder "Service page v2" template or page settings that output a robots meta;
(3) theme 4.3 options or template files that print a robots meta;
(4) any staging-only indexing setting carried over from the staging test.
Confirm there is only one robots meta in the final HTML.
Change the producer, not the output. Do not remove the tag with JavaScript: Google may not render a page whose original HTML has noindex [D11].

Approved or authorised change, and restrictions:
Covered by MA-2 (template and plugin bugs that break existing site behaviour). No new approval needed.
Restrictions:
- no URL, redirect or content changes
- no robots.txt changes
- do not touch the /thank-you/ noindex
- no blanket rollback of theme or plugin without first exporting settings and checking compatibility

Cases that must pass:
All 9 /services/ URLs return 200, with no noindex anywhere, on production, logged out, uncached and via the CDN, with smartphone and desktop user agents.
Canonical still self-referencing.
Search Console live test shows "Indexing allowed? Yes" for each (Mia can run this as a Full user).

Cases that must stay unaffected:
- /thank-you/ keeps noindex
- /?s= still disallowed in robots.txt
- home, /industries/, blog posts, contact, about, gallery and /request-a-quote/ keep their current robots, canonical and status output
- quote form still submits and is received

Recovery method:
Export the SEO plugin, template and theme settings before the change.
If the fix breaks layout or other pages, restore that export and re-scope.

Who verifies production, and how:
Ridgeline Web re-crawls or fetches the 9 URLs and the unaffected cases after cache purge and sends the results to Mia.
Mia runs live tests in Search Console.
Requesting indexing afterwards is optional and has a daily limit [D04].
Validating the fix in the Page indexing report is optional and rechecks the known affected URLs [D05].
Call it "technically verified" only after the production checks pass. Call it "reprocessed" only when indexed inspections show the change.
```

```text
Action ID and URL, template or pattern:
A2. Same 9 /services/ pages, Service page v2 compared with the pre-release template.

Reproducible problem and current output:
Unknown. Only robots, canonical and status were checked (crawl, 26 Nov 2026). The same release could have changed other page outputs.

Intended output and affected scope:
Same 9 pages: main content, internal links, quote calls to action and their targets, title, headings, structured data and mobile layout match the pre-release version unless a change was intended.

Producer to change (or how to find it):
Compare the current output with the pre-release template, a backup or archived copies.
Name the producer of each difference (page builder template, theme, SEO plugin).

Approved or authorised change, and restrictions:
MA-2 covers fixing bugs that break existing behaviour.
New content, design or feature changes need Mia's written approval.

Cases that must pass:
A list of every difference, each marked intended or regression, with its producer.

Cases that must stay unaffected:
Pages not on the v2 template.

Recovery method:
Keep the pre-release template or settings export as the baseline.

Who verifies production, and how:
Ridgeline Web prepares the comparison. Mia reviews which differences were intended.
```

## 10. Open items and routes

**Open items:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Exact onset of the drop and how the service pages dropped out | Daily Search Console data by page for `/services/`, 20 Oct to 25 Nov 2026 | Mia Torres |
| Which component writes the noindex | Ridgeline's trace (section 9) | Sam Okafor |
| Whether a confirmed Google update overlaps the period | Search Status Dashboard entries with dates [D25] | Sam Okafor or Mia Torres |
| Manual actions or security issues | Screenshots of both reports | Mia Torres |
| Other v2 regressions | A2 comparison | Sam Okafor |
| Whether the service pages are in the sitemap, and which 6 sitemap URLs redirect | Sitemap file and crawl rows | Mia Torres or Sam Okafor |
| GA4 event definition and the gap with the quote log | Event setup, and an owner-authorised form test | Ridgeline Web, Mia Torres |
| Seasonal baseline for December review | Same-period 2025 data for `/services/` | Mia Torres |
| The 5 earlier noindex exclusions | Page indexing report example URLs | Mia Torres |
| Intended state of `/tag/` archives | Owner decision | Mia Torres |

**Routes:**

- **`/tag/` archive decision:** page or site architecture planning. Needs the 34 URLs, any clicks or impressions they get, and the business purpose.
- **Lead and call measurement:** measurement workflow. Needs the GA4 event definition, the quote log with dates, and a source field for phone quotes if Mia wants search calls counted.
- **Content quality of the service pages:** content workflow, only if the pages underperform after they are indexed again and A2 finds no regression.
- **Strategy:** no change to business priorities is indicated. A1 restores existing pages rather than opening new work.

**Work states:** A1 to A11 are all **Proposed**. None has been approved, implemented, technically verified, reprocessed or outcome reviewed. A1 and any bug fixes under A2 are already covered by MA-2, but nothing in the evidence shows they have been done.
