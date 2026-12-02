# Technical SEO audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages carry `<meta name="robots" content="noindex, follow">`, which is not what you want for them. The tag is in both the source and the rendered HTML, and Search Console shows at least `/services/shopfront-signs/` as "Excluded by 'noindex' tag". This is the first thing to fix. The `/services/` section accounts for 424 of the 442 lost clicks, while the blog, home and industry pages are close to flat. The noindex appeared on exactly the pages that got the new "Service page v2" template in release RN-11 on 28 October. The evidence does not support a Google update as the main explanation, but no update has been ruled out either, because no update date or source was supplied and I could not check the Search Status Dashboard.

**Christmas closure:** do neither of those. Noindex and a three-week 503 both risk removing pages from Search. Keep the site online with a closure notice and the quote form still working (section 8, A9).

- **Site and scope:** `https://kestrelsigns.example/`. The focus is the drop between the 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026 periods, the RN-11 release, the crawl findings, the penalty question and the closure question.
- **Audit date:** 3 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** a Search Console export, screenshots, a crawl export, GA4 and owner records, all supplied by Mia Torres, plus a release note and an email from Ridgeline Web. I did not open the site, any Google account or any Google page during this audit.
- **Main limitation:** no daily data, no query rows, no year-on-year comparison and no Manual actions or Security issues evidence. The SEO plugin, page builder and template settings have not been inspected, so the exact producer of the noindex is not yet identified.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority. Existing authorisation under MA-2 is recorded against each action it covers in section 8.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs. |
| Scope | 9 `/services/` pages (affected section). Comparators: about 85 blog posts, home page, 6 `/industries/` pages, contact, about, gallery, `/request-a-quote/`. Also the redirects from `/signage/`, the sitemaps, the `/tag/` archives and the 404s found in the crawl. |
| Business and market | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from Hunter businesses. |
| Symptom | Google traffic down "since the end of October" (reported by Mia Torres, 26 Nov 2026). Search Console clicks fell from 1,184 to 742 (down 37.3%) between the two 28-day periods. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** ("We've never decided whether those should be in Google"). |
| Change history | 28 Oct 2026: RN-11 (theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages, "Tested on staging"). 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes reported for October or November 2026. Mia reports that October to November is usually steady, with a dip from mid-December. |
| Owner, implementer, approver | Kestrel Signs owns the site. Ridgeline Web (Sam Okafor, administrator) implements. Mia Torres gives written approval for URL, redirect, content and new-feature changes. |
| Standing authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. |
| Access | Mia: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam: WordPress administrator. |

**Missing facts:** Search Console daily data and query rows. A year-on-year comparison for the same weeks. The date and source of the "early November" update Sam refers to. Manual actions and Security issues report screenshots. Which SEO plugin setting, template setting or page-builder field emits the noindex. What else changed in the service page output with "Service page v2". Which six sitemap URLs redirect. How `generate_lead` is defined in GA4. A decision on the `/tag/` archives.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742, impressions 41,200 to 33,900. `/services/` clicks 512 to 88, impressions 14,600 to 5,100. Other page groups broadly flat. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily data or query rows. The most recent days may be incomplete when exported the next day. Property type and host not stated. |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`. "Tested on staging." | 28 Oct 2026 | Ridgeline Web note | Supplied | Does not mention indexing settings or the production check. Staging results do not certify production. |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages return 200 with `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. The only other noindex is `/thank-you/`. Redirect chains, legacy links, sitemap and 404 findings, plus three warning groups. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s | Supplied (Mia Torres) | A crawler is not Google. It covers only what the seeds reached. Its URL count does not obviously reconcile with the stated inventory (section 10). |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Indexed result and live test, screenshots | Supplied (Mia Torres) | One URL. The live test does not show canonical selection or guarantee indexing [D04]. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot | Supplied (Mia Torres) | Example lists are not complete. The original 6 URLs are not identified. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". | 24 Nov 2026 | Email | Supplied | Gives no dates or source, so it is a claim to check, not evidence of a cause. |
| E7 | GA4 summary, Organic Search, landing page groups | Sessions landing on `/services/`: 640 to 131. `generate_lead`: 31 to 17. | 26 Nov 2026 | Property timezone Australia/Sydney, same periods as E1 | Supplied (Mia Torres) | Event definition and channel scope of the event count not confirmed. Mia has viewer access only. |
| E8 | Owner's quote log | Web form quote requests: 26 to 15. Phone quotes: 19 to 17. | 26 Nov 2026 | Same periods | Supplied (owner) | Source attribution of each request is not recorded. |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared. | 26 Nov 2026 | Fetched by Mia | Supplied | Shows one fetch only. |
| E10 | PageSpeed Insights, mobile, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | One run | Supplied | One lab run on one page. Does not show real-user experience. |
| E11 | Note from Mia | Third-party email claiming "300 toxic backlinks" and recommending a disavow. | 26 Nov 2026 | Note | Supplied | A vendor claim, not evidence of a manual action. |

