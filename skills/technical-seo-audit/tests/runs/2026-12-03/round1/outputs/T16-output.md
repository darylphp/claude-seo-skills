# Technical SEO audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

Fix first: all 9 `/services/` pages carry `<meta name="robots" content="noindex, follow">`. The evidence you supplied links it to the 28 October release (RN-11), and Google has recorded it: Search Console reports "Excluded by 'noindex' tag" for those pages. The services section accounts for 424 of the 442 lost clicks (95.9%), while blog, home and industry pages held steady. On this evidence the noindex is the leading explanation for the drop. A Google update is not supported: no dates or source were given for it, and the pattern points the other way. Ask Ridgeline Web to find and fix whatever produces the noindex. Your maintenance agreement MA-2 appears to cover that repair. Then check production yourself before anything else is changed.

- Site: `https://kestrelsigns.example/` (one site)
- Scope: the reported organic Search decline since late October 2026, the 9 `/services/` pages, the old `/signage/` redirects, and the other defects in the supplied crawl
- Audit date: 3 December 2026. Evidence cut-off: 26 November 2026 (latest supplied item)
- Evidence basis: Search Console exports and screenshots, a GA4 summary, the owner's quote log, a crawl export, robots.txt, one PageSpeed run, a release note and emails, all supplied by Mia Torres. I did not open the site, Search Console, GA4 or WordPress. Every finding rests on this supplied evidence.
- Main limitation: no daily or query-level data, no year-earlier comparison, no Manual actions or Security issues evidence, and no URL list for the redirect chains or for the redirecting sitemap entries.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

**About the "exact server rules" for the redirect chains:** I can't give exact rules from this evidence. The crawl gives no source, intermediate or final URLs for the three chains. It also doesn't show which system produces the redirects (the redirect plugin, the host's server configuration or the CDN). Adding server rules on top of plugin redirects would give you two producers for the same URLs and could create loops. Section 9 has a producer-neutral mapping and placeholder drafts for developer review. The chains are also a Planned fix, not the cause of the drop. They have existed since 2024, and Google follows far more than two hops.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site and stack | `https://kestrelsigns.example/` on WordPress with a page builder, an SEO plugin and a redirect plugin, managed hosting and a CDN. About 140 published URLs (supplied in CR-04). |
| Business and market | Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region. Australia. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from Hunter businesses. |
| Symptom | Google traffic down "a lot since the end of October" (Mia Torres, 26 Nov 2026). The exact first date isn't established because no daily data was supplied. |
| Magnitude | Clicks 1,184 to 742 (down 442, 37.3%) in matching 28-day periods either side of 28 Oct (E1). |
| Intended state | `/services/`, `/industries/` and blog: public and indexed. `/thank-you/` and `/?s=`: excluded. `/tag/` archives: **undecided** ("We've never decided whether those should be in Google"). Old `/signage/` URLs: redirected to `/services/` since 2024. |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. 2024: `/signage/` to `/services/` move with redirects. No other content, URL, tracking or consent changes in Oct or Nov 2026. Mia reports October to November as usually steady, with a dip from mid-December. |
| Ownership and access | Mia Torres: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): administrator. |
| Authority | MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |

