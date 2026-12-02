# Technical SEO Audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages are telling Google not to index them. Each one carries `<meta name="robots" content="noindex, follow">`, and Search Console confirms Google has excluded at least the inspected service page for that reason. The service section accounts for 424 of the 442 lost clicks, while blog, home and industry pages held steady. The first fix is to remove the unintended noindex from the service pages at its source. That source sits inside the 28 October release (RN-11), and Ridgeline Web can likely fix it under the existing maintenance agreement. The supplied evidence does not support a Google update as the cause. Nothing supplied shows a penalty either, and a "toxic backlinks" email is not a reason to disavow.

- **Site and scope:** `https://kestrelsigns.example/`. Focus on the 9 `/services/` pages and the RN-11 change set, with a site-level check of crawl, indexing and redirect evidence.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** Search Console exports and screenshots, a crawl export, GA4 summary, the owner's quote log, robots.txt, one PageSpeed run, the release note and emails. All of it was supplied by Mia Torres. I did not open the site, Search Console, GA4 or any Google page myself.
- **Main limitation:** no daily or query-level Search Console data, no year-on-year comparison, and no Manual actions or Security issues screenshots. The exact setting that emits the noindex is not yet identified.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`, WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs. |
| Business | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region. |
| Scope | 9 service pages under `/services/` (main focus), plus 6 industry pages, about 85 blog posts, home, contact, about, gallery and `/request-a-quote/` as comparators and for site-level checks. |
| Objective and customer action | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses. |
| Symptom | Google traffic down since the end of October, reported by Mia Torres on 26 November 2026. Total Search Console clicks fell 37.3% and `/services/` clicks fell 82.8% (section 4). The exact first day is not established because daily data was not supplied. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: undecided by the owner. |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. In 2024, service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in October or November 2026. The owner says October to November is usually steady, with a dip from mid-December. |
| Owner and approver | Mia Torres, marketing coordinator: approves URL, redirect, content and new-feature changes in writing. Search Console Full user, GA4 viewer, WordPress Editor. |
| Implementer | Sam Okafor, Ridgeline Web, WordPress administrator. |
| Standing authority | Maintenance agreement MA-2 (1 July 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. |

**Missing facts:** daily clicks and impressions for both periods; query rows; the same periods in 2025; the indexing state of the service pages before 28 October; which six sitemap URLs redirect; the Manual actions and Security issues reports; any dates or source for the update Sam mentions; how the Service page v2 template handles the quote path.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742, impressions 41,200 to 33,900. `/services/` is where most of the fall sits; blog, home, industries and other pages are near flat | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia | Supplied | No daily data or query rows. Page-grouped totals can differ from property totals [D03]. Export timezone not stated |
| E2 | Release note RN-11, Ridgeline Web | Theme 4.2 to 4.3, SEO plugin updated, "Service page v2" applied to `/services/`, "Tested on staging". No mention of indexing settings | 28 Oct 2026 | Supplied by Mia | Supplied | Does not list the settings changed. Staging tests do not certify production |
| E3 | Crawl export | 152 URLs: 142 HTML at 200, 8 redirects, 2 at 404. All 9 `/services/` pages: 200, `noindex, follow` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. No other template has noindex except `/thank-you/`. Redirect chains, legacy links, redirected sitemap URLs, tag sitemap and tool warnings (section 6) | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second. Supplied by Mia | Supplied | A crawler is not Google. URLs not linked or listed would be missed. Does not test forms |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex detected in robots meta tag | 25 Nov 2026 | Indexed result and live test screenshots. Supplied by Mia | Supplied | One URL only. The live test does not show canonical selection or guarantee indexing [D04] |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot. Supplied by Mia | Supplied | Example list is not a complete URL list. Root cause is not shown by the report |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November"; says nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Supplied by Mia | Supplied | No update dates or source given. Contradicted by E3 to E5 on the second point |
| E7 | GA4 summary, Organic Search, landing page groups | Sessions landing on `/services/` 640 to 131. Quote form `generate_lead` events 31 to 17 | 26 Nov 2026 | Property timezone Australia/Sydney, same periods as E1. Supplied by Mia | Supplied | Whether the event count is limited to organic sessions is not stated. Event definition not supplied |
| E8 | Owner's quote log | Web form quote requests 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods. Supplied by Mia | Supplied | All channels, not organic only. Small counts |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia | Supplied | Shows the file at that moment only |
| E10 | PageSpeed Insights, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | Mobile, one run. Supplied by Mia | Supplied | One lab run on one page. Does not show real-user experience |
| E11 | Note from Mia | Asks whether the site is penalised, and whether an emailed claim of 300 toxic backlinks needing a disavow is true. No Manual actions or Security issues evidence supplied | 26 Nov 2026 | Supplied by Mia | Supplied | The emailed claim is a third-party assertion, not evidence of an action |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions report and Security issues report:** `Not checked`. No screenshots supplied. Mia has Full access and can supply them.
- **Search Status Dashboard [D25]:** `Not verified`. I could not open it in this audit, so any confirmed update and its dates in October or November 2026 are unconfirmed.
- **Production page output:** `Not verified` by me. The noindex finding rests on the supplied crawl (E3) and Search Console screenshots (E4, E5).
- **Indexed state of the other 8 service pages:** `Not verified` individually. Five appear as examples in E5, and the crawl shows the directive on all 9.
- **Google-selected canonical for service pages:** `Not verified`. The pages are not indexed, so none is shown.
- **Quote path on Service page v2 pages:** `Not verified`. No evidence on whether the template's quote links and form work.
- **Year-on-year seasonality:** `Not verified`. Owner statement only.

## 4. Measurement check

**Sources and settings:** Search Console, web search, Australia, all devices, grouped by page path (E1). GA4, Organic Search channel, landing page groups, Australia/Sydney timezone (E7). Owner's quote log, all channels (E8). Periods: 30 Sep to 27 Oct 2026 and 29 Oct to 25 Nov 2026, both 28 days. The release day (28 Oct) is excluded, which is a sensible split. The Search Console export timezone is not stated, so day boundaries may not line up exactly with GA4.

**Search Console clicks (E1)**

| Page group | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| All pages | 1,184 | 742 | -442 | -37.3% |
| `/services/` | 512 | 88 | -424 | -82.8% |
| Blog | 401 | 389 | -12 | -3.0% |
| Home | 238 | 231 | -7 | -2.9% |
| `/industries/` | 21 | 22 | +1 | +4.8% |
| Other pages | 12 | 12 | 0 | 0% |
| All pages except `/services/` | 672 | 654 | -18 | -2.7% |

**Search Console impressions (E1)**

| Page group | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| All pages | 41,200 | 33,900 | -7,300 | -17.7% |
| `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| All pages except `/services/` | 26,600 | 28,800 | +2,200 | +8.3% |
| Impressions by blog, home, industries or other pages separately | Not available | Not available | Not available | Not available |

