# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

The service section was set to `noindex`. All 9 `/services/` pages carried `<meta name="robots" content="noindex, follow">` in the 26 November crawl, and Search Console showed the shopfront page as "Excluded by 'noindex' tag". That section accounts for 424 of the 442 clicks lost between the two periods, while the blog, home page and industry pages held steady. The supplied evidence supports the unintended noindex, which coincides with release RN-11 on 28 October, as a supported explanation for the services loss. It does not support the "Google update" explanation: no date or source was given for it, and the rest of the site did not move.

Sam's repair has been confirmed for one URL only. Your 27 November note says the live test for `/services/shopfront-signs/` now shows indexing allowed. The other 8 service pages have not been checked since the repair. Google's indexed record has not been shown to update for any of them. What to do first:

1. Ask Sam to confirm the repair on all 9 pages in production.
2. Ask him to record which setting or template produced the noindex, so the next update does not bring it back.
3. Check that the new service template still sends visitors to the quote form.

There is no evidence of a penalty. The Manual actions and Security issues reports were not supplied, so they are `Not checked`. A "300 toxic backlinks" email is not a reason to disavow anything.

- **Site and scope:** `https://kestrelsigns.example/`. Main focus: the 9 `/services/` pages on the "Service page v2" template. Other findings come from the supplied site crawl.
- **Audit date:** 3 December 2026. **Evidence cut-off:** your update of 27 November 2026.
- **Evidence basis:** supplied Search Console exports and screenshots, a GA4 summary, the owner's quote log, a supplied crawl export, robots.txt, one PageSpeed Insights run, the release note, and emails and notes. I opened no account and fetched no page. All evidence is labelled Supplied.
- **Main limitation:** there is no production evidence for 8 of the 9 service pages after the repair. There is no daily or query-level Search Console data, no year-ago comparison, and no snapshot of the service pages before the release.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

- **Site:** `https://kestrelsigns.example/` on WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, plus contact, about, gallery and `/request-a-quote/`.
- **Objective:** quote requests through the `/request-a-quote/` form, and phone calls from businesses in the Hunter region.
- **Symptom:** Google clicks fell from 1,184 to 742 when comparing 30 Sep to 27 Oct 2026 with 29 Oct to 25 Nov 2026 (E1). Mia Torres reported it on 26 Nov 2026. Daily data was not supplied, so the exact start date is `Not available`.
- **Intended state:**
  - Service, industry and blog pages: public and indexed.
  - `/thank-you/` and internal search (`/?s=`): excluded.
  - Tag archives (`/tag/`): undecided by the owner.
