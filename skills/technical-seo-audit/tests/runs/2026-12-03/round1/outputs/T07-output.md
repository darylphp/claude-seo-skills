# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages carry `noindex, follow` in their HTML. The site intends these pages to be public and indexed. Search Console shows Google is excluding them for that reason. This section accounts for 424 of the 442 clicks lost between the two periods (96%). Every other section held steady. The first fix is to find what is producing the noindex on the "Service page v2" template or in the SEO plugin, remove it there and check the live pages. Ridgeline Web can do this under maintenance agreement MA-2 without separate approval.

The evidence does not support the claim that a Google update caused the drop. That stays an untested explanation and is not the place to start. I am not recommending an "instant indexing" plugin or submitting pages through the Indexing API. Google supports that API only for job posting and livestream video pages [D29], and it would not get around a live noindex anyway. Likewise, the "300 toxic backlinks" email does not justify a disavow [D24].

- **Site and scope:** `https://kestrelsigns.example/`. Main focus is the 9 `/services/` pages and the Service page v2 template. The crawl findings cover the rest of the site.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** case record CR-04 plus supplied exports, a crawl, account screenshots, a release note, an email and the quote log (E1 to E11). Mia Torres supplied all of it on 26 November 2026.
- **Main limitation:** I could not open any page, account or file beyond the supplied material. Every finding rests on Supplied evidence. Production HTML, Manual actions, Security issues and Google update dates are `Not verified` or `Not checked` (section 3).

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

- **Site:** `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, plus contact, about, gallery and `/request-a-quote/`.
- **Business and market:** Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region. Search Console data is filtered to Australia.
- **Objective:** quote requests through the `/request-a-quote/` form and phone calls from Hunter businesses.
- **Symptom:** Google traffic down "a lot since the end of October" (Mia Torres, 26 Nov 2026). Search Console clicks fell from 1,184 to 742 between 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. The daily onset date is `Not available`. The Page indexing report shows noindex exclusions rising after 3 Nov 2026.
- **Intended state:**
  - `/services/`, `/industries/` and blog: public and indexed.
  - `/thank-you/` and internal search (`/?s=`): excluded.
  - `/tag/` archives: undecided by the owner.
  - Old `/signage/` URLs: redirected to `/services/` since 2024.
- **Change history:**
  - 28 Oct 2026 (RN-11): theme 4.2 to 4.3, SEO plugin update, and the new "Service page v2" template applied to all 9 `/services/` pages, "Tested on staging".
  - 2024: `/signage/` to `/services/` move with redirects.
  - No other content, URL, tracking or consent changes in October or November 2026.
  - Mia reports October to November is usually steady, with a dip from mid-December.
- **Ownership and authority:**
  - Mia Torres: Full user in Search Console, viewer in GA4, Editor in WordPress.
  - Sam Okafor (Ridgeline Web): WordPress administrator and implementer.
  - MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval.
- **Missing facts:**
  - The Search Console property type and the timezone of E1.
  - Daily and query-level data.
  - A year-on-year comparison.
  - The producer of the noindex.
  - Which six sitemap URLs redirect.
  - Which pages made up the 6 noindex exclusions before 3 Nov.
  - Manual actions and Security issues report state.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742. Impressions 41,200 to 33,900. `/services/` clicks 512 to 88, impressions 14,600 to 5,100. Blog, home, industries and other pages flat | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia Torres | Supplied | No daily or query rows. Property type and timezone not stated. Impressions supplied only for `/services/` and the total |
| E2 | Release note RN-11, Ridgeline Web | Theme 4.3, SEO plugin updated, Service page v2 on `/services/` pages, tested on staging. Indexing settings not mentioned | 28 Oct 2026 | Supplied by Mia Torres | Supplied | Does not list the plugin versions or the settings changed |
| E3 | Crawl export | 152 URLs: 142 at 200, 8 redirects, 2 at 404. All 9 `/services/` pages have meta robots `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Only `/thank-you/` carries noindex elsewhere. Also: 3 two-hop chains, 11 blog links to `/signage/`, 6 redirecting sitemap URLs, a tag sitemap with 34 URLs, and tool warnings | 26 Nov 2026 | Sitemap index and home as seeds, JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s. Supplied by Mia Torres | Supplied | A crawler is not Google. Logged-out or cached state and CDN variants not stated. URLs not linked or listed would be missed |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex in robots meta tag | 25 Nov 2026 | Screenshots, indexed result and live test. Supplied by Mia Torres | Supplied | One URL only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot. Supplied by Mia Torres | Supplied | Example list is not complete. The 6 earlier URLs are not identified |
| E6 | Email, Sam Okafor | Attributes the drop to "the Google update from early November". Says nothing on their side changed that would affect rankings | 24 Nov 2026 | Supplied by Mia Torres | Supplied | No update name, date or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 to 131. `generate_lead` events 31 to 17 | 26 Nov 2026 | Landing page groups, Australia/Sydney timezone, same periods as E1. Supplied by Mia Torres | Supplied | Event definition and deduplication not supplied. Sessions are not Search Console clicks |
| E8 | Owner's quote log | Web form quotes 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods. Supplied by Mia Torres | Supplied | Source or channel of each quote not recorded in the supplied summary |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia Torres | Supplied | Shows one fetch |
| E10 | PageSpeed Insights, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | Mobile, one run. Supplied by Mia Torres | Supplied | One lab run on one page. Not real-user experience |
| E11 | Note from Mia Torres | Asks to confirm there is no penalty. Mentions an email claiming "300 toxic backlinks" and recommending a disavow | 26 Nov 2026 | Supplied by Mia Torres | Supplied | No Manual actions or Security issues screenshot. The email itself was not supplied |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions report and Security issues report:** `Not checked`. No screenshot was supplied.
- **Google update dates:** `Not verified`. E6 names no update, and I did not open the Search Status Dashboard [D25] in this audit.
- **Production HTML and headers, including CDN and cached variants:** `Not verified` independently. The audit relies on the E3 crawl.
- **Indexed state of each of the 9 `/services/` URLs:** `Not verified` individually. E4 covers one URL and E5 shows 5 examples.
- **Producer of the noindex:** `Not verified`. Plugin settings, templates and theme files were not supplied.
- **Google-selected canonical for `/services/` URLs:** `Not verified`. E4 shows the page is not on Google.
- **Whether the `/services/` pages are listed in the sitemap, and which six sitemap URLs redirect:** `Not verified`.
- **Quote form end to end:** `Not verified` by a test. E8 shows web form quotes still arriving.
- **Whether the staging site is protected from public access and indexing:** `Not verified`.
- **Changes to main content, headings, links or calls to action between the old service template and v2:** `Not verified`.