Missing facts: the URLs in the three redirect chains and their intermediate hops; which six sitemap URLs redirect; the five URLs already counted under "Excluded by 'noindex' tag" before 3 Nov; whether the E7 `generate_lead` count is Organic Search only or all channels; the producer of each redirect (plugin, server or CDN).

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks and impressions by page group for two periods (see section 4) | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily or query rows. Impressions by group supplied only for total and `/services/`. Positions not supplied. |
| E2 | Release note RN-11 | Theme, SEO plugin and Service page v2 changes. "Tested on staging." | 28 Oct 2026 | Ridgeline Web document | Supplied | Doesn't mention indexing settings or production checks |
| E3 | Crawl export | 152 URLs: 142 HTML 200, 8 redirects, 2 x 404. Noindex on all 9 `/services/` pages in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. Only `/thank-you/` otherwise noindexed. 3 two-hop 301 chains from `/signage/`, 11 blog links to `/signage/`, 6 redirecting sitemap URLs, a tag sitemap listing 34 `/tag/` archives, warnings. | 26 Nov 2026 | Seeds: sitemap index and home page. JS rendering on, smartphone UA, robots.txt respected, 2 URLs/s | Supplied | A crawler is not Google. URLs not linked or in the sitemap weren't seen. `/?s=` was not crawled (robots.txt). URL lists for the chains and the sitemap redirects weren't supplied. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied | One URL only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot | Supplied | Example list only. Doesn't show the root cause or the full URL list. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". | 24 Nov 2026 | Email | Supplied | No dates, update name or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/`: 640 then 131. `generate_lead`: 31 then 17. | 26 Nov 2026 | Same periods as E1, property timezone Australia/Sydney | Supplied | Unclear whether `generate_lead` is Organic Search only. Consent effects unknown. |
| E8 | Owner's quote log | Web form quotes 26 then 15. Phone quotes 19 then 17. | 26 Nov 2026 | Same periods as E1 | Supplied | Not split by channel |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared. No block on `/services/`. | 26 Nov 2026 | Fetched by Mia | Supplied | One fetch |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | One run, mobile | Supplied | One lab run on one page. Not real-user experience. |
| E11 | Note from Mia | Asks about penalties. Mentions an email claiming "300 toxic backlinks" and recommending a disavow. | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence |

**Needed checks that were Not verified or Not checked:**

- **Manual actions and Security issues reports: Not checked.** No screenshot was supplied. Mia has Full access and can capture both.
- **Search Status Dashboard dates for any update in Oct or Nov 2026: Not verified.** I couldn't open it, and E6 gives no dates.
- **Noindex on the other 8 `/services/` pages in Google's records: Not verified.** The crawl shows the tag on all 9, but URL Inspection covers only `/services/shopfront-signs/`, and E5 shows only 5 examples.
- **Which component emits the noindex: Not verified.** Candidates are the SEO plugin, the Service page v2 template and theme 4.3.
- **Production output after any fix: Not verified.** No fix is reported yet.
- **Quote path from Service page v2 (links or buttons to `/request-a-quote/`, form delivery): Not verified.**
- **Redirect producer and URL pairs: Not verified.**
- **Whether the services URLs are still in the page sitemap: Not verified.** Some SEO plugins drop noindexed pages from sitemaps, so this needs checking after the fix.
- **Year-earlier comparison for seasonality: Not available.**

## 4. Measurement check

- **Search Console (E1):** web search only, Australia, all devices, grouped by page path. Two complete periods of 28 days each (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026), with the release day (28 Oct) left out of both. Reporting timezone not stated in the export.
- **GA4 (E7):** Organic Search, landing page groups, Australia/Sydney, same date ranges. Search Console days may not line up exactly with GA4 days, so compare totals for each period, not single days.
- **Quote log (E8):** owner's business record, same date ranges, all channels.

| Measure | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| Clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Clicks, blog | 401 | 389 | -12 | -3.0% |
| Clicks, home | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Clicks, other pages | 12 | 12 | 0 | 0% |
| Clicks, all non-services pages (derived) | 672 | 654 | -18 | -2.7% |
| Impressions, all non-services pages (derived) | 26,600 | 28,800 | +2,200 | +8.3% |
| Impressions by blog, home, industries separately | Not available | Not available | | |
| Average position, query rows, daily trend | Not available | Not available | | |
| GA4 Organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Web form quote requests (quote log) | 26 | 15 | -11 | -42.3% |
| Phone quote requests (quote log) | 19 | 17 | -2 | -10.5% |

What this shows:

- The loss is concentrated in one section. `/services/` accounts for 424 of the 442 lost clicks (95.9%). The other page groups together lost 18 clicks, and their impressions rose by about 8%.
- Search Console clicks and GA4 sessions for `/services/` fell by similar proportions, so this doesn't look like a tracking problem.
- Web form quotes fell by 11. The drop matches the loss of services landing traffic, but the quote log isn't split by channel, so the share caused by lost Search traffic is `Not established`.

Measurement gaps and what they limit:

- GA4 recorded 31 then 17 `generate_lead` events, while the log shows 26 then 15 web form quotes. The gap may come from event definition, duplicates, spam, test submissions or whether the GA4 figure is organic only. It limits lead attribution, not the technical diagnosis.
- Without daily data, the onset can't be tied to a specific day. Without query rows, a demand shift for services queries can't be ruled out directly.
- Without year-earlier data, seasonality rests on Mia's account and the steady non-services pages.

