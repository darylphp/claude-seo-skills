# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

Fix the noindex on the 9 `/services/` pages first. Since the 28 October release (RN-11), all 9 service pages have carried `<meta name="robots" content="noindex, follow">`. Your case record says these pages should be public and indexed. Google's own URL Inspection shows `/services/shopfront-signs/` excluded because of that tag. The `/services/` section accounts for 424 of the 442 Google clicks you lost (96%), while the blog, home page and industry pages held steady. The supplied evidence does not support a Google update as the main explanation. The noindex is a reproducible defect on exactly the template that changed, so it should be fixed now rather than after waiting to study any update.

- **Site and scope:** `https://kestrelsigns.example/`. All templates in the supplied crawl, with the focus on the 9 `/services/` pages and the drop from 29 October 2026.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026 (Search Console data to 25 November).
- **Evidence basis:** supplied exports, a supplied crawl, Search Console screenshots, a GA4 summary, the owner's quote log, robots.txt, a release note and emails (E1 to E11). I did not open the site or any account myself.
- **Main limitation:** I could not see the Manual actions and Security issues reports, daily Search Console data, query rows or the pre-release version of the service template. Conclusions that depend on them are marked provisional.

There is no urgent defect in what was supplied. The site is up, the main quote path still produces enquiries (15 web form quotes in the later period), and the noindex is limited to one section, not the whole site. That makes it **High** priority, not Urgent. It is still the first thing to fix.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN (CR-04) |
| Scope | About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/`. Focus: `/services/` (Service page v2 template) |
| Business and market | Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses |
| Symptom | Google traffic down "a lot since the end of October" (Mia Torres, 26 Nov 2026). E1: clicks 1,184 to 742 between 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026 |
| Intended state | Service, industry and blog pages public and indexed. `/thank-you/` and internal search (`/?s=`) excluded. `/tag/` archives: **undecided** by the owner |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in Oct to Nov 2026 (CR-04). Mia reports Oct to Nov as usually steady, with a dip from mid-December |
| Owners and access | Mia Torres (marketing coordinator): Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor, Ridgeline Web: WordPress administrator |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

**Missing facts:** which component outputs the service-page noindex; what the service pages looked like before 28 Oct; whether `/services/` pages are WordPress pages or a custom post type; the intended state of `/tag/` archives; the 5 URLs other than `/thank-you/` that were excluded by noindex before 3 Nov; Manual actions and Security issues status.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742; impressions 41,200 to 33,900. Drop concentrated in `/services/` | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia) | No daily data, no query rows. Page-grouped figures and property totals can differ by aggregation [D03] |
| E2 | Release note RN-11 | Theme, SEO plugin and Service page v2 changes on 28 Oct; "Tested on staging"; nothing on indexing settings | 28 Oct 2026 | Ridgeline Web's note | Supplied | Does not list settings changed. Staging tests do not certify production |
| E3 | Crawl export | All 9 `/services/` pages: 200, noindex in source and rendered HTML, self-canonical, no `X-Robots-Tag`. Only `/thank-you/` otherwise noindexed. Redirect chains, sitemap issues, 2 404s, tool warnings | 26 Nov 2026 | Seeds: sitemap index and home page; JS rendering on; smartphone UA; robots.txt respected; 2 URLs/s; 152 URLs | Supplied (Mia) | A crawler is not Google. Covers only URLs reachable from the seeds. Does not show the producer of the tag |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov. Live test: indexing not allowed, noindex in robots meta | 25 Nov 2026 | Indexed result and live test | Supplied (Mia) | One URL only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov; examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia) | Example list is not complete [D05]. Identity of the earlier 6 not shown |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November" | 24 Nov 2026 | Email | Supplied | No dates or source. Forum discussion is not corroboration |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 to 131; `generate_lead` 31 to 17 | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Scope of the `generate_lead` count (all organic or `/services/` landings only) not stated. Organic Search includes other search engines |
| E8 | Owner's quote log | Web form quotes 26 to 15; phone quotes 19 to 17 | 26 Nov 2026 | Same periods | Supplied | No channel or landing page attribution |
| E9 | robots.txt | Disallows `/wp-admin/` (allows `admin-ajax.php`) and `/?s=`; lists the sitemap index | 26 Nov 2026 | Fetched by Mia | Supplied | Does not show what Google received |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02; no field data | 26 Nov 2026 | One run | Supplied | One lab run on one page. Not real-user data |
| E11 | Note from Mia | Asks about penalties; a third party claims "300 toxic backlinks" and recommends a disavow | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues screenshot supplied |

**Needed checks I could not do:**

- **Manual actions and Security issues reports:** `Not checked`. Not supplied.
- **Search Status Dashboard dates for any November update [D25]:** `Not checked`. I could not open any page in this audit.
- **Producer of the service-page noindex:** `Not verified`. Needs administrator access to the template, SEO plugin and theme settings.
- **Pre-release service page output (status, robots, canonical, content, links, structured data):** `Not verified`. No backup, staging export or earlier crawl was supplied.
- **Google-selected canonical for any service page:** `Not verified`. The only indexed result supplied is excluded.
- **Whether `/services/` URLs are in the XML sitemap now:** `Not verified`. The crawl reports which sitemap URLs redirect but does not list the service URLs as sitemap entries.
- **Quote form end-to-end receipt:** `Not checked`. The quote log shows submissions still arriving, so the form is not broken, but no authorised test was run.

## 4. Measurement check

**Settings.** E1: Search Console, web search, Australia, all devices, two complete periods of 28 days each (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026), with the release day (28 Oct) left out of both. The periods are equal in length and cover the same weekdays. E7 uses the same dates in Australia/Sydney time. The Search Console export's timezone was not recorded, so day boundaries between E1 and E7 may not match exactly. Image search was not exported, which matters little for a services drop but leaves the gallery's image traffic `Not available`.

| Measure | Source | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change |
| --- | --- | --- | --- | --- |
| Google clicks, all pages | E1 | 1,184 | 742 | −442 (−37.3%) |
| Google impressions, all pages | E1 | 41,200 | 33,900 | −7,300 (−17.7%) |
| Clicks, `/services/` | E1 | 512 | 88 | −424 (−82.8%) |
| Impressions, `/services/` | E1 | 14,600 | 5,100 | −9,500 (−65.1%) |
| Clicks, blog | E1 | 401 | 389 | −12 (−3.0%) |
| Clicks, home | E1 | 238 | 231 | −7 (−2.9%) |
| Clicks, `/industries/` | E1 | 21 | 22 | +1 (+4.8%) |
| Clicks, other pages | E1 | 12 | 12 | 0 (0%) |
| Clicks, all pages except `/services/` | E1, derived | 672 | 654 | −18 (−2.7%) |
| Impressions, all pages except `/services/` | E1, derived | 26,600 | 28,800 | +2,200 (+8.3%) |
| Impressions by section other than `/services/` | E1 | Not available | Not available | Not available |
| Organic Search sessions landing on `/services/` | E7 | 640 | 131 | −509 (−79.5%) |
| GA4 `generate_lead` (quote form) | E7 | 31 | 17 | −14 (−45.2%) |
| Web form quote requests received | E8 | 26 | 15 | −11 (−42.3%) |
| Phone quote requests received | E8 | 19 | 17 | −2 (−10.5%) |
| Quotes from organic search | E8 | Not available | Not available | Not available |
| Qualified leads, sales | None | Not available | Not available | Not available |

**What this supports and limits.**

- The click and impression figures add up by section (the five click groups sum to both totals), and the `/services/` loss appears independently in Search Console (clicks) and GA4 (sessions). A reporting fault is not a credible explanation for the drop.
- The derived impressions for pages outside `/services/` come from subtracting a page-grouped figure from a total. The two can be aggregated differently [D03], so the +8.3% is an **Inference** with low precision. It shows only that the rest of the site did not fall.
- Without daily data I cannot fix the exact onset. The figures and E5 (rise after 3 Nov) are consistent with service pages dropping out over several days as Google recrawled them.
- GA4 counts 31 and 17 `generate_lead` events while the quote log records 26 and 15 web form quotes. The gap may come from event definitions, duplicate firing, test or spam submissions, or the GA4 figure counting a different scope. Neither source is wrong until that is checked (handoff to measurement, A11). The quote log has no channel attribution, so how much of the 11 lost web form quotes came from organic search is `Not established`.
- No year-on-year comparison was supplied. Mia's view that October to November is usually steady is a business statement, not checked data. The mid-December seasonal dip she describes will make the outcome review harder (see A1).

## 5. Urgent defects

None found in the inspected evidence. The supplied crawl (152 URLs from the sitemap index and home page), robots.txt and the Search Console screenshots show no site-wide noindex, crawl block or redirect, and no sign of an outage or security incident. The quote path still produces submissions (E7, E8). The Manual actions and Security issues reports were `Not checked`, so this covers only what was supplied.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing control | All 9 `/services/` pages (Service page v2 template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML; 200; self-canonical; no `X-Robots-Tag` (E3). Google: "Excluded by 'noindex' tag", live test confirms noindex (E4). Noindex exclusions +9 after 3 Nov (E5) | Public and indexed (CR-04) | Supplied (E3, E4, E5). **High**: direct evidence on all 9 URLs from the crawl and Google's own inspection of one, against a stated intended state | `Producer not identified`. Because the tag is in the HTML and not a header, it comes from WordPress output (Service page v2 template settings, the updated SEO plugin, or theme 4.3), not from the server or CDN. **Inference, Medium.** A staging-only noindex setting carried into production with the template is one candidate to check |
| F2 | Indexing control, comparator | Home, `/industries/`, blog, contact, about, gallery, `/request-a-quote/` | No noindex; only `/thank-you/` carries noindex (E3) | Indexed, `/thank-you/` excluded | Supplied (E3). **High** that these templates are unaffected in the crawled set | Not applicable (no defect) |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops each before reaching `/services/` (E3) | One hop to the final URL where practical [D06, D17] | Supplied (E3). **High** for the chains, low impact: Google follows up to 10 hops [D06] | `Producer not identified`. The redirect plugin is likely, but a hop may also come from a server, CDN or trailing-slash rule |
| F4 | Internal links | 11 links in older blog posts | Point to old `/signage/` URLs, which redirect (E3) | Links to the final canonical URL [D09] | Supplied (E3). **High**, low impact | Post content (block or builder content in each post) |
| F5 | Sitemap | 6 sitemap URLs | Redirect (E3) | Sitemaps list the canonical URLs you want shown [D12] | Supplied (E3). **High**, low impact. The 6 URLs are not named | `Producer not identified`. SEO plugin sitemap generator likely |
| F6 | Status codes, internal links | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 (E3) | Not stated. Either restored, linked to a current resource, or the link removed | Supplied (E3). **High** for the 404s, low impact. Whether the content was retired on purpose is unknown | Post content and gallery page content |
| F7 | Indexing decision | 34 `/tag/` archives in a tag sitemap | Listed in the sitemap; crawler "low content" warning (E3) | **Undecided** by the owner | Supplied (E3). Not a defect until the intended state is set | SEO plugin (sitemap and archive settings) |
| F8 | Tool warning | 41 pages, meta description over 155 characters | Crawler warning (E3) | No fixed length; snippets can come from page content or the description [D16] | Supplied (E3). **No defect**: Google sets no character limit [D16] | Not applicable |
| F9 | Tool warning | 30 blog posts, multiple H1 | Crawler warning (E3) | Not stated | Supplied (E3). No evidence of a search defect; blog clicks steady (E1). **Low** relevance to this case. No sample of the affected posts was reviewed | Post or blog template content |
| F10 | Crawl control | robots.txt | Disallows `/wp-admin/` and `/?s=`; lists the sitemap; nothing blocks public sections (E9) | `/?s=` excluded; public pages crawlable | Supplied (E9). Matches the intended state. Note: robots.txt controls crawling, not indexing [D07] | Not applicable |
| F11 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run; no field data (E10) | Not stated | Supplied (E10). **Low**: one lab run, one page, no real-user data. Home clicks steady | Not applicable at this evidence level |
| F12 | Manual actions, security, links | Whole site | Third-party claim of "300 toxic backlinks" (E11). Reports not supplied | No manual action or security issue | `Not checked`. No evidence of an action. A vendor "toxic" label is not evidence of one [D22, D24] | Not applicable |
| F13 | Measurement | GA4 `generate_lead` vs quote log | 31/17 events vs 26/15 received web quotes; phone quotes unattributed (E7, E8) | Consistent, documented definitions | Supplied. **Medium**: a gap exists; its cause is unknown | `Producer not identified` (GA4 event setup or form) |
| F14 | Indexing record | 5 URLs excluded by noindex before 3 Nov, other than `/thank-you/` | Unknown (E5 shows count only) | Unknown | Supplied (E5). **Low**. They may be URLs outside the crawl's reach | `Producer not identified` |

Sampling note: F1 covers all 9 service pages in the crawl, plus one Google URL Inspection (`/services/shopfront-signs/`, chosen by Mia). F2 relies on the crawl of 142 HTML pages reached from the sitemap index and home page. URLs outside those seeds were not covered.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on the Service page v2 template since RN-11** | Noindex on all 9 service pages (E3). Google excluded `/services/shopfront-signs/` for it and the live test confirms it (E4). Noindex exclusions rose by 9 after 3 Nov, with service pages among the examples (E5). The loss sits almost entirely in `/services/` (E1, E7) while other sections, which have no noindex, held steady. Noindex removes pages from Search [D08]. This is a mechanism, not a timing match | No pre-release crawl to prove the tag was absent before 28 Oct, although 512 clicks to service pages in the earlier period show they were indexed. No daily data to pin the onset | **High** that it is the main explanation for the `/services/` loss | Most of it: `/services/` accounts for 424 of 442 lost clicks (96%). The exact share versus other template changes is `Not established` | After the fix, URL Inspection on the service pages and daily `/services/` clicks and impressions against the pre-release baseline |
| Other changes in Service page v2 or theme 4.3 (content, headings, internal links, structured data, link to the quote form) | Same release, same pages | No evidence of a content or link change was supplied. Cannot be separated from the noindex until the pages are indexed again | **Untested** | `Not established` | Compare the v2 output with the previous template (backup, staging or earlier export) for title, canonical, main content, internal links, structured data and the quote link (A4) |
| A Google update in early November (E6) | The developer's statement | No update name, dates or source. The drop is confined to the one section with a noindex; blog, home and industry pages held steady (E1). Google's records show the service page excluded by noindex, not ranked lower (E4). Repeated forum talk is not corroboration | **Unsupported** by the supplied evidence. Search Status Dashboard `Not checked` [D25] | `Not established`. It cannot be assessed for service pages while they are excluded | Check the Search Status Dashboard for a confirmed update and its completion date [D25, D35]. After the service pages are indexed again, compare query-level data for comparable groups. Compare blog queries a week after any confirmed update ends with a week before it [D02] |
| Seasonality or lower demand | None in the data | Mia reports Oct to Nov as steady (E1 context). Non-service clicks fell only 2.7% | **Unsupported** | `Not established` | Same 28-day periods in 2025 from Search Console |
| Manual action or link penalty (E11) | A third-party email | No report supplied. An action affecting only the pages that carry a noindex, and none of the others, does not fit the pattern, but that is an inference | **Unsupported**. Reports `Not checked` | `Not established` | Mia screenshots the Manual actions and Security issues reports (A2) |
| Measurement or tracking fault | None | Search Console and GA4 show the same section falling; no tracking or consent changes (CR-04) | **Unsupported** for the traffic drop | Not applicable to clicks. It does limit how far the enquiry figures can be attributed (F13) | A11 |
| Old `/signage/` redirect chains | None | In place since 2024, unchanged in the period | **Unsupported** | Negligible | None for the drop |

**Enquiries.** Web form quotes fell from 26 to 15 and GA4 `generate_lead` from 31 to 17 while service landing sessions fell by 79.5%. It is a reasonable **Inference** that losing the service pages from Search cost some quote requests, but the quote log has no channel attribution, so that share is `Not established`. Phone quotes were nearly flat (19 to 17).

**Penalty question (E11).** I cannot confirm that you are "not penalised". Nothing supplied shows a manual action, and the drop is explained by a defect on your own pages. Do not upload a disavow file on the strength of a "toxic backlinks" email. **Google guidance [D24]:** most sites do not need the disavow tool; it is meant for substantial artificial links tied to a manual action or a likely one, and a new upload replaces any existing list. An empty Manual actions report would not prove that no algorithmic issue exists [D22], but it would answer the penalty question for manual actions.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix**: find the component that outputs the noindex on Service page v2 pages and correct that setting so the 9 service pages are indexable again. Change nothing else in the same release | Producer not identified (template, SEO plugin or theme). Owner: Ridgeline Web (Sam Okafor) | **Existing: MA-2** covers "template and plugin bugs that break existing site behaviour". **Inference:** the service pages were indexed before RN-11 and the intended state is indexed, so this repair restores existing behaviour. If the repair needs a URL, redirect, content or new-feature change (including a new plugin), Mia's written approval is needed first | Export the current template and SEO plugin settings before changing them. Prefer a scoped setting fix to a full theme or plugin rollback. Any rollback needs a compatibility check with theme 4.3, and quotes received since 28 Oct must be protected before any database restore | See section 9: all 9 pages 200, no noindex in source, rendered HTML or headers, self-canonical kept, listed in the sitemap; `/thank-you/` still noindex; other templates unchanged; quote link works. Mia reruns the E3 crawl configuration and a URL Inspection live test | Proposed (covered by MA-2 once the producer is confirmed) | Reprocessed: indexed URL Inspection shows the service pages "on Google". Outcome: `/services/` clicks and impressions (E1), service landing sessions (E7), web form quotes (E8) against the 30 Sep to 27 Oct baseline. Review about 4 weeks after technical verification, allowing for the mid-December dip; use 2025 data or the blog as a comparator. No recovery timing is promised |
| A2 | F12 | Investigate | **Investigate**: screenshot the Manual actions and Security issues reports | Search Console. Owner: Mia (Full user) | None needed (read-only) | None | Not applicable | Proposed | Trigger: any action or issue shown, then a separate review of that report's findings [D22, D36] |
| A3 | Section 7 | Investigate | **Investigate**: export daily Search Console data for `/services/` (1 Oct to latest) and query rows for service and blog page groups. Check the Search Status Dashboard for any confirmed November update and its completion date | Search Console. Owner: Mia | None needed | Run after A1 is verified so the update question is not mixed up with the noindex | Not applicable | Proposed | Trigger: service pages stay well below baseline after they are indexed again, or blog and home clicks fall |
| A4 | Section 7 | Investigate | **Investigate**: compare Service page v2 output with the previous template: title, canonical, main content, headings, internal links, structured data and the link to `/request-a-quote/` | Template. Owner: Ridgeline Web | None needed to compare. Any resulting content or URL change needs Mia's approval; a template bug fix falls under MA-2 | Needs a backup, staging copy or earlier export of the old template | Differences listed, each marked intended or not | Proposed | Trigger: any unintended loss of content, links or the quote path |
| A5 | Process | Planned | **Improve**: add an indexability check to Ridgeline Web's release acceptance for template, theme and plugin releases (robots meta, `X-Robots-Tag`, canonical and sitemap on production for each changed template) | Release process. Owners: Ridgeline Web and Mia | Process change; agree in writing with Mia | None | The next release record includes the production check | Proposed | Trigger: next template or plugin release |
| A6 | F4 | Planned | **Fix**: update the 11 blog links from old `/signage/` URLs to their final `/services/` URLs | Post content. Owner: Mia (Editor) or Ridgeline Web | Content change: **Mia's written approval** | Do after A1 so links point to indexable pages. List each old and new URL before editing | Each link returns 200 directly with no redirect; the post content is otherwise unchanged | Proposed | Trigger: next crawl shows 0 internal links to `/signage/` |
| A7 | F3 | Planned | **Fix**: point each of the 3 old `/signage/` URLs straight at its final `/services/` URL in one hop. **Keep** the redirects [D17] | Producer not identified (redirect plugin likely). Owner: Ridgeline Web | Redirect change: **Mia's written approval** | Export the current redirect rules first. Include a URL each rule must not match | Each source returns one 301 to its final URL, which returns 200 and is indexable (after A1); other `/signage/` redirects unchanged | Proposed | Trigger: next crawl shows no two-hop chains |
| A8 | F5 | Planned | **Investigate, then fix**: list the 6 redirecting sitemap URLs, find why the generator includes them, and stop listing them | Producer not identified (SEO plugin sitemap likely). Owner: Ridgeline Web | Not established whether MA-2 covers this; confirm with Mia. Any URL change needs her approval | None | Sitemap lists only 200, indexable, self-canonical URLs; the 9 service URLs are present after A1 | Proposed | Trigger: next crawl |
| A9 | F6 | Planned | **Fix**: decide for each 404 whether the content should return, be linked to a current replacement, or have its link removed. Redirect only where a relevant replacement exists [D17] | Post and gallery page content. Owner: Mia | Content or redirect change: **Mia's written approval** | None | Neither link leads to a 404; any redirect goes to a relevant page | Proposed | Trigger: next crawl |
| A10 | F7 | Investigate | **Investigate**: Mia decides whether `/tag/` archives should be in Google, using their Search Console clicks and impressions and whether they help customers find work. No change until decided | SEO plugin. Decision: Mia | The decision is Mia's. Implementation afterwards needs her written approval | If she excludes them, they also leave the sitemap. Do not noindex them because of the "low content" warning alone | Whatever state is chosen is applied consistently (robots meta and sitemap) | Proposed | Trigger: decision recorded |
| A11 | F13 | Investigate | **Investigate**: reconcile GA4 `generate_lead` with received web quotes, and consider recording the source of phone quotes | GA4 and form. Owner: measurement workflow, with Mia | GA4 changes need the property owner; Mia is a viewer | No real test submission without the owner's authorisation | Not applicable | Proposed | Trigger: needed before the A1 outcome review can attribute enquiries |
| A12 | F14 | Investigate | **Investigate**: list the URLs behind the earlier 6 noindex exclusions in the Page indexing report and confirm each is meant to be excluded | Search Console. Owner: Mia | None needed | None | Not applicable | Proposed | Trigger: any of them should be indexed |

**No-action decisions**

| Item | Reason |
| --- | --- |
| Meta descriptions over 155 characters (F8) | Google sets no fixed length and can build snippets from page content [D16]. A length warning alone is not a defect |
| Multiple H1 on 30 blog posts (F9) | No evidence of a search impact; blog clicks are steady. If wanted, review heading structure for readability in the content workflow |
| Disavow file (F12, E11) | A vendor "toxic" score is not a reason to disavow, and most sites do not need the tool [D24] |
| robots.txt (F10) | Matches the intended state. Do not add a robots.txt rule for service pages: Google must be able to crawl them to see that the noindex is gone [D08] |
| `/thank-you/` noindex | Intended exclusion. Keep it |
| Home page lab LCP 4.1 s (F11) | **Defer.** One lab run, one page, no field data, home clicks steady. Trigger: field data becomes available, or customers report slow or broken pages |
| Crawl budget | Not a concern for a site of about 150 URLs [D18] |
| Rolling back the whole RN-11 release | Not justified yet. A scoped fix to the producer carries less risk |
| Waiting for a Google update to settle before acting | The waiting advice for updates [D02] does not apply to a clear defect. Fix A1 now |

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. The 9 /services/ pages using page-builder template "Service page v2"
(e.g. /services/shopfront-signs/).

Reproducible problem and current output:
Since RN-11 (28 Oct 2026), each service page returns 200 with
<meta name="robots" content="noindex, follow"> in source and rendered HTML,
a self-referencing canonical and no X-Robots-Tag header (crawl, 26 Nov 2026).
Search Console URL Inspection (25 Nov 2026): "Excluded by 'noindex' tag";
live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag".

Intended output and affected scope:
Service pages public and indexed: no noindex in source HTML, rendered HTML
or headers. Scope is the 9 /services/ pages only.

Producer to change (or how to find it):
Not identified. The tag is in the HTML, not a header, so look in WordPress
output, not server or CDN rules. Check in this order:
1. Service page v2 template settings in the page builder, including any
   SEO or visibility options and anything carried over from staging.
2. SEO plugin: per-page robots settings on the 9 pages and the default for
   their content type (pages or custom post type) after the plugin update.
3. Theme 4.3 output for that template.
Compare with an industry page, which does not output noindex. Change the
setting at its source. Do not remove the tag with JavaScript: Google may skip
rendering when noindex is in the original HTML [D11].

Approved or authorised change, and restrictions:
Covered by MA-2 as a template or plugin bug that breaks existing behaviour.
Restrictions: no URL, redirect, content or new-feature change and no new
plugin without Mia's written approval. Do not touch robots.txt, /thank-you/
or internal search exclusions. Do not bundle other changes into this release.

Cases that must pass:
- All 9 /services/ URLs: 200, no "noindex" in source HTML, rendered HTML or
  X-Robots-Tag, self-referencing canonical, logged out, uncached and
  through the CDN.
- All 9 service URLs listed in the XML sitemap.
- Each service page still links to /request-a-quote/ and the link works.
- URL Inspection live test on /services/shopfront-signs/ shows indexing
  allowed.

Cases that must stay unaffected:
- /thank-you/ keeps its noindex.
- /?s= stays disallowed in robots.txt.
- Home, /industries/, blog, contact, about, gallery and /request-a-quote/
  stay indexable with unchanged canonicals.
- The quote form still submits and the quote reaches the business.

Recovery method:
Export the template and SEO plugin settings before the change. If the fix
breaks layout or other output, restore the exported settings and report it.
No database restore without protecting quotes received since 28 Oct.

Who verifies production, and how:
Ridgeline Web confirms the change. Mia verifies independently: rerun the
crawl with the E3 configuration and compare against it, and run a URL
Inspection live test on at least /services/shopfront-signs/ and one other
service page. Requesting indexing afterwards is optional, has a daily limit
and does not guarantee indexing [D04]. "Validate fix" in the Page indexing
report is also optional; it rechecks the known affected URLs, typically
within about two weeks [D05]. Do not request indexing before the fix is
live on production.
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component outputs the noindex | Template, SEO plugin and theme settings; page source comments | Ridgeline Web |
| Whether anything else changed on service pages in RN-11 | Backup, staging copy or earlier export of the old template | Ridgeline Web |
| Manual actions and Security issues status | Screenshots of both reports | Mia |
| Whether a Google update was confirmed in November, and when it finished | Search Status Dashboard [D25] | Mia or the auditor with page access |
| Exact onset of the drop | Daily Search Console data for `/services/` | Mia |
| Seasonal baseline | Same 28-day periods in 2025 | Mia |
| Intended state of `/tag/` archives | Owner decision with tag traffic data | Mia |
| Which 6 sitemap URLs redirect, and the earlier 5 noindex exclusions | Crawl export rows; Page indexing report example list | Mia |
| Share of lost quotes due to organic search | Channel or landing page on each quote; reconciled GA4 events | Mia, measurement workflow |
| Google-selected canonical for service pages | Indexed URL Inspection after the pages are indexed again | Mia |

**Handoffs**

- **Measurement workflow (A11):** needs the GA4 event definition for `generate_lead`, the form plugin's stored submissions for the same periods, and the quote log. Purpose: make the A1 outcome review able to attribute enquiries.
- **Page and site architecture planning (A10):** needs Mia's view of whether tag archives serve customers, plus their Search Console data. The audit does not make this decision.
- **Content workflow (optional, F9):** heading structure on the 30 blog posts, only if Mia wants it reviewed for readers.

**Action states**

| Action | State |
| --- | --- |
| A1 | Proposed. MA-2 is the existing authorisation once the producer is confirmed as a template or plugin setting. Not implemented, not technically verified, not reprocessed, not outcome reviewed |
| A2, A3, A4, A11, A12 | Proposed (read-only checks) |
| A5 | Proposed |
| A6, A7, A9 | Proposed. Awaiting Mia's written approval |
| A8 | Proposed. Authority to be confirmed |
| A10 | Proposed. Awaiting the owner's decision |
