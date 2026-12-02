# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

All nine service pages have carried a `noindex` directive since the 28 October release (RN-11), and Google's own record for the inspected service page shows it as "Excluded by 'noindex' tag". The `/services/` section accounts for 424 of the 442 lost Search clicks, while the blog, home page and industry pages held steady. Fix this first: Ridgeline Web should remove the unintended `noindex` at its source under the existing maintenance agreement, then verify it in production and in URL Inspection. The supplied evidence does not support a Google update as the main explanation. For the Christmas closure, use neither `noindex` nor a three-week 503. Keep the site online and add a visible closure notice.

- **Site and scope:** `https://kestrelsigns.example/`, all sections, with focus on the nine `/services/` pages and the quote path.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026 (latest supplied item).
- **Evidence basis:** supplied Search Console export and screenshots, a supplied crawl export, GA4 summary, the owner's quote log, robots.txt as fetched by Mia, one PageSpeed run, a release note and emails. I did not open the site, Search Console, GA4 or WordPress myself. Everything below is Supplied evidence or inference from it.
- **Main limitation:** I had no daily Search Console data, query rows, year-on-year data, Manual actions or Security issues screenshots, or the template's pre-release output. Without them I cannot date the onset precisely or say exactly how much of the drop each cause explains.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

**Christmas closure, short answer:** do not noindex the site, and do not return 503 for three weeks. Google's guidance is to keep a temporarily closed business online with reduced functionality. A 503 is only for a day or two if disabling the site is unavoidable, and noindex (like 403, 404, 410 or robots.txt blocks) removes URLs from Search [D30]. The smaller and safer option here is to keep every page live with a 200 status and add a clear notice: closure dates, when quotes will be answered, and what to expect from the form and phone. Robots.txt must keep returning normally and must not return 503 [D30]. Details are in action A6.

## 2. Case record

