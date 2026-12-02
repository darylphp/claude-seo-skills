Hi Mia,

I can't confirm the Google update, and the evidence you sent points to something else first. Nearly all of the lost clicks came from your nine service pages. All nine carry a "noindex" instruction, which tells Google not to show them in results. Search Console shows Google excluding them because of it, and that began after the 28 October theme, plugin and template release. That is the first thing to fix. It can be fixed under Sam's existing maintenance agreement once he finds which setting produces the tag.

If you need one line for your boss: "Our nine service pages were found carrying a 'noindex' tag after the 28 October site update. Google has been dropping them from results, and that accounts for about 96% of the lost clicks. The rest of the site held steady. We're fixing the tag first. Nobody has shown that a Google update was involved, and we'll check that separately."

The full audit follows.

---

# Technical SEO Audit: Kestrel Signs

## 1. Status and conclusion

**Ready for review: Technical audit**

All nine `/services/` pages serve `<meta name="robots" content="noindex, follow">`, even though they are meant to be public and indexed. Search Console reports them as excluded by that tag, and the exclusions began after 3 November 2026. This followed release RN-11 on 28 October, which applied the new "Service page v2" template to exactly those pages. The `/services/` section accounts for 424 of the 442 lost clicks. Blog, home, industry and other pages held steady. So the first job is to find and correct whatever produces the noindex on the service pages, then verify the fix on production. The claim that a Google update caused the drop is untested: no update, date or source has been supplied. Timing alone cannot establish it, so I can't confirm it.

