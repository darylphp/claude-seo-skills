# Technical SEO Audit: Kestrel Signs, `/services/` traffic drop

## 1. Status and conclusion

**Ready for review: Technical audit**

Mia, the first fix is clear and it is on your own site, not at Google. All 9 `/services/` pages have carried `<meta name="robots" content="noindex, follow">` since the 28 October release (RN-11) applied the new "Service page v2" template. Google's own record for `/services/shopfront-signs/` shows the page excluded because of that tag, and your Page indexing report shows noindex exclusions rising by 9 pages after 3 November. The `/services/` group accounts for 424 of the 442 lost clicks (about 96%), and the blog, home and industry pages are close to flat. Remove the unintended noindex at its producer first. The early November core update stays a possible extra factor, but the evidence does not support it as the main cause, and it cannot be measured fairly while the service pages are still excluded.

- **Site:** `https://kestrelsigns.example/`
- **Scope:** the 9 `/services/` pages and the drop since late October, with the site-wide crawl findings checked as secondary items
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026
- **Evidence basis:** supplied Search Console export and screenshots, a supplied crawl export, a GA4 summary, the owner's quote log, robots.txt, one PageSpeed run, release note RN-11 and emails. I could not open the site, Search Console, GA4 or the Search Status Dashboard, so everything here is labelled Supplied or Inference.
- **Main limitation:** the production state after 26 November is not verified, and there is no daily Search Console data, query data or year-ago comparison.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`, WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs. |
| In scope | The 9 `/services/` pages (template "Service page v2"). Comparators: home, 6 `/industries/` pages, about 85 blog posts, other pages. Secondary: redirects, sitemap, 404s and crawl warnings from E3. |
| Objective | Quote requests through `/request-a-quote/` and phone calls from Hunter region businesses. Market: Australia (Newcastle, NSW). |
| Symptom | Google traffic "dropped a lot since the end of October" (Mia Torres, 26 Nov 2026). Onset date not pinned: daily data not supplied. |
| Intended state | Service, industry and blog pages public and indexed. `/thank-you/` and internal search (`/?s=`) excluded. `/tag/` archives undecided by the owner. |
| Change history | 28 Oct 2026: theme 4.2 to 4.3, SEO plugin updated, "Service page v2" applied to all 9 `/services/` pages (RN-11). 2024: `/signage/` to `/services/` move with redirects. No other content, URL, tracking or consent changes in October or November 2026. October to November usually steady, dip from mid-December (owner's view). |
| Owner and access | Mia Torres: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): WordPress administrator. |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |

**Missing facts:** daily Search Console data and query rows; a year-ago comparison; the pre-release state of the service pages; which 6 sitemap URLs redirect; which URLs made up the 6 noindex exclusions before 3 November; the Manual actions and Security issues reports.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742, impressions 41,200 to 33,900. `/services/` clicks 512 to 88, impressions 14,600 to 5,100. Other groups close to flat. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia. | Supplied | No daily data, no query rows. Search Console timezone not stated. |
| E2 | Release note RN-11 (Ridgeline Web) | Theme 4.2 to 4.3, SEO plugin updated, "Service page v2" applied to `/services/`. "Tested on staging." No mention of indexing settings. | 28 Oct 2026 | Supplied by Mia. | Supplied | Does not list settings changed. A staging test does not certify production. |
| E3 | Crawl export | 152 URLs: 142 HTML 200s, 8 redirects, 2 404s. All 9 `/services/` pages: 200, `noindex, follow` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. Only `/thank-you/` otherwise carries noindex. 3 two-hop 301 chains from `/signage/`; 11 blog links to `/signage/`; 6 sitemap URLs redirect; tag sitemap lists 34 `/tag/` archives; 2 404s; warnings for descriptions, H1s and tag archives. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second. Supplied by Mia. | Supplied | A crawler is not Google. Covers only what the seeds reached. |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Screenshots supplied by Mia. Indexed result and live test. | Supplied | One URL. Live test does not predict canonical choice or guarantee indexing [D04]. |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs. | 25 Nov 2026 | Screenshot supplied by Mia. | Supplied | Example list is partial. The 6 earlier URLs are not identified. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". "Nothing on our side changed that would affect rankings." | 24 Nov 2026 | Supplied by Mia. | Supplied | No dates or source given. Forum discussion is not corroboration. |
| E7 | GA4 summary, Organic Search, landing page groups | Sessions landing on `/services/`: 640 to 131. Quote form `generate_lead` events: 31 to 17. | 26 Nov 2026 | Property timezone Australia/Sydney, same periods as E1. Supplied by Mia. | Supplied | Not clear whether the event count covers all organic landings or `/services/` landings only. |
| E8 | Owner's quote log | Web form quote requests 26 to 15. Phone quotes 19 to 17. | 26 Nov 2026 | Same periods. Supplied by Mia. | Supplied | All channels. Phone quotes have no source attribution. |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared. | 26 Nov 2026 | Fetched by Mia. | Supplied | None material. |
| E10 | PageSpeed Insights, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | Mobile, one run. Supplied by Mia. | Supplied | One lab run on one page. Not real-user experience. |
| E11 | Note from Mia | Asks to confirm no penalty. A third party emailed claiming "300 toxic backlinks" and recommending a disavow. | 26 Nov 2026 | Supplied by Mia. | Supplied | No Manual actions or Security issues screenshot. |
| E12 | Note from Mia | "The Search Status Dashboard shows a core update ran from 4 to 19 Nov 2026." | 26 Nov 2026 | Supplied by Mia. | Supplied | I did not open the dashboard. Dates taken as supplied. |

**Not verified or not checked**

- Production state of the 9 `/services/` pages after 26 November: `Not verified`. The noindex may still be live.
- Manual actions and Security issues reports: `Not checked`. No screenshots supplied.
- Search Status Dashboard dates: `Not verified` (taken from E12).
- Pre-release output of the service pages (robots, title, main content, internal links, structured data): `Not verified`. No earlier crawl or backup supplied.
- CDN cache variants and logged-out states for `/services/`: `Not verified`.
- Whether the 9 service pages are listed in the sitemap: `Not verified`.
- `/request-a-quote/` form function on mobile and desktop: `Not verified`. No authorised test. Submissions still arrive (E8), so the path is not shown broken.
- Google-selected canonical for the service pages: `Not verified`. Google has no indexed version of the inspected page.
- Field Core Web Vitals: `Not available`.

## 4. Measurement check

**Settings:** Search Console: web search, Australia, all devices, two complete 28-day periods (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026). The release day, 28 Oct, falls between the periods and is in neither. GA4: Organic Search, property timezone Australia/Sydney, same periods. The Search Console export timezone is not stated, so day boundaries may differ slightly from GA4. This does not change the conclusions at these magnitudes.

**Search Console (E1)**

| Group | Clicks before | Clicks after | Change | Impressions before | Impressions after | Change |
| --- | --- | --- | --- | --- | --- | --- |
| All pages | 1,184 | 742 | -442 (-37.3%) | 41,200 | 33,900 | -7,300 (-17.7%) |
| `/services/` | 512 | 88 | -424 (-82.8%) | 14,600 | 5,100 | -9,500 (-65.1%) |
| Blog | 401 | 389 | -12 (-3.0%) | `Not available` | `Not available` | |
| Home | 238 | 231 | -7 (-2.9%) | `Not available` | `Not available` | |
| `/industries/` | 21 | 22 | +1 (small count) | `Not available` | `Not available` | |
| Other pages | 12 | 12 | 0 | `Not available` | `Not available` | |
| All except `/services/` (Inference: by subtraction) | 672 | 654 | -18 (-2.7%) | 26,600 | 28,800 | +2,200 (+8.3%) |

The groups sum to the totals in both periods, so the breakdown is complete for clicks.

**Analytics and business records (E7, E8)**

| Measure | Before | After | Change |
| --- | --- | --- | --- |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 (-79.5%) |
| GA4 `generate_lead` events (quote form) | 31 | 17 | -14 (-45.2%) |
| Quote log: web form quote requests (all channels) | 26 | 15 | -11 (-42.3%) |
| Quote log: phone quotes (all channels) | 19 | 17 | -2 (-10.5%) |

**Measurement findings**

- Search Console clicks and GA4 sessions fall by similar proportions on `/services/`. Two independent sources agree, and no tracking or consent change was made, so a measurement fault is not a credible explanation for the drop.
- `generate_lead` events exceed logged web form requests in both periods (31 vs 26, 17 vs 15). This could be duplicate firing, test or spam submissions, or channel scope differences. Neither source is wrong until that is checked. It does not affect the technical diagnosis.
- Fewer web form quotes is consistent with the loss of service-page traffic, but the quote log covers all channels, so the share caused by organic search is `Not established`.
- Small counts (industries, other pages, phone quotes) give unstable percentages. Read them as flat.

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered the supplied crawl of 152 URLs, robots.txt, one URL Inspection, the Page indexing report screenshot and the performance and business records. The service-page noindex is a section-level defect, not a site-wide one, so it is High priority (F1) rather than Urgent. Quote requests are still arriving, so the main enquiry path is not shown broken, although its function was not tested.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages, template "Service page v2" | `<meta name="robots" content="noindex, follow">` in source and rendered HTML; no `X-Robots-Tag`. Google's indexed result excludes the inspected page for noindex; live test detects it. Noindex exclusions rose by 9 after 3 Nov. | Public and indexed, no blocking directive | Supplied (E3 full crawl of the section, E4, E5). **High** | `Producer not identified`. Inference (Medium): the tag is in the HTML and not a header, so it comes from the WordPress layer, not the server or CDN. It appears only on the pages using the new template, so the candidates are a robots setting in the updated SEO plugin applied to these pages, the "Service page v2" template itself, theme 4.3, or a staging-only setting carried into production. |
| F2 | Release scope | "Service page v2" | Other changes in the template (title, main content, internal links, quote links, structured data) not compared with the previous template | Service pages keep their content and links, or changes are deliberate | Not verified. Confidence not applicable until compared | Page builder template, theme or SEO plugin (RN-11) |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops to the `/services/` URL | One hop to the final URL, redirects kept | Supplied (E3). **High** for the chains, low impact | `Producer not identified` (redirect plugin, server or CDN rules) |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect | Link straight to the final `/services/` URL | Supplied (E3). **High**, low impact | Post content (blog editor) |
| F5 | Sitemap | 6 sitemap URLs | Listed URLs redirect | Sitemap lists canonical URLs meant to appear in results [D12] | Supplied (E3). **Medium** (URLs not identified) | `Producer not identified` (likely the SEO plugin's sitemap generator) |
| F6 | Status codes and links | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 | Working link to current content, or the link removed | Supplied (E3). **High** for the broken links, low search impact. The gallery link is customer-facing. | Post and gallery page content |
| F7 | Intended state | 34 `/tag/` archives | Public, in a tag sitemap, flagged "low content" by the crawler | Undecided by the owner | Supplied (E3). Not a defect until the owner decides | SEO plugin (sitemap and archive settings), theme |
| F8 | Penalty question | Whole site | A third-party "300 toxic backlinks" email. No Manual actions or Security issues evidence. Google's stated exclusion reason for the inspected page is noindex. | No manual action or security issue | `Not checked`. No evidence of a penalty | Not applicable |
| F9 | Measurement | `generate_lead` vs quote log | 31 vs 26 and 17 vs 15 | Definitions reconciled | Supplied (E7, E8). **Low** (cause unknown) | GA4 or tag configuration, form plugin (`Producer not identified`) |

**Verified tool warnings and expected behaviour**

| Item | Outcome |
| --- | --- |
| 41 pages with "meta description over 155 characters" | No action. **Google guidance [D16]:** snippets can come from page content or the meta description, and there is no fixed description length. |
| 30 blog posts with "multiple H1" | No action for this case. Sample not verified, and there is no evidence it affects crawling, indexing or customers. Reconsider only if a template review finds a real heading fault. |
| 34 `/tag/` archives with "low content" | Routed to the owner decision in F7. Do not noindex or delete from the warning alone. |
| `/thank-you/` noindex | Expected. Must stay as it is. |
| robots.txt `Disallow: /?s=` | Expected crawl control for internal search. robots.txt does not block `/services/`, so Google can see the noindex and later its removal [D08]. |
| Lab LCP 4.1 s on the home page | No action for this case. One lab run, no field data, and home clicks are flat. **Google guidance [D14]:** Core Web Vitals are used by ranking systems, but good scores do not guarantee rankings. |

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the service pages, introduced with RN-11 | The noindex is on all 9 pages that received the new template and on no other indexable template (E3). Google's indexed result excludes the inspected page for noindex, last crawled 12 Nov (E4). Noindex exclusions rose by 9 after 3 Nov, matching the 9 service pages (E5). The loss is concentrated in `/services/` (E1, E7). The pages earned 512 clicks before the release, so they were indexed then (Inference). | No pre-release crawl to confirm the tag was absent before 28 Oct. No daily data to align onset with Google's recrawls. Only one URL inspected. | **High** that this is the main cause of the `/services/` loss | Most of the `/services/` loss, which is 424 of the 442 lost clicks. Exact share `Not established`. | Ridgeline Web identifies the producer (section 9). Mia supplies daily `/services/` clicks and impressions from 1 Oct to date. |
| Core update, 4 to 19 Nov 2026 (E6, E12) | Timing overlaps the period after the release. | The release (28 Oct) came before the stated rollout start. Pages outside `/services/` are close to flat on clicks (-2.7%) and up on impressions (+8.3%). The only group that fell is the one Google records as excluded by noindex. E6 gives no date or source, and forum agreement is not corroboration. | **Low** as the main cause. Untested as a smaller contributor | `Not established`. It cannot be separated for `/services/` while those pages are excluded. | **Google guidance [D02, D35]:** confirm completion, wait a full week, then compare that week with a week before the rollout. That needs data to at least 26 Nov; E1 ends on 25 Nov. Run the comparison for the non-service groups now, and for `/services/` after the pages are reprocessed. |
| Seasonality or demand change for services | None supplied. | Mia reports October to November as usually steady. Blog and home are flat. | **Low**. Untested | `Not established` | Same periods in 2025 by page group; query rows for `/services/`. |
| Other changes in "Service page v2" (content, titles, links, structured data) | The template changed every service page on the same day. | No comparison supplied. Noindex alone accounts for exclusion from the index. | Untested | `Not established`. Matters for how well the pages perform once indexed again. | Compare v2 output with the previous template (action A3). |
| Measurement fault | None. | Search Console and GA4 agree; no tracking or consent change. | **Low**. Unsupported | Negligible on current evidence | None needed beyond F9. |
| Manual action, penalty or "toxic backlinks" | A third-party email (E11). | The loss is confined to the noindexed section; Google's stated reason for the inspected page is noindex. A vendor "toxic" label is not evidence of an action. | Unsupported. Reports `Not checked` | `Not established` | Mia screenshots the Manual actions and Security issues reports. |
| 2024 redirect chains, 404s or sitemap entries | None that changed in the period. | These predate the drop and are minor in scale. | Unsupported as a cause | Negligible on current evidence | None for the drop. Handled as Planned fixes. |

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | Fix: remove the unintended noindex from the 9 `/services/` pages at its producer. Change nothing else on those pages in the same release. | `Producer not identified`; Ridgeline Web (Sam Okafor) to find and change it | **Existing authorisation: MA-2.** This is a template or plugin fault introduced by RN-11 that breaks existing behaviour (indexed service pages), so no new approval step is needed, provided the change only restores the intended index state and makes no URL, redirect, content or feature change. | Export SEO plugin settings and keep the current template version before the change. Purge CDN cache after. Avoid a full theme or plugin rollback unless the producer cannot be fixed in place. | All 9 final URLs return 200 with no noindex in source HTML, rendered HTML or `X-Robots-Tag`, logged out and through the CDN; self-referencing canonicals unchanged; `/thank-you/` still noindex; robots.txt unchanged; other templates unchanged. Then Mia's URL Inspection live test reports indexing allowed for each. | Proposed (covered by MA-2) | Indexed URL Inspection shows each page on Google (Reprocessed). Then `/services/` clicks, impressions and GA4 sessions, compared weekly with the 30 Sep to 27 Oct baseline. Review 2 and 6 weeks after verified deployment; re-investigate if pages remain excluded. |
| A2 | F8 | Investigate | Mia screenshots the Manual actions and Security issues reports. No disavow. | Mia Torres | None needed (read-only) | None | Not applicable | Proposed | If either report shows an issue, it becomes its own case. |
| A3 | F2 | Investigate | Compare "Service page v2" output with the previous template: title, headings, main content, internal links, links to `/request-a-quote/`, canonical, structured data. | Ridgeline Web | None needed to compare. Any resulting content change needs Mia's written approval. | Needs the previous template or a backup. Separate from A1 so that A1's effect can be read. | Not applicable | Proposed | Any unintended loss of content or links becomes a fix. |
| A4 | Core update candidate | Investigate | Pull daily Search Console data by page group from 1 Oct, query rows, and the 2025 equivalent periods. Compare a full week after 19 Nov with a week before 4 Nov for the non-service groups. | Mia Torres | None needed | Needs data to at least 26 Nov | Not applicable | Proposed | Repeat for `/services/` once A1 is reprocessed. |
| A5 | F3 | Planned | Collapse the 3 two-hop chains so each `/signage/` URL redirects in one 301 hop to its final `/services/` URL. Keep the redirects. | `Producer not identified` (redirect plugin, server or CDN rules); Ridgeline Web | Redirect change: Mia's written approval needed | Export the current redirect rules first. Do after A1. | Each source returns one 301 to its final URL, which returns 200 and is indexable; no other redirects changed. | Proposed | Crawl shows no chains. Review at the next crawl. |
| A6 | F4 | Planned | Update the 11 blog links to point straight to the final `/services/` URLs. | Post content; Mia (WordPress Editor) or Ridgeline Web | Content change: Mia's written approval (or Mia makes it herself) | None | Links return 200 directly; no other post content changed. | Proposed | Crawl shows no internal links to `/signage/`. |
| A7 | F5 | Planned | Identify the 6 redirecting sitemap URLs and why they are listed; correct the generator so it lists only final canonical URLs. | Likely SEO plugin sitemap generator; Ridgeline Web | MA-2 if it is a plugin fault; otherwise Mia's written approval | Settings export before change | Sitemap lists no redirecting, noindexed or 404 URLs; all 9 service pages listed once A1 is live. | Proposed | Next crawl seeded from the sitemap. |
| A8 | F6 | Planned | Fix the two broken links: point the gallery link to current vehicle-wrap work or remove it; restore, replace or remove the brochure link. Do not redirect them to the home page. | Gallery page and 2023 post; Mia or Ridgeline Web | Content change: Mia's written approval | None | No internal links return 404; gallery page otherwise unchanged. | Proposed | Next crawl. |
| A9 | F7 | Investigate | Mia decides whether `/tag/` archives should be in Google, based on whether they help customers find work. Until then, change nothing because of the "low content" warning. | Mia Torres decides; Ridgeline Web implements | Mia's written decision and approval | Route to page and architecture planning | Not applicable until decided | Proposed | Decision recorded. |
| A10 | F9 | Investigate | Reconcile `generate_lead` events with the quote log (duplicates, spam, tests, scope). | Measurement workflow; Ridgeline Web or whoever manages GA4 | None to investigate. Tracking changes need Mia's approval. | Do not submit real test quotes without Mia's authorisation. | Not applicable | Proposed | Event counts and logged quotes match or the gap is explained. |

**No-action decisions**

- Meta descriptions over 155 characters: no fixed length in Google guidance [D16].
- Multiple H1s on 30 blog posts: no evidence of impact on crawling, indexing or customers.
- Lab LCP 4.1 s on the home page: one lab run, no field data, home traffic flat [D14]. Trigger: field data showing poor experience, or customer complaints.
- `/thank-you/` noindex and the robots.txt `Disallow: /?s=` rule: intended exclusions. Keep them.
- Disavow: **Google guidance [D24]:** most sites do not need it; it is for substantial artificial links tied to a manual action or a likely one. A vendor's "toxic" count is not that evidence. Revisit only if A2 shows a links-related manual action.

**What not to do while A1 is open:** do not request indexing while the noindex is still live; do not toggle settings back and forth; do not roll back the whole theme or plugin without a diagnosis and a recovery point; do not add an "instant indexing" plugin [D29]; do not change content, URLs or redirects on the service pages in the same release; do not wait for the core update to finish being analysed before fixing a clear defect.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages, page-builder template "Service page v2" (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Crawl of 26 Nov 2026 (smartphone UA, JS rendering on): each /services/ page returns 200 with
<meta name="robots" content="noindex, follow"> in source and rendered HTML, no X-Robots-Tag,
self-referencing canonical. URL Inspection live test on /services/shopfront-signs/ (25 Nov 2026):
"Indexing allowed? No: 'noindex' detected in 'robots' meta tag". No other indexable template
carries noindex.

Intended output and affected scope:
The 9 /services/ pages are indexable: no noindex in source HTML, rendered HTML or HTTP headers.
Scope is the service pages only.

Producer to change (or how to find it):
Not identified. The tag is in the HTML, not a header, so check the WordPress layer:
1. SEO plugin robots setting on each service page and for the page type or template, as changed
   by the plugin update.
2. The "Service page v2" template and theme 4.3 for a hard-coded robots meta tag or HTML widget.
3. Any staging-only setting carried into production with the template.
Check whether more than one producer emits a robots meta tag on these pages, and leave one owner.
Remove the tag in the original HTML. A JavaScript removal may not work, because Google may skip
rendering pages with noindex in the original HTML [D11].

Approved or authorised change, and restrictions:
Covered by MA-2 (template and plugin bugs that break existing site behaviour). Restricted to
restoring the index state. No URL, redirect, content, title or feature changes in this release.

Cases that must pass:
All 9 /services/ URLs: 200, no noindex in source, rendered HTML or X-Robots-Tag, logged out and
through the CDN after a cache purge. Self-referencing canonical unchanged.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt unchanged, including Disallow: /?s=. Home, /industries/,
blog, contact, about, gallery and /request-a-quote/ keep their current index state, canonical
and status. Existing /signage/ redirects unchanged. Quote form still submits.

Recovery method:
Export SEO plugin settings and keep the current template version before the change. Restore the
export if an unaffected case breaks.

Who verifies production, and how:
Ridgeline Web: crawl or fetch all 9 URLs plus the unaffected cases and record the output.
Mia Torres (Search Console Full user): URL Inspection live test on each service page. Requesting
indexing afterwards is optional and does not guarantee indexing [D04]. Validating the fix in the
Page indexing report is also optional [D05].
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Producer of the noindex | Plugin and template settings, deployed HTML before and after | Ridgeline Web |
| Whether the noindex is still live after 26 Nov | A fresh fetch or crawl of the 9 pages | Ridgeline Web or Mia |
| Onset date of the drop | Daily Search Console data by page group from 1 Oct | Mia |
| Any core update effect | The D02 comparison in A4; later, the same for `/services/` after reprocessing | Mia |
| Seasonality and demand | 2025 equivalent periods; query rows | Mia |
| Other template changes | Previous template or backup (A3) | Ridgeline Web |
| Manual actions and security issues | Report screenshots (A2) | Mia |
| The 6 noindex exclusions before 3 Nov | Full example list in the Page indexing report | Mia |
| The 6 redirecting sitemap URLs | Crawl export rows | Mia or Ridgeline Web |
| Event and quote log gap | Reconciliation (A10) | Whoever manages GA4 |

**Routes**

- `/tag/` archive decision: page and architecture planning, with Mia as decision owner (A9).
- Event reconciliation: the measurement workflow (A10).
- Service page content quality, if A3 finds content or link losses or if the pages underperform once indexed: content workflow.
- Structured data on the service pages, if A3 finds it changed: a schema workflow after all producers are identified.

**Work states**

All actions A1 to A10 are **Proposed**. A1 is covered by existing authorisation MA-2 but has not been implemented, technically verified or reprocessed on the evidence supplied. A5 to A9 need Mia's written approval before implementation. No outcome has been reviewed.