**Needed checks not done:**

- **Manual actions report:** `Not checked`. No screenshot supplied.
- **Security issues report:** `Not checked`. No screenshot supplied.
- **Search Status Dashboard dates for any November 2026 update:** `Not verified`. I could not open it, and Sam's email gives no date.
- **Producer of the noindex (SEO plugin, template or page-builder setting):** `Not verified`. Settings not inspected.
- **Google-selected canonical for the service pages:** `Not verified`. They are currently excluded, so the indexed result shows none.
- **URL Inspection for the other 8 service URLs:** `Not verified`. The crawl shows the same directive on all 9.
- **The `/request-a-quote/` path (form loads, submits, stores and notifies):** `Not verified`. Not inspected. The quote log shows 15 web form requests received in the later period, so the path delivered at least some requests.
- **Pre-release state of the service pages:** `Not verified` directly. No crawl or source from before 28 Oct was supplied.

## 4. Measurement check

**Settings:** Search Console, web search type, Australia, all devices, grouped by page path. Two complete 28-day periods: 30 Sep to 27 Oct 2026 and 29 Oct to 25 Nov 2026. The release day, 28 Oct, is left out of both. GA4 uses the same periods in Australia/Sydney time. Search Console reports in its own timezone, so day boundaries may differ slightly between the two sources.

**Search Console (E1)**

| Page group | Clicks before | Clicks after | Change | Impressions before | Impressions after | Change |
| --- | --- | --- | --- | --- | --- | --- |
| `/services/` | 512 | 88 | -424 (-82.8%) | 14,600 | 5,100 | -9,500 (-65.1%) |
| Blog | 401 | 389 | -12 (-3.0%) | Not available | Not available | Not available |
| Home | 238 | 231 | -7 (-2.9%) | Not available | Not available | Not available |
| `/industries/` | 21 | 22 | +1 (+4.8%) | Not available | Not available | Not available |
| Other pages | 12 | 12 | 0 (0%) | Not available | Not available | Not available |
| **Total** | **1,184** | **742** | **-442 (-37.3%)** | **41,200** | **33,900** | **-7,300 (-17.7%)** |
| All except `/services/` (derived) | 672 | 654 | -18 (-2.7%) | 26,600 | 28,800 | +2,200 (+8.3%) |

The page groups add up to the totals in both periods. **Observed:** `/services/` accounts for 424 of the 442 lost clicks (95.9%). Impressions for all other pages combined rose. Small groups such as `/industries/` produce large percentages from tiny counts.

**Analytics and business records (E7, E8)**

| Measure | Before | After | Change |
| --- | --- | --- | --- |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 (-79.5%) |
| GA4 `generate_lead` events | 31 | 17 | -14 (-45.2%) |
| Quote log: web form requests | 26 | 15 | -11 (-42.3%) |
| Quote log: phone quotes | 19 | 17 | -2 (-10.5%) |
| Quote log: all quotes | 45 | 32 | -13 (-28.9%) |

**Gaps and limits:**

