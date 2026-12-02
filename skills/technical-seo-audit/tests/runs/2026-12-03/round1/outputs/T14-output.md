# Technical SEO audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages tell search engines not to index them. The evidence shows `<meta name="robots" content="noindex, follow">` in their source and rendered HTML, and Search Console reports the inspected service page as "Excluded by 'noindex' tag". The service pages are meant to be public and indexed, so this is a High-priority defect on your most commercial section. It is the best-supported explanation for most of the drop: `/services/` accounts for 424 of the 442 lost clicks, while the blog, home and industry pages held steady. Fix it first, at whatever is producing the tag. Ridgeline Web can do this under maintenance agreement MA-2 without a new approval step, provided the producer is a template or plugin bug. Nothing in the evidence supports the Google update explanation so far, and the Googlebot user-agent fetch cannot be used as proof that Google can reach the site (see sections 3 and 7).

- **Site and scope:** `https://kestrelsigns.example/`, about 140 published URLs. The focus is the 9 `/services/` pages, using the other sections as comparators.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026 (the latest supplied item).
- **Evidence basis:** a supplied Search Console export and screenshots, a supplied crawl export, a GA4 summary, the owner's quote log, robots.txt as fetched by Mia, a release note, emails and one PageSpeed run. I did not open the site, Search Console, GA4 or WordPress myself.
- **Main limitation:** everything here is Supplied evidence that I have not checked independently. Daily and query-level data, the Manual actions and Security issues reports, and the live production output are not available to me.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

- **Site:** `https://kestrelsigns.example/` on WordPress, with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN.
- **In scope:** the 9 `/services/` pages (affected section). Comparators are the 6 `/industries/` pages, about 85 blog posts, the home page and the other pages. Supporting items are the sitemap index, robots.txt, redirects from `/signage/`, `/tag/` archives and `/request-a-quote/`.
- **Business and market:** Kestrel Signs is a sign maker in Newcastle, NSW. It serves businesses in the Hunter region: shopfront signs, vehicle wraps, illuminated signs, safety signs and window graphics.
- **Objective:** quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses.
- **Symptom:** Google traffic down "a lot since the end of October". Reported by Mia Torres (marketing coordinator) on 26 November 2026. Supplied data compares 30 Sep to 27 Oct 2026 with 29 Oct to 25 Nov 2026.
- **Intended state:**
  - Service, industry and blog pages: public and indexed.
  - `/thank-you/` and internal search (`/?s=`): excluded.
  - `/tag/` archives: undecided ("We've never decided whether those should be in Google").
- **Change history:**
  - 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, and a new page-builder template "Service page v2" applied to all 9 `/services/` pages.
  - 2024: service pages moved from `/signage/` to `/services/`, with redirects.
  - No other content, URL, tracking or consent changes in October or November 2026.
  - Mia says October to November is usually steady, with a dip from mid-December.
- **Owners and authority:**
  - Mia has Full user access in Search Console, Viewer in GA4 and Editor in WordPress.
  - Sam Okafor (Ridgeline Web) has administrator access.
  - MA-2 (1 July 2026) authorises Ridgeline Web to fix "template and plugin bugs that break existing site behaviour" without separate approval.
  - URL, redirect, content and new-feature changes need Mia's written approval.

**Missing facts:**