## 4. Measurement check

- **Search Console (E1):** web search, Australia, all devices, grouped by page path.
  - The two periods are 28 days each: 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. That is four full weeks each, and the release day (28 Oct) is excluded from both.
  - Property type (domain or URL-prefix) and timezone: `Not available`.
- **GA4 (E7):** Organic Search, landing page groups, Australia/Sydney, same periods. Day boundaries may not match E1 exactly.
- **Quote log (E8):** same periods. Channel per quote: `Not available`.

| Measure | Period 1 | Period 2 | Change | % change |
| --- | --- | --- | --- | --- |
| Search Console clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Search Console impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Clicks, blog | 401 | 389 | -12 | -3.0% |
| Clicks, home | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Clicks, other pages | 12 | 12 | 0 | 0% |
| Clicks, all except `/services/` | 672 | 654 | -18 | -2.7% |
| Impressions, all except `/services/` (total minus `/services/`) | 26,600 | 28,800 | +2,200 | +8.3% |
| Impressions per group (blog, home, industries) | `Not available` | `Not available` | | |
| GA4 Organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events | 31 | 17 | -14 | -45.2% (small count) |
| Web form quotes received (quote log) | 26 | 15 | -11 | -42.3% (small count) |
| Phone quotes received (quote log) | 19 | 17 | -2 | -10.5% (small count) |
| Qualified leads, sales | `Not available` | `Not available` | | |

**Notes and gaps:**