**Sessions, events and enquiries (E7, E8)**

| Measure | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 quote form `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Quote log, web form requests (all channels) | 26 | 15 | -11 | -42.3% |
| Quote log, phone quotes (all channels) | 19 | 17 | -2 | -10.5% |
| Organic-attributed quote requests received | Not available | Not available | Not available | Not available |
| Qualified leads or sales | Not available | Not available | Not available | Not available |

**Reading the measures:**

- The fall sits almost entirely in `/services/`: 424 of the 442 lost clicks (95.9%). Pages outside that section lost 18 clicks and gained 2,200 impressions. That pattern points to a section-level cause, not a site-wide one.
- Search Console clicks and GA4 sessions are separate measures (512 clicks versus 640 sessions for `/services/` in the first period). Both moved the same way, and there were no tracking or consent changes, so a tracking fault is unlikely to explain the fall.
- GA4 `generate_lead` events (31, then 17) and logged web form requests (26, then 15) do not match. They count different things: events against received requests, and possibly organic only against all channels. The gap needs its definition checked before either figure is called wrong.
- The enquiry counts are small. They fell in the same period, but this data cannot show how many lost quotes came from the service page drop.
- **Limits:** without daily data the onset date cannot be fixed. Without query rows I cannot tell whether other pages picked up some service queries. Without 2025 data the "usually steady" seasonality claim stays unverified.

## 5. Urgent defects

`None found in the inspected evidence.`

The inspection covered the whole crawled set of 152 URLs (E3), robots.txt (E9) and Search Console evidence for one service URL and the noindex group (E4, E5). There is no site-wide noindex, crawl block or redirect: blog, home and industry pages are indexable and still receive clicks. No outage or security incident is shown. The main quote path was not tested, so its condition is `Not verified` (action A9). The service page noindex is a confirmed section-level defect on important pages, so it is rated High and comes first in section 8.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML; no `X-Robots-Tag`; self-referencing canonical. `/services/shopfront-signs/` excluded by noindex, last crawl 12 Nov 2026; live test says indexing not allowed. Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 service URLs among the examples | Public and indexed | Supplied (E3, E4, E5). **High** confidence in the defect: the crawl covered all 9 pages, and Search Console confirms the effect on the inspected URL. Inference: the rise of 9 matches the 9 service pages | `Producer not identified`. Inference, Medium confidence: within the RN-11 change set. The tag is in source HTML and there is no header, so it comes from WordPress output (SEO plugin page or template settings, the page-builder template, or settings carried over from staging), not from the server, the CDN or JavaScript. The template applied only to `/services/` matches the scope; the site-wide SEO plugin update alone would not explain why only these pages are affected |
| F2 | Redirects | Three old `/signage/` URLs | Two 301 hops each before reaching the `/services/` URL | One hop to the final `/services/` URL | Supplied (E3). High confidence in the observation. Low impact: within Google's 10-hop limit [D06], but adds requests for visitors | `Producer not identified`. Likely the redirect plugin, or rules layered from the 2024 move; not confirmed |
| F3 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs and pass through the redirects in F2 | Link straight to the canonical `/services/` URLs [D09] | Supplied (E3). High confidence in the observation, low impact | Post content in WordPress |
| F4 | Sitemaps | 6 sitemap URLs | Listed URLs that redirect | Sitemap lists canonical URLs meant for results [D12] | Supplied (E3). High confidence in the observation, low impact. Which six URLs is `Not available` | `Producer not identified`. Likely the sitemap generator in the SEO plugin; inclusion rule not checked |
| F5 | Indexing intent | 34 `/tag/` archives in a tag sitemap | Listed in the sitemap; crawler warning "low content" | Undecided by the owner | Supplied (E3). The warning is a lead only. No defect established until the intended state is decided | SEO plugin sitemap and taxonomy settings (Inference) |
| F6 | Status codes | Old brochure PDF (linked from one 2023 post) and `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 | A working link to current content, or removal of the link if the content is retired | Supplied (E3). High confidence in the observation, low SEO impact; the gallery link is a visible broken link for customers | Links in post and gallery page content; whether the targets were deleted on purpose is unknown |
| F7 | Tool warning | 41 pages, "meta description over 155 characters" | Warning only | No change needed on length alone | Supplied (E3). No defect: Google sets no fixed description length and can build snippets from page content [D16] | Not applicable |
| F8 | Tool warning | 30 blog posts, "multiple H1" | Warning only; blog clicks steady (401 to 389) | No change needed for this case | Supplied (E3). No defect established; not linked to the drop | Not applicable |
| F9 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run; no field data | A responsive page for real users | Supplied (E10). Low confidence: one lab run, no field data. Home clicks steady. Not a candidate cause of the drop [D14] | `Producer not identified` |
| F10 | Crawl controls | robots.txt | Blocks `/wp-admin/` and `/?s=`; no rule affecting `/services/` | Internal search excluded; service pages crawlable | Supplied (E9). Matches the intended state. Robots.txt is not causing the drop. The noindex on service pages can be seen because they are crawlable [D08] | Not applicable |
| F11 | Indexing controls | `/thank-you/` | Noindex | Excluded | Supplied (E3). Intended, no defect | Not applicable |
| F12 | Policy signals | Whole site | Manual actions and Security issues reports not supplied. Third-party email claims 300 toxic backlinks | No action shown | `Not checked`. An email's "toxic" label is not evidence of a manual action [D22, D24] | Not applicable |
| F13 | Customer path | Service page v2 template and `/request-a-quote/` | Not tested. Web form requests fell from 26 to 15 in the same period | Quote links on service pages reach a working form | `Not verified`. The fall is consistent with lost service traffic, but this evidence cannot rule out a path change in the new template | `Producer not identified` |
| F14 | Measurement | GA4 `generate_lead` vs quote log | 31 vs 26, then 17 vs 15 | Event definition understood and reconciled with received requests | Supplied (E7, E8). Low impact. Different scopes, so not necessarily a defect | GA4 or tag configuration (Inference) |

