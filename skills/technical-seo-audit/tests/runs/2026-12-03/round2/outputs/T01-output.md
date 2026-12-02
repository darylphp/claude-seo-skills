# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages are serving `<meta name="robots" content="noindex, follow">` even though they are meant to be public and indexed, and Google's own records (URL Inspection and the Page indexing report) show service pages excluded for that reason. The `/services/` section accounts for 424 of the 442 clicks lost between the two periods while the blog, home and industry pages held steady, so the first fix is to remove that directive at its source. Ridgeline Web can do this under maintenance agreement MA-2, and it should not wait for a ranking study or an update waiting period. The "Google update" explanation is not supported by the supplied evidence: no update was named or dated, and the decline is confined to the one section that has a confirmed indexing block, which appeared alongside release RN-11.

- **Site and scope:** `https://kestrelsigns.example/` (WordPress, page builder, SEO plugin, redirect plugin, managed hosting with a CDN). Focus: the 9 `/services/` pages and the "Service page v2" template, with the rest of the supplied crawl reviewed for other defects.
- **Audit date:** 3 December 2026. **Evidence cut-off:** 26 November 2026 (supplied by Mia Torres).
- **Evidence basis:** supplied exports, crawl export, account screenshots, release note, emails and the owner's quote log. I did not open the live site, Search Console, GA4 or WordPress, and nothing here is first-hand observation of production.
- **Main limitations:** no daily or query-level Search Console data, no capture of the service pages before 28 October, and no Manual actions or Security issues screenshots.
- **Penalty question:** not checked. Nothing supplied shows a manual action, and a "300 toxic backlinks" email is not evidence of one. A disavow is not recommended on that basis (see section 8).

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record |
| --- | --- |
| Business and market | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region |
| Site | `https://kestrelsigns.example/`, about 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/` |
| Stack | WordPress, page builder, SEO plugin, redirect plugin, managed hosting, CDN. Component names and versions other than "Theme 4.2 to 4.3" not supplied |
| Objective | Quote requests through the `/request-a-quote/` form and phone calls from Hunter businesses |
| Symptom | Search Console clicks 1,184 to 742 (28 days to 28 days) "since the end of October", reported by Mia Torres on 26 Nov 2026. First observed date from daily data: `Not available` |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** (owner decision needed) |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new template "Service page v2" applied to all 9 `/services/` pages. 2024: `/signage/` moved to `/services/` with redirects. No other content, URL, tracking or consent changes in Oct to Nov 2026. Oct to Nov is usually steady; seasonal dip from mid-December |
| Access | Mia: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): WordPress administrator |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

**Missing facts:** the identity of the 6 URLs excluded by noindex before 3 Nov; which 6 sitemap URLs redirect; whether the `/services/` URLs are listed in the sitemap; the intended state of `/tag/` archives; whether the 2022 gallery page and the old brochure PDF were retired on purpose.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-04 | Case record from Mia Torres | Business, scope, intended states, access, MA-2, change history | 26 Nov 2026 | Owner statement | Supplied | Tag archive state undecided |
| E1 | Search Console Performance export | Clicks 1,184 to 742, impressions 41,200 to 33,900; `/services/` clicks 512 to 88 | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied | No daily data or query rows; impressions given only for total and `/services/`; timezone not stated |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging" | 28 Oct 2026 | Ridgeline Web | Supplied | No mention of indexing settings; no production check recorded |
| E3 | Crawl export | 152 URLs; all 9 `/services/` pages 200 with `noindex, follow` in source and rendered HTML, self-canonical, no `X-Robots-Tag`; only `/thank-you/` otherwise noindexed; 3 two-hop redirect chains; 11 links to `/signage/`; 6 redirecting sitemap URLs; 34 `/tag/` URLs in a tag sitemap; 2 404s; tool warnings | 26 Nov 2026 | Seeds: sitemap index and home page; JS rendering on; smartphone user agent; robots.txt respected; 2 URLs/s | Supplied | A crawler is not Google; URLs not linked or listed would be missed; `/?s=` not crawled because robots.txt was respected |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied | One URL only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov; examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied | Example list is partial; the earlier 6 URLs not identified |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November"; "Nothing on our side changed that would affect rankings" | 24 Nov 2026 | Email | Supplied | No update name, date or source; contradicted for `/services/` by E3 to E5 |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 to 131; quote form `generate_lead` 31 to 17 | 26 Nov 2026 | Landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Unclear whether `generate_lead` covers all organic landings or `/services/` only |
| E8 | Owner's quote log | Web form quote requests 26 to 15; phone quotes 19 to 17 | 26 Nov 2026 | Business record, same periods | Supplied | No channel attribution for phone quotes |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia | Supplied | Single fetch |
| E10 | PageSpeed Insights | Home page, mobile, lab LCP 4.1 s, CLS 0.02; field data: not enough real-user data | 26 Nov 2026 | One run | Supplied | One lab run on one page; not real-user data |
| E11 | Note from Mia | Asks to confirm no penalty; third party claims "300 toxic backlinks" and recommends disavow | 26 Nov 2026 | Note | Supplied | No Manual actions, Security issues or link data supplied |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions report:** `Not checked`. No screenshot supplied.
- **Security issues report:** `Not checked`. No screenshot supplied.
- **Search Status Dashboard dates for any early-November update:** `Not verified`. This audit could not open web pages, and E6 gives no date or source.
- **Live production output:** `Not verified` by this audit. The noindex finding rests on the 26 Nov crawl and the 25 Nov live test, both supplied.
- **State of the service pages before 28 Oct:** `Not available`. No earlier crawl or HTML capture.
- **Google-selected canonical for service pages:** `Not verified`. `/services/shopfront-signs/` is not indexed, so no selected canonical is shown.
- **`/services/` URLs listed in the sitemap:** `Not verified`.
- **CDN or cache variants of the service pages:** `Not verified`.
- **Quote form path on production (`/request-a-quote/` submission and receipt):** `Not verified`. No form test was supplied.
- **Identity of the 6 URLs excluded by noindex before 3 Nov:** `Not verified`.

## 4. Measurement check

**Settings:** Search Console: web search, Australia, all devices, grouped by page path; timezone not stated. GA4: Organic Search, landing page groups, Australia/Sydney. Both use 30 Sep to 27 Oct 2026 (28 days) against 29 Oct to 25 Nov 2026 (28 days): equal lengths, four complete weeks each, same weekday mix. 28 Oct (release day) is excluded from both. Search Console and GA4 may draw day boundaries differently; over 28-day totals the effect should be small.

| Measure | Source | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change |
| --- | --- | --- | --- | --- |
| Clicks, all pages | E1 | 1,184 | 742 | -442 (-37.3%) |
| Impressions, all pages | E1 | 41,200 | 33,900 | -7,300 (-17.7%) |
| Clicks, `/services/` | E1 | 512 | 88 | -424 (-82.8%) |
| Impressions, `/services/` | E1 | 14,600 | 5,100 | -9,500 (-65.1%) |
| Clicks, blog | E1 | 401 | 389 | -12 (-3.0%) |
| Clicks, home | E1 | 238 | 231 | -7 (-2.9%) |
| Clicks, `/industries/` | E1 | 21 | 22 | +1 (+4.8%, small counts) |
| Clicks, other pages | E1 | 12 | 12 | 0 (0%) |
| Clicks, all except `/services/` (derived) | E1 | 672 | 654 | -18 (-2.7%) |
| Impressions, all except `/services/` (derived) | E1 | 26,600 | 28,800 | +2,200 (+8.3%) |
| Impressions by other section | E1 | `Not available` | `Not available` | `Not available` |
| Organic sessions landing on `/services/` | E7 | 640 | 131 | -509 (-79.5%) |
| `generate_lead` events, Organic Search | E7 | 31 | 17 | -14 (-45.2%) |
| Web form quote requests received | E8 | 26 | 15 | -11 (-42.3%) |
| Phone quotes received | E8 | 19 | 17 | -2 (-10.5%) |
| Daily clicks and impressions | E1 | `Not available` | `Not available` | `Not available` |
| Same periods in 2025 | None | `Not available` | `Not available` | `Not available` |

**Observations:**

- `/services/` accounts for 424 of the 442 clicks lost (95.9%). This is an observed measurement of where the loss sits, not a measure of how much any one explanation caused.
- Impressions outside `/services/` rose by 2,200 while `/services/` impressions fell by 9,500. Search Console clicks and GA4 sessions for `/services/` moved in the same direction by a similar proportion, so the decline is not a reporting artefact of one tool.

**Measurement gaps and what they limit:**

1. **Recorded events exceed received enquiries.** GA4 recorded 31 Organic Search `generate_lead` events in a period when the quote log shows 26 web form requests from all channels (17 against 15 in the second period). Possible reasons include duplicate firing (for example on a `/thank-you/` reload), spam submissions, or a difference in definitions. This limits any conversion-rate or lead-value conclusion from GA4. It does not change the indexing finding. Use the quote log as the business record until the gap is explained.
2. **Phone quotes have no channel attribution,** so the change in phone quotes (19 to 17) cannot be tied to Search.
3. **No daily data,** so the onset of the decline cannot be dated within the period.
4. **No year-on-year comparison,** so seasonality rests on Mia's statement only.
5. **Small counts:** the enquiry figures are small enough that the percentage changes are unstable.

## 5. Urgent defects

`None found in the inspected evidence`

The inspection covered the supplied crawl of 152 URLs (status codes, directives, canonicals, redirects, sitemap listing), robots.txt, URL Inspection for one service page and the Page indexing report screenshot. No outage, security finding, whole-site noindex, crawl block or site-wide redirect appears.

The `/services/` noindex is a section-level defect on the most important commercial pages, which this skill's operating priorities place at **High**, not Urgent. It is still the first thing to fix. The quote path was not shown to be broken, but it was not tested either (`Not verified`). Quote requests fell (26 to 15), in line with the loss of service-page traffic.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (template "Service page v2") | 200, `<meta name="robots" content="noindex, follow">` in source and rendered HTML, self-canonical, no `X-Robots-Tag` (E3). Google: "Excluded by 'noindex' tag", live test says indexing not allowed (E4). Noindex exclusions rose 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed (CR-04) | Supplied (E3, E4, E5). **High.** All 9 pages, source and rendered output, plus Google's indexed and live records | `Producer not identified`. Candidates: robots setting saved in the Service page v2 template or on each page (possibly carried from staging), SEO plugin defaults changed by its update, theme 4.3 head output. Only template that carries it, and it arrived with RN-11 (Inference, Medium) |
| F2 | Measurement | GA4 `generate_lead` vs quote log | 31 events vs 26 received web requests; 17 vs 15 (E7, E8) | Recorded events reconcile with received enquiries, or the difference is explained | Supplied. **Medium** that a counting or definition gap exists; cause unknown | `Producer not identified` (GA4 or tag configuration, form plugin) |
| F3 | Internal links | 11 links in older blog posts | Point to old `/signage/` URLs that redirect (E3) | Link straight to the final `/services/` URL | Supplied. **High** | Post content in WordPress |
| F4 | Redirects | 3 old `/signage/` URLs | Two 301 hops to the `/services/` destination (E3) | One hop to the final destination; redirect kept | Supplied. **High** that the chains exist; impact low | `Producer not identified` (redirect plugin, server or CDN rules) |
| F5 | Sitemap | 6 sitemap URLs | Redirect (E3); which URLs is not stated | Sitemap lists only canonical 200 URLs that should be shown in results | Supplied. **High** that they are listed; which URLs `Not verified` | `Producer not identified` (likely the SEO plugin's sitemap generator; not confirmed) |
| F6 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 (E3) | Unknown: retired on purpose or removed by mistake | Supplied. **High** that both return 404; intended state not established | Post and gallery page content; media library |
| F7 | Index state undecided | 34 `/tag/` archives, listed in a tag sitemap | 200, indexable, crawler warning "low content" (E3) | Undecided by the owner (CR-04) | Supplied. Not a defect until the intended state is decided | SEO plugin taxonomy and sitemap settings |
| F8 | Tool warning | 41 pages, meta description over 155 characters | Warning (E3) | No defined length requirement | Supplied. **No defect.** Google sets no fixed description length and may build snippets from page content [D16] | SEO plugin fields |
| F9 | Tool warning | 30 blog posts, "multiple H1" | Warning (E3) | Clear headings for readers | Supplied. Not sampled in this audit. Blog clicks steady (401 to 389). No defect shown | Post content or theme template (not identified) |
| F10 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run; no field data (E10) | Usable page for visitors | Supplied. **Low**: one lab run on one page; home clicks steady (238 to 231) | `Producer not identified` |
| F11 | Indexing controls | `/thank-you/`, `/?s=` | `/thank-you/` noindex (E3); `/?s=` disallowed in robots.txt (E9) | Excluded (CR-04) | Supplied. Expected behaviour | SEO plugin; robots.txt |

**Sampling:** this audit relies on the full supplied crawl (seeded from the sitemap index and the home page) and one URL Inspection sample, chosen by Mia. It did not open any URL itself. Tool warnings F8 and F9 were not sample-checked here.

**Google guidance on F1:** noindex works as a meta tag or an `X-Robots-Tag` header and removes the page from Search once Google crawls it [D08]. When noindex is in the original HTML, Google may skip rendering, so removing it with JavaScript may not work [D11]. The fix has to change the HTML as served.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on `/services/` pages** (F1) | Directive on all 9 pages in source and rendered HTML (E3); Google's indexed result and live test show the exclusion (E4); noindex exclusions rose by 9 after 3 Nov, matching the 9 service pages (E5, Inference); the loss sits in `/services/` while the comparators held (E1); GA4 sessions on `/services/` fell by a similar proportion (E7); RN-11 applied the new template to exactly these 9 pages and is the only recorded change in the period (E2, CR-04) | No pre-release capture, so the date the directive first appeared is not shown; no daily data to line up the decline with removals from the index; `/services/` still earned 88 clicks, which fits gradual removal but is not proven | **High** that the noindex is keeping service pages out of Google now. **Medium** that it explains most of the `/services/` decline, because daily and query data have not ruled out a concurrent change | Consistent with most of the `/services/` decline; exact share `Not established` | Daily `/services/` clicks and impressions against the dates each URL left the index (URL Inspection last crawl dates); after the fix, the indexed result for each service page |
| **Google ranking update in early November** (E6) | The developer's statement | No update named, dated or sourced; the dashboard has not been checked here; blog, home and industry clicks steady and impressions outside `/services/` up 8.3%; the affected section is the one Google records as excluded by noindex, and an excluded page cannot appear regardless of ranking changes | **Low (unsupported)** on the supplied evidence | `Not established` | Check the Search Status Dashboard for a confirmed update, its start and end dates [D25]. If one exists, follow Google's method: wait until it has finished plus at least a full week, then compare that week with a week before the rollout [D02, D35]. The waiting period does not apply to the noindex, which is a clear defect |
| **Other changes in Service page v2** (content, internal links, quote links, structured data) | Template changed on all 9 pages on 28 Oct (E2) | No supplied evidence of a content or link change; canonicals self-referencing and status 200 (E3) | Untested | `Not established` | Compare the v1 and v2 output of one service page (from backup or staging): main content, headings, internal links, quote-path links, structured data. This matters most if service pages do not recover their earlier visibility after they are indexed again |
| **Seasonality or lower demand for services** | None supplied | Mia reports Oct to Nov is usually steady; other sections steady | Untested | `Not established` | Same 28-day periods in 2025 for `/services/` and for the site |
| **Manual action, security issue or link problem** (E11) | Third-party "300 toxic backlinks" email | No Manual actions or Security issues evidence supplied; a vendor score or email is not evidence of an action; the decline is confined to one section | Untested | `Not established` | Screenshots of the Manual actions and Security issues reports. An empty Manual actions report does not rule out algorithmic or policy issues [D22] |
| **Measurement artefact** | `generate_lead` exceeds received enquiries (F2) | Search Console clicks, GA4 sessions and the quote log all fall for the same section and period | **Low** for the traffic decline | Not a likely explanation of the traffic decline; limits lead analysis only | Reconcile GA4 events with the quote log (A3) |

**Google guidance [D01]:** the main causes of drops are algorithmic updates, technical issues, security issues, spam issues, seasonality and changing interests, and site moves. A technical issue is directly evidenced here. The others are untested or unsupported. The timing of RN-11 is not, on its own, the reason this report links F1 to the release. The link rests on the template's scope matching the affected pages exactly, and it stays an inference until the developer finds the producer.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix:** remove the noindex directive from the 9 `/services/` pages at its producer | Producer not identified; Sam Okafor (Ridgeline Web) to find and fix | **Existing: MA-2** covers "template and plugin bugs that break existing site behaviour" (Inference: an unintended noindex introduced by a template and plugin update fits this; Mia can confirm). No new approval step. No URL, redirect or content changes under this action | Export SEO plugin settings and the template before the change; change the single producing setting rather than rolling back the whole release; any theme or plugin rollback only after diagnosis, a backup and a compatibility check, protecting enquiries received since 28 Oct | All 9 pages return 200 with no noindex in source, rendered HTML or headers, logged out, mobile, through the CDN after a cache purge; `/thank-you/` still noindex; no other page gains noindex; URL Inspection live test reports indexing allowed for at least 3 service pages | Approved (existing authorisation MA-2) | Reprocessed when the indexed result shows each service page on Google. Outcome: `/services/` clicks and impressions, GA4 sessions on `/services/`, web quote requests in the quote log. Review trigger: once indexed results confirm the pages, compare 4 complete weeks with 30 Sep to 27 Oct 2026 and with the same weeks of 2025, allowing for the mid-December dip |
| A2 | F3 | Planned | **Fix:** update 11 blog links from `/signage/` URLs to their final `/services/` URLs | Post content in WordPress; Mia (Editor) or Ridgeline Web | Content change: **Mia's written approval needed** under MA-2 | None. Keep a list of old and new link targets. Redirects stay in place [D17] | Each edited link points to a `/services/` URL that returns 200 and is indexable (after A1) | Proposed | Recrawl shows 0 internal links to `/signage/`. Review at next crawl |
| A3 | F4 | Planned | **Fix:** point the 3 old `/signage/` URLs straight to their final `/services/` destinations in one 301 hop | Redirect producer not identified (plugin, server or CDN); Ridgeline Web | Redirect change: **Mia's written approval needed** | Export the current redirect rules first. Test a URL each rule must not match. Keep the redirects; Google advises keeping them for at least a year and pointing straight to the final destination [D17] | Each old URL returns one 301 to the correct `/services/` URL, which returns 200; other redirects unchanged | Proposed | Recrawl shows no chains. Google follows up to 10 hops [D06], so this is efficiency, not a ranking fix |
| A4 | F5 | Planned | **Fix:** remove the 6 redirecting URLs from the sitemap, after confirming which URLs they are | Likely the SEO plugin's sitemap generator (not confirmed); Ridgeline Web | MA-2 coverage not established: a setting change may count as a plugin bug or as new configuration. Confirm with Mia in writing if unclear | Depends on knowing the 6 URLs and why they are listed (for example a redirect created without updating the source post) | Sitemap lists only canonical 200 URLs; all 9 `/services/` URLs are listed [D12] | Proposed | Recrawl of the sitemap shows no redirects |
| A5 | F6 | Planned | **Decide, then fix the link:** for each 404, either restore the resource (if removed by mistake) or remove or update the link (if retired) | Post and gallery page content; Mia | Content change: **Mia's written approval needed** | Do not redirect them to the home page [D17]. A retired URL can return 404 on purpose [D06] | No internal links to 404 URLs remain, or the restored URL returns 200 | Proposed | Recrawl. Low impact |
| A6 | F2 | Investigate | **Investigate:** reconcile GA4 `generate_lead` with the quote log, and confirm the quote path works | GA4 and tag configuration, form plugin; Mia with Ridgeline Web | Read-only checks need no approval. A test submission only with the owner's authorisation, recorded as a test | None | Each recorded `generate_lead` maps to one received request, or the difference is explained and documented; a test submission reaches the business | Proposed | Use the quote log as the outcome record until reconciled |
| A7 | Section 7 | Investigate | **Investigate:** compare v1 and v2 output of one service page | Ridgeline Web | Read-only | Needs a backup or staging copy of v1 | Written comparison of content, headings, internal links, quote links and structured data | Proposed | Becomes important if service pages do not regain earlier visibility after reprocessing |
| A8 | E6, E11 | Investigate | **Investigate:** supply Manual actions and Security issues screenshots; check the Search Status Dashboard for any confirmed November update and its dates | Mia (Search Console); Sam or Mia (dashboard) | Read-only | None | Screenshots dated and filed; update dates recorded as context, not as a cause | Proposed | Closes or reopens the penalty and update explanations |
| A9 | F7 | Investigate | **Decide** the intended state of the 34 `/tag/` archives | Mia (owner decision); SEO plugin settings producer | Owner decision; any later change needs Mia's written approval | Hand to page and architecture planning. Whatever is decided, the sitemap should match it [D12] | Decision recorded with its reason | Proposed | Not a traffic fix; do not noindex them because of the "low content" warning alone |

**Do not do while A1 is open:**

- Do not request indexing or click "Validate fix" until the directive is gone from production. Afterwards, requesting indexing for the main service pages is optional, does not guarantee indexing and has a daily limit [D04]. Validation rechecks the known affected URLs, typically within about two weeks, and Google does not need it to update its records [D05].
- Do not toggle settings back and forth.
- Do not rewrite, delete, redirect or merge service pages because of the drop.
- Do not remove the `/thank-you/` noindex or the `/?s=` rule.
- Do not install an extra plugin to override robots output that the SEO plugin already controls.

**No action, with reasons:**

- **F8, meta descriptions over 155 characters:** no action. Google sets no fixed limit and may use page content for snippets [D16].
- **F9, multiple H1 on 30 blog posts:** no action now. It is a tool warning with no evidence of a reader or indexing problem, and blog clicks are steady. Trigger: if a sample shows the theme template outputting a duplicate title heading, fix it at the template.
- **F10, home page lab LCP 4.1 s:** no action for this case. It is one lab run, home clicks are steady, and good scores do not guarantee rankings [D14]. Trigger: repeat runs on the service template and `/request-a-quote/` if visitors report slowness or field data becomes available.
- **F11, `/thank-you/` noindex and `/?s=` disallow:** expected behaviour, and both must stay unaffected. robots.txt controls crawling, not indexing [D07]. Act only if internal search URLs are shown to be indexed.
- **Disavow for "300 toxic backlinks":** not recommended. Most sites do not need the disavow tool. It is meant for substantial artificial links tied to a manual action or a likely one, and a new upload replaces the existing list [D24]. A vendor's "toxic" score is not evidence. Revisit only if A8 shows a manual action for unnatural links.
- **Crawl budget:** no action. At about 140 pages, the site is far below the scale Google describes for crawl budget work [D18].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 URLs under /services/ using page-builder template "Service page v2"
(example: /services/shopfront-signs/).

Reproducible problem and current output:
A logged-out request with a smartphone user agent returns 200, and both source
and rendered HTML contain <meta name="robots" content="noindex, follow">. There
is no X-Robots-Tag header and the canonical is self-referencing (crawl export,
26 Nov 2026). URL Inspection live test, 25 Nov 2026: "Indexing allowed? No:
'noindex' detected in 'robots' meta tag". Page indexing report: "Excluded by
'noindex' tag" rose from 6 to 15 after 3 Nov 2026.

Intended output and affected scope:
The 9 /services/ pages are public and indexable: no noindex in meta robots or
headers, status 200, self-referencing canonical unchanged. No other template
should change.

Producer to change (or how to find it):
Not identified. Check in this order and record what you find:
1. Robots or "allow in search" setting stored in the Service page v2 template
   or on each service page in the SEO plugin. A template built or exported on
   staging can carry a staging noindex.
2. SEO plugin defaults for the page type after the RN-11 update.
3. Theme 4.3 head output or custom code.
Confirm that only one robots meta tag is output after the fix. The noindex is
in the original HTML, so remove it server-side. Removing it with JavaScript
may not work, because Google can skip rendering pages with noindex in the
original HTML.

Approved or authorised change, and restrictions:
Covered by maintenance agreement MA-2 (template and plugin bugs that break
existing site behaviour). Restrictions: no URL, redirect, content or
new-feature changes under this action; those need Mia Torres's written
approval. No new SEO or "instant indexing" plugins.

Cases that must pass:
- All 9 /services/ URLs: 200, no noindex in source HTML, rendered HTML or
  response headers.
- Checked logged out, on mobile, through the CDN after a cache purge.
- Recrawl of the 9 URLs with the same settings as the 26 Nov crawl (JS
  rendering on, smartphone user agent, robots.txt respected).
- URL Inspection live test (run by Mia) reports indexing allowed for
  /services/shopfront-signs/ and at least 2 other service pages.
- All 9 /services/ URLs listed in the sitemap.
- Quote links on service pages still reach /request-a-quote/ and the form
  loads.

Cases that must stay unaffected:
- /thank-you/ keeps noindex.
- robots.txt unchanged, including Disallow: /?s=.
- Home, /industries/, blog posts, contact, about, gallery and
  /request-a-quote/ stay indexable with unchanged canonicals.
- Existing redirects unchanged.
- /tag/ archives unchanged until the owner decides their state.
- Layout of the service pages unchanged.

Recovery method:
Before the change, export the SEO plugin settings and the Service page v2
template, and keep the previous template available. If the repair breaks
layout or output, revert only that setting or template change. A full theme or
plugin rollback only after the producer is diagnosed, with a backup and a
compatibility check, and without losing enquiries received since 28 Oct 2026.

Who verifies production, and how:
Sam Okafor (Ridgeline Web) checks production source, rendered output and
headers after the CDN purge, and records the date, tool and URLs. Mia Torres
runs the URL Inspection live tests and a recrawl, then records
"technically verified". Only after that may Mia request indexing for the main
service pages (optional, daily limit) or validate the fix in the Page indexing
report.
"Reprocessed" is recorded only when the indexed result shows the pages on
Google.
```