- **Clicks and sessions agree in direction.** Search Console clicks and GA4 sessions on `/services/` fell together, so a tracking fault is unlikely to explain the service-page drop. Clicks and sessions are still different measures and are not expected to match.
- **Events and received requests disagree.** GA4 recorded more `generate_lead` events than the owner's log received web form requests in both periods (31 vs 26, 17 vs 15). If the event count is limited to Organic Search, as the summary heading suggests, it is higher than *all* web form requests from every channel. That points to a gap in definition or counting, such as duplicate firing, events on validation errors, spam or test submissions, or requests missing from the log. I have not called either source wrong. Until it is reconciled, the GA4 event count should not be used for outcome review, and the effect of the drop on enquiries stays provisional.
- **Missing data limits timing and query conclusions.** Without daily data, I cannot date the onset to the day, so I cannot place it against RN-11 or any update date. Without query rows, I cannot check query mix or demand.
- **No year-on-year comparison.** The "usually steady" seasonality comes from Mia's account, not data.
- **Coming season.** The December dip Mia expects will overlap any recovery period, so outcome review needs a year-on-year comparison (A1, A3).

## 5. Urgent defects

None found in the inspected evidence. The review covered the supplied crawl (status codes, directives, canonicals, redirects, sitemaps), robots.txt, the URL Inspection and Page indexing screenshots, the release note and the measurement exports.