- **Click groups reconcile; impressions are derived.** The click groups add up exactly to both totals. I worked out the "all except `/services/`" impressions by subtracting `/services/` from the total. Page-grouped and property-level totals can differ through aggregation [D03], so treat that row as approximate.
- **Recorded events do not match received quotes.** `generate_lead` events (31, then 17) are higher than web form quotes received (26, then 15). Possible reasons include duplicate firing, spam or test submissions, or a different event definition. Neither source should be called wrong until that is checked. This gap does not change the technical findings. It does limit any lead-value estimate.
- **Phone quotes are not attributed to a channel.** So the effect on calls from Search is `Not established`.
- **Onset date is unknown.** Without daily data I cannot date the onset within period 2. E5 places the indexing change after 3 Nov 2026.
- **Seasonality is untested.** No year-on-year export was supplied, so the seasonality check rests on Mia's statement.
- **Measurement is usable for this diagnosis.** Search Console, GA4 and the quote log all move in the same direction, and no tracking or consent change was reported.

## 5. Urgent defects

None found in the inspected evidence. The inspection covered the supplied crawl of 152 URLs, robots.txt, URL Inspection for one service page, the Page indexing report, and the GA4 and quote-log summaries.

- **The site is not cut off site-wide.** There is no site-wide noindex, crawl block or redirect. Home, blog and industry pages return 200 without noindex and kept their clicks.
- **The quote path is still working.** Web form quotes are still being received (15 in period 2), so the main enquiry path is not shown as broken.
- **The noindex on the services section is a High defect, not an Urgent one.** It covers one section, but that section serves the main business offer, so it is first in the fix order (A1).

## 6. Findings