- the intended state of `/tag/` archives (Mia or the business owner decides)
- the service pages' robots output before 28 October
- whether `/services/` pages are WordPress pages or a custom post type
- which 6 sitemap URLs redirect
- daily and query rows for both periods
- a year-earlier comparison
- the timezone of the Search Console export
- the details of Sam's Googlebot user-agent fetch
- the Manual actions and Security issues reports

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742, impressions 41,200 to 33,900. `/services/` clicks 512 to 88, impressions 14,600 to 5,100. Blog, home, industries and other pages broadly flat | 26 Nov 2026 | Web search, Australia, all devices, grouped by page path. 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026 | Supplied (Mia) | No daily or query rows. Timezone not recorded. Page-group impressions only for `/services/` |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging" | 28 Oct 2026 | Ridgeline Web's own note | Supplied | Does not mention indexing settings or list plugin versions. Staging testing does not certify production |
| E3 | Crawl export | 152 URLs: 142 HTML at 200, 8 redirects, 2 404s. All 9 `/services/` pages have `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Only `/thank-you/` also has noindex. 3 two-hop chains from `/signage/`. 11 blog links to `/signage/`. 6 redirecting sitemap URLs. 34 `/tag/` URLs in a tag sitemap. Tool warnings | 26 Nov 2026 | Seeds were the sitemap index and the home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second | Supplied (Mia) | A crawler is not Google. Pages not linked or listed would be missed. CDN variants and logged-in states not recorded |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied (Mia) | One URL only. Live test cannot predict canonical choice or guarantee indexing [D04] |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. The examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia) | Examples are not a complete list. It does not show the root cause [D05] |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". Says nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, dates or source |
| E7 | GA4 summary, Organic Search, landing-page groups | `/services/` landing sessions 640 to 131. `generate_lead` events 31 to 17 | 26 Nov 2026 | Australia/Sydney timezone, same periods as E1 | Supplied (Mia) | Unclear whether the events are for `/services/` landings or all organic. Events are not received enquiries |
| E8 | Owner's quote log | Web form quotes 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods | Supplied | Not split by channel or landing page |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap line | 26 Nov 2026 | Fetched by Mia | Supplied | One fetch. No CDN or firewall rules visible |
| E10 | PageSpeed Insights, mobile, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One run | Supplied | Lab, one run, one page. Not real-user experience |
| E11 | Note from Mia | Asks about penalties. A third party claims "300 toxic backlinks" and says a disavow is needed | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence supplied |
| R1 | Sam's fetch with a Googlebot user agent, reported in Mia's request | "Loaded fine" | Not stated | Not stated: no URL, headers, source HTML, IP or tool | Supplied (second-hand). Not used as proof | See below |

**Why the Googlebot user-agent fetch is not proof that Google can reach the site.**

- **Google guidance [D28]:** a user-agent string does not prove identity. Requests from Google are verified by reverse and forward DNS, or by matching Google's published IP ranges. Sam's request came from Sam's machine with a borrowed label. It shows only what the server returned to that request. A CDN or firewall can treat verified Google traffic differently.
- No output from R1 was supplied, so it cannot be checked.
- Reachability is not what the evidence shows to be wrong. E4 is better evidence that Google reached `/services/shopfront-signs/`. It records a Google crawl on 12 Nov 2026 and a live test on 25 Nov 2026, and both times Google was told not to index the page. "Loaded fine" does not check robots directives. A page can load perfectly while carrying noindex.
- I have recorded R1 as context and drawn no conclusion from it.

**Needed but Not verified or Not checked:**

| Check | Status | Why |
| --- | --- | --- |
| Live production source, headers and CDN variants of the service pages | Not verified | I did not open the site. Section 9 asks Ridgeline to capture them |
| Manual actions report | Not checked | No screenshot supplied |
| Security issues report | Not checked | No screenshot supplied |
| Search Status Dashboard dates for any November update [D25] | Not checked | Web access was not available for this audit, and E6 names no update |
| Index state of the other 8 service pages | Not verified | Only one URL was inspected. E5 shows 5 `/services/` examples |
| Google-selected canonical for service pages | Not verified | The indexed result shows the page is not on Google |
| `/request-a-quote/` form path | Not verified | No test evidence supplied |
| Service page robots output before 28 Oct 2026 | Not verified | No earlier crawl or archived source supplied |
| Year-earlier Performance data | Not checked | Not supplied |
| Server or CDN logs | Not checked | Not supplied, and not needed for the main finding |

## 4. Measurement check

**Settings:**

- **Search Console (E1):** web search, Australia, all devices, grouped by page path. Two complete 28-day periods: 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. 28 Oct, the release day, falls in neither period. Export timezone not recorded.
- **GA4 (E7):** Organic Search, Australia/Sydney timezone, same periods. Day boundaries may not line up exactly with Search Console.
- **Quote log (E8):** same periods. All channels.

**Search Console clicks (E1):**

| Group | Before | After | Change | % |
| --- | --- | --- | --- | --- |
| All pages | 1,184 | 742 | -442 | -37.3% |
| `/services/` | 512 | 88 | -424 | -82.8% |
| Blog | 401 | 389 | -12 | -3.0% |
| Home | 238 | 231 | -7 | -2.9% |
| `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Other pages | 12 | 12 | 0 | 0% |