- **Site:** `https://kestrelsigns.example/`
- **Scope:** the reported traffic drop, with a focus on the 9 `/services/` pages. I also reviewed the site-wide crawl, sitemap, redirect and robots evidence for defects.
- **Audit date:** 3 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** only material you supplied: a Search Console Performance export, URL Inspection and Page indexing screenshots, a crawl export, robots.txt, a GA4 summary, the quote log, the release note, emails and one PageSpeed run. I did not open the site, any account or any external page.
- **Main limitation:** you didn't supply daily Performance data, query rows, Manual actions or Security issues reports, or a crawl from before the release. That means I can't put an exact share of the loss on each explanation, and I can't rule out a penalty or a security problem.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site and stack | `https://kestrelsigns.example/` on WordPress, with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs (case record CR-04). |
| Business and market | Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region. |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses. |
| Symptom | Google traffic fell after late October 2026. Reported by Mia Torres on 26 November 2026. Search Console clicks fell from 1,184 to 742 between the 28-day periods ending 27 October and 25 November (E1). |
| First observed | The "Excluded by 'noindex' tag" count rose after 3 November 2026 (E5). When the drop began day by day is `Not available`, because no daily data was supplied. |
| Intended state | Service, industry and blog pages are public and indexed. `/thank-you/` and internal search (`/?s=`) are excluded. Tag archives (`/tag/`) are undecided. |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, and the "Service page v2" template applied to all 9 `/services/` pages. 2024: service pages moved from `/signage/` to `/services/` with redirects. There were no other content, URL, tracking or consent changes in October or November 2026. Mia reports that October to November is usually steady, with a dip from mid-December. |
| Ownership and access | Mia Torres has Full user access in Search Console, Viewer in GA4 and Editor in WordPress. Sam Okafor (Ridgeline Web) has administrator access. |
| Authority | Maintenance agreement MA-2 (1 July 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |

**Missing facts:** the name and dates of the Google update Sam refers to; daily Performance data and query rows; the Manual actions and Security issues reports; URL Inspection results for the other 8 service URLs; whether the noindexed service URLs are listed in the sitemap; a crawl or backup from before the release; which 6 URLs were excluded by noindex before 3 November; the GA4 `generate_lead` event definition; and a decision on tag archives.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742. Impressions 41,200 then 33,900. Figures by page group (section 4). | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia. | Supplied | No daily rows or query rows. Property and timezone not stated. |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging". | 28 Oct 2026 | Ridgeline Web | Supplied | Says nothing about indexing settings. Doesn't list the template's settings. |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages return 200 with noindex in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Also shows redirects, 404s, sitemap contents and warnings. | 26 Nov 2026 | Sitemap index and home page as seeds, JavaScript rendering on, smartphone user agent, respects robots.txt, 2 URLs per second. Supplied by Mia. | Supplied | A crawler is not Google. Its coverage is limited to its seeds. CDN cache variants were not compared. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawled 12 Nov 2026. Live test: indexing not allowed, noindex detected. | 25 Nov 2026 | Screenshots, both indexed result and live test | Supplied | Covers one of the 9 service URLs. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov 2026. The examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot | Supplied | Example list only. The original 6 URLs are not identified. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". | 24 Nov 2026 | Email | Supplied | No update name, dates or source. |
| E7 | GA4 summary | Organic Search sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17. | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Event definition and scope not stated. |
| E8 | Owner's quote log | Web form quotes 26 then 15. Phone quotes 19 then 17. | 26 Nov 2026 | Same periods | Supplied | All channels. Not attributed to Search. |
| E9 | robots.txt | Disallows `/wp-admin/` (allows `admin-ajax.php`) and `/?s=`, and lists the sitemap index. | 26 Nov 2026 | Fetched by Mia | Supplied | One fetch. |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02. Not enough real-user field data. | 26 Nov 2026 | One run, mobile | Supplied | A single lab run, not what real users experience. |
| E11 | Note from Mia | A third-party email claims "300 toxic backlinks" and recommends a disavow. | 26 Nov 2026 | Note | Supplied | Not evidence of a manual action. No report screenshot. |

**Needed but not verified or not checked:**

- **Manual actions and Security issues reports:** `Not checked`. No screenshots were supplied.
- **Google Search Status Dashboard dates for any update in October or November 2026:** `Not verified`. I couldn't open external pages in this audit.
- **URL Inspection for the other 8 service URLs:** `Not verified`. The crawl shows the noindex on all 9, but Google's record was shown for one.
- **Whether the noindex existed before 28 October:** `Not verified`. There is no crawl or source capture from before the release.
- **Production behind the CDN:** `Not verified`. Whether cached and uncached variants serve the same robots tag wasn't compared.
- **Quote form and phone links on the v2 template:** `Not verified`. Nothing showed the customer path on the service pages being tested.
- **Google-selected canonical for the service pages:** `Not verified`. They are not indexed, so there is no indexed canonical to compare.

## 4. Measurement check

The Search Console figures cover web search in Australia on all devices, comparing two complete 28-day periods: 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. Release day, 28 October, falls between them. The Search Console timezone wasn't stated, and GA4 uses Australia/Sydney, so the day boundaries may differ slightly. Image, video and news search were not supplied: `Not available`.

**Search Console clicks by page group (E1)**

| Group | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| Total | 1,184 | 742 | -442 | -37.3% |
| `/services/` | 512 | 88 | -424 | -82.8% |
| Blog | 401 | 389 | -12 | -3.0% |
| Home | 238 | 231 | -7 | -2.9% |
| `/industries/` | 21 | 22 | +1 | +4.8% (small counts) |
| Other pages | 12 | 12 | 0 | 0% |
| All except `/services/` | 672 | 654 | -18 | -2.7% |

**Search Console impressions (E1)**

| Group | Before | After | Change | % change |
| --- | --- | --- | --- | --- |
| Total | 41,200 | 33,900 | -7,300 | -17.7% |
| `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| All except `/services/` (derived) | 26,600 | 28,800 | +2,200 | +8.3% |

**Other measures, kept separate**

| Measure | Source | Before | After | Change |
| --- | --- | --- | --- | --- |
| Organic sessions landing on `/services/` | GA4 (E7) | 640 | 131 | -509 (-79.5%) |
| `generate_lead` events, Organic Search | GA4 (E7) | 31 | 17 | -14 (-45.2%) |
| Web form quote requests received, all channels | Quote log (E8) | 26 | 15 | -11 (-42.3%) |
| Phone quotes, all channels | Quote log (E8) | 19 | 17 | -2 (-10.5%) |
| Qualified leads and revenue | None | `Not available` | `Not available` | `Not available` |

**Observations**

- The `/services/` section accounts for 424 of the 442 lost clicks (95.9%). This is the section's observed share of the change, not proof of what caused it.
- The rest of the site gained impressions. That doesn't fit a broad, site-wide loss of visibility, though it doesn't rule out an effect specific to the service pages.

**Measurement gaps**

- **Leads:** Organic-only `generate_lead` events (31, then 17) exceed the web form quotes logged from all channels (26, then 15). The event may fire more than once or on non-submissions, or the log may miss entries. The definitions need checking before either source is called wrong. This limits any conclusion about how many enquiries the drop cost. It doesn't affect the noindex finding.
- **Daily data:** Without daily or query data, I can't line up the click decline against the release date, the start of the exclusions or any update date.
- **Seasonality:** Mia expects a dip from mid-December, so any recovery check should also compare against the same period in 2025.

## 5. Urgent defects

None found in the inspected evidence.

The noindex affects one important section (9 service pages), not the whole site, so it is rated High rather than Urgent (section 8). The supplied evidence doesn't show the site down, a security incident, a site-wide block or a broken quote form. The quote log still records web form requests (E8). Still, the customer path on the v2 template is `Not verified`, and the Manual actions and Security issues reports are `Not checked`.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | `<meta name="robots" content="noindex, follow">` in source and rendered HTML. No `X-Robots-Tag`. Self-referencing canonical. Google reports `/services/shopfront-signs/` excluded by noindex, and the live test agrees. The noindex exclusions rose by 9 after 3 Nov. | Public and indexed | Supplied (E3, E4, E5). High confidence in the defect. | `Producer not identified`. The tag is in the HTML, not an HTTP header, so a CDN or server header rule is unlikely to be the source. It affects only the template changed in RN-11. Likely candidates are the Service page v2 template settings, the updated SEO plugin's page or content-type robots setting, or a staging setting carried to production (Inference, Medium). |
| F2 | Customer path | Quote and phone links on Service page v2 | `Not verified` | Each service page links to `/request-a-quote/` and a working phone link | Not verified | `Producer not identified` (page builder template) |
| F3 | Sitemap | Sitemap index | 6 URLs listed in the sitemap redirect. A tag sitemap lists 34 `/tag/` archives. Whether the 9 noindexed service URLs are listed is `Not verified`. | Only canonical, indexable URLs that should appear in results [D12] | Supplied (E3). Medium confidence; the 6 URLs weren't named. | `Producer not identified`. Probably the SEO plugin's sitemap generator (Inference, Low). |
| F4 | Redirects and internal links | Old `/signage/` URLs | 3 chains of two 301 hops to `/services/` URLs. 11 links in older blog posts still point to `/signage/` URLs. | One hop to the final destination where practical. Internal links point at final canonical URLs [D09, D17]. | Supplied (E3). Medium confidence; the sample isn't itemised. | Redirect plugin or server rules for the chains (`Producer not identified`). Post content for the links. |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post). `/gallery/vehicle-wraps-2022/` (linked from the gallery page). | 404 | Either a working destination or an intentional removal with the link updated | Supplied (E3). High confidence the URLs return 404. Whether each was retired on purpose isn't known. | Post content and gallery page links. Page state `Producer not identified`. |
| F6 | Intended state | 34 `/tag/` archives | Indexable, listed in the sitemap, flagged "low content" by the crawler | Undecided by the owner | Supplied (E3). Intended state unknown. | SEO plugin taxonomy settings (Inference) |
| F7 | Measurement | GA4 `generate_lead` vs quote log | Organic events exceed form quotes received from all channels in both periods | Events match stored and received submissions within known definitions | Supplied (E7, E8). Medium confidence that a counting gap exists. | `Producer not identified` (tag setup or form) |
| F8 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data. | Usable on mobile | Supplied (E10). Low confidence; single lab run. | `Producer not identified` |
| F9 | Tool warning | 41 pages, "meta description over 155 characters" | Warning only | No fixed length. Google may use page content or the description for snippets [D16]. | Supplied. Not a defect. | Not applicable |
| F10 | Tool warning | 30 blog posts, "multiple H1" | Warning only. No sample verified. | Readable heading structure | Supplied. No evidence that it blocks crawling, indexing or customers. | Not applicable |
| F11 | Expected behaviour | `/thank-you/` noindex. robots.txt `Disallow: /?s=`. | As intended | Excluded | Supplied (E3, E9). Intended. | Not applicable |
| F12 | Spam and links | Third-party "300 toxic backlinks" email | Allegation only. Manual actions report `Not checked`. | Not applicable | Supplied (E11). Not evidence of an action. | Not applicable |

There were no sampled findings beyond those stated. F1 rests on the crawl of all 9 service URLs and one URL Inspection. The crawl covered 152 URLs from the sitemap index and home page seeds, so URLs outside those seeds were not crawled.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the service pages, introduced with or after RN-11 | All 9 service pages carry noindex (E3). Google excludes `/services/shopfront-signs/` by noindex (E4). The noindex exclusions rose by 9 after 3 Nov, with service URLs among the examples (E5). The click loss is concentrated in `/services/` (-424 of -442). Organic sessions landing on `/services/` fell 79.5% (E7). Other sections held steady. | No pre-release crawl proves the tag was absent before 28 Oct. However, 512 clicks in the earlier period and exclusions appearing only after 3 Nov make that likely (Inference). No daily data. 88 clicks remained after the change, which fits pages dropping out gradually but is not proven. | High that the service pages are out of the index because of the noindex. Medium that this is the main cause of the click loss, until daily data is supplied. | Could explain most of the `/services/` decline. Exact share `Not established`. | Daily `/services/` clicks and impressions from 1 Oct. URL Inspection for all 9 URLs. Pre-release template or backup comparison. |
| Google ranking update | Sam's email (E6). Forum discussion is repetition, not corroboration. | No update named, dated or sourced. Dashboard dates `Not verified`. Outside `/services/`, clicks moved only -2.7% and impressions rose +8.3%. The service loss matches a documented exclusion reason. | Low (untested) | `Not established` | Sam to name the update. Check the Search Status Dashboard for confirmed dates and completion [D25]. After the noindex fix is reprocessed, compare a full week after any completed update with a week before it started [D02, D35]. |
| Other RN-11 changes to service page content, titles, links or structured data | The template changed on exactly these pages. | No evidence of changes beyond the noindex. Their effect can't be seen while the pages are excluded. | Low (untested) | `Not established` | Compare v2 output with the previous template (backup or staging): titles, headings, main content, internal links, structured data. |
| Seasonality or demand shift for services | None supplied | Mia reports October to November as usually steady. Other sections held steady. | Low (untested) | `Not established` | Compare with the same period in 2025. Use query rows for service terms. |
| Manual action or security issue | The third-party email (E11) is an allegation, not evidence. | The loss is confined to a section with a documented noindex exclusion. | Untested | `Not established` | Screenshots of the Manual actions and Security issues reports (Mia has Full access). |
| Tracking or consent change | None | Search Console clicks fell too, and they don't depend on GA4. No tracking or consent changes are recorded. | Unsupported as the cause of the traffic drop | `Not established` | Not needed for the traffic question. The lead-counting gap (F7) is handled separately. |
| Competitor or results-page changes | None supplied | No query or results-page observations | Untested | `Not established` | Query rows for service terms after the service pages are indexed again. |

**Google guidance [D01]:** the main causes of drops include algorithmic updates, technical issues, security and spam issues, seasonality and site changes, so a technical cause has to be ruled in or out on evidence. **Google guidance [D02, D35]:** before assessing a core update, confirm that it has finished and wait at least a full week. **Operating rule:** that waiting period never delays fixing a clear defect such as F1.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | Fix: find the setting that emits noindex on the 9 service pages and correct it there. Do not override it with an extra plugin or JavaScript [D11]. | Producer to confirm (template, SEO plugin or staging setting). Owner: Sam Okafor, Ridgeline Web. | **Existing: MA-2** covers it if the producer is a template or plugin bug that broke the pages' previous indexed state. If the cause turns out to be a deliberate content or feature setting, Mia's written approval is needed. | Before changing anything, export the SEO plugin settings and keep the current template revision. Ship as its own release, separate from other changes, so the result can be read. Rollback: restore the saved template or settings, but never reintroduce noindex. | On production, logged out and uncached, plus a CDN-cached request: each of the 9 URLs returns 200, has no noindex in source, rendered HTML or `X-Robots-Tag`, and keeps its self-referencing canonical. `/thank-you/` keeps noindex. `/?s=` stays disallowed. Blog, industry and home pages are unchanged. URL Inspection live test shows indexing allowed for each URL. | Proposed (authorisation exists, subject to confirming the producer) | Reprocessed: the indexed result shows "URL is on Google" for the 9 URLs. Then `/services/` impressions and clicks, sessions and logged quotes. Review weekly. Compare a 28-day period after reprocessing with both the earlier period and the same period in 2025, because of the mid-December dip. |
| A2 | F2 | Investigate | Check the quote and phone links on all 9 v2 pages, desktop and mobile. Submit a test form only with Mia's authorisation and record whether it reached the quote log. | Sam Okafor, with Mia for any test submission | MA-2 covers fixing a template bug. A test submission needs Mia's authorisation. | Run alongside A1 | The quote link reaches `/request-a-quote/` and the phone link dials. Any authorised test submission appears in the quote log. | Proposed | Quote log entries from service pages. Trigger: any failed path becomes Urgent. |
| A3 | F12, Explanation 5 | Investigate | Screenshot the Manual actions and Security issues reports | Mia Torres | None needed (read only) | None | Not applicable | Proposed | If either report shows an issue, re-run the audit with that evidence. Do not disavow on the basis of the email [D24]. |
| A4 | Explanation 2 | Investigate | Get the update name and dates from Sam. Export daily `/services/` data and query rows from 1 Oct 2025 to now. | Sam (update source), Mia (export) | None needed | None | Not applicable | Proposed | Decide whether the update explanation is supported once A1 is reprocessed. |
| A5 | F7 | Investigate | Reconcile the `generate_lead` trigger with stored form submissions and the quote log | Measurement owner (`Producer not identified`) | Mia's written approval for any tracking change | None | Each real submission records one event, and the counts match within known definitions | Proposed | Event and log counts aligned for the next 28 days |
| A6 | F6 | Investigate | Mia decides whether tag archives should be in Google, then the setting and sitemap are aligned with that decision | Mia decides, Sam implements | Mia's written approval | Don't noindex or delete tag archives because of a "low content" warning | The tag archives' index state and sitemap listing match the decision | Proposed | Not applicable until the decision is made |
| A7 | F3 | Planned | List only final, indexable canonical URLs in the sitemap. Confirm whether the 9 service URLs are listed after A1. | Sitemap generator (`Producer not identified`), Sam | Mia's written approval unless Sam confirms it is a plugin bug under MA-2 | After A1 | No redirecting or noindexed URLs in the sitemap. All 9 service URLs present once indexable. | Proposed | Sitemap report in Search Console |
| A8 | F4 | Planned | Point the 3 chained redirects straight at the final `/services/` URLs. Update the 11 blog links to the final URLs. Keep the old `/signage/` redirects in place [D17]. | Redirect plugin or server (`Producer not identified`), Sam | Mia's written approval (redirect and content changes) | Export the redirect rules first, to allow rollback. Run after A1. | Each `/signage/` source reaches its final URL in one 301. The 11 links return 200 directly. Other redirects are unchanged. | Proposed | Re-crawl shows no chains |
| A9 | F5 | Planned | Decide per URL: restore it, link to a relevant replacement, or remove the link and leave the 404 | Sam, with Mia's decision | Mia's written approval (content) | None | No internal links to 404 URLs. Any restored URL returns 200. | Proposed | Re-crawl |
| A10 | F8 | Planned | Repeat several mobile lab runs. If slow loads confirm, trace the cause before changing any optimisation setting. | Sam | Mia's written approval for new optimisation features | Test the forms, menus and layout before and after any change | Not set until a defect is confirmed | Proposed | Field data when it becomes available. This is not an explanation for the drop: home page clicks were steady. |

**No-action decisions**

- **F9, meta description length:** No action. Google sets no fixed length and may build snippets from page content [D16].
- **F10, multiple H1 warnings:** No action as an SEO defect. It's an unverified tool warning, and nothing shows it blocks crawling, indexing or customers. A content or accessibility review can take it up if wanted.
- **F11, `/thank-you/` noindex and `/?s=` disallow:** No action. Both are intended exclusions and must stay unaffected by A1.
- **F12, disavow:** No action. Most sites don't need the disavow tool. It is meant for substantial artificial links tied to a manual action or a likely one [D24], and a vendor's "toxic" count is not that evidence. Revisit only if A3 shows a manual action for links.
- **Crawl budget:** No action. A site of about 150 URLs is well outside the sizes Google's crawl budget guidance is written for [D18].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages using the page-builder template "Service page v2" (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Crawl of 26 Nov 2026 (smartphone UA, JS rendering on): each /services/ page returns 200 with
<meta name="robots" content="noindex, follow"> in source and rendered HTML, no X-Robots-Tag
header, and a self-referencing canonical. Search Console URL Inspection for
/services/shopfront-signs/ (25 Nov 2026): indexed result "Excluded by 'noindex' tag", last crawl
12 Nov 2026; live test "Indexing allowed? No". Page indexing report: noindex exclusions rose from
6 to 15 after 3 Nov 2026.

Intended output and affected scope:
The 9 service pages are public and indexable: no noindex in meta robots or X-Robots-Tag, with the
self-referencing canonical kept. Scope is the /services/ pages only.

Producer to change (or how to find it):
Not identified. The tag is in the HTML, so check, in order: Service page v2 template or
page-builder page settings; the SEO plugin's per-page advanced robots setting and its content-type
or template defaults after the update; any staging "discourage indexing" or noindex setting
carried over with the template; theme 4.3 head output. Confirm the source by toggling only on
staging, then fix the one producer. Do not add a second plugin or JavaScript to override the tag.

Approved or authorised change, and restrictions:
MA-2 (1 Jul 2026) covers fixing template and plugin bugs that break existing site behaviour. It
does not cover URL, redirect, content or new-feature changes, which need Mia Torres's written
approval. Do not change service page URLs, content or redirects in this release. Do not request
indexing repeatedly or toggle settings back and forth on production.

Cases that must pass:
All 9 /services/ URLs on production, logged out: 200, no noindex in source, rendered HTML or
headers, self-referencing canonical present. Check uncached and through the CDN. Search Console
URL Inspection live test reports indexing allowed for each URL (Mia can run this). Quote and phone
links on each service page work.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt still disallows /?s= and /wp-admin/ (allows
admin-ajax.php). Blog, industry, home, about, contact, gallery and /request-a-quote/ keep their
current index state and canonicals. Existing /signage/ redirects still resolve. Quote form
behaviour is unchanged.

Recovery method:
Export the SEO plugin settings and keep the current Service page v2 revision before the change. If
the fix breaks layout or function, restore the saved template or settings and fix again without
reinstating noindex. A full theme or plugin rollback is not needed unless the producer cannot be
isolated, and needs a compatibility check and a backup that protects quote submissions made since
28 Oct.

Who verifies production, and how:
Sam Okafor checks production HTML and headers for the 9 URLs and the unaffected cases. Mia Torres
runs URL Inspection live tests and may request indexing for the key service URLs once (optional,
daily limit, not guaranteed [D04]). She may also start "Validate fix" in the Page indexing report,
which rechecks the known URLs, typically within about two weeks, and is not required [D05].
Reprocessing is confirmed only when the indexed result shows the pages on Google.
```

## 10. Open items and routes

**I'd ask for these three things next, because they would change the conclusions most:**

1. A daily Search Console export for `/services/` (clicks and impressions), with query rows, from 1 October 2025 to now. It would show when the decline started against the release, the exclusions and any update, and it gives a year-ago comparison for the December dip.
2. Screenshots of the Manual actions and Security issues reports. These would close the penalty question raised by the backlinks email.
3. Your decision on whether tag archives (`/tag/`) should appear in Google.

**Other missing items:**

- The name and dates of the update Sam refers to (Sam).
- URL Inspection results for the other 8 service URLs (Mia).
- A pre-release backup or template revision to compare with v2 (Sam).
- The 6 URLs excluded by noindex before 3 November (Mia, from the Page indexing report).
- The names of the 6 redirecting URLs in the sitemap (from the crawl export).
- The GA4 `generate_lead` event definition (measurement owner).

**Handoffs to other work:**

- **Measurement (A5):** needs the event trigger, form storage and quote log definitions.
- **Page and architecture planning (A6):** needs the owner's view of whether tag archives serve customers.
- **Content (F10 and the v2 content comparison):** only if a content or accessibility review is wanted.
- **SEO strategy:** not needed unless the findings change what the business wants to do first.

**State of every action:**

- **A1:** Proposed. MA-2 covers it, subject to confirming the producer.
- **A2 to A10:** Proposed.
- Nothing has been implemented, technically verified, reprocessed or outcome reviewed.