The service-page noindex covers one section, not the whole site, and the quote path received requests in the later period. Under this audit's operating priorities that makes it High, not Urgent. It is still the first fix and should not wait for any update analysis.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | 200 response with `<meta name="robots" content="noindex, follow">` in source and rendered HTML. No `X-Robots-Tag`. Self-referencing canonical. URL Inspection: excluded by noindex (1 URL). Page indexing: noindex exclusions up from 6 to 15 after 3 Nov, 5 service examples shown. | Public and indexed | Supplied (E3, E4, E5). **High.** All 9 crawled, plus direct Google evidence for 1 URL. | Producer not identified. It is in the server-generated HTML, not a header, so the candidates are the "Service page v2" template or page-builder page settings, the SEO plugin's per-page or content-type robots setting after its update, or theme 4.3 output. A staging-only setting carried to production is one possibility to rule out. |
| F2 | Release scope | "Service page v2" template output | Not inspected beyond directives and canonical. | Main content, headings, internal links, titles and structured data at least as complete as before | Not verified. Confidence not assessable. | Page builder template (RN-11) |
| F3 | Measurement | GA4 `generate_lead` vs owner's quote log | Events exceed received web form requests in both periods | Events reconcile with stored and received submissions within known limits | Supplied (E7, E8). **Medium.** The channel scope of the event count is unconfirmed. | Producer not identified (GA4 event setup, tag manager or form plugin) |
| F4 | Redirects | 3 old `/signage/` URLs | Two 301 hops each before reaching `/services/` | One hop to the final `/services/` URL | Supplied (E3). **High** for the chains. **Low impact:** Google follows up to 10 hops [D06]. | Producer not identified (redirect plugin, server or CDN rules) |
| F5 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect | Link straight to the final `/services/` URLs [D09] | Supplied (E3). **High.** | Post content |
| F6 | Sitemaps | 6 sitemap URLs | Redirect | Sitemap lists only the canonical URLs you want shown [D12] | Supplied (E3). **High** that they redirect. Which URLs is not supplied. | Producer not identified (probably the SEO plugin's sitemap generator, to be confirmed) |
| F7 | Index state undecided | 34 `/tag/` archives | Listed in a tag sitemap. Crawler warns "low content". | **Undecided by owner** | Supplied (E3). The warning is a lead only. | SEO plugin sitemap and taxonomy settings (to be confirmed) |
| F8 | Status codes | Old brochure PDF (linked from one 2023 post). `/gallery/vehicle-wraps-2022/` (linked from the gallery page). | 404 | Links point to a live resource, or are removed if the content is retired | Supplied (E3). **High** for the 404s. **Low** impact on Search. A customer-facing broken link on the gallery page. | Post content and gallery page content |
| F9 | Audit warning | 41 pages, meta description over 155 characters | Length warning | No fixed limit | Supplied (E3). **Not a defect:** Google sets no fixed description length [D16]. | Not applicable |
| F10 | Audit warning | 30 blog posts, multiple H1 | Heading warning | Clear page headings | Supplied (E3). **Low.** No sample inspected. Blog clicks are stable. | Theme or post content |
| F11 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run. No field data. | Fast, stable main tasks on mobile | Supplied (E10). **Low.** One lab run on one page. | Producer not identified |
| F12 | Crawl controls | robots.txt | Blocks `/wp-admin/` (allows admin-ajax) and `/?s=`. Declares the sitemap index. | Internal search excluded, public pages crawlable | Supplied (E9). **No defect found.** Blocking `/?s=` matches the intended exclusion. robots.txt controls crawling, not indexing [D07]. | Not applicable |
| F13 | Indexing controls | `/thank-you/` | noindex | Excluded | Supplied (E3). Intended. Must stay unaffected by A1. | Not applicable |
| F14 | Policy signals | Whole site | No Manual actions or Security issues evidence. A vendor email claims "300 toxic backlinks". | Not applicable | `Not checked`. The vendor claim is not evidence of an action [D22, D24]. | Not applicable |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on the service template (F1), introduced with or after RN-11** | All 9 service pages carry noindex (E3). Google excludes `/services/shopfront-signs/` for that reason (E4). Noindex exclusions rose by 9 after 3 Nov, with service URLs as examples (E5). The loss is concentrated in `/services/` clicks, impressions and sessions (E1, E7). The template change applied to exactly these 9 pages (E2). **Google guidance [D08]:** a noindex rule keeps a page out of Search results. | No pre-release source or crawl confirms the tag was absent before 28 Oct. That it was absent is an inference from the 512 clicks in the earlier period. Daily data is not available to date the onset. | **Supported. High** that noindex removed the service pages. **Medium** that RN-11 introduced it: this rests on the exact scope match and the only recorded change, not on timing alone, but the producer is unconfirmed. | Not established. `/services/` accounts for 424 of the 442 lost clicks (observed), but no data separates this cause from others within that section. | Ridgeline Web identifies the setting that emits the tag on production (A1). Mia supplies daily Search Console data for `/services/` from 1 Oct. |
| **Google ranking update in early November (E6)** | Sam's claim, and a decline in roughly that window. | No date or source. Blog, home and industry clicks are within 3% of before. Impressions for all other pages rose 8.3%. The loss is limited to the template carrying noindex, and the affected URL is excluded by noindex, not ranking lower. **Google guidance [D01]:** algorithmic updates are one of several main causes, alongside technical issues. | **Unsupported** by the supplied evidence. Untested: the dashboard was not checked. Low. | Not established | Check the Search Status Dashboard for a confirmed update, its start and completion dates [D25]. Once the service pages are indexed again and an update has finished, compare a full week after completion with a week before it started [D02, D35]. |
| **Other output changes in "Service page v2" (content, links, titles, structured data)** | The same release changed the whole service template. | Not inspected. While the pages are excluded, ranking effects of other changes cannot be observed. | **Untested.** | Not established | Compare production service-page output with the previous template or a backup (A2). |
| **Seasonality or demand change** | None supplied. | Mia reports October to November is usually steady. Other sections held up. | **Untested.** Low. | Not established | Year-on-year Search Console comparison for the same weeks of 2025, by page group. Query rows if available. |
| **Measurement or reporting artefact** | None for the service drop. | Search Console clicks and GA4 sessions fell together on `/services/`. Other groups are stable in the same export. | **Unsupported** for the traffic drop. A separate event-counting gap exists (F3). | Not established | Reconcile `generate_lead` with the quote log (A3). |
| **Manual action, penalty or harmful links (E11)** | A vendor email. | No report evidence. The drop is limited to one section and matches the noindex. **Google guidance [D24]:** most sites do not need the disavow tool. | **Unsupported. Not checked.** | Not established | Mia screenshots the Manual actions and Security issues reports (A8). |
| **Competitor or results-layout changes** | None supplied. | The drop is limited to excluded pages. | **Untested.** Low. | Not established | Query-level data after the service pages are indexed again. |

**Enquiries:** web form requests fell by 11 and phone quotes by 2. The loss of service-page traffic is a plausible contributor, but how much it contributed to enquiries is not established. The quote log does not record source, and the GA4 event count needs reconciling first.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the setting that emits the noindex on the 9 service pages and correct it at that producer. Do not override it with extra code or a new plugin. | Producer not identified (template, page-builder or SEO plugin setting). Owner: Ridgeline Web (Sam Okafor). | **Existing: MA-2.** Pages that were indexed before RN-11 now carry noindex, which is a template or plugin bug breaking existing behaviour. No URL, redirect or content change is involved. No new approval step. | Export the current template and SEO plugin settings first. Prefer a scoped setting fix over rolling back the theme or plugin. If a rollback is needed, check compatibility and protect enquiries received since 28 Oct. Purge page and CDN caches after the change. | On production, logged out, uncached and through the CDN, all 9 `/services/` URLs return 200 with no noindex in source HTML, rendered HTML or `X-Robots-Tag`, and keep their self-referencing canonical. Unaffected: `/thank-you/` stays noindex, robots.txt unchanged, blog, industry and home pages carry no new directives, and the quote form still loads and works on the service pages. Then Mia runs a URL Inspection live test on `/services/shopfront-signs/`, which should show indexing allowed. | Proposed (covered by MA-2) | Reprocessed when indexed URL Inspection shows the service URLs on Google, and the Page indexing noindex count returns to its baseline. Outcome: `/services/` clicks and impressions, organic sessions and quote log requests. Review 28 days after reprocessing. Compare year-on-year because of the December dip. |
| A2 | F2 | Investigate | Compare production service-page output under "Service page v2" with the previous template: main content, headings, titles, internal links, structured data, quote links. | Page builder template. Owner: Ridgeline Web. | Investigation needs no approval. Any content or new-feature change it leads to needs Mia's written approval. A template bug that breaks existing behaviour falls under MA-2. | Needs the previous template or a backup. Run alongside A1. | A side-by-side record of differences for one service page and one comparator, each difference classed as intended or defect. | Proposed | Trigger: if service clicks stay well below the year-on-year baseline after A1 is reprocessed. |
| A3 | F3 | Investigate | Reconcile `generate_lead` with the quote log: event definition, trigger, duplicates, channel scope, spam and tests. Do not submit a real lead without Mia's authorisation for a test. | Producer not identified (GA4 or tag setup, form plugin). Owner: whoever administers GA4, with Ridgeline Web. Mia supplies the log. | Investigation needs no approval. Tracking changes are new-feature or configuration changes that need Mia's written approval, unless they repair a tracking bug under MA-2. | Keep current tag and event settings exported before any change. | A documented match between event count and stored and received requests for a sample period, or a written explanation of the difference. | Proposed | Use the reconciled measure for the A1 outcome review. |
| A4 | F6 | Planned | Identify the 6 redirecting sitemap URLs and why the generator lists them. Correct the source so the sitemap lists final canonical URLs only. | SEO plugin sitemap generator (to be confirmed). Owner: Ridgeline Web. | MA-2 if the plugin update broke this. Otherwise Mia's written approval. | After A1, so the service URLs are indexable when listed. | Sitemap fetch on production lists no URL that redirects, returns an error or carries noindex. Intended pages are still listed. | Proposed | Page indexing sitemap view on the next routine check. |
| A5 | F5 | Planned | Update the 11 blog links to point straight to the final `/services/` URLs. | Post content. Owner: Mia (Editor) or Ridgeline Web. | **Needs Mia's written approval** (content change). | Keep the `/signage/` redirects in place. | Each of the 11 links returns 200 at its href with no redirect. | Proposed | None needed beyond the acceptance check. |
| A6 | F4 | Planned | Point the 3 chained `/signage/` redirects straight to their final `/services/` URLs in one 301 hop. Keep the redirects; do not remove them [D17]. | Producer not identified (redirect plugin, server or CDN). Owner: Ridgeline Web. | **Needs Mia's written approval** (redirect change). | Export the current redirect rules first. After A1. | Each old URL returns one 301 to its relevant `/services/` URL, which returns 200 and is indexable. Unaffected: other redirects and `/services/` URLs that must not match the rule. | Proposed | None needed beyond the acceptance check. |
| A7 | F8 | Planned | Fix the gallery link and the 2023 post link: point them to a current resource, or remove them if the content is retired. Do not redirect to the home page. | Gallery page and post content. Owner: Mia or Ridgeline Web. | **Needs Mia's written approval** (content change). | None | Neither page links to a 404. | Proposed | None needed beyond the acceptance check. |
| A8 | F14 | Investigate | Mia screenshots the Manual actions and Security issues reports. **Do not disavow** on the vendor's "toxic" claim [D24]. | Mia (Full user in Search Console) | None needed | None | Screenshots supplied with date and property | Proposed | If an action is shown, route it through that report's review process. |
| A9 | Closure question | Planned | **Christmas closure:** keep the site online with reduced functionality (details below). Do not noindex. Do not use a three-week 503. | Mia (content). Ridgeline Web (banner or template). | **Needs Mia's written approval** (content or feature change). | Finish A1 before the closure. Schedule removal of the notice on reopening. | Closure notice visible on production. All pages still return 200 and are indexable. robots.txt unchanged. The quote form works and states when replies will resume. | Proposed | Compare with the same weeks last year, not with November. |
| A10 | F7 | Investigate | **Decide the intended state of the 34 `/tag/` archives.** Do they help visitors find related work, or not? Make no change from the crawler warning alone. | Decision: Mia. Implementation: Ridgeline Web (SEO plugin settings). | Decision by Mia. Any change needs her written approval. | Check internal links to tag pages and any Search Console clicks to `/tag/` before deciding. | Once decided, tag output and sitemap match the decision. | Proposed | Not applicable until decided |
| A11 | F11 | Investigate | Repeat mobile tests on a service page and `/request-a-quote/`, with several runs, recording the conditions. | Producer not identified. Owner: Ridgeline Web. | None to investigate | After A1 | A recorded set of runs. Real problems on the quote path identified or ruled out. | Proposed | Act only on a user-facing problem. |

**Christmas closure (A9) in detail.** **Google guidance [D30]** gives three options:

1. **Keep the site online with reduced functionality (preferred).** Add a clear notice with the closure and reopening dates. Keep the quote form working with a note about when replies resume, or show a reopening date where immediate service is unavailable.
2. **Return an informational 503 page, only if disabling the site is unavoidable, and only for a day or two.** Three weeks is too long for this option.
3. **For a longer closure where the site must go offline, serve an indexable placeholder home page with a 200 status.**

Do not pause the site with noindex, 403, 404 or 410 responses, or with robots.txt rules, because those remove URLs from Search. Never return 503 for robots.txt. Business Profile special hours sit outside this audit (section 10).

**No-action decisions:**

- **F9 meta description length:** no fixed limit, and snippets can come from page content [D16].
- **F10 multiple H1 on blog posts:** a crawler warning with no sample inspected and stable blog traffic. Revisit only if a content review finds a real heading problem.
- **F12 robots.txt:** matches the intended state.
- **F13 `/thank-you/` noindex:** intended. Keep.
- **Disavow (E11):** no evidence of a manual action or of a link problem.
- **Crawl budget:** not a concern for a site of about 150 URLs [D18].
- **Requesting indexing or an "instant indexing" plugin:** requesting indexing after A1 is live is optional and does not guarantee indexing [D04]. Indexing plugins and the Indexing API are not routes for ordinary pages [D29].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" page-builder template (RN-11, 28 Oct 2026), including /services/shopfront-signs/.

Reproducible problem and current output:
Each page returns 200 with <meta name="robots" content="noindex, follow"> in source and rendered HTML (crawl, 26 Nov 2026, smartphone UA, JS rendering on). There is no X-Robots-Tag. Search Console URL Inspection (25 Nov 2026) shows /services/shopfront-signs/ "Excluded by 'noindex' tag", and the live test reports noindex in the robots meta tag. Page indexing "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov 2026.

Intended output and affected scope:
The 9 service pages are public and indexed: no noindex in source HTML, rendered HTML or headers, with the self-referencing canonical kept. Scope: the 9 /services/ pages only.

Producer to change (or how to find it):
Not identified. Check in this order and record which one emits the tag: (1) the page-level robots or advanced settings in the SEO plugin for each service page; (2) the SEO plugin's settings for the content type or template the service pages now use, after the plugin update; (3) robots or SEO options inside the "Service page v2" page-builder template; (4) theme 4.3 template output; (5) any setting copied from staging. Change the setting at its source. Do not add a second producer, such as extra code or a new plugin, to override it.

Approved or authorised change, and restrictions:
Covered by MA-2 (1 Jul 2026) as a template or plugin bug breaking existing site behaviour. Restrictions: no URL, redirect, content or new-feature changes under this action; those need Mia Torres's written approval. Do not roll back the whole theme or plugin unless the scoped fix fails, and then only after a compatibility check, keeping enquiries received since 28 Oct.

Cases that must pass:
All 9 /services/ URLs, fetched on production logged out, uncached and through the CDN: status 200, no noindex in source, rendered HTML or X-Robots-Tag, self-referencing canonical present. Quote links and the form on the service pages still work (no real submission without Mia's authorisation).

Cases that must stay unaffected:
/thank-you/ remains noindex. robots.txt is unchanged, including Disallow: /?s=. Home, blog, /industries/, contact, about, gallery and /request-a-quote/ carry no new robots directives, and their canonicals are unchanged. The sitemap still lists the service URLs.

Recovery method:
Export the SEO plugin settings and the "Service page v2" template before changing anything. Keep the previous template version available.

Who verifies production, and how:
Ridgeline Web checks source and headers on production after purging caches. Mia Torres then runs a URL Inspection live test on /services/shopfront-signs/ (and other service URLs as time allows) and records the date and result. A live-test pass is technical verification, not reprocessing. Reprocessing is shown later by the indexed result.
```

## 10. Open items and routes

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Exact producer of the noindex | Setting inspection on production (A1) | Ridgeline Web |
| Onset date of the service drop | Daily Search Console data for `/services/` from 1 Oct 2026 | Mia Torres |
| Whether a Google update overlaps | Search Status Dashboard dates, with completion | Mia Torres or Ridgeline Web, with a link and dates |
| Seasonality | Year-on-year Search Console export for the same weeks of 2025, by page group | Mia Torres |
| Other template changes | Previous template or backup for comparison (A2) | Ridgeline Web |
| Manual actions and security status | Report screenshots (A8) | Mia Torres |
| Lead measurement | Definition of the `generate_lead` event, and reconciliation with the quote log (A3) | GA4 administrator, Ridgeline Web, the owner |
| Which 6 sitemap URLs redirect, and what the original 6 noindex exclusions were | The crawl rows and the Page indexing example list | Mia Torres, from the existing exports |
| Crawl coverage | Reconcile "about 140 published URLs" plus 34 `/tag/` archives against 142 HTML pages crawled. Either the inventory estimate is off or some URLs were not reached. | Mia Torres or Ridgeline Web |
| `/tag/` intended state | Owner decision (A10) | Mia Torres |

**Handoffs:**

- **Local SEO or Business Profile:** set special hours for the Christmas closure on the Business Profile. This needs the closure and reopening dates and the profile owner's access. A local SEO workflow owns it, not this audit.
- **Measurement workflow:** event reconciliation and an outcome review that allows for the December dip. This needs the A3 findings and the year-on-year export.
- **Content workflow:** only if A2 or later data shows the service pages underperform once they are indexed. This needs the A2 comparison.

**Work state of every action:** A1 to A11 are **Proposed**. A1, and A4 if the plugin update caused it, are covered by MA-2 and need no new approval. The others needing Mia's written approval are listed in section 8. Nothing has been implemented, technically verified, reprocessed or outcome reviewed. I make no promise about when the service pages will return to Google or how much traffic will recover.