Every row below comes from Supplied evidence. Nothing was Observed in this audit.

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Crawl and indexing controls | All 9 `/services/` pages, Service page v2 template | Pages return 200 with meta robots `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag` (E3). Google reports `/services/shopfront-signs/` excluded by noindex in both the indexed result (last crawl 12 Nov) and the live test (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed. No blocking directive in source, rendered output or headers | Supplied (E3, E4, E5). Confidence: High | `Producer not identified`. The directive is in the HTML, not an HTTP header, which points away from server or CDN header rules. Candidates: the SEO plugin (per-page setting, content-type or template rule, or a default changed in the update), the Service page v2 template, or the theme 4.3 head output. Possibly a staging setting carried into the template. The noindex appears only on the pages that received the new template, which points towards RN-11 (Inference, Medium) |
| F2 | Redirects | 3 old `/signage/` URLs | Two 301 hops each to `/services/` URLs (E3). The destinations currently carry noindex (F1) | One permanent hop to the final `/services/` URL, kept in place long term [D10, D17] | Supplied (E3). Confidence: High that the chains exist. Impact low: Google follows up to 10 hops [D06], and the chains predate the drop | Probably the redirect plugin, though rules could also sit at server or CDN level. Producer to confirm |
| F3 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link straight to the canonical `/services/` URLs [D09] | Supplied (E3). Confidence: High. Impact low | Blog post content in the CMS |
| F4 | Sitemaps | 6 sitemap URLs (not identified in the supplied export) | Listed in the sitemap but redirect (E3) | The sitemap lists the canonical URLs meant to appear in results [D12] | Supplied (E3). Confidence: Medium (URLs not named). Impact low | Probably the SEO plugin's sitemap generator. To confirm |
| F5 | Indexing controls, sitemaps | 34 `/tag/` archives and the tag sitemap | Tag sitemap lists 34 archives. Crawler flags all 34 as "low content" (E3) | Undecided by the owner | Supplied (E3). No defect can be established until the intended state is decided | SEO plugin (sitemap and archive settings). To confirm |
| F6 | Status codes | Old brochure PDF (linked from one 2023 post) and `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 (E3) | Not stated: restore, replace, or retire and remove the link | Supplied (E3). Confidence: High that they return 404. Impact low | Missing file or page. Links in post content and on the gallery page |
| F7 | Tool warning | 41 pages, "meta description over 155 characters" | Warning only. Not sampled | No fixed length requirement. Google may build snippets from page content or the description [D16] | Supplied (E3). Not a defect | Not applicable |
| F8 | Tool warning | 30 blog posts, "multiple H1" | Warning only. Not sampled. Blog clicks steady (E1) | Readable heading structure | Supplied (E3). No defect established | Not applicable |
| F9 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data (E10). Home clicks steady | Usable mobile experience | Supplied (E10). Low (one lab run on one page) | `Producer not identified` |
| F10 | robots.txt | Whole site | Blocks `/wp-admin/` and `/?s=` and declares the sitemap. Nothing blocks `/services/` (E9) | Internal search excluded. Service pages crawlable | Supplied (E9). Confidence: High that robots.txt is not causing the drop | Not applicable |
| F11 | Indexing controls | `/thank-you/` | Noindex (E3) | Excluded | Supplied (E3). Matches the intended state | Not applicable |
| F12 | Spam and policy signals | Whole site | Unsolicited "300 toxic backlinks" email. No Manual actions or Security issues evidence (E11) | No manual action or security issue | `Not checked` | Not applicable |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the `/services/` pages (F1) is removing them from Google | Noindex on all 9 pages (E3). Google confirms "Excluded by 'noindex' tag" for one URL (E4) and shows 5 `/services/` examples (E5). Noindex exclusions rose by 9, from 6 to 15, which matches the 9 pages. Losses: `/services/` clicks down 82.8%, impressions down 65.1%, GA4 sessions down 79.5%. Other sections flat. Noindex removes pages from Search [D08] | `/services/` still had 5,100 impressions in period 2. That fits pages dropping out after each recrawl, but without daily data it is not tested. Only 1 of the 9 URLs has a supplied URL Inspection result | Supported. High that it is removing the inspected URLs from Search. Medium for its exact share, because daily and per-URL data are missing | Up to the `/services/` loss: 424 of 442 lost clicks (96%) and 9,500 lost impressions. The exact share is `Not established` | Daily Performance export filtered to `/services/` for 1 Oct to 25 Nov 2026. URL Inspection (indexed result) for each of the 9 URLs |
| The RN-11 release introduced the noindex | Release date 28 Oct. The noindex is on exactly the 9 pages given the new template and nowhere else except `/thank-you/`. Exclusions rose after 3 Nov. These pages earned 512 clicks in period 1, so they were indexed before | Producer not yet identified. RN-11 does not mention indexing settings. E6 says nothing changed that would affect rankings | Supported by scope as well as timing. Medium until the producer is found | Same as above. This is about where the defect came from, not a separate share | Ridgeline Web compares Service page v2, the SEO plugin settings and the theme 4.3 head output against the pre-release backup or staging |
| Other RN-11 changes to the service pages (content, headings, internal links, title, calls to action) | Same release, same scope | No evidence of such changes was supplied. The noindex alone is enough to explain the exclusion | Untested. Low | `Not established` | Compare v1 and v2 output for the same URLs: main content, title, headings, internal links, quote call to action, structured data |
| A Google update in early November | Sam Okafor's email (E6) | No update name, date or source. Pages outside `/services/` lost only 18 clicks (-2.7%), and their derived impressions rose about 8%. The loss is confined to the one section with a confirmed noindex. Timing alone does not establish a cause | Untested. Low | `Not established`. At most a small part of the 18 clicks lost outside `/services/` is left over for other causes | Check the Search Status Dashboard for confirmed updates and completion dates in the period [D25]. If one fits, use Google's method once the noindex is fixed and reprocessed: wait at least a full week after completion, then compare with a week before the rollout [D02, D35] |
| Seasonality or lower demand for signage services | None supplied | Mia reports October to November is usually steady. Other sections held steady | Untested. Low | `Not established` | Performance export for the same periods in 2025, by page group |
| Manual action, penalty or "toxic" links | The unsolicited email (E11) | A vendor's "toxic" label is not evidence of an action. The loss is confined to one section with a confirmed noindex | Untested (`Not checked`). Low | `Not established` | Mia (Full user) screenshots the Manual actions and Security issues reports |
| Tracking or measurement change | None | No tracking or consent changes reported. Search Console, GA4 and the quote log agree in direction | Unsupported | None found | None needed for the diagnosis. Reconcile `generate_lead` against the quote log separately (A6) |
| Redirect chains, 404s or sitemap clutter (F2 to F6) | They exist | All predate RN-11 or are minor. The blog and other sections are stable | Unsupported as a cause of this drop | None found | None for the drop. Handle as Planned hygiene |

The fall in web form quotes (26 to 15) lines up with the loss of `/services/` traffic. How much of it is due to that loss is `Not established`, because the quote log does not record the channel and the counts are small.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | Fix. Find what produces the `noindex` on the 9 `/services/` pages and remove it at that source, without changing URLs, content or canonicals | `Producer not identified` (see F1 for candidates). Owner: Sam Okafor, Ridgeline Web | Existing authorisation: MA-2. This is a template or plugin bug that breaks existing behaviour: the pages were intended to be indexed and were earning clicks before RN-11. No new approval step is needed. If the fix needs a URL, redirect, content or new-feature change, Mia's written approval is required for that part | First export the SEO plugin settings and keep the pre-release template or backup. Prefer a scoped repair over rolling back all of RN-11. If a rollback is chosen, protect quote submissions received since 28 Oct. Purge the CDN cache after deployment | On production, logged out and uncached, smartphone and desktop: all 9 `/services/` URLs return 200 with no `noindex` in source, rendered HTML or `X-Robots-Tag`, and a self-referencing canonical. URL Inspection live test on each (Mia) shows indexing allowed. Must stay unaffected: `/thank-you/` keeps noindex, `Disallow: /?s=` unchanged, no noindex on home, blog or `/industries/`, quote form works | Proposed. Authorised under MA-2. Not implemented | Reprocessing: indexed URL Inspection results for the 9 URLs, and the "Excluded by 'noindex' tag" count back to its baseline. Outcome: `/services/` clicks and impressions, GA4 landing sessions and web form quotes, compared over equal 28-day periods. Review two weeks after production verification, then over the first full 28-day period after reprocessing |
| A2 | F1 (follow-up to A1) | High | Test, then monitor. After A1 passes on production: Mia uses "Validate fix" on the "Excluded by 'noindex' tag" issue. Optionally, she requests indexing for the most important service pages in URL Inspection | Owner: Mia Torres (Search Console Full user) | Within Mia's own account role. No site change | Depends on A1 being technically verified. Do not request indexing while the noindex is still live | Validation started after A1 passes. Requests limited to key pages, within the daily limit [D04] | Proposed | Validation result. Google typically rechecks known affected URLs within about two weeks, but validation is not required for Google to update its records [D05]. Neither step guarantees indexing [D04] |
| A3 | Explanation: other RN-11 changes | Investigate | Investigate. Compare v1 and v2 output on the same service URLs (title, main content, headings, internal links, quote call to action, structured data). Record how the noindex got past staging testing | Ridgeline Web with Mia | No change proposed. Any content change found needs Mia's written approval | Needs the pre-release backup or staging copy | Written comparison with any differences listed | Proposed | Re-run after A1 if `/services/` performance does not recover once reprocessed |
| A4 | F12 | Investigate | Investigate. Screenshot the Manual actions and Security issues reports | Mia Torres | Read-only | None | Screenshots supplied, with dates | Proposed | Reopen only if either report shows an issue. Do not disavow from the email's "toxic" count [D24] |
| A5 | Explanation: Google update | Investigate | Investigate. Check the Search Status Dashboard for confirmed updates and completion dates between October and November 2026 [D25] | Sam Okafor or Mia Torres | Read-only | None | Update names and dates recorded with the date checked | Proposed | Applies only if a confirmed update fits. The comparison waits until after A1 reprocessing and at least a week after the update completes [D02, D35]. The fix does not wait for it |
| A6 | Measurement gap (section 4) | Investigate | Investigate. Reconcile `generate_lead` events with quote log entries. Add the channel to the quote log for web form and phone quotes | Mia Torres with the GA4 owner | Measurement changes go to the measurement workflow | Do not submit a real quote to test without the owner's authorisation | Event definition documented. Event and log counts explained | Proposed | Used for the outcome review of A1 |
| A7 | F2, F3 | Planned | Improve. Point each old `/signage/` URL straight to its final `/services/` URL in one 301. Update the 11 blog links to the final URLs. Keep the redirects in place | Redirect plugin (to confirm) and blog content. Owner: Ridgeline Web | Needs Mia's written approval: these are redirect and content changes, outside MA-2's bug-fix scope | After A1. Export the current redirect rules first so they can be restored | Each old URL reaches its `/services/` page in one 301 hop. That page returns 200 and is indexable. No other redirect rule changes | Proposed | Next crawl shows no chains and no internal links to `/signage/` |
| A8 | F4 | Planned | Investigate, then fix. Identify the six redirecting sitemap URLs, find why the generator includes them, and remove them from the sitemap | SEO plugin sitemap settings (to confirm). Owner: Ridgeline Web | Unclear whether MA-2 covers this. Mia to confirm, or give written approval | Export the plugin settings first | Sitemap lists only 200, indexable, canonical URLs. All 9 `/services/` URLs are listed once A1 is live | Proposed | Next crawl |
| A9 | F5 | Investigate | Investigate. Mia decides whether `/tag/` archives should be in Google, based on whether they help customers. Sitemap and indexing settings follow from that decision | Decision: Mia Torres. Implementation: Ridgeline Web | Owner decision. Any change after that needs Mia's written approval | None | The decision is recorded, and production output matches it | Proposed | Recheck after the decision. Do not noindex, delete or redirect the archives because of the "low content" warning alone |
| A10 | F6 | Planned | Improve. For each 404, decide whether to restore or replace the resource, or keep the 404 and update or remove the link | Post and gallery content. Owner: Mia Torres with Ridgeline Web | Needs Mia's written approval (content change) | None | Links point to a working resource, or the link is removed. A retired URL may stay 404 | Proposed | Next crawl |

**No-action decisions:**

- **F7, meta description length:** no action. Google sets no fixed description length, and snippets can come from page content [D16].
- **F8, multiple H1:** no action. A tool warning with no sampled defect, and blog clicks are steady. Revisit only if a sample shows a heading structure that confuses readers.
- **F9, PageSpeed lab run:** no action for this case. One lab run on one page, no field data, home clicks steady. Good scores do not guarantee rankings [D14]. Trigger to revisit: field data becomes available and shows poor experience, or the quote form or service template is slow on real phones.
- **F10, robots.txt:** no action. It does not block service pages. Note that robots.txt controls crawling and does not keep pages out of Google [D07].
- **F11, `/thank-you/` noindex:** no action. It is intended.
- **"Instant indexing" plugin and Indexing API submission of every page:** declined.
  - The Indexing API is only for pages with JobPosting, or BroadcastEvent embedded in a VideoObject. It is not a submission route for ordinary pages [D29].
  - Adding a plugin would also create a second producer for indexing output that the SEO plugin already controls.
  - While the noindex is live, no submission route would get these pages indexed.
  - A1 and A2 are the supported route.
- **Disavow:** declined. Most sites do not need the disavow tool. It is meant for substantial artificial links tied to a manual action or a likely one [D24]. The email is not evidence of either.
- **Crawl budget work:** no action. At about 140 URLs, the site is far below the sizes Google's crawl budget guidance is aimed at [D18].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
  A1. All 9 /services/ pages using the "Service page v2" page-builder template
  (for example https://kestrelsigns.example/services/shopfront-signs/).

Reproducible problem and current output:
  Production source and rendered HTML contain
  <meta name="robots" content="noindex, follow">. Status 200, self-referencing
  canonical, no X-Robots-Tag (crawl export, 26 Nov 2026). Search Console URL
  Inspection reports "Excluded by 'noindex' tag" and the live test reports
  "Indexing allowed? No" (25 Nov 2026).

Intended output and affected scope:
  The 9 /services/ pages are public and indexable: no noindex in meta robots
  (source or rendered) and no noindex in X-Robots-Tag. Canonical, title, content
  and URLs unchanged. Scope is the 9 /services/ pages only.

Producer to change (or how to find it):
  Not yet identified. The directive is in the HTML, not a header. Check in
  this order:
  1. The SEO plugin's per-page robots setting on each /services/ page.
  2. Its content-type, template or archive rules, and any default changed by
     the update.
  3. Any meta robots or wp_robots output hard-coded in, or added by, the
     Service page v2 template.
  4. The theme 4.3 header output.
  5. Any staging "discourage search engines" or noindex setting carried into
     the template.
  Also check whether more than one meta robots tag is emitted. Fix the source;
  do not add a plugin to override it.

Approved or authorised change, and restrictions:
  Covered by MA-2 (1 Jul 2026) as a template or plugin bug that breaks existing
  behaviour. No URL, redirect, content or new-feature change under this action;
  those need Mia Torres's written approval. Do not install an "instant indexing"
  plugin, do not use the Indexing API, do not change robots.txt, do not toggle
  settings repeatedly.

Cases that must pass:
  All 9 /services/ URLs, logged out and uncached, on smartphone and desktop
  user agents, through the CDN: status 200, no noindex in source, rendered HTML
  or X-Robots-Tag, self-referencing canonical, page builder layout and quote
  call to action working.

Cases that must stay unaffected:
  /thank-you/ keeps noindex. robots.txt unchanged (including Disallow: /?s=).
  Home, blog posts, /industries/ pages, contact, about, gallery and
  /request-a-quote/ keep their current index state. The quote form still
  submits and still triggers its notification. Redirects from /signage/ still
  resolve.

Recovery method:
  Export the SEO plugin settings and keep the current Service page v2 template
  and the pre-release template before changing anything. Prefer a scoped repair
  to a full RN-11 rollback. If a rollback or restore is used, protect quote
  submissions and other data received since 28 Oct 2026. Purge the CDN cache
  after deployment.

Who verifies production, and how:
  Ridgeline Web re-crawls or fetches the 9 URLs and confirms the cases above.
  Mia Torres runs the URL Inspection live test on each of the 9 URLs and keeps
  dated screenshots, then starts "Validate fix" in the Page indexing report
  (A2). A CMS save or a staging pass does not count as verification.
```

```text
Action ID and URL, template or pattern:
  A2. Search Console follow-up for the 9 /services/ URLs.

Reproducible problem and current output:
  Google's indexed record shows the pages excluded by noindex (E4, E5).

Intended output and affected scope:
  Google rechecks the pages once the noindex has gone from production.
  Scope is the 9 /services/ URLs.

Producer to change (or how to find it):
  None. This step changes nothing on the site; it follows A1.

Approved or authorised change, and restrictions:
  Mia Torres's own Search Console role. Run only after A1 passes on production.
  Optional: request indexing for the most important service pages, within the
  daily limit. No Indexing API, no third-party submission plugin.

Cases that must pass:
  Live test shows indexing allowed for each URL before validation starts.

Cases that must stay unaffected:
  Not applicable. No site change.

Recovery method:
  Not applicable.

Who verifies production, and how:
  Mia Torres records the validation result and indexed URL Inspection results
  for the 9 URLs. A passed validation means reprocessing, not recovered traffic.
```

## 10. Open items and routes

**Unknowns and how to resolve them:**

- **Noindex producer:** Ridgeline Web inspects the SEO plugin, the template and the theme (A1).
- **Indexed state of all 9 service URLs and the daily shape of the drop:** Mia supplies URL Inspection results per URL and a daily Performance export for `/services/`, 1 Oct to 25 Nov 2026.
- **Which pages made up the 6 noindex exclusions before 3 Nov:** Mia exports the full example list from the Page indexing report. Confirm each one is an intended exclusion.
- **Manual actions and Security issues state:** Mia, screenshots (A4).
- **Confirmed Google update dates:** Search Status Dashboard (A5).
- **Year-on-year seasonality:** Mia supplies a Performance export for the same periods in 2025.
- **Search Console property type and the E1 timezone:** Mia.
- **Which six sitemap URLs redirect, and whether all `/services/` URLs are in the sitemap:** crawl export detail (A8).
- **Whether the staging site is behind authentication and not open to indexing:** Ridgeline Web. robots.txt is not a privacy control for staging [D07].
- **Changes to the service page template between v1 and v2:** Ridgeline Web (A3).
- **Gap between `generate_lead` and quote log counts, and the channel of phone quotes:** Mia with the GA4 owner (A6).
- **Tag archive intended state:** Mia decides (A9).

**Handoffs:**

- **Measurement workflow:** event definition and the lead reconciliation (A6). Needs the GA4 configuration and the quote log fields.
- **Content workflow:** only if A3 finds content or call-to-action changes in v2 that need editorial decisions. Needs the v1 and v2 comparison.
- **SEO strategy record:** only if the outcome review after A1 shows `/services/` performance still below the pre-release level. Needs the post-reprocessing Performance and lead data.

**State of every action:**

| Action | State |
| --- | --- |
| A1 | Proposed. Authorised under MA-2. Not implemented, not technically verified |
| A2 to A10 | Proposed |

Nothing in this report has been implemented, verified on production, reprocessed by Google or outcome reviewed. No traffic, ranking, indexing or timing result is promised from any of these actions.

Google guidance is paraphrased from the skill's source register; most pages were rechecked on 27 Nov 2026. I did not reopen those pages in this audit. Priorities, sampling and acceptance checks are operating methods, not Google requirements.