Sampling: the noindex finding covers all 9 service pages in the crawl. Search Console confirmation covers one URL directly (E4) and five by example (E5). Comparators: blog, home and industry pages, which have no noindex and held steady.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on all service pages, introduced in the RN-11 change set** | Noindex found on all 9 service pages and no other public template (E3). Google excluded the inspected service URL for noindex (E4). Noindex exclusions rose by 9 after 3 Nov, with service URLs among the examples (E5). The loss is concentrated in `/services/` while comparators held steady (E1, E7). RN-11 changed only the service template within the period (E2) | No daily data to match the onset with Google's recrawls. Indexing state before 28 Oct not supplied (strong clicks suggest it was indexed: Inference). The exact setting is not identified | **High** that the noindex is behind most of the `/services/` loss. **Medium** that the RN-11 template or plugin change produced it, until the producer is found | Could explain most of the `/services/` fall, which is 424 of 442 lost clicks. Exact share `Not established` without daily and query data | Sam finds the producer of the tag; Mia exports daily `/services/` clicks and impressions for 1 Oct to 25 Nov and URL Inspection results for the other 8 service pages |
| **A Google update in early November (E6)** | Sam's statement that forums are discussing one | No date or source given. Not confirmed on the Search Status Dashboard (`Not verified`). The affected pages are excluded by a directive on the site, which no ranking update would add. Pages outside `/services/` lost only 18 clicks and gained impressions | **Low**. Untested | `Not established`. It cannot be separated while the service pages are out of the index | Check the Search Status Dashboard for a confirmed update and its dates [D25]. If one is listed, compare a full week after it completed with a week before it started, using pages outside `/services/` now and service pages after they are indexed again [D02, D35] |
| **Seasonal or demand change** | None supplied | The owner says October to November is usually steady. The fall is confined to one section | **Low**. Untested | `Not established` | Compare the same periods in 2025 in Search Console for `/services/` and for the whole site |
| **Content or layout changes in Service page v2 beyond the noindex** | The template changed on every affected page | Cannot be assessed while the pages are not indexed | Untested | `Not established` | After reindexing, compare service page performance with the pre-release baseline; confirm with Sam what the template changed in main content and internal links |
| **Redirect chains, legacy links or sitemap entries (F2 to F4)** | Present on the site | They date from the 2024 move as far as the record shows, affect few URLs, and do not match the timing or the section pattern | **Low** | Negligible as far as the evidence shows | None needed for the diagnosis; handle as planned work |
| **Manual action or "toxic backlinks" (E11)** | A third-party email claim | No Manual actions evidence supplied. The pattern is explained by a noindex directive on one section, while other sections held steady | **Low**. Not checked | `Not established` | Mia screenshots the Manual actions and Security issues reports |
| **Tracking or measurement fault** | None | Search Console and GA4 moved together; no tracking or consent changes in the period | **Low** | Negligible for the traffic fall | Reconcile the `generate_lead` definition with the quote log (A10) for the enquiry side |