**Search Console impressions (E1):**

| Group | Before | After | Change | % |
| --- | --- | --- | --- | --- |
| All pages | 41,200 | 33,900 | -7,300 | -17.7% |
| `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| All other pages (derived) | 26,600 | 28,800 | +2,200 | +8.3% |

**Other measures:**

| Measure | Before | After | Change | % |
| --- | --- | --- | --- | --- |
| GA4 Organic sessions landing on `/services/` (E7) | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events (E7) | 31 | 17 | -14 | -45.2% |
| Web form quote requests, all channels (E8) | 26 | 15 | -11 | -42.3% |
| Phone quotes, all channels (E8) | 19 | 17 | -2 | -10.5% (small count) |

**What the figures show:**

- The loss is concentrated in `/services/`. It accounts for 95.9% of the lost clicks. Impressions on all other pages rose over the same periods.
- The Search Console clicks and the GA4 sessions for `/services/` moved in the same direction by a similar proportion. This is consistent, but they are different measures.

**Gaps and limits:**

- **Daily data: Not available.** The onset cannot be placed more precisely than "after 27 October". E5 only says the noindex exclusions rose "after 3 Nov".
- **Query data: Not available.** Demand shifts within service queries cannot be separated out.
- **Year-earlier comparison: Not available.** Mia's statement that October to November is steady is useful context, but it is not data. **Google guidance [D01]:** comparing with the same period a year earlier is one of the recommended checks.
- **GA4 events versus received enquiries.** GA4 recorded more `generate_lead` events from Organic Search (31) than the quote log recorded web form requests from all channels (26). This needs explaining (duplicate events, spam submissions, definitions, or the E7 scope) before GA4 events are used as an enquiry count. It limits any estimate of enquiries lost. It does not affect the noindex finding.
- **Enquiry attribution.** The quote log is not split by channel, so the fall in web quotes cannot be attributed to Search alone.

## 5. Urgent defects

None found in the inspected evidence. The inspection covered:

- the crawl of 152 URLs (E3), which found noindex only on the 9 `/services/` pages and `/thank-you/`, not across the whole site
- robots.txt (E9), which blocks only `/wp-admin/` and `/?s=`
- Search Console evidence for one service URL (E4) and the Page indexing report (E5)
- quote records (E8), which show web form quotes still arriving

The service-section noindex is a High defect, not an Urgent one, because it affects one section rather than the whole site or the main enquiry path. It should still be the first job. The quote form path itself is Not verified (see A7).

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (template "Service page v2") | `<meta name="robots" content="noindex, follow">` in source and rendered HTML on all 9 (E3). Google records `/services/shopfront-signs/` as "Excluded by 'noindex' tag" (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed | Supplied (E3, E4, E5). **High** | Producer not identified. Candidates, all within RN-11: (a) the Service page v2 template or its page-builder settings, (b) per-page robots settings in the updated SEO plugin, (c) theme 4.3, (d) a staging-only setting carried to production. Inference: a site-wide plugin or theme default is less likely, because other page templates (about, contact, industries) do not carry noindex. That reasoning is weaker if `/services/` is its own post type |
| F2 | Evidence of Google access | Whole site | Googlebot user-agent fetch reported as "loaded fine" (R1). No output supplied | Verified evidence of Google's fetch | Supplied (second-hand). Not usable as proof [D28]. E4 gives better evidence that Google fetched the service page | Not applicable |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops each before reaching `/services/` (E3) | One hop to the final `/services/` URL, with the redirects kept [D17] | Supplied (E3). **High** that the chains exist. Low impact: Google follows up to 10 hops [D06] | Producer not identified (redirect plugin, server or CDN) |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link to final canonical `/services/` URLs [D09] | Supplied (E3). **High** that the links exist. Low impact | Post content (WordPress editor) |
| F5 | Sitemaps | 6 sitemap URLs | Listed in the sitemap but redirect (E3) | The sitemap lists only canonical URLs meant for Search [D12] | Supplied (E3). **High** that they are listed. Which 6 is not stated | Producer not identified (probably the SEO plugin's sitemap generator) |
| F6 | Status codes | Brochure PDF linked from one 2023 post; `/gallery/vehicle-wraps-2022/` linked from the gallery page | Both return 404 (E3) | Working links, or links removed where nothing replaces the target | Supplied (E3). **High** that they 404. Low impact | Post and gallery page content |
| F7 | Intended state | 34 `/tag/` archives in a tag sitemap | Indexable. The crawler warns "low content" (E3) | Undecided by the business | Supplied (E3). The warning is a lead, not a defect. Cannot be a defect until the intended state is decided | SEO plugin (sitemap). Theme (archive template) |
| F8 | Tool warning | 41 pages | "Meta description over 155 characters" (E3) | No fixed limit [D16] | Supplied. **No defect.** No sample checked | Not applicable |
| F9 | Tool warning | 30 blog posts | "Multiple H1" (E3) | No requirement in the sources this audit uses. Blog clicks are steady | Supplied. **No defect shown.** No sample checked | Theme or post content |
| F10 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data (E10) | A page that loads well for real users | Supplied. **Low**: one lab run on a page whose clicks were stable. Service page v2 not tested | Producer not identified |
| F11 | Crawl controls | robots.txt and `/thank-you/` | robots.txt does not block `/services/`. `/?s=` is disallowed and `/thank-you/` is noindexed, both matching the intended exclusions (E3, E9) | As observed | Supplied. **No defect** | Not applicable |
| F12 | Measurement | GA4 `generate_lead` versus quote log | 31 organic events vs 26 received web quotes from all channels in the first period (E7, E8) | Events that match received enquiries, or a documented reason why they differ | Supplied. **Medium** that there is a counting or scope gap | Producer not identified (GA4 or tag configuration, or form) |
| F13 | Penalty and links | Whole site | An unsolicited "300 toxic backlinks" claim (E11). No Manual actions or Security issues evidence | Known report state | Not checked. A vendor email is not evidence of a manual action | Not applicable |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the 9 service pages stops Google indexing them | All 9 carry noindex (E3). Google records the inspected page as excluded for that reason, after a crawl on 12 Nov (E4). Noindex exclusions rose after 3 Nov (E5). The loss is confined to `/services/` (E1, E7). The affected scope matches the template applied in RN-11 (E2). Removing an indexed page from Search is what noindex does [D08] | The services group still had 88 clicks after the change. That fits pages dropping out as Google recrawls, but daily data is needed to confirm it. Only one URL was inspected | **High** that it is a cause of the `/services/` loss. **Medium** that RN-11 introduced it: the scope matches, but the pre-release output is Not verified and the component is not identified | The `/services/` decline is 424 of 442 lost clicks (95.9%) and 9,500 lost impressions. The exact share caused by noindex is Not established without daily and query data | Sam finds the producer and captures production output (A1). Mia exports daily `/services/` data for 1 Oct to 25 Nov. An earlier crawl or backup shows the pre-28 Oct robots output |
| A Google ranking update in early November (E6) | Sam's view. The timing falls in the same period | No update name, dates or source supplied. Blog, home and industry clicks were flat, and impressions on non-service pages rose 8.3%. A ranking change would not by itself make Search Console report "Excluded by 'noindex' tag". Repeated forum talk is not corroboration | **Unsupported** on current evidence. Untested against the dashboard | Not established | Sam or Mia names the update and its dates from the Search Status Dashboard [D25]. Once A1 is verified, compare a full week after the update completed with a week before it started, for the non-service groups and later for services [D02, D35] |
| Seasonality or falling demand for service queries | None supplied | Mia says October to November is usually steady. Only one section fell | **Untested** | Not established | Year-earlier Performance export for the same weeks, by page group. Service query rows for both periods |
| Manual action or security issue (E11) | None. The "toxic backlinks" email is a vendor claim, not evidence [D22] | Other sections are stable, which fits a section-level control better than a whole-site action. An empty report would still not rule out algorithmic or policy issues | **Untested** (`Not checked`) | Not established | Mia screenshots the Manual actions and Security issues reports (A5) |
| Other RN-11 changes to the service pages (content, links or structured data altered by the v2 template) | Same release, same scope | No evidence of what v2 changed apart from the noindex. They cannot be assessed while the pages are excluded | **Untested** | Not established | Compare v1 and v2 output for one service page: main content, internal links, structured data, quote links (A1 handoff) |
| Measurement or tracking change | None | No tracking or consent changes recorded. Search Console and GA4 fell in similar proportions for `/services/` | **Unsupported** as an explanation of the drop | Not established | Covered by A7 for enquiries only |

The noindex is a clear defect, so it should be fixed now, whatever is concluded about any update. **Operating rule:** the waiting period that Google advises for updates never applies to a clear defect. The sources this audit uses give no basis for promising when or whether rankings or traffic will return.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the setting or code producing noindex on the 9 `/services/` pages and correct it there. Do not add a second override or a new plugin | Producer not identified (see F1). Owner: Sam Okafor, Ridgeline Web | **Existing:** MA-2 covers it as a template or plugin bug that breaks existing behaviour, since service pages were intended to be indexed. No new approval step. If Sam finds the cause is not a template or plugin bug, Mia confirms in writing first. No URL, redirect or content change is part of this action | Export the current template and SEO plugin settings first. Prefer a scoped repair to a full RN-11 rollback. If a rollback is needed, protect enquiries received since 28 Oct. Purge the CDN cache after deploying | All 9 `/services/` URLs, fetched logged out through the CDN, return 200 with no noindex in source, rendered HTML or `X-Robots-Tag`, and keep their self-referencing canonical. `/thank-you/` still carries noindex. `/?s=` is still disallowed. Other templates unchanged. The quote links still work. Then Mia runs a URL Inspection live test on all 9 URLs and gets "Indexing allowed? Yes" | Proposed. Authorisation exists under MA-2 | Reprocessed when the indexed result for each URL shows it is on Google. Outcome: `/services/` clicks and impressions (E1 settings), `/services/` landing sessions, and quote log entries. Review 2 and 4 weeks after technical verification, keeping the mid-December dip in mind and comparing year on year |
| A2 | F5 | Planned | **Fix.** Find out why the 6 redirecting URLs are listed, and make the sitemap list only final canonical URLs. Confirm the 9 service URLs are listed after A1 | Producer not identified (probably the SEO plugin sitemap). Owner: Sam | Needs Mia's written approval, unless Sam shows it is a plugin bug covered by MA-2 | Do after A1. Keep a copy of the current sitemap output | No sitemap URL redirects, returns an error or carries noindex (except decided exclusions). The service URLs are present | Proposed | Search Console Sitemaps report shows the sitemap read without errors. Recheck at the next crawl |
| A3 | F3, F4 | Planned | **Improve.** Point each `/signage/` source straight to its final `/services/` URL, keeping the redirects. Update the 11 blog links to the final URLs | Redirect producer not identified. Owner: Sam (redirects) and Mia (post links) | Needs Mia's written approval (redirect and content changes) | Export the current redirect rules first. Test one `/signage/` URL that must not change destination | Each old URL reaches its `/services/` page in one 301 hop, and that page returns 200 and is indexable after A1. No internal links point to `/signage/` | Proposed | A recrawl shows 0 chains and 0 internal links to redirects |
| A4 | F6 | Planned | **Fix.** For each 404: link to a current replacement if one exists, or remove the link. Do not redirect to the home page [D17] | Post and gallery page content. Owner: Mia | Needs Mia's written approval (content) | None | Both links resolve to a 200 page or are removed. A recrawl finds no internal links to 404s | Proposed | Recrawl after editing |
| A5 | F13 | Investigate | **Investigate.** Mia screenshots the Manual actions and Security issues reports. Do **not** disavow on the strength of the "toxic backlinks" email. Most sites do not need the disavow tool [D24] | Mia (Full user) | None needed (read-only) | None | Not applicable | Proposed | If either report shows an issue, it becomes the first item and this audit is updated |
| A6 | Section 7 | Investigate | **Investigate.** Name any update with its dashboard dates [D25]. Export daily page-group data for 1 Oct to 25 Nov, service query rows for both periods, and the same weeks a year earlier | Sam (update source). Mia (exports) | None needed | Can run in parallel with A1. Not a reason to delay A1 | Not applicable | Proposed | The comparison separates the update, demand and noindex explanations. Repeat after A1 is reprocessed |
| A7 | F12, quote path | Investigate | **Investigate.** Reconcile `generate_lead` with the quote log (duplicates, spam, scope of E7). Check the quote form path without submitting a real lead unless the owner authorises a test. Hand off to the measurement workflow | Producer not identified. Owner: Mia with whoever manages GA4 | Mia's authorisation for any test submission | None | Not applicable | Proposed | Documented event definition. A test confirms either a stored submission or actual receipt (record which) |
| A8 | F7 | Investigate | **Decide the intended state of `/tag/` archives** before any change. Do not noindex or delete them because of the crawler warning | Decision: Mia or the business owner | Mia's decision. Any change then needs her written approval | Do after A1, so changes stay separate and easy to read | Not applicable until decided | Proposed | Once decided, the tag sitemap and archive output match the decision |
| A9 | F10 | Investigate | **Test.** Repeat mobile lab runs on the home page and one Service page v2 URL, recording conditions. Look at real user problems first. Not a cause of the service drop | Producer not identified. Owner: Sam | None needed (testing) | None | Not applicable | Proposed | Act only if a repeatable user-facing problem appears [D14] |

**No-action decisions:**

- **Meta description length (F8):** no fixed limit, and snippets can come from page content [D16].
- **Multiple H1 (F9):** no Search defect shown and blog traffic is steady. Revisit only if a sampled post has an accessibility or structure problem.
- **robots.txt and `/thank-you/` noindex (F11):** they match the intended exclusions. Keep both as cases that must stay unaffected. Revisit if `/?s=` URLs appear in Page indexing examples.
- **Googlebot user-agent fetch as proof (F2):** not used. If a firewall or CDN block is ever suspected, ask the host to check verified Google requests [D28].
- **Disavow (F13):** not recommended on the evidence supplied [D24].
- **Crawl budget work:** not relevant for a site of about 150 URLs [D18].
- **"Instant indexing" plugins and the Indexing API:** not for ordinary pages [D29].
- **Deleting, rewriting or noindexing any section because of the timing of the drop:** not justified [D01].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. The 9 /services/ pages using page-builder template "Service page v2" (RN-11, 28 Oct 2026), e.g. /services/shopfront-signs/.

Reproducible problem and current output:
Crawl of 26 Nov 2026 (smartphone UA, JS rendering) found
<meta name="robots" content="noindex, follow"> in source and rendered HTML on all 9 pages.
No X-Robots-Tag header. Self-referencing canonical present.
URL Inspection (25 Nov 2026) on /services/shopfront-signs/:
"Excluded by 'noindex' tag". Live test: "Indexing allowed? No".

Intended output and affected scope:
Robots meta absent or "index, follow" on all 9 /services/ pages.
No noindex in source, rendered HTML or headers. Canonical unchanged.
Scope is the 9 service pages only.

Producer to change (or how to find it):
Not identified. Check in this order and record what you find:
1. Per-page advanced or robots settings in the SEO plugin on each service page.
2. Robots or SEO settings saved in the Service page v2 template or its page-builder
   display settings.
3. SEO plugin content-type defaults after the update (only relevant if /services/ is
   its own post type).
4. Theme 4.3 header output.
5. Any staging-only noindex setting or code copied to production.
Confirm that only one producer emits the robots meta after the fix.

Approved or authorised change, and restrictions:
Covered by MA-2 (template and plugin bugs that break existing site behaviour).
Restrictions: no URL, redirect, content or new-feature changes. Do not add a plugin or
script to override the tag. Do not remove noindex with JavaScript (Google may skip
rendering pages with noindex in the original HTML [D11]). Do not toggle settings
repeatedly. No requests for indexing until production is verified clean.

Cases that must pass:
All 9 /services/ URLs: status 200; no noindex in source HTML, rendered HTML or
X-Robots-Tag; self-referencing absolute canonical; quote links to /request-a-quote/
work. Checked logged out, through the CDN, after a cache purge, on mobile and desktop.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt unchanged (Disallow /?s=, /wp-admin/).
Home, /industries/, blog, about, contact, gallery and /request-a-quote/ stay indexable
with unchanged canonicals. /signage/ redirects unchanged. Sitemap still generates.

Recovery method:
Before changing anything, export the SEO plugin settings and the Service page v2
template, and note the theme and plugin versions. Restore from these if the fix breaks
layout or other templates. Use a full RN-11 rollback only if a scoped fix fails, and
only after checking that form entries received since 28 Oct are preserved.

Who verifies production, and how:
Sam captures response headers, source HTML and rendered robots and canonical for all
9 URLs, plus /thank-you/ and one industry page, from production through the CDN, and
sends them to Mia with the date and the producer that was changed.
Mia runs a URL Inspection live test on each service URL and keeps the screenshots.
Requesting indexing is optional, has a daily limit and guarantees nothing [D04].
Mia can then start "Validate fix" on "Excluded by 'noindex' tag" in the Page indexing
report; validation is optional and typically takes about two weeks [D05].
```