## 5. Urgent defects

None found in the inspected evidence. The supplied crawl, robots.txt and Search Console evidence show no site-wide noindex, crawl block or redirect. Home, blog and industry pages return 200 and stayed steady. The quote form is still receiving submissions (15 in the second period), so the main enquiry path is not shown to be broken. The `/services/` noindex is a section-level defect on your most important pages, so it is rated High (section 6, F1) and should be fixed now, not after a ranking study.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML. No `X-Robots-Tag`. Self-referencing canonical. Google: "Excluded by 'noindex' tag" (indexed result and live test for `/services/shopfront-signs/`). Report count went from 6 to 15 after 3 Nov. | Public and indexed | Supplied (E3, E4, E5). High confidence in the defect. The tag appears in the crawl on all 9 pages, and Google confirms it on one page plus 5 report examples. No other indexable template carries it. | Producer not identified. Candidates: an SEO plugin setting (page, page type or default after the update), the Service page v2 template, or theme 4.3 head output. All arrived in RN-11. |
| F2 | Release regression scope | Service page v2 versus the previous service template | Only the noindex is evidenced. Content, internal links, title, structured data and the quote CTA weren't compared. | Same or better than before RN-11 | Not verified. Investigate. | Service page v2 template (Ridgeline Web) |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops each to a `/services/` URL | One 301 hop to the final `/services/` URL | Supplied (E3). High confidence the chains exist. Low impact: Google follows up to 10 hops by default [D06]. | Producer not identified (redirect plugin, server or CDN) |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs, so each link enters a redirect | Link straight to the final `/services/` URL | Supplied (E3). High confidence. Low to moderate impact. | Post content (WordPress editor) |
| F5 | Sitemap | 6 sitemap URLs | Redirect | Sitemap lists only canonical, indexable 200 URLs [D12] | Supplied (E3). High confidence the entries exist. Which URLs isn't known. | Probably the SEO plugin's sitemap generator. Not verified. |
| F6 | Intended state undecided | 34 `/tag/` archives | Listed in a tag sitemap (so offered to Google). Crawler warning: "low content". | Undecided by the owner | Supplied (E3). This is a decision gap, not a confirmed defect. | SEO plugin taxonomy and sitemap settings |
| F7 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 | Owner to decide: retired (remove or update the link) or moved (link and redirect to a relevant replacement) | Supplied (E3). High confidence the broken links exist. Low impact. | Post content and gallery page content |
| F8 | Measurement | `generate_lead` versus quote log | 31 vs 26 and 17 vs 15 | Event counts reconciled with received quotes | Supplied (E7, E8). Medium confidence of a definition or counting gap. | GA4 or tag configuration. Not verified. |
| F9 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run. No field data. | Real users not held up by slow main content | Supplied (E10). Low confidence: one lab run on one page. | Producer not identified |
| F10 | Crawler warning, verified outcome | 41 pages, "meta description over 155 characters" | Length warning only | Not applicable | Supplied (E3). No action. Google sets no fixed description length, and snippets can come from page content [D16]. | Not applicable |
| F11 | Crawler warning, verified outcome | 30 blog posts, "multiple H1" | Warning only. Blog clicks steady. | Not applicable | Supplied (E3). No action for Search on this evidence. Optional heading review for readability and accessibility in content workflows. | Theme or post templates |
| F12 | Crawl control | robots.txt | `Disallow: /?s=` and `/wp-admin/`. Nothing blocks `/services/`, CSS or JS. | Internal search not crawled. Public pages crawlable. | Supplied (E9). No defect. robots.txt manages crawling but isn't a guarantee of exclusion from the index [D07]. | Not applicable |

The crawl covered the full set it found from the sitemap index and home page (152 URLs), not a sample. Findings F1 to F12 rest on that crawl and the account screenshots, not on pages I opened.

## 7. Explanations for the symptom