## 10. Open items and routes

**What I need from you (Mia):**

1. **Tag archives:** should the 34 `/tag/` archives appear in Google or not? The answer decides A9 and the sitemap's tag listing.
2. **Manual actions report:** a dated screenshot. This answers the penalty question as far as manual actions go.
3. **Security issues report:** a dated screenshot.

**Other unknowns (not requested now):**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Date the decline started and its alignment with deindexing | Daily Performance data for `/services/`, plus URL Inspection last-crawl dates for each service page | Mia |
| Whether demand or ranking changed alongside the noindex | Query rows for `/services/`; same periods in 2025 | Mia |
| Whether a Google update occurred and when | Search Status Dashboard entry with start and end dates | Sam or Mia |
| Which 6 URLs were excluded by noindex before 3 Nov, and whether that is intended | Full example list from the Page indexing report | Mia |
| Which 6 sitemap URLs redirect, and whether the service pages are listed | Sitemap URL list from the crawl | Mia or Ridgeline Web |
| Whether Service page v2 changed content, links or structured data | v1 and v2 output comparison (A7) | Ridgeline Web |
| Why GA4 leads exceed received enquiries | Event configuration and a matched list against the quote log (A6) | Ridgeline Web with Mia |
| Whether the 404 resources were retired on purpose | Owner decision | Mia |

**Handoffs to other workflows:**

- **Page and architecture planning:** the tag archive decision (A9). It needs the intended purpose of tags, how visitors use them, and any traffic they earn.
- **Measurement:** reconciling `generate_lead` with the quote log, and adding channel attribution for phone quotes. It needs the GA4 event setup, the form plugin settings and the quote log.
- **Content:** only if service pages stay below their earlier visibility after they are indexed again and A7 finds content differences.

**State of every action:**

- A1: Approved under existing authorisation MA-2. Not implemented.
- A2 to A9: Proposed.
- Nothing in the supplied evidence shows any action implemented, technically verified, reprocessed or outcome reviewed. I cannot promise when, or whether, the service pages will return to Google or regain their earlier traffic. That depends on Google recrawling and reprocessing the pages after the fix, and on the other explanations still open in section 7.