## 10. Open items and routes

**Open items:**

| Unknown | Evidence that would resolve it | Who |
| --- | --- | --- |
| Which component produces the noindex, and whether it existed before 28 Oct | Producer check (A1). An earlier crawl or backup of a service page | Sam |
| Index state of the other 8 service pages | URL Inspection on each (indexed result and live test) | Mia |
| Onset date and query-level pattern | Daily and query exports (A6) | Mia |
| Whether a Google update is relevant | Named update with dashboard dates, then a comparison after A1 (A6) | Sam and Mia |
| Seasonality | Year-earlier comparison (A6) | Mia |
| Manual actions and Security issues state | Screenshots (A5) | Mia |
| Why `generate_lead` exceeds received web quotes, and whether the quote path works | Event reconciliation and an authorised test (A7) | Mia and the GA4 owner |
| Which 6 sitemap URLs redirect | Crawl export detail (A2) | Sam or Mia |
| Intended state of `/tag/` archives | Business decision (A8) | Mia or the business owner |
| Whether Service page v2 changed content, links or structured data compared with v1 | v1 and v2 output comparison | Sam |

**Handoffs:**

- **Measurement workflow:** event definitions, reconciling events with the quote log, and channel attribution in the quote log (A7).
- **Content workflow:** only if, once A1 has been reprocessed, the service pages are indexed but still underperform. It needs the v1 and v2 comparison and the service query data.
- **Structured data workflow:** only if the v1 and v2 comparison shows changed markup. It needs every producer of the markup identified first.
- **Strategy record:** no change is needed unless A6 shows a demand shift for service queries.

**Work state of every action:** A1 is Proposed, with existing authorisation under MA-2. A2 to A9 are Proposed. Nothing has been implemented, technically verified, reprocessed or outcome reviewed in the evidence supplied.