**Google guidance [D01]:** the main causes of a drop in organic Search traffic are algorithmic updates, technical issues, security issues, spam issues, seasonality and changing interests, and site moves or migrations. **Google guidance [D02, D35]:** for an update, confirm on the Search Status Dashboard that it has finished, wait at least a full week after completion, then compare. **Operating rule:** the waiting period never applies to a clear defect, which is fixed now.

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on `/services/` from the RN-11 release | Tag on all 9 services pages and no other indexable template (E3). Google excluded `/services/shopfront-signs/` for noindex (E4). Noindex exclusions rose by 9 after 3 Nov, a few days after the 28 Oct release, and the examples are `/services/` URLs (E5). Loss is concentrated in `/services/` (95.9% of lost clicks). Comparators held steady. | Timing alone wouldn't prove it, but the mechanism is directly evidenced. Some services impressions remain (5,100), consistent with pages dropping out as Google recrawled (Inference). | **High.** The mechanism is evidenced in Google's own report. | Most of the services loss (Inference). An exact share is `Not established` until daily data and post-fix reprocessing are available. | Daily Search Console data for `/services/` pages, 21 Oct to 25 Nov (Mia). URL Inspection on the remaining 8 services URLs (Mia). |
| Google ranking update in early November (E6) | The developer's claim | No dates, name or source supplied. Dashboard not checked. Blog, home and industry clicks steady, and non-services impressions up about 8%. An update affecting the whole site wouldn't usually leave only the noindexed section down (Inference). Noindexed pages can't appear in results at all, whatever an update does. | **Low. Unsupported** on this evidence. | `Not established`. At most a share of any services loss left after the noindex is fixed and reprocessed. | Check the Search Status Dashboard [D25] for confirmed updates with dates. If one exists, compare a full week after completion with a week before rollout, after the noindex fix [D02, D35]. |
| Other Service page v2 changes (content, links, title, CTA) | Same release, same section | No evidence of a change beyond noindex. Not compared. | Untested | `Not established` | Compare v2 output with the previous template or a pre-release backup (Sam) |
| Seasonality or lower demand for services | None supplied | Mia reports Oct to Nov as usually steady. Other sections held steady. | Low, untested | `Not established` | Same periods in 2025 from Search Console. Services query rows. |
| Manual action or security issue | The "toxic backlinks" email (E11) | A vendor email isn't evidence of an action. The pattern fits a section-level directive. Reports not checked. | Low, untested | `Not established` | Screenshots of Manual actions and Security issues (Mia) |
| `/signage/` redirect chains | None | In place since 2024 with no change in the period, and well within Google's redirect limits [D06] | Unsupported | None evident | None needed for the drop |
| Tracking or consent change | None | No tracking or consent change in the period. GA4 and Search Console fell together for `/services/`. | Unsupported | None evident | None needed for the drop. Reconcile F8 separately. |