- **Change history:**
  - 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin update, and the "Service page v2" template applied to all 9 `/services/` pages.
  - 2024: `/signage/` URLs moved to `/services/` with redirects.
  - No other content, URL, tracking or consent changes in October or November 2026.
  - Mia says October to November is usually steady, with a dip from mid-December.
  - 26 Nov 2026: Sam Okafor reportedly fixed the noindex (Mia's update, 27 Nov).
- **Who owns, implements and approves:**
  - Mia Torres (marketing coordinator): Full user in Search Console, viewer in GA4, Editor in WordPress.
  - Sam Okafor (Ridgeline Web): administrator and implementer.
  - Maintenance agreement MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval.
  - URL, redirect, content and new-feature changes need Mia's written approval.
- **Missing facts:**
  - What Sam changed on 26 Nov, and where.
  - Post-repair output for the other 8 service pages.
  - Manual actions and Security issues report state.
  - The dates and source of the claimed Google update.
  - Year-ago data for the same weeks.
  - What else changed between the old service template and "Service page v2".
  - Whether tag archives should be indexed.
  - Whether the GA4 event and the quote log measure the same thing.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks and impressions by page group across two 28-day periods (section 4) | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path; supplied by Mia | Supplied | No daily data, query rows or year-ago period; property type and timezone not stated |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging" | 28 Oct 2026 | Ridgeline Web | Supplied | No mention of indexing settings; no production check recorded |
| E3 | Crawl export | 152 URLs; all 9 `/services/` pages return 200 with meta robots noindex in source and rendered HTML, self-canonical, no `X-Robots-Tag`; redirect, sitemap, 404 and warning details in section 6 | 26 Nov 2026 | Seeds: sitemap index and home page; JavaScript rendering on; smartphone user agent; robots.txt respected; 2 URLs per second; supplied by Mia | Supplied | Crawled on the same day as the reported repair, so it may predate it; a crawler is not Google; only URLs reachable from these seeds |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex in robots meta tag | 25 Nov 2026 | Indexed result and live test, screenshots supplied by Mia | Supplied | One URL; before the repair |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026; the examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot supplied by Mia | Supplied | Examples are not a complete list; the 6 earlier pages are not identified |
| E6 | Email from Sam Okafor | Says the cause is "the Google update from early November" | 24 Nov 2026 | Forwarded by Mia | Supplied | No dates, no source; a claim, not evidence of a cause |
| E7 | GA4 summary | Organic sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17 | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Unclear whether the event count covers organic sessions only or all landing pages; consent settings not stated |
| E8 | Owner's quote log | Web form quotes 26 then 15; phone quotes 19 then 17 | 26 Nov 2026 | Same periods as E1 | Supplied | Channel or source of each quote not recorded |
| E9 | robots.txt | `Disallow: /wp-admin/` (with `admin-ajax.php` allowed), `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia | Supplied | One fetch |
| E10 | PageSpeed Insights | Home page only, mobile: lab LCP 4.1 s, CLS 0.02; not enough real-user field data | 26 Nov 2026 | Mobile, one run | Supplied | One lab run on one page; does not show what real users experience |
| E11 | Note from Mia | Asks about a penalty; a third party claims "300 toxic backlinks" | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues screenshot; no backlink data |
| E12 | Update from Mia | "Sam fixed it yesterday. The live test for the shopfront page now says indexing allowed." | 27 Nov 2026 | Mia's note of a live test on `/services/shopfront-signs/`; test date not stated, assumed 26 or 27 Nov | Supplied | One URL; no screenshot; does not say what was changed |

**Checks that were needed but are `Not verified` or `Not checked`:**

- **The other 8 `/services/` pages after the repair: `Not verified`.** E3 is the only evidence for them, and it shows noindex on the day of the repair.
- **Source HTML, rendered HTML and headers of `/services/shopfront-signs/` after the repair: `Not verified`.** Only the live-test result (E12) was reported. Cached CDN variants were not checked either.
- **Google's indexed record after the repair: `Not verified`.** E4 shows the indexed result from before the repair.
- **Manual actions and Security issues reports: `Not checked`.** No screenshots were supplied.
- **Search Status Dashboard dates for the claimed early-November update [D25]: `Not checked`.** I could not open the dashboard for this audit, and E6 gives no date.
- **The quote path on the Service page v2 template: `Not verified`.** This covers the call-to-action links to `/request-a-quote/`, the phone links and the form submission.
- **Service page content, titles, internal links and structured data before and after RN-11: `Not verified`.** There is no snapshot from before the release.
- **Backlink data: `Not checked`.** None was supplied.

## 4. Measurement check

- **Search Console (E1):** web search only, Australia, all devices. Two complete 28-day periods of equal length: 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. The release day, 28 Oct, falls in neither. The property type and reporting timezone were not stated.
- **GA4 (E7):** Organic Search, timezone Australia/Sydney, same periods.
- **Quote log (E8):** same periods. The channel is not recorded.

| Measure | Group | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | % change |
| --- | --- | --- | --- | --- | --- |
| GSC clicks | Whole site | 1,184 | 742 | -442 | -37.3% |
| GSC clicks | `/services/` | 512 | 88 | -424 | -82.8% |
| GSC clicks | Blog | 401 | 389 | -12 | -3.0% |
| GSC clicks | Home | 238 | 231 | -7 | -2.9% |
| GSC clicks | `/industries/` | 21 | 22 | +1 | +4.8% |
| GSC clicks | Other pages | 12 | 12 | 0 | 0% |
| GSC impressions | Whole site | 41,200 | 33,900 | -7,300 | -17.7% |
| GSC impressions | `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| GSC impressions | All other pages together (derived from the two rows above) | 26,600 | 28,800 | +2,200 | +8.3% |
| GSC impressions | Blog, home, industries, other (each) | Not available | Not available | Not available | Not available |
| GA4 organic sessions | Landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events | Quote form (scope unclear) | 31 | 17 | -14 | -45.2% |
| Quote log | Web form quote requests | 26 | 15 | -11 | -42.3% |
| Quote log | Phone quotes | 19 | 17 | -2 | -10.5% |
| Qualified leads, sales | Any | Not available | Not available | Not available | Not available |

**Observations:**

- The services section accounts for 424 of the 442 lost clicks (95.9%). This is an observed share of the loss. It is not the share that any one explanation accounts for.
- Impressions outside `/services/` rose slightly. Clicks on the blog, home, industry and other pages were broadly flat. These groups are the unaffected comparators.
- The services section still earned 88 clicks and 5,100 impressions in the second period. Inference: this fits pages dropping out of Google's index one by one as Google recrawled them, rather than all at once. E4 shows one such recrawl on 12 Nov. Daily data would show the timing.
- GA4 organic sessions on `/services/` fell by a similar proportion to Search Console clicks. No tracking or consent changes were recorded. A measurement artefact is therefore not a supported explanation for the drop.
- **Measurement gaps that limit conclusions:**
  - **Form events vs quote requests:** GA4 recorded more form events (31, then 17) than the quote log recorded web form requests (26, then 15). The two may not cover the same thing: the event may be organic-only or all channels, and the log does not record source. Duplicate events, spam or test submissions are also possible. I cannot say how many quotes came from organic search, so the loss in quotes is not attributed to the services drop.
  - **Small counts:** the quote counts are small, so the percentage changes are volatile.
  - **No query rows or daily data:** I cannot separate demand, position and indexing effects within the section, or date the start of the decline.
  - **No year-ago data:** Mia's view that October to November is steady is not tested.

## 5. Urgent defects

None found in the inspected evidence. I checked for a site-wide noindex, crawl block or redirect, an outage, a security incident, and a broken main enquiry path, based on E3, E9, E4, E5 and E8.

- **The noindex affected one section, not the whole site.** It is reported as a High finding (F1) rather than Urgent.
- **The quote form is still producing requests.** The log shows 15 in the second period, so the main enquiry path is not shown to be broken. It has not been tested on the new template (F2).
- **Security was not assessed.** The Security issues report was not supplied, so this is a limit of the audit, not a pass.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | 26 Nov crawl: 200, `noindex, follow` in source and rendered HTML, self-canonical, no `X-Robots-Tag` (E3). Shopfront page excluded by noindex in the indexed result and the live test on 25 Nov (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 `/services/` examples (E5). Reported repaired 26 Nov. Live test on the shopfront page now shows indexing allowed (E12). | Public and indexed, with no blocking directive in source, rendered output or headers | Supplied (E3, E4, E5, E12). **High** for the defect before the repair. Repair shown for 1 of 9 URLs only. | `Producer not identified`. The noindex is in the HTML, not a header, so the server and CDN header rules are less likely. Places to check: the SEO plugin's page-level or content-type setting, the Service page v2 template, theme 4.3, or a staging setting carried into production. |
| F2 | Customer path | Service page v2 template: links to `/request-a-quote/`, phone links, form | Not inspected (no evidence supplied). Web form quotes fell 26 to 15 (E8); the source of each quote is unknown. | Every service page links to a working quote form and phone number | `Not verified` | `Producer not identified` (page builder template, form plugin) |
| F3 | Measurement | GA4 `generate_lead` vs quote log | 31 and 17 events vs 26 and 15 logged web form requests; scope of the event count unclear; no source field in the log (E7, E8) | Recorded events and received requests reconcile, and the source of each request is known | Supplied. **Medium** that a gap exists; its cause is unknown. | `Producer not identified` (GA4 configuration, form plugin, log process) |
| F4 | Redirects | 3 old `/signage/` URLs | Two 301 hops each to `/services/` URLs (E3) | One 301 hop to the final `/services/` URL | Supplied. **High**. Low impact: Google follows up to 10 hops [D06]. | Not confirmed. Inference: the redirect plugin is the first place to check, then server and CDN rules. |
| F5 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link straight to the canonical `/services/` URLs [D09] | Supplied. **High**. Low impact. | Post content (WordPress editor) |
| F6 | Sitemap | 6 sitemap entries | Listed URLs that redirect (E3); which 6 is not stated | The sitemap lists only canonical URLs meant to be indexed [D12] | Supplied. **High** that it occurs; the cause is unknown. | Not confirmed. Inference: the SEO plugin's sitemap generator. |
| F7 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 (E3) | Links lead to live, relevant content, or are removed if the content is retired | Supplied. **High**. Low impact; the gallery link is more visible. | Post and gallery page content; the reason for the missing gallery page is not identified. |
| F8 | Indexing scope | 34 `/tag/` archives | In the tag sitemap; crawler warns "low content" (E3) | Undecided by the owner | Supplied. The intended state is unknown, so no defect is established. | SEO plugin sitemap and taxonomy settings (not confirmed) |
| F9 | Tool warning | 41 pages with "meta description over 155 characters" | Crawler warning (E3) | No fixed length; Google can build the snippet from page content or the description depending on the query [D16] | Supplied. Not a defect. | Not applicable |
| F10 | Tool warning | 30 blog posts with "multiple H1" | Crawler warning (E3) | No blocking issue. Blog clicks are stable (-3.0%). | Supplied. Not a crawl or indexing defect. No sample was inspected. | Not applicable |
| F11 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02; not enough field data (E10) | Real users can load and use the page | Supplied. **Low**: one run on one page, and home clicks are stable. | Not applicable |
| F12 | Crawl controls | robots.txt, `/thank-you/` | `/?s=` disallowed (E9); `/thank-you/` is the only other noindex page in the crawl (E3) | Both excluded. Note that robots.txt controls crawling and does not by itself keep a URL out of the index [D07]. | Supplied. Matches the intended state. | robots.txt (SEO plugin or file); page setting |
| F13 | Penalty concern | Whole site | No Manual actions or Security issues evidence supplied; a third-party email claims "300 toxic backlinks" (E11) | Not applicable | `Not checked` | Not applicable |
| F14 | Indexing record | 6 pages excluded by noindex before 3 Nov (E5) | Only `/thank-you/` carries noindex in the crawl; the other 5 are not identified | Each exclusion is intended | Supplied. **Low**: they may be pages outside the crawl, or URLs since removed. | `Producer not identified` |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the `/services/` template, coinciding with RN-11 | Noindex on all 9 service pages (E3). Google recorded the shopfront page as excluded by noindex (E4). Noindex exclusions rose after 3 Nov, with service URLs among the examples (E5). The loss is concentrated in that section while comparators are flat (E1). RN-11 is the only recorded change in the period, and it was applied to exactly these pages (E2). Pages excluded by noindex are dropped from Search [D08]. | There is no evidence from before 28 Oct showing the pages were free of noindex, so the start date is not shown. It was first observed in Google's data after 3 Nov (E5). Services still earned some clicks in the second period. | **Supported.** High that it contributed to the services loss. | `Not established`. The section's observed loss is 424 clicks; how much of that the noindex explains is not separated from the other candidates. | Daily clicks and impressions for `/services/` from 1 Oct, to line up the decline with the noindex recrawl dates. Indexed URL Inspection results for each service page after the repair. |
| Other changes in the Service page v2 template (content, titles, internal links, structured data, layout) | Applied on the same date to the same pages (E2) | No evidence of any such change was supplied | **Untested.** Low. | `Not established` | Sam compares the previous service template, or a backup or staging copy, with Service page v2: main content, title, headings, links, structured data, call to action. |
| A Google ranking update in early November | Sam's email (E6) | No date or source given. Dashboard dates `Not checked` [D25]. Blog, home and industry clicks were flat. The decline is limited to the section that carries a confirmed noindex. | **Unsupported** by the supplied evidence. Low. | `Not established` | Check the Search Status Dashboard for an update and its completion date. If one is confirmed, compare service queries after the repair has been reprocessed and at least a week after the update finished [D02, D35]. The waiting period does not apply to the noindex, which is a clear defect. |
| Seasonal or demand change for signage services | None supplied | Mia reports October to November as usually steady. Impressions outside `/services/` rose. | **Untested.** Low. | `Not established` | Search Console year-on-year comparison for the same weeks of 2025, and service query rows |
| Measurement or tracking change | None | No tracking or consent changes were recorded. GA4 sessions and Search Console clicks fell by similar proportions. | **Unsupported.** Low. | `Not established` | None needed for the click drop. F3 covers the quote counting gap. |
| Manual action or security issue | Mia asked about a penalty (E11) | The pattern is limited to one section and matches a confirmed noindex. The reports were not supplied. | **Untested** (`Not checked`). Low. | `Not established` | Mia sends screenshots of the Manual actions and Security issues reports [D22, D36]. An empty report does not rule out other issues. |
| Harmful backlinks ("300 toxic backlinks") | An unsolicited email (E11) | A vendor's "toxic" score is not evidence of a manual action or harm. Most sites do not need the disavow tool [D24]. | **Unsupported.** | `Not established` | None, unless a Manual actions screenshot shows an unnatural-links action |

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | Fix: complete and verify the noindex repair on all 9 service pages. Record which producer emitted the noindex and what was changed, so the next theme, plugin or template update does not reintroduce it. | `Producer not identified` (Sam to record it). Owner: Sam Okafor, Ridgeline Web. | MA-2: Inference that it covers a template or plugin bug breaking existing behaviour, since the pages were meant to be indexed and the release removed that. Mia to confirm if in doubt. | Keep a record of the setting or template before and after the change. Purge the CDN cache after the change. Do not switch settings on and off repeatedly. | See section 9. All 9 URLs, logged out, uncached and through the CDN: 200, no noindex in meta robots in source or rendered HTML, no noindex `X-Robots-Tag`, self-canonical unchanged. URL Inspection live test shows indexing allowed for each. `/thank-you/` keeps noindex. `/?s=` is still disallowed. | `/services/shopfront-signs/`: Implemented and Technically verified for "indexing allowed" (Supplied, Mia's note of 27 Nov, live test; source, header and CDN variants `Not verified`). Other 8 pages: repair reported, `Not verified`. All 9: not reprocessed; outcome not reviewed. | Indexed URL Inspection for each page shows it on Google. "Excluded by 'noindex' tag" in the Page indexing report falls back to the intended level. `/services/` clicks and impressions recover in weekly Search Console comparisons, read against the mid-December seasonal dip. Review when each page's last crawl date is later than 26 Nov. If any is still excluded by noindex, reopen A1. |
| A2 | F2 | Investigate | Check that every Service page v2 page links to `/request-a-quote/` and shows the phone number. Run one form submission only with Mia's authorisation, and record whether it was stored and received. | `Producer not identified` (page builder template, form plugin). Owner: Sam, with Mia. | A test submission needs Mia's authorisation. A repair of a broken template element would fall under MA-2. | None | Links resolve to `/request-a-quote/` with a 200 response. Phone links work on mobile. The test request appears in the quote log. | Proposed | Web form quote requests per period in the quote log. Review if requests stay below the earlier level after service traffic recovers. |
| A3 | Section 7, row 2 | Investigate | Compare the previous service template with Service page v2: main content, title, headings, internal links, structured data, call to action. | Ridgeline Web (Sam) | None needed for the comparison. Any content or feature change found needs Mia's written approval. | Needs the previous template, a backup or the staging copy | Written list of differences per element, checked on production | Proposed | Decides whether further changes are needed beyond A1. Review after A1 is reprocessed. |
| A4 | F13 | Investigate | Mia sends screenshots of the Manual actions and Security issues reports. Do not disavow. | Mia Torres (Full user in Search Console) | None needed | None | Not applicable | Proposed | If either report shows an issue, open the relevant review route [D22, D36] and reassess. |
| A5 | F3 | Investigate | Reconcile GA4 `generate_lead` with the quote log: check the event definition and scope, duplicates, spam and test entries. Add a source field to the log. | `Producer not identified`. Owners: Mia (log), Ridgeline Web (GA4 and form). | A tracking change needs Mia's written approval (new feature). | None | Events and logged requests agree for a test period, or the difference is explained | Proposed | Lets the business attribute quotes to organic search. Review after one full month. |
| A6 | F4 | Planned | Point the 3 old `/signage/` sources straight to their final `/services/` URLs in one 301 hop. | Not confirmed (redirect plugin first). Owner: Sam. | Redirect change: Mia's written approval needed. | Export the redirect rules first so they can be restored. Keep redirects in place [D17]. | Each old URL returns one 301 to its final `/services/` URL, which returns 200 and is indexable. Other redirects unchanged. | Proposed | No outcome measure beyond the acceptance check |
| A7 | F5 | Planned | Update the 11 blog links to the final `/services/` URLs. | WordPress post content. Owner: Mia or Sam. | Content change: Mia's written approval needed. | Do after A1, so links point to indexable pages | Recrawl shows no internal links to `/signage/` URLs | Proposed | Recrawl after the change |
| A8 | F6 | Planned | Identify the 6 redirecting sitemap entries and why the generator lists them. Correct the generator or its settings so the sitemap lists only canonical, indexable URLs. | Not confirmed (SEO plugin sitemap generator, inference). Owner: Sam. | MA-2 if it is a plugin bug. Mia's approval if it is a configuration or URL decision. | Keep the current settings for recovery | Sitemap lists no redirecting, 404 or noindexed URLs. The 9 service pages are listed. | Proposed | Sitemap status in Search Console after the change |
| A9 | F7 | Planned | Gallery link: restore the page, link to a relevant current page, or remove the link. Brochure PDF: restore it if it is still valid, otherwise remove or replace the link. Do not redirect either to the home page [D17]. | Gallery page and 2023 post content. Owner: Mia to decide, Sam to implement. | Content or URL change: Mia's written approval needed | None | Neither link returns 404 in a recrawl | Proposed | Recrawl |
| A10 | F8 | Investigate | Mia decides whether tag archives should appear in Search, based on whether they help customers. Do not noindex or delete them because of the "low content" warning alone. | Owner: Mia (decision). Sam implements any agreed change. | Mia's written approval for any change | Decide after A1 is verified, to avoid overlapping changes | Depends on the decision: sitemap and directives match it | Proposed | Not applicable until a decision |
| A11 | F14 | Investigate (low) | Identify the 5 pages, other than `/thank-you/`, that were excluded by noindex before 3 Nov, using the Page indexing report examples. Confirm each exclusion is intended. | Owner: Mia | None needed | None | Each listed URL has a confirmed intended state | Proposed | None |
| A12 | Section 7, rows 1 and 3 | Investigate | Export daily `/services/` data and service query rows from 1 Oct, the same weeks of 2025, and the Search Status Dashboard dates. | Mia (Search Console); dashboard is public | None needed | None | Not applicable | Proposed | Separates the noindex timing from any update or demand effect |

**No-action decisions:**

- **F9 meta description length (41 pages):** Google sets no fixed description length, and snippets can come from page content [D16]. Trigger: none.
- **F10 multiple H1 (30 blog posts):** this does not block crawling or indexing, blog clicks are stable, and no sample shows a defect. Trigger: a sampled post shows the template rendering a broken heading structure.
- **F11 home page lab LCP:** one lab run with no field data, and home clicks are stable. Do not chase a score for SEO alone [D14]. Trigger: field data becomes available and shows a problem, or customers report slow pages.
- **F12 robots.txt and `/thank-you/`:** these match the intended state and must stay unchanged during A1. Trigger: `/?s=` URLs appear as indexed in Search Console.
- **Disavow:** not justified by a vendor's "toxic" count [D24]. Trigger: a manual action for unnatural links appears in A4.
- **Full theme rollback:** not recommended. A repair is already reported and a scoped fix of the producer carries less risk. Reconsider only if A1 cannot be completed and a backup and compatibility check exist.

**Optional, after A1 is verified:** Mia can request indexing for the main service pages in URL Inspection, or validate the fix in the Page indexing report. Neither is required for Google to update its records. Requests have a daily limit and do not guarantee indexing. Validation rechecks the known affected URLs, typically within about two weeks [D04, D05]. Do not request indexing for a page that still shows noindex.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" template
(including /services/shopfront-signs/).

Reproducible problem and current output:
Crawl of 26 Nov 2026 (supplied) showed
<meta name="robots" content="noindex, follow"> in source and rendered
HTML on all 9 pages, with a self-referencing canonical and no
X-Robots-Tag. Reported repaired 26 Nov. The live test on
/services/shopfront-signs/ now shows indexing allowed (Mia, 27 Nov).
The other 8 pages have not been checked since the repair.

Intended output and affected scope:
All 9 service pages: 200, indexable, self-canonical, no noindex in meta
robots or X-Robots-Tag, in source, rendered and CDN-cached responses.
Scope is the /services/ section only.

Producer to change (or how to find it):
Not identified. Please record which one emitted the noindex and what
you changed: the SEO plugin's per-page or per-content-type robots
setting, the Service page v2 template, theme 4.3, or a staging setting
carried into production. Check the deployed HTML, not only the
settings screen. If two producers output robots meta, record both and
leave one owner.

Approved or authorised change, and restrictions:
MA-2 (1 Jul 2026) covers fixing template and plugin bugs that break
existing site behaviour. Mia can confirm this falls under it. URL,
redirect, content and new-feature changes need Mia's written approval.
Do not change intended exclusions.

Cases that must pass:
- Each of the 9 /services/ URLs, fetched logged out and uncached, and
  through the CDN: 200, no "noindex" in meta robots (source and
  rendered), no noindex X-Robots-Tag, self-referencing canonical.
- URL Inspection live test on each: "Indexing allowed? Yes"
  (run by Mia; screenshot with date).
- The repair survives a cache purge and a re-save of the Service page
  v2 template.

Cases that must stay unaffected:
- /thank-you/ keeps noindex.
- robots.txt still disallows /?s= and /wp-admin/ (admin-ajax.php
  allowed), and still declares the sitemap index.
- Blog, /industries/ and home pages stay indexable.
- /tag/ archives unchanged until Mia decides (A10).
- Quote form and phone links on service pages work (A2).

Recovery method:
A record of the setting or template before and after the change.
Restore the previous state only if the fix breaks the template, then
re-diagnose. Do not switch the setting back and forth.

Who verifies production, and how:
Sam runs a production check of all 9 URLs (source, rendered, headers,
cached and uncached) and sends the output with the date. Mia runs the
URL Inspection live test on each and saves dated screenshots. A
recrawl with the same settings as the 26 Nov crawl confirms that only
/thank-you/ carries noindex. Add a production robots-directive check
for each template to future release notes, as RN-11 recorded only a
staging test.
```

## 10. Open items and routes

**Unknowns and who can resolve them:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| State of the other 8 service pages after the repair | The A1 production checks and live tests | Sam, Mia |
| What produced the noindex, and what was changed | Sam's change record | Sam |
| Whether Google has reprocessed the pages | Indexed URL Inspection results with a last crawl date after 26 Nov; Page indexing report noindex count | Mia |
| When the services decline started | Daily Search Console data for `/services/` from 1 Oct | Mia |
| Other template changes in RN-11 | A3 comparison | Sam |
| Whether an early-November Google update was confirmed, and when it finished | Search Status Dashboard [D25] | Mia or Sam (public page) |
| Seasonality and demand | Year-on-year Search Console comparison, service query rows | Mia |
| Manual actions and security state | Report screenshots | Mia |
| How many quotes come from organic search | A5 reconciliation and a source field in the quote log | Mia, Ridgeline Web |
| Tag archive intended state | Owner decision | Mia |

**The three most useful items to send next:**

1. Sam's production check of all 9 service pages, with a note of what he changed.
2. Screenshots of the Manual actions and Security issues reports.
3. Daily and year-on-year Search Console data for `/services/`.

**Handoffs to other workflows:**

- **Measurement workflow:** the GA4 and quote log reconciliation and source tracking (A5). It needs the GA4 event definition, the form plugin settings and the log.
- **Content workflow:** if A3 finds that service page content, titles or calls to action changed materially. It needs the before-and-after comparison and Mia's approval scope.
- **Page or architecture planning:** the tag archive decision (A10), if Mia wants support deciding which archives help customers.

**Work state of every action:**

- **A1:**
  - Implemented and technically verified for "indexing allowed" on `/services/shopfront-signs/` only (Supplied, 27 Nov).
  - Repair reported for the other 8 pages but `Not verified`.
  - Not reprocessed for any page.
  - Outcome not reviewed.
- **A2 to A12:** Proposed.

No action in this report is approved by it. Recovery of service page traffic and quote requests is not promised. It depends on Google recrawling the pages and on the other explanations still open in section 7.