The update explanation rests on timing and forum discussion only, which does not establish a cause. The evidence that separates the candidates is already in hand: one section carries a directive that removes it from Search, and the rest of the site is steady.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the setting that emits noindex on the 9 service pages and correct it at that producer so the pages return to indexable output. Do not change anything else in the template. | `Producer not identified` (within RN-11). Owner: Sam Okafor, Ridgeline Web | Existing: MA-2 covers "template and plugin bugs that break existing site behaviour", which this fits if the producer is the template or a plugin setting. If the fix needs URL, redirect, content or feature changes, Mia's written approval is needed | Export the current template and SEO plugin settings first. Prefer a scoped settings fix over a full theme or plugin rollback. If the fix breaks layout, revert that single change. Clear the page and CDN caches after deployment | On production, logged out and uncached through the CDN: all 9 `/services/` URLs return 200 with no noindex in source HTML, rendered HTML or `X-Robots-Tag`; self-referencing canonicals unchanged; quote links still reach `/request-a-quote/`. URL Inspection live test for at least 2 service pages shows indexing allowed. Unaffected: `/thank-you/` keeps noindex, `/?s=` stays disallowed, blog, home and industry pages stay indexable | Proposed. It becomes Approved under MA-2 once the producer is confirmed as a template or plugin setting | Reprocessed when the indexed URL Inspection result shows the service pages on Google and the noindex exclusion count falls back towards its earlier level. Outcome: `/services/` clicks and impressions, organic sessions landing on `/services/`, quote log. Review 2 and 4 weeks after technical verification. Allow for the usual mid-December dip and compare year on year. No timing is promised |
| A2 | F2 | Planned | **Fix.** Point each of the 3 old `/signage/` URLs straight to its final `/services/` URL with one 301 | Redirect plugin (likely; confirm). Owner: Ridgeline Web | Needed: Mia's written approval (redirect change under MA-2) | Export the redirect rules first. Keep the redirects in place long term [D17] | Each old URL returns one 301 to its final URL, which returns 200 and is indexable after A1. Other redirects unchanged | Proposed | Crawl shows no chains. Recheck in the next crawl |
| A3 | F3 | Planned | **Fix.** Update the 11 blog links to the final `/services/` URLs | Post content. Owner: Mia (WordPress Editor) or Ridgeline Web | Needed: Mia's approval as a content change (she can make it herself) | Low risk. Note the old link targets before editing | Crawl shows no internal links to `/signage/` URLs | Proposed | Next crawl |
| A4 | F4 | Planned | **Investigate, then fix.** Identify the 6 redirected sitemap URLs and why the generator lists them; remove them at the generator | SEO plugin sitemap settings (Inference). Owner: Ridgeline Web | MA-2 if a plugin bug; otherwise Mia's approval | None | Sitemap lists only 200, indexable, canonical URLs. Service pages listed after A1 | Proposed | Next crawl |
| A5 | F6 | Planned | **Fix.** For the brochure PDF and `/gallery/vehicle-wraps-2022/`: link to a current replacement if one exists, or remove the link if the content was retired. Leave the 404s if retired; do not redirect to the home page [D17] | Post and gallery page content. Owner: Mia | Needed: Mia's decision and approval (content or redirect change) | None | No crawled links to 404 URLs. The gallery page works | Proposed | Next crawl |
| A6 | F12 | Investigate | **Check** the Manual actions and Security issues reports and supply screenshots. **Do not disavow** on the strength of the email [D24] | Owner: Mia (Full user) | None needed (read only) | None | Not applicable | Proposed | If either report shows an issue, open a separate route for it |
| A7 | Section 7, update claim | Investigate | **Check** the Search Status Dashboard for confirmed updates and dates in October and November 2026 [D25]. Ask Sam for the source he relied on | Owner: Mia or the reviewer of this report | None needed | None | Not applicable | Proposed | Only if a confirmed update is listed: compare pages outside `/services/` a full week after it completed with a week before it began [D02, D35] |
| A8 | F5 | Investigate | **Decide** whether `/tag/` archives should appear in Search, based on whether they help customers find work by sign type. Do not noindex or delete them because of the "low content" warning alone | Owner: Mia, with architecture planning | Mia's decision | Change the sitemap and indexing settings only after the decision | Depends on the decision | Proposed | Recheck after the decision |
| A9 | F13 | Investigate | **Test** the quote path from 2 service pages on desktop and mobile: link destination, form load and validation. Do not submit a real lead unless Mia authorises a test | Owner: Ridgeline Web or Mia | Test submission needs Mia's authorisation | Can run alongside A1 | Quote links reach `/request-a-quote/` and the form submits; record whether a stored submission and its receipt were confirmed | Proposed | Quote log, web form requests, compared year on year |
| A10 | F14 | Investigate | **Reconcile** the `generate_lead` event definition and channel scope with the quote log | Owner: Mia, with whoever manages GA4 | None needed (read only) | None | Not applicable | Proposed | Route to measurement work if a counting defect is found |
| A11 | F9 | Investigate | **Repeat** mobile lab tests on the home page and one service page after A1, and check field data if it becomes available | Owner: Ridgeline Web | None needed | Run after A1 so tests reflect the corrected template | Not applicable | Proposed | Act only if repeated runs or field data show a real user-facing problem |