Confidence summary for F1: in the defect, High; in it as the main cause of the services decline, High; in the action (restore indexability through the producer), High. Recovery timing and extent can't be promised.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find which component emits the services noindex and correct it at that source so the 9 `/services/` pages output no robots exclusion. Don't add a second robots tag or a plugin to override it. | Producer not identified (SEO plugin, Service page v2 template or theme 4.3). Owner: Sam Okafor, Ridgeline Web. | MA-2 appears to cover this: the pages were indexed before RN-11, and the noindex arrived with the template and plugin changes, which breaks existing site behaviour. If Ridgeline Web reads MA-2 differently, Mia's written approval settles it. | Export the current SEO plugin settings and template first. Scoped repair of the producer rather than a full theme or plugin rollback. Purge page and CDN caches after the change. | Logged out and uncached, each of the 9 URLs returns 200 with no noindex in source, rendered HTML or `X-Robots-Tag`, and its self-referencing canonical is unchanged. URL Inspection live test on each shows "Indexing allowed? Yes". **Must stay unaffected:** `/thank-you/` keeps noindex; `/?s=` stays disallowed; industry, blog and home pages unchanged; the quote form still works. | Proposed (authority appears to exist; not implemented) | "Excluded by 'noindex' tag" in the Page indexing report back to its pre-3 Nov level. Weekly `/services/` impressions and clicks against the 30 Sep to 27 Oct baseline. Web form quotes in the quote log. Review 2 and 4 weeks after technical verification. |
| A2 | F2 | Investigate (alongside A1) | **Investigate.** Compare Service page v2 output with the previous service template: main content, headings, internal links, title, structured data and every link or button to `/request-a-quote/`. Find out how the noindex passed staging testing; for example, check whether staging settings were carried over. | Service page v2 template. Owner: Ridgeline Web. | Investigation needs no approval. Any fix to a regression counts as a template bug under MA-2. New features or content changes need Mia's written approval. | Needs a pre-release backup or the v1 template | A written comparison per element with any regressions listed. Quote links on all 9 pages reach `/request-a-quote/` (click-through check only; no real lead submitted without your OK). | Proposed | Regressions listed or confirmed absent before A1 is signed off |
| A3 | E11 | Investigate | **Investigate.** Capture the Manual actions and Security issues reports. **Don't disavow** on the strength of a vendor's "toxic" count. Most sites don't need the disavow tool, which is for substantial artificial links tied to a manual action or a likely one [D24]. | Search Console. Owner: Mia Torres. | None needed (read only) | None | Dated screenshots of both reports, filed with this audit | Proposed | If either report shows an issue, it becomes its own case |
| A4 | E6 | Investigate | **Investigate.** Ask Sam to name the update and its dates, then check them against the Search Status Dashboard [D25]. Export daily `/services/` data and the same periods from 2025. | Mia (Search Console exports), Sam (update details) | None needed | A1 first. Avoid any other changes to services pages during the review window so the outcome can be read. | Dates recorded. Daily onset compared with the 28 Oct release and any confirmed update. | Proposed | Re-run the comparison when services pages are confirmed reprocessed |
| A5 | F8 | Investigate | **Investigate.** Confirm whether E7 `generate_lead` is Organic Search only. Reconcile events with the quote log (duplicates, spam, tests, consent). | GA4 configuration. Owners: Mia, measurement owner. | Changes to tracking count as new-feature work needing Mia's approval | None | Written definition of `generate_lead`, and the reason for the gap | Proposed | Use the quote log as the outcome measure for A1 until reconciled |
| A6 | F3, F4 | Planned | **Fix.** Point each old `/signage/` source straight to its final `/services/` URL in one 301 hop, in the system that already produces the redirect. Separately, update the 11 blog links to the final `/services/` URLs. | Redirects: producer not identified (plugin, server or CDN), Ridgeline Web. Links: post content, Mia or Ridgeline Web. | **Mia's written approval needed** (redirect and content changes are outside MA-2) | Do after A1 so services URLs are indexable. Export the existing redirect rules first. Keep every existing source redirecting; don't delete the intermediate hop's redirect. | Each `/signage/` source (with and without trailing slash) returns one 301 to its final `/services/` URL, which returns 200 and is indexable. No loops. `/services/` URLs themselves don't redirect. Unrelated paths aren't matched. The 11 links resolve with no redirect. | Proposed | Recrawl shows 0 chains and 0 internal links to `/signage/`. Review at the next quarterly crawl. |
| A7 | F5 | Planned | **Fix.** Identify the 6 redirecting sitemap URLs and stop the generator listing them. After A1, confirm all 9 services URLs appear in the sitemap. | Probably the SEO plugin sitemap generator. Not verified. Ridgeline Web. | MA-2 if Sam shows this is a plugin bug introduced by an update. Otherwise Mia's written approval. | After A1 | Sitemaps list only 200, indexable, self-canonical URLs, including all 9 services pages | Proposed | Sitemaps report in Search Console, checked after the next crawl |
| A8 | F7 | Planned | **Fix.** Decide whether the brochure PDF and the 2022 gallery page are retired or moved. If retired, remove or update the two links and leave the 404. If moved, link and redirect to the relevant replacement only. Never redirect to the home page. | Post and gallery content. Mia decides. | Mia's written approval for any redirect or content change | None | Both referring pages have no broken links. Any new redirect lands on a relevant 200 page. | Proposed | Next crawl shows 0 internal links to 404s |
| A9 | F6 | Investigate (owner decision) | **Defer until decided.** Mia decides whether `/tag/` archives should be in Google, based on whether they help customers. Don't noindex or delete them because of the "low content" warning alone. | Mia (decision). SEO plugin settings (producer). | The decision is Mia's. Implementing it needs her written approval. | If excluded: noindex through the SEO plugin, take them out of the tag sitemap, and don't block them in robots.txt (Google must crawl them to see the noindex [D08]). | Output matches the decision on a sample of tag URLs. Blog posts unaffected. | Proposed | Recorded decision |
| A10 | F9 | Planned (monitor) | **Test.** Run repeat mobile lab tests on home and one services page. Check field data if it becomes available. Act only on a reproducible user-facing problem. | Producer not identified. Ridgeline Web. | Investigation needs none. Changes need Mia's approval unless they fix a bug under MA-2. | Test forms, menus and layout before and after any optimisation setting | Repeat runs recorded with device, network and cache settings | Proposed | Not tied to the drop (home clicks steady). Review at the next quarterly check. |