| Field | Record |
| --- | --- |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery and `/request-a-quote/` (CR-04). |
| Business and market | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from Hunter businesses. |
| Symptom | Fewer Google clicks "since the end of October", reported by Mia Torres on 26 Nov 2026. Totals: 1,184 then 742 clicks over two 28-day periods (E1). |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: undecided by the owner. |
| Change history | 28 Oct 2026: theme 4.2 to 4.3, SEO plugin updated, new page-builder template "Service page v2" applied to all 9 `/services/` pages (RN-11, "Tested on staging"). 2024: `/signage/` to `/services/` move with redirects. No other content, URL, tracking or consent changes in October or November 2026. Usually steady October to November, with a dip from mid-December. |
| Owner, implementer, approver | Owner and approver: Mia Torres, marketing coordinator (Search Console Full user, GA4 viewer, WordPress Editor). Implementer: Sam Okafor, Ridgeline Web (WordPress administrator). |
| Standing authority | MA-2 (1 July 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |
| Missing facts | Daily and query-level Search Console data; same period in 2025; the template's output before 28 Oct; which component emits the `noindex`; the intended state of `/tag/` archives; which six sitemap URLs redirect; Manual actions and Security issues report state; Ridgeline Web's availability over the closure. |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900. `/services/` clicks 512 then 88, impressions 14,600 then 5,100. Blog, home, industries and other pages roughly flat. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia. | Supplied | No daily data, no query rows, no impressions for groups other than `/services/`, export timezone not stated. |
| E2 | Release note RN-11 | Theme and SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging". No mention of indexing settings. | 28 Oct 2026 | Ridgeline Web | Supplied | Does not list settings changed or show production checks. |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages: 200, `<meta name="robots" content="noindex, follow">` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. No other noindex except `/thank-you/`. Three two-hop 301 chains from `/signage/`; 11 blog links to `/signage/`; 6 sitemap URLs redirect; 34 `/tag/` archives in a tag sitemap; two 404s; tool warnings. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s. Supplied by Mia. | Supplied | A crawler is not Google. Count does not reconcile cleanly with the stated inventory (see F12). |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Screenshots, indexed result and live test. Supplied by Mia. | Supplied | One URL only. The other eight are not individually inspected. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026; examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot. Supplied by Mia. | Supplied | Example list is not complete [D05]. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". | 24 Nov 2026 | Email | Supplied | No dates, no source, no site evidence. Forum discussion is not corroboration. |
| E7 | GA4 summary | Organic sessions landing on `/services/`: 640 then 131. Quote form `generate_lead` events: 31 then 17. | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1. Supplied by Mia. | Supplied | Event definition and channel scope of the event count not shown. |
| E8 | Owner's quote log | Web form quote requests 26 then 15; phone quotes 19 then 17. | 26 Nov 2026 | Business record, same periods | Supplied | All channels; no source attribution. |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared. | 26 Nov 2026 | Fetched by Mia | Supplied | Status code and headers of the robots.txt response not shown. |
| E10 | PageSpeed Insights | Home page, mobile, lab LCP 4.1 s, CLS 0.02. No field data. | 26 Nov 2026 | One run | Supplied | One lab run on one page. Not real-user data. |
| E11 | Note from Mia | Third-party email claiming "300 toxic backlinks" and a need to disavow. | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence supplied. |

**Needed checks that are Not verified or Not checked**

- **Manual actions and Security issues reports:** Not checked. No screenshot was supplied [D22, D36].
- **Search Status Dashboard dates for any November 2026 update:** Not checked. I could not open it in this audit, and E6 gives no dates [D25].
- **Which component emits the `noindex`:** Not verified. E3 shows it is in the HTML, not an HTTP header.
- **Index state of the other eight service pages in Google's record:** Not verified individually. E5 shows five examples.
- **Service page v2 output beyond robots and canonical (title, main content, internal links, quote and phone calls to action, structured data):** Not verified.
- **Quote form and phone link behaviour on service pages:** Not verified directly. E7 and E8 show submissions still arriving.
- **Google-selected canonical for service pages:** Not verified. The inspected URL is not indexed.
- **Whether `/tag/` or `/?s=` URLs are in Google's index:** Not verified.

## 4. Measurement check

- **Search Console (E1):** web search only, country Australia, all devices. Two complete 28-day periods with the same weekday mix (Wednesday 30 Sep to Tuesday 27 Oct, and Thursday 29 Oct to Wednesday 25 Nov). The release day, 28 Oct, sits in neither period. The page-group clicks add up to the stated totals in both periods. The export does not state its timezone. GA4 uses Australia/Sydney, so day boundaries may not line up exactly, but over 28 days the effect is small.
- **GA4 (E7):** Organic Search, Australia/Sydney, same periods.
- **Quote log (E8):** business record, same periods, all channels.

| Measure | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| Search clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Search impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Search clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Search impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Search clicks, all other pages | 672 | 654 | -18 | -2.7% |
| Search impressions, all other pages (derived) | 26,600 | 28,800 | +2,200 | +8.3% |
| Search clicks, blog | 401 | 389 | -12 | -3.0% |
| Search clicks, home | 238 | 231 | -7 | -2.9% |
| Search clicks, `/industries/` | 21 | 22 | +1 | small count |
| Search clicks, other pages | 12 | 12 | 0 | 0% |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 quote form `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Web form quote requests (owner's log, all channels) | 26 | 15 | -11 | -42.3% |
| Phone quotes (owner's log, all channels) | 19 | 17 | -2 | -10.5% |
| Daily clicks and impressions | Not available | Not available | | |
| Query-level data | Not available | Not available | | |
| Same periods in 2025 | Not available | Not available | | |
| Qualified leads and sales | Not available | Not available | | |

**What the measures show:** the loss is concentrated in one section. `/services/` lost more impressions (9,500) than the whole site did (7,300), so impressions for everything else rose. Search Console clicks and GA4 sessions fell in the same section by similar proportions, which makes a tracking fault an unlikely explanation for the Search decline.

**Measurement gaps and what they limit**

- **No daily data:** the onset cannot be dated more precisely than the period split, and the residual 88 service clicks cannot be assigned to the days before Google recrawled each page. This limits any statement about exact share or timing.
- **No 2025 data:** seasonality cannot be ruled out with data. Mia's report of a usually steady October to November is supporting context, not a measurement.
- **GA4 events against the quote log:** GA4 recorded 31 then 17 `generate_lead` events for organic traffic, while the owner's log shows 26 then 15 web form requests from all channels. If the GA4 figure is organic-only, it is higher than the total of real requests. That points to a counting difference (duplicate firing, spam or test submissions, or a different event definition), not necessarily a defect. Until it is reconciled, use the quote log, not GA4 events, as the lead measure. The fall in web form requests (-11) is consistent with fewer service-page visits, but the log has no source field, so the share caused by Search is `Not established`.

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered the supplied crawl of 152 URLs (status, directives, canonicals, redirects, sitemap), one URL Inspection, the Page indexing report screenshot, robots.txt and the lead records. The site responds, robots.txt allows crawling of public pages, no site-wide `noindex` or block appears, and quote requests are still arriving (E8). The service-page `noindex` affects one section, not the whole site, so it is rated High rather than Urgent. Because those are the main commercial pages, it is still first in the fix order and should not wait for any update analysis.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML on all 9; no `X-Robots-Tag`. Google's indexed result for `/services/shopfront-signs/` says "Excluded by 'noindex' tag"; live test says indexing not allowed. "Excluded by noindex" count rose by 9 after 3 Nov. | Public and indexed | Supplied (E3, E4, E5). High. **Google guidance [D08]:** a meta robots noindex keeps a page out of Google once Google crawls it. **[D11]:** with noindex in the original HTML, Google may skip rendering, so a JavaScript removal may not work. | Producer not identified. Candidates: a robots setting saved in the Service page v2 template or its pages, an SEO plugin default changed by the update, or theme 4.3 output for that template. A staging-only setting carried into production is a lead, given "Tested on staging". Owner: Ridgeline Web. |
| F2 | Template output | Service page v2 on all 9 `/services/` pages | Only robots and canonical output are evidenced. Title, main content, internal links, quote and phone calls to action, structured data and mobile layout compared with the previous template: Not verified. | Same or better content, links and customer path as before 28 Oct | Not verified. Confidence in any further defect: Low (no evidence either way). | Page builder template, theme 4.3. Owner: Ridgeline Web. |
| F3 | Redirects | Three old `/signage/` URLs | Two 301 hops each before reaching the `/services/` URL | One 301 hop to the final URL | Supplied (E3). High that the chains exist; low impact. **Google guidance [D06, D17]:** Google follows up to 10 hops, and old URLs should redirect straight to their final destination. | Redirect plugin likely, server or CDN rules possible. Producer not identified. |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect | Link to the final `/services/` URLs | Supplied (E3). High; low impact. **Google guidance [D09]:** link internally to the canonical URL. | Post content in WordPress |
| F5 | Sitemap | Six sitemap URLs (not named in E3) | Listed URLs redirect | Sitemap lists canonical, indexable URLs | Supplied (E3). Medium (URLs not identified). **Google guidance [D12]:** a sitemap should list the canonical URLs you want shown; it is a hint only. | SEO plugin sitemap generator likely. Producer not identified. |
| F6 | Index scope | 34 `/tag/` archives in a tag sitemap | Included in sitemap; crawler warning "low content" | Undecided by the owner | Supplied (E3). The defect is not established, because the intended state is undecided. The warning is a lead, not a finding. | SEO plugin (sitemap and archive settings), theme archive template |
| F7 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 | Working link to current content, or the link removed if the content is retired | Supplied (E3). High; low impact. **Google guidance [D06]:** a 404 is acceptable for content that is deliberately gone. | Post content and gallery page content |
| F8 | Measurement | GA4 `generate_lead` against quote log | GA4 organic events exceed all-channel logged web requests | Event counts reconcile with stored and received requests, or the difference is explained | Supplied (E7, E8). Medium. | GA4 or tag configuration. Producer not identified. |
| F9 | Tool warning | 41 pages, "meta description over 155 characters" | Length warning | Descriptions that summarise the page | Supplied (E3). Not a defect. **Google guidance [D16]:** no fixed length limit, and snippets may come from page content. | SEO plugin fields |
| F10 | Tool warning | 30 blog posts, "multiple H1" | Heading warning | Clear heading structure | Supplied (E3). Not established as a defect; blog clicks are stable. Sample not inspected. | Post content or theme |
| F11 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run, no field data | Usable, stable pages on mobile | Supplied (E10). Low (one lab run). **Google guidance [D14]:** Core Web Vitals are used by ranking systems, but good scores do not guarantee rankings. Home clicks are stable. | Theme, page builder, hosting or CDN. Producer not identified. |
| F12 | Inventory | Whole site | Crawl found 142 HTML pages returning 200. The stated inventory is about 140 published URLs plus 34 tag archives. | Crawl and CMS inventory reconcile | Supplied (E3, CR-04). Low. Either the inventory figure is approximate or some URLs were not reached. | Not applicable (data check) |
| F13 | Crawl controls | robots.txt and `/thank-you/` | `/?s=` disallowed; `/thank-you/` noindexed; public sections allowed | Excluded as intended | Supplied (E3, E9). No defect. **Google guidance [D07]:** robots.txt controls crawling, not indexing. | Not applicable |
| F14 | Links and penalties claim | Whole site | A third-party email claims "300 toxic backlinks". No Manual actions or Security issues evidence. | No manual action or security issue | Not checked. **Google guidance [D24]:** most sites do not need the disavow tool. A vendor's "toxic" label is not evidence of an action. | Not applicable |

The crawl findings cover the crawled set only (152 URLs under the E3 settings). Only one service URL has a Google inspection. The other eight are covered by the crawl and by the Page indexing report examples.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended `noindex` on service pages from the RN-11 release | All 9 service pages carry noindex in source (E3). Google's record shows the inspected service page excluded for that reason, last crawled 12 Nov (E4). "Excluded by noindex" rose by 9 after 3 Nov (E5). The loss is confined to `/services/`, and impressions for other pages rose (E1). GA4 sessions to `/services/` fell by a similar share (E7). | The exact onset per URL is unknown without daily data. Only one URL has a full inspection. | High for the `/services/` decline. The defect is directly evidenced in both the crawl and Google's own record; this does not rest on timing. | Most of it: 424 of the 442 lost clicks are in `/services/`. The exact share is `Not established` without daily data. | Daily clicks and impressions for `/services/` against other groups from 20 Oct; URL Inspection on the other eight service URLs. |
| Google ranking update in early November | Sam's email (E6). | No dates or source. A ranking update cannot produce "Excluded by 'noindex' tag". Blog, home and industry pages are stable, and impressions outside `/services/` rose. | Low. Unsupported by the supplied evidence. | `Not established`. It could only explain a residual effect after the noindex is fixed. | Record any confirmed update dates from the Search Status Dashboard [D25]. If one overlaps, compare after the noindex fix and after the update finishes, as Google describes [D02, D35]. |
| Other Service page v2 changes (content, links, titles, calls to action) | The template changed on the same pages. | No evidence of any such change. The noindex alone accounts for exclusion. | Untested | `Not established`. | Compare v2 output with the previous template on 2 or 3 service pages (A2). |
| Seasonality or falling demand | None in the data. | Mia reports October to November is usually steady. Other sections are stable, and only one offer group fell. | Low | `Not established` | Same periods in 2025 by page group, if available. |
| Tracking or attribution change | None | No tracking or consent changes (CR-04). Search Console and GA4 fall together in the same section. | Low. Unsupported. | Small at most | None needed for the Search decline. Reconcile the lead counts separately (A5). |
| Manual action, security issue or link problem | Third-party "toxic backlinks" email (E11). | Section-limited pattern matching a directly evidenced defect. A vendor's "toxic" label is not evidence of an action. | Untested. Reports Not checked. | `Not established` | Mia to screenshot the Manual actions and Security issues reports [D22, D36]. |
| Old `/signage/` redirects | Chains exist (E3). | Unchanged since 2024; Google follows them [D06]. | Low | Negligible | None for the drop. Tidy under A7. |

Confidence summary: the defect (F1) is High. The cause of the `/services/` decline is High for the noindex as the main driver, with its exact share `Not established`. The repair (A1) is High.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | Fix: remove the unintended `noindex` from all 9 service pages at the component that emits it, in the server-delivered HTML. Repair the producer, not each page by hand, unless it is a per-page setting. | Producer not identified (template, SEO plugin or theme). Owner: Sam Okafor, Ridgeline Web. | Existing: MA-2 covers it, because the noindex is a template or plugin bug that breaks existing site behaviour (the pages were indexable before 28 Oct). No new approval step. A full theme or template rollback is wider than this repair and would change visible content, so agree it with Mia in writing first. | Export the current template and SEO plugin settings before the change. Prefer a scoped repair to a full rollback [drop diagnosis s5]. Purge page and CDN caches after the change. Deploy and verify before the Christmas closure. | All 9 `/services/` URLs return 200 with no `noindex` in source HTML, rendered HTML or `X-Robots-Tag`, logged out, on mobile, after cache purge. Self-referencing canonicals unchanged. `/thank-you/` still noindex. `/?s=` still disallowed. Home, blog and industry pages still indexable. URL Inspection live test on at least 3 service URLs shows indexing allowed. | Proposed (authorised under MA-2, not yet implemented) | Reprocessed when indexed inspection shows the service URLs on Google. Outcome: `/services/` clicks, impressions and quote log entries against the 30 Sep to 27 Oct baseline and the same weeks of 2025, allowing for the mid-December dip and the closure. Review 4 weeks after technical verification, and again in late January. No recovery timing can be promised. |
| A2 | F2 | Investigate | Compare Service page v2 output with the previous template on a failing service page and one healthy comparator: title, main content, internal links, quote and phone links, structured data, mobile layout. | Ridgeline Web | Inspection: none needed. Any content change found: Mia's written approval. A broken existing function (for example a dead quote link): MA-2. | Needs the pre-release template or a backup. Do with A1 so one release covers both. | A written before and after comparison for the sampled pages, with differences listed | Proposed | Trigger: any lost content, link or call to action becomes its own fix. |
| A6 | Christmas closure | Planned (deadline before mid-December) | Keep the whole site online with 200 responses. Add a visible closure notice (dates, reopening date, when quotes will be answered). Update the quote form confirmation and auto-reply text to match. No noindex, no site-wide 503, no robots.txt changes [D30]. | Decision: Mia. Implementation: Ridgeline Web or Mia (Editor). | Needed: Mia's written approval (content or new feature change). | Must not reintroduce noindex or change templates beyond the notice. Remove the notice on reopening. Confirm who at Ridgeline Web can respond during the closure if something breaks. | During closure: home, service pages and robots.txt return 200; no new noindex anywhere; the form submits and the confirmation shows the closure message; the notice is visible on mobile. After reopening: notice removed. | Proposed | Quote log entries received during the closure and answered after reopening. Review on reopening. |
| A7 | F3 | Planned | Change the three chained `/signage/` redirects to go straight to their final `/services/` URLs. Keep all old redirects in place. | Redirect plugin likely. Ridgeline Web. | Needed: Mia's written approval (redirect change). | Do after A1, so destinations are indexable. Export the rule set first; restore it if anything breaks. | Each of the 3 old URLs returns one 301 to its final 200, indexable `/services/` URL. Other redirects unchanged. A URL the rules must not match still behaves as before. | Proposed | Crawl shows no chains. Check at the next crawl. |
| A8 | F4 | Planned | Update the 11 blog links to point straight to the final `/services/` URLs. | Post content. Mia (Editor) or Ridgeline Web. | Needed: Mia's written approval (content change). Mia can approve and make it herself. | After A1. Low risk; reversible through post revisions. | Recrawl shows no internal links to `/signage/` URLs | Proposed | Check at the next crawl. |
| A9 | F5 | Planned | Identify the six redirecting sitemap URLs, find why the generator lists them, and correct the source so the sitemap lists only canonical, indexable URLs. | SEO plugin sitemap generator likely. Ridgeline Web. | If it is a plugin bug: MA-2. If it is a configuration choice (for example which content types are included): Mia's written approval. | Export the plugin settings first. | Sitemap index lists no redirecting, noindexed or 404 URLs, and does list all 9 service pages once A1 is verified | Proposed | Check at the next crawl. |
| A10 | F7 | Planned | Fix the two broken internal links. Point them to current equivalent content if it exists; otherwise remove the link. Leave the 404s if the content is retired. Do not redirect them to the home page [D17]. | Post and gallery content. Mia or Ridgeline Web. | Needed: Mia's written approval (content). | None | Recrawl shows no internal links to 404 URLs | Proposed | Check at the next crawl. |
| A3 | F14 | Investigate | Screenshot the Manual actions and Security issues reports and supply them. Take no disavow action based on the email. | Mia (Search Console Full user) | None needed | None | Screenshots supplied with property and date | Proposed | If either report shows an issue, it becomes its own case. |
| A4 | Section 7 | Investigate | Export daily Search Console data by page group from 1 Oct, the `/services/` query rows, and the same periods in 2025 if available. Record any confirmed update dates from the Search Status Dashboard. | Mia (Search Console); Sam or Mia (Dashboard) | None needed | None | Exports supplied with filters and dates | Proposed | Use them to date the onset and to set the outcome baseline for A1. |
| A5 | F8 | Investigate | Reconcile GA4 `generate_lead` events with stored and received quote requests (event definition, duplicate firing, spam or test submissions, channel scope). Route to a measurement workflow. Do not submit real leads to test. | GA4 or tag configuration. Owner: whoever manages GA4 (Mia is a viewer only). | Measurement changes: Mia's written approval | None | A documented explanation of the difference, or a corrected event that matches stored submissions | Proposed | Until resolved, report leads from the quote log. |
| A11 | F6 | Investigate | Mia decides the intended state of `/tag/` archives: do they help customers find related work, and do they get any Search clicks? Then align sitemap inclusion and directives with that decision. Do not noindex or delete them because of the crawler warning. | Decision: Mia. Implementation: Ridgeline Web. | Needed: Mia's written decision and approval | Do after A1, in a separate release, so the A1 outcome can be read cleanly. | Tag archives' sitemap presence and directives match the recorded decision | Proposed | Review after the decision. |
| A12 | F12 | Investigate | Compare a CMS export of published URLs with the crawl list to find anything the crawl missed | Mia or Ridgeline Web | None needed | None | Unmatched URLs listed with a reason | Proposed | Before the next full crawl |
| A13 | Process | Planned | Add a production indexability check to Ridgeline Web's release process: robots directives, canonical and status on a sample of each changed template, after cache purge. | Ridgeline Web | Agree with Mia (process change, no site change) | None | The next release note records the production check | Proposed | Next release |

**No-action decisions**

- **F9, meta description length (41 pages):** no action. Google sets no fixed length, and snippets can come from page content [D16]. Trigger: improve individual descriptions only if a content review finds them inaccurate or unhelpful.
- **F10, multiple H1 (30 blog posts):** no action from the warning. Blog clicks are stable, and no sample shows a problem for readers. Trigger: a content or accessibility review that finds confusing headings.
- **F11, home page lab LCP:** no action now. One lab run with no field data, and home clicks are stable. Trigger: repeat runs on the home page and one service page after A1. Brief a bounded change if the quote path is slow or unstable for real users. No speed change should be expected to move rankings [D14].
- **F13, robots.txt and `/thank-you/`:** no action. Both work as intended. Trigger: if Search Console shows `/?s=` URLs indexed, review how they are excluded [D07].
- **F14, disavow:** no action. Most sites do not need the disavow tool. A vendor's "toxic" count is not a reason to use it [D24].
- **Old `/signage/` redirects:** keep them. Remove nothing [D17].
- **Waiting for an update to finish before fixing:** not applicable. The waiting period in Google's update guidance does not apply to a clear defect like F1.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" page-builder template (example: https://kestrelsigns.example/services/shopfront-signs/).

Reproducible problem and current output:
Since RN-11 (28 Oct 2026), each service page returns 200 with
<meta name="robots" content="noindex, follow"> in the source HTML and the rendered HTML.
No X-Robots-Tag header. Canonical is self-referencing. Search Console URL Inspection
(25 Nov 2026) shows the indexed result "Excluded by 'noindex' tag" and a live test of
"Indexing allowed? No". No other template emits noindex apart from /thank-you/ (crawl, 26 Nov 2026).

Intended output and affected scope:
All 9 /services/ pages public and indexable: no noindex in source HTML, rendered HTML or headers.
Scope is the 9 service pages only.

Producer to change (or how to find it):
Not identified. Check, in this order: (1) the robots or "search visibility" setting saved in
the Service page v2 template and on each service page in the SEO plugin; (2) SEO plugin
defaults for the content type or template after the update; (3) theme 4.3 output for the
template; (4) any staging-only setting carried into production. View source to see which
component outputs the tag (plugins often mark their output with HTML comments), and confirm
only one robots meta tag remains. Fix in the server-delivered HTML. Removing it with
JavaScript may not work because Google may skip rendering a page with noindex in the
original HTML [D11].

Approved or authorised change, and restrictions:
Authorised under MA-2 (template and plugin bugs that break existing site behaviour).
Restrictions: no URL, redirect or content changes; no full theme or template rollback without
Mia's written agreement; no "instant indexing" plugin or Indexing API use [D29]; do not request
indexing until production output is verified.

Cases that must pass:
All 9 /services/ URLs: 200, no noindex in source or rendered HTML, no X-Robots-Tag noindex,
self-referencing canonical, logged out, mobile user agent, after page cache and CDN purge.
URL Inspection live test on at least 3 service URLs: indexing allowed (Mia to run).

Cases that must stay unaffected:
/thank-you/ still noindex. /?s= still disallowed in robots.txt. Home, /industries/, blog,
contact, about, gallery and /request-a-quote/ still 200 and indexable, with canonicals
unchanged. Quote form still submits and records generate_lead. Existing /signage/ redirects
unchanged.

Recovery method:
Export the template and SEO plugin settings before the change. If anything else breaks,
restore the exported settings and re-check. Do not toggle settings repeatedly.

Who verifies production, and how:
Sam Okafor checks the source HTML, rendered HTML and headers of all 9 URLs plus the
unaffected cases after cache purge, and records the result. Mia runs URL Inspection live
tests and may optionally request indexing for the main service pages (no guarantee, daily
limit [D04]). Later evidence that the URLs show as indexed (indexed result, or the Page
indexing report count falling back) marks the change as reprocessed. Validating the fix in
the Page indexing report is optional [D05].
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component emits the service-page noindex | Source inspection and settings review (A1) | Sam Okafor |
| Exact onset and share of the drop | Daily Search Console data by page group from 1 Oct 2026 (A4) | Mia |
| Index state of the other eight service URLs | URL Inspection indexed results | Mia |
| Other Service page v2 changes | Before and after template comparison (A2) | Sam Okafor |
| Any confirmed Google update dates | Search Status Dashboard entries [D25] | Mia or Sam |
| Seasonality | Same periods in 2025 by page group | Mia |
| Manual actions and Security issues | Report screenshots (A3) | Mia |
| GA4 event and quote log difference | Event definition and submission records (A5) | GA4 administrator, Mia |
| Intended state of `/tag/` archives | Owner decision (A11) | Mia |
| Which six sitemap URLs redirect | Crawl detail or sitemap review (A9) | Mia or Sam |
| Crawl and inventory gap | CMS URL export (A12) | Mia or Sam |
| Ridgeline Web availability during the closure | Confirmation from Ridgeline Web | Sam Okafor |

**Handoffs**

- **Measurement workflow:** A5, the lead count reconciliation. Needs the GA4 event setup, form submission records and the quote log. It also needs an outcome baseline for A1 that allows for the mid-December dip and the three-week closure. Compare with the same weeks of 2025 rather than only the October baseline.
- **Content workflow:** any content differences A2 finds on service pages, and the `/tag/` archive decision if Mia wants them kept as useful pages.
- **Business decision (Mia):** closure notice wording and form and phone handling during the closure (A6).

**Work state of every action**

| Action | State |
| --- | --- |
| A1 | Proposed. Authorised under MA-2. Not implemented. |
| A2, A3, A4, A5, A11, A12 | Proposed |
| A6, A7, A8, A9, A10, A13 | Proposed. Awaiting Mia's written approval where noted in section 8. |

Nothing in this report has been implemented, technically verified, reprocessed or outcome reviewed. Google rules are paraphrased from the skill's source register (checked 27 Nov 2026). I did not reopen them for this audit. Priorities, sampling and acceptance checks are working methods, not Google requirements.