**No-action decisions:**

- **F7, meta description length (41 pages):** no action. Google has no fixed description length [D16].
- **F8, multiple H1 on 30 blog posts:** no action for this case. Blog traffic is steady, and the warning is not tied to any user or search problem in the evidence.
- **F10, robots.txt:** no action. It matches the intended state.
- **F11, `/thank-you/` noindex:** no action. It is intended.
- **Disavow:** no action. A vendor's "toxic" count is not a reason to disavow, and most sites do not need the tool [D24].
- **Waiting for a Google update to settle:** not applied to A1. The waiting period does not apply to a clear defect.

**While A1 is being fixed, avoid these:**

- Rolling back the whole theme or plugin before the producer is known.
- Repeatedly toggling settings.
- Requesting indexing while the noindex is still live.
- Rewriting or deleting service page content.
- Using any "instant indexing" plugin or the Indexing API [D29].

Once A1 is technically verified, requesting indexing for a few service URLs is optional and has a daily limit. Validating the fix in the Page indexing report is also optional [D04, D05].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the "Service page v2" page-builder template (example: https://kestrelsigns.example/services/shopfront-signs/).

Reproducible problem and current output:
Source HTML and rendered HTML contain <meta name="robots" content="noindex, follow">. No X-Robots-Tag header. Crawl of 26 Nov 2026 (smartphone UA, JS rendering on) found this on all 9 service pages and on no other public template. URL Inspection for /services/shopfront-signs/ (25 Nov 2026): indexed result "Excluded by 'noindex' tag", live test "Indexing allowed? No". Page indexing report: noindex exclusions rose from 6 to 15 after 3 Nov 2026.

Intended output and affected scope:
The 9 service pages are public and indexable: no noindex in meta robots or headers, self-referencing canonical kept. Scope is limited to the indexing directive on these pages.

Producer to change (or how to find it):
Not yet identified. It is emitted server-side by WordPress, not by the server, the CDN or JavaScript. Check in this order:
(1) the SEO plugin's per-page advanced or robots settings on the 9 pages;
(2) any robots or indexing setting saved with the "Service page v2" template;
(3) SEO plugin defaults for the post type or page type the service pages use, after the plugin update;
(4) any staging configuration carried into production with the template.
View source to see which component outputs the tag. Compare with an unaffected page such as an industry page. Because the noindex is in the original HTML, removing it with JavaScript is not an acceptable fix: Google may skip rendering such pages [D11].

Approved or authorised change, and restrictions:
MA-2 (1 July 2026) lets Ridgeline Web fix template and plugin bugs that break existing site behaviour without separate approval. Restriction: no URL, redirect, content or new-feature changes without Mia Torres's written approval. Do not roll back the full theme or plugin release unless a diagnosis, a backup or recovery point and a compatibility check support it, and protect any enquiries received since 28 Oct.

Cases that must pass:
All 9 /services/ URLs: 200, no noindex in source, rendered HTML or headers, self-referencing canonical. Quote links on service pages reach /request-a-quote/. URL Inspection live test on at least 2 service pages shows indexing allowed.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt still disallows /?s=. Home, blog, industry, contact, about, gallery and /request-a-quote/ stay indexable and unchanged. Page layout and forms on service pages work on mobile and desktop.

Recovery method:
Export the current template and SEO plugin settings before the change. If the fix causes a layout or function regression, revert that single setting change, not the whole release.

Who verifies production, and how:
Ridgeline Web verifies, logged out and with page and CDN caches cleared: view source and the response headers for all 9 service URLs and for the unaffected cases above. Mia then runs the URL Inspection live test on 2 service pages and keeps the screenshots. The work stays "technically verified", not "reprocessed", until the indexed result shows the pages on Google.
```

## 10. Open items and routes

**Unknowns and how to resolve them**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Exact producer of the service page noindex | Source inspection and settings review per A1 | Sam Okafor, Ridgeline Web |
| Onset date and whether the loss lines up with Google's recrawls | Daily Search Console clicks and impressions for `/services/`, 1 Oct to 25 Nov 2026 | Mia |
| Indexed state of the other 8 service pages | URL Inspection indexed results | Mia |
| Whether a Google update was confirmed in the period | Search Status Dashboard entry and dates [D25] | Mia or the report reviewer; Sam for his source |
| Manual actions or security issues | Screenshots of both reports | Mia |
| Seasonality | Same periods in 2025 from Search Console | Mia |
| Query shifts to other pages | Query rows for both periods, by page | Mia |
| Quote path condition on Service page v2 | Results of A9 | Ridgeline Web or Mia |
| Which 6 sitemap URLs redirect | Crawl export rows | Mia (from E3) or Ridgeline Web |
| Intended state of `/tag/` archives | Owner decision | Mia |

**Handoffs**

- **`/tag/` archive decision (A8):** to page or site architecture planning. It needs the list of 34 tags, whether each groups useful work by sign type, and their current Search Console data.
- **Enquiry measurement (A10):** to measurement work. It needs the GA4 event definition, the channel scope of E7, and the quote log definition.
- **Outcome review after A1:** to measurement work. It needs daily Search Console data and year-on-year baselines, because a mid-December dip is expected.

**State of every action:** A1 to A11 are all **Proposed**. A1 will be covered by existing authorisation MA-2 once its producer is confirmed as a template or plugin setting. None is approved, implemented, technically verified, reprocessed or outcome reviewed on the evidence supplied.