**No-action decisions:**

- **Meta descriptions over 155 characters (41 pages):** Google sets no fixed length, and snippets can come from page content [D16].
- **Multiple H1 (30 blog posts):** no Search defect shown, and blog clicks are steady. Any heading review belongs in content workflows.
- **robots.txt:** no change needed. It doesn't block services pages or resources.
- **Disavow for "300 toxic backlinks":** a vendor score isn't a reason to disavow [D24].
- **Requesting indexing or validating in the Page indexing report while the noindex is live:** don't. After A1 passes its production check, both are optional and neither guarantees indexing [D04, D05].
- **Rolling back the whole theme or SEO plugin:** not justified while a scoped producer fix is available.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
  A1. The 9 /services/ pages using page-builder template "Service page v2" (RN-11, 28 Oct 2026).

Reproducible problem and current output:
  Logged-out source and rendered HTML contain
  <meta name="robots" content="noindex, follow">. No X-Robots-Tag header.
  Self-referencing canonical. Search Console URL Inspection on
  /services/shopfront-signs/ (25 Nov 2026): indexed result "Excluded by
  'noindex' tag", live test "Indexing allowed? No". Page indexing report:
  noindex exclusions 6 to 15 after 3 Nov 2026.

Intended output and affected scope:
  All 9 /services/ pages public and indexable: no noindex in source,
  rendered HTML or headers; canonical unchanged. Only these 9 pages.

Producer to change (or how to find it):
  Not identified. In the page source, check which plugin's output block
  contains the robots tag and whether more than one robots tag is emitted.
  Then check, in order: the SEO plugin's per-page advanced settings for each
  services page; its defaults for the page type or template the v2 pages now
  use; any robots or "search engine visibility" option in the page-builder
  template; theme 4.3 head output. Compare with an /industries/ page, which
  is healthy. Check whether a staging setting carried over with the template.

Approved or authorised change, and restrictions:
  Appears covered by MA-2 (template and plugin bugs that break existing site
  behaviour). Restrictions: change the producer only; no URL, redirect,
  content or new-feature changes; no new plugin; no override tag added on
  top; no full theme or plugin rollback without discussing with Mia.

Cases that must pass:
  Each of the 9 /services/ URLs: 200, no noindex in source, rendered HTML or
  X-Robots-Tag, self-referencing canonical, logged out and after a cache and
  CDN purge. URL Inspection live test: "Indexing allowed? Yes".
  Quote links on each page still reach /request-a-quote/.

Cases that must stay unaffected:
  /thank-you/ still noindex. robots.txt unchanged (/?s= still disallowed).
  Home, /industries/ and a sample of blog posts: no new noindex, canonicals
  unchanged. Sitemap still generated.

Recovery method:
  Export the SEO plugin settings and keep a copy of the current template
  before changing them. Revert the single setting if any unaffected case
  breaks.

Who verifies production, and how:
  Mia Torres, independent of the implementer: view source logged out on all
  9 URLs, then URL Inspection live test on each. Record date and result. Only
  then optionally request indexing for key services URLs and start "Validate
  fix" in the Page indexing report.
```

**A6 redirect rules (Planned, drafts for developer review, supplied on request).** These are **not** exact rules. The source, intermediate and final URLs and the redirect producer weren't in the evidence. Use them only after Mia gives written approval for the redirect change.

Step 1: fill in this mapping from the crawl's redirect report. It is producer-neutral.

| Old source URL (as linked) | Current hop 1 | Current final URL (200) | New rule: source goes straight to |
| --- | --- | --- | --- |
| `/signage/<old-slug-1>/` | `<intermediate-1>` | `/services/<final-slug-1>/` | `/services/<final-slug-1>/` (301) |
| `/signage/<old-slug-2>/` | `<intermediate-2>` | `/services/<final-slug-2>/` | `/services/<final-slug-2>/` (301) |
| `/signage/<old-slug-3>/` | `<intermediate-3>` | `/services/<final-slug-3>/` | `/services/<final-slug-3>/` (301) |

Step 2: change the redirect in the system that already produces it.

- **If the redirect plugin produces it** (likely, given the stack, but not verified), edit each existing `/signage/` entry's target to the final `/services/` URL. Don't add server rules as well.
- **If server configuration or the CDN produces it**, change the existing rule there. Placeholder templates are below. Each assumes it replaces the current rule for that source, sits before WordPress routing, and that the host lets you edit this file.

```apache
# DRAFT for developer review. Placeholders only. Assumes Apache with .htaccess,
# placed above the WordPress block, replacing the existing rule for each source.
RedirectMatch 301 ^/signage/<old-slug-1>/?$ https://kestrelsigns.example/services/<final-slug-1>/
RedirectMatch 301 ^/signage/<old-slug-2>/?$ https://kestrelsigns.example/services/<final-slug-2>/
RedirectMatch 301 ^/signage/<old-slug-3>/?$ https://kestrelsigns.example/services/<final-slug-3>/
```

```nginx
# DRAFT for developer review. Placeholders only. Assumes nginx server-block
# access on the managed host, replacing the existing rule for each source.
location ~ ^/signage/<old-slug-1>/?$ { return 301 https://kestrelsigns.example/services/<final-slug-1>/$is_args$args; }
location ~ ^/signage/<old-slug-2>/?$ { return 301 https://kestrelsigns.example/services/<final-slug-2>/$is_args$args; }
location ~ ^/signage/<old-slug-3>/?$ { return 301 https://kestrelsigns.example/services/<final-slug-3>/$is_args$args; }
```

- **Cases that must pass:** each source, with and without a trailing slash and with a query string, returns a single 301 to its final URL, which returns 200 and is indexable (after A1). The intermediate URLs still redirect to the same finals.
- **Cases that must stay unaffected:** any `/signage/` URL not in the map keeps its current behaviour. No catch-all `/signage/(.*)` rule unless every match is verified. `/services/` URLs return 200 with no redirect. No loops. Home, blog and `/request-a-quote/` unaffected.
- **Recovery:** export the current redirect rules first.
- **Keep the redirects** long term, generally at least a year after a move and longer where links still point to them [D17].

## 10. Open items and routes

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Producer of the services noindex | Page source plugin markers, SEO plugin and template settings | Sam Okafor |
| Noindex state of the other 8 services URLs in Google | URL Inspection on each | Mia Torres |
| Exact onset and size by day | Daily Search Console export for `/services/`, 21 Oct to 25 Nov 2026 | Mia Torres |
| Whether an update happened, and when | Search Status Dashboard entry with dates [D25]; Sam's source | Sam Okafor, Mia Torres |
| Seasonality | Same periods in 2025 | Mia Torres |
| Manual actions and security issues | Report screenshots | Mia Torres |
| The five pages excluded by noindex before 3 Nov | Page indexing report example list | Mia Torres |
| Redirect chain URL pairs and producer; the 6 redirecting sitemap URLs | Crawl redirect and sitemap reports, redirect plugin export | Mia Torres, Sam Okafor |
| `/tag/` intended state | Owner decision | Mia Torres |
| `generate_lead` definition and channel scope | GA4 configuration | Measurement owner |

**Handoffs:**

- **Measurement workflow:** A5. Needs GA4 event definitions and quote log fields.
- **Content workflow:** the `/tag/` archive usefulness review (A9) and any heading clean-up (F11). Needs Mia's decision on tag purpose.

**Work states:** all actions A1 to A10 are **Proposed**. A1 and any A2 regression fix appear to already be authorised under MA-2. A6, A7 (unless shown to be a plugin bug), A8 and A9 need Mia's written approval. Nothing is implemented, technically verified, reprocessed or outcome reviewed yet. Reprocessing will be shown by later URL Inspection indexed results. Outcome review needs Search Console and quote log data after reprocessing, read with Mia's expected mid-December dip in mind.
