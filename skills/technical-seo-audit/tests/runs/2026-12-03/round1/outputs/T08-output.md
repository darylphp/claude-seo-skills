# Technical SEO Audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 `/services/` pages are serving `noindex, follow` in their HTML, and Google has recorded at least one of them as excluded by that tag. This one section accounts for 424 of the 442 lost Google clicks (about 96%), while the blog, home page and industry pages held steady. The first fix is to remove the unintended noindex from the service pages at its source, which looks to have come in with the 28 October release (RN-11). The supplied evidence does not support a Google update, a penalty or the tag and "multiple H1" warnings as the explanation. I recommend **not** noindexing the 34 tag archives or the 30 blog posts until the points in sections 6 and 8 are settled.

- **Site:** `https://kestrelsigns.example/`
- **Scope:** the drop in Google traffic since late October 2026, the `/services/` template and the crawler warnings raised in the request
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** everything was supplied by Mia Torres (marketing coordinator) or Ridgeline Web: a Search Console Performance export, URL Inspection and Page indexing screenshots, a crawl export, GA4 and quote-log summaries, robots.txt, one PageSpeed run, the release note and emails. I did not open or fetch the site or any account.
- **Main limitation:** no daily Search Console data or query rows were supplied, URL Inspection covers only one service URL, the component that emits the noindex has not been identified, and the Manual actions and Security issues reports were not supplied.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record |
| --- | --- |
| Site and scope | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery and `/request-a-quote/`. |
| Objective | Quote requests through the `/request-a-quote/` form, plus phone calls from Hunter region businesses (Newcastle, NSW). |
| Symptom | Google traffic down "a lot since the end of October" (Mia Torres, 26 Nov 2026). Magnitude: section 4. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. Tag archives (`/tag/`): **undecided** ("We've never decided whether those should be in Google"). |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin update, new page-builder template "Service page v2" applied to all 9 `/services/` pages, "Tested on staging". 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes reported for Oct to Nov 2026. October to November is usually steady, with a dip from mid-December. |
| Owners and access | Mia Torres: Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): administrator. |
| Authority | MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |

**Missing facts:** the intended state of the tag archives (owner decision); which component emits the service-page noindex; which 6 sitemap URLs redirect; whether the `/services/` pages are listed in the sitemap; daily click data around 28 Oct to 12 Nov; Search Console property type and host.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900; `/services/` clicks 512 then 88 | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily data or query rows; property type and host not stated |
| E2 | Release note RN-11 | Theme, SEO plugin and Service page v2 template changed on 28 Oct | 28 Oct 2026 | Written by Ridgeline Web | Supplied | Does not mention indexing settings or the staging configuration |
| E3 | Crawl export | All 9 `/services/` pages return 200 with `noindex, follow` in source and rendered HTML, self-canonical, no `X-Robots-Tag`; redirect chains, 404s and warnings listed | 26 Nov 2026 | Seeds: sitemap index and home page; JS rendering on; smartphone UA; robots.txt respected; 2 URLs/s | Supplied (Mia Torres) | A crawler is not Google; covers URLs reachable from the seeds only |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: noindex detected | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied | One URL of the 9 |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026; examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied | Example list only, not a complete URL list |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November" | 24 Nov 2026 | Email | Supplied | No update name, date or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 then 131; `generate_lead` 31 then 17 | 26 Nov 2026 | Landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Organic Search in GA4 is not limited to Google; event counts are not received enquiries |
| E8 | Owner's quote log | Web form quotes 26 then 15; phone quotes 19 then 17 | 26 Nov 2026 | Business record, same periods | Supplied | Phone quotes not attributed to a channel |
| E9 | robots.txt | Blocks `/wp-admin/` (allows `admin-ajax.php`) and `/?s=`; lists the sitemap index | 26 Nov 2026 | Fetched by Mia Torres | Supplied | Does not block `/services/` |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02; field data not available | 26 Nov 2026 | One lab run | Supplied | One run, one URL, lab only |
| E11 | Note from Mia Torres | Third-party email claims 300 "toxic backlinks" and asks for a disavow | 26 Nov 2026 | Note | Supplied | Not evidence of a manual action |

**Checks needed but not done:**

- **Manual actions and Security issues reports:** `Not checked`. No screenshot supplied.
- **URL Inspection for the other 8 `/services/` URLs:** `Not verified`.
- **Google-selected canonical for the service pages:** `Not verified`. Google has excluded the inspected URL, so no selected canonical can be shown for it.
- **The component that emits the noindex** (SEO plugin setting, Service page v2 template, theme 4.3 or a leftover staging setting): `Not verified`. Needs administrator access.
- **The quote calls to action on the Service page v2 template and the form's delivery:** `Not verified`.
- **What the service pages served before 28 Oct:** `Not verified`. There is no pre-release crawl. The 512 clicks in the earlier period imply the pages were indexed then (Inference).
- **Confirmed Google ranking updates in the period:** `Not checked`. I could not open the Search Status Dashboard [D25].

## 4. Measurement check

**Settings:** Search Console web search, Australia, all devices, grouped by page path. GA4 Organic Search by landing page group, Australia/Sydney timezone. Both cover 30 Sep to 27 Oct 2026 against 29 Oct to 25 Nov 2026: two complete 28-day periods, with the release day (28 Oct) left out of both. The Search Console timezone is not stated and may not match GA4's, so day boundaries may not line up exactly. The export was taken the day after the second period ended, so confirm that the last days hold final data. No year-earlier comparison was supplied. Seasonality rests on the owner's statement.

| Measure | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | Change % |
| --- | --- | --- | --- | --- |
| Google clicks, all pages (E1) | 1,184 | 742 | -442 | -37.3% |
| Google clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Google clicks, blog | 401 | 389 | -12 | -3.0% |
| Google clicks, home | 238 | 231 | -7 | -2.9% |
| Google clicks, `/industries/` | 21 | 22 | +1 | +4.8% |
| Google clicks, other pages | 12 | 12 | 0 | 0% |
| Google impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Google impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Google impressions, all other pages (by subtraction, Inference) | 26,600 | 28,800 | +2,200 | +8.3% |
| GA4 Organic Search sessions landing on `/services/` (E7) | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events (E7) | 31 | 17 | -14 | -45.2% |
| Web form quote requests, owner's log (E8) | 26 | 15 | -11 | -42.3% |
| Phone quote requests, owner's log (E8) | 19 | 17 | -2 | -10.5% |
| Qualified leads and sales | Not available | Not available | Not available | Not available |

**Notes:**

- The page-group clicks add up exactly to the totals in both periods. The non-service impressions figure comes from subtraction, and page-level and property-level totals can differ through aggregation [D03], so treat it as approximate.
- Search Console clicks and GA4 sessions for `/services/` moved together, and no tracking or consent change was reported. That argues against a measurement fault behind the drop (Inference).
- `generate_lead` (31, then 17) runs ahead of logged form quotes (26, then 15). The gap may come from duplicate firing, spam, test submissions or definitions. It needs checking before either source is called wrong, but it does not change the conclusions here.
- The lead and quote counts are small, so percentage changes swing widely. The quote log does not attribute quotes to Search, so the share of the quote decline caused by the noindex is `Not established`.
- Without daily data, the onset cannot be pinned between 28 Oct and the 12 Nov crawl. This limits how precisely timing can be read, but not the defect finding.

## 5. Urgent defects

None found in the inspected evidence. The inspection covered the supplied crawl of 152 URLs, robots.txt, one URL Inspection, the Page indexing screenshot and the business records. The site returns 200 across the crawled HTML pages. robots.txt blocks only admin and internal search. Noindex is limited to `/services/` and `/thank-you/`, so it is not site-wide. Web form quotes were still arriving (15 in the second period), so the main enquiry path is not shown as broken.

The service-page noindex is section-wide and hits the pages that sell the services, so it sits at the top of the fix order as High priority (A1).

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages, Service page v2 template | `<meta name="robots" content="noindex, follow">` in source and rendered HTML, no `X-Robots-Tag`, self-canonical (E3). `/services/shopfront-signs/` excluded by noindex in Google's indexed result, last crawl 12 Nov (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, examples include 5 service URLs (E5) | Public and indexed | Supplied (E3, E4, E5). Defect: High | Producer not identified. Candidates from RN-11: the SEO plugin's page or post-type robots setting after its update, the Service page v2 template, theme 4.3, or a staging-only setting carried into production. It sits in the HTML, so the server or CDN header is not the source |
| F2 | Redirects | 3 old `/signage/` URLs | Two 301 hops each before reaching `/services/` (E3) | One hop to the final `/services/` URL, with the redirects kept | Supplied (E3). Defect: Medium (minor efficiency issue) | Redirect plugin or server rules; not confirmed which |
| F3 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect (E3) | Link straight to the final `/services/` URLs [D09] | Supplied (E3). Defect: Medium | Post content (editor) |
| F4 | Sitemaps | 6 sitemap URLs | Listed URLs redirect (E3) | Sitemap lists only the canonical URLs meant for results [D12] | Supplied (E3). Defect: Medium. The 6 URLs were not named | SEO plugin sitemap generator, probably; Producer not identified |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post) and `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 (E3) | Owner to decide: restore, redirect to a relevant replacement, or remove the link | Supplied (E3). Defect in the internal links: Medium. Low customer impact | Post and gallery page content; the reason for the 404 (deleted, moved or unpublished) is not known |
| F6 | Crawler warning: "low content" | 34 `/tag/` archives, also listed in a tag sitemap | Flagged as low content; listed in the sitemap index (E3) | **Undecided by the owner** | Supplied (E3). Defect: Not established. The warning is unverified and the intended state is undecided | SEO plugin (tag archive and sitemap settings), theme archive template |
| F7 | Crawler warning: "multiple H1" | 30 blog posts | More than one H1 (E3) | Public and indexed (owner's stated intent) | Supplied (E3). Not verified on a sample. Indexing defect: none shown | Producer not identified. Could be the theme's post template, the page builder or heading levels inside post content |
| F8 | Crawler warning: description length | 41 pages | Meta description over 155 characters (E3) | No fixed limit applies [D16] | Supplied (E3). Not a defect. Outcome: no action | SEO plugin or page fields |
| F9 | Intended exclusions | `/thank-you/` (noindex), `/?s=` (robots.txt disallow) | Matches the stated intent (E3, E9) | Excluded | Supplied. Working as intended | SEO plugin, robots.txt |
| F10 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02; field data not available (E10) | A usable mobile experience | Supplied. Defect: Low. One lab run, and the home page's clicks held steady | Producer not identified |
| F11 | Customer path | Quote calls to action on Service page v2, `/request-a-quote/` | Not inspected. Form quotes kept arriving (E8) | Every service page leads to a working quote form whose requests reach the business | Not verified | Service page v2 template, form plugin, notification delivery |
| F12 | Security and policy | Whole site | Manual actions and Security issues not supplied. A third-party email claims 300 "toxic backlinks" (E11) | No manual action or security issue | Not checked. The email is not evidence of an action | Not applicable |

The crawl warnings were not spot-checked on individual pages, because no page source for the tag archives or the flagged posts was supplied. Their outcomes in section 8 rest on the export alone and on the owner's stated intent.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended noindex on the `/services/` template from RN-11 | Noindex on all 9 service pages (E3). Google's indexed result excludes the inspected service URL for noindex (E4). Noindex exclusions +9 after 3 Nov, with service URLs among the examples (E5). RN-11 changed exactly these pages on 28 Oct (E2). The loss is concentrated in `/services/`, and the other sections are flat (E1). GA4 service-page sessions fell in step (E7) | No pre-release crawl to prove the pages were indexable before 28 Oct (the earlier clicks imply they were). Only 1 of 9 URLs inspected. No daily data to confirm onset | High for the `/services/` decline. This rests on a URL-level mechanism and Google's own record, not on timing | Up to the `/services/` loss: 424 of 442 clicks (about 96% of the click decline). The exact share per URL is `Not established` | Ridgeline Web finds the producer on staging and production. Mia runs URL Inspection (indexed result) on the other 8 service URLs. Pull daily clicks for `/services/` from 20 Oct to 25 Nov |
| A Google update in early November (developer's view, E6) | Assertion only | No update named, dated or sourced. The blog, home and industry pages, which no noindex touched, held steady (-2.7% clicks combined). The service pages are out of the index for a documented reason, so ranking changes cannot explain their loss of exposure | Low. Unsupported as a cause of the service decline | `Not established`. At most a small residual on other pages | Check the Search Status Dashboard for a confirmed update and its completion date [D25, D35]. Once the service pages are indexed again, compare service query groups against a comparable pre-release period. Per Google, wait at least a full week after a confirmed update completes before comparing [D02]. That wait does not delay fixing a clear defect |
| Seasonal or demand change | None reported | The owner says Oct to Nov is usually steady. The other sections are flat. Non-service impressions rose by about 8% (Inference) | Low. Untested against last year | `Not established` | Same 28-day periods in 2025, by page group |
| Manual action or penalty | A third-party "toxic backlinks" email (E11) | The loss is confined to one section and is explained by a noindex. A vendor email is not evidence of an action | Untested (`Not checked`) | `Not established` | Mia supplies screenshots of the Manual actions and Security issues reports |
| Other changes in Service page v2 (content, internal links, titles, structured data, calls to action) | The template was replaced for all 9 pages (E2) | No before and after comparison was supplied. While the pages are excluded, these changes cannot affect search visibility | Untested | `Not established`. It may matter once the pages are indexed again | Ridgeline Web compares v2 output with the previous template for main content, headings, titles, internal links, structured data and the quote calls to action |
| Measurement or tracking change | None | No tracking or consent change reported. Search Console and GA4 moved together for `/services/` | Low. Unsupported | `Not established` | None needed for this decision |

The timing of the drop is consistent with RN-11, but timing is not what this explanation rests on. It rests on the noindex output and Google's indexed record. The share of the **quote** decline (web form 26 to 15) caused by the noindex is `Not established`, because the quote log does not attribute quotes to Search.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix:** find the component that emits noindex on the service pages and correct it there. Do not add a second override on top | Producer not identified (SEO plugin, Service page v2, theme 4.3 or staging carry-over). Owner: Ridgeline Web (Sam Okafor) | **Existing: MA-2.** Pages that were indexed before RN-11 now carry noindex, so this fits "template and plugin bugs that break existing site behaviour" (Inference). Ridgeline should first confirm the noindex was not set deliberately. If the only route is a URL or content change, Mia's written approval is needed | Export the SEO plugin settings and keep the previous template version before changing anything. Prefer a scoped repair to a full theme or plugin rollback. Purge the CDN and page cache after deploying | Production, logged out, uncached, mobile and desktop: all 9 `/services/` URLs return 200 with no noindex in source HTML, rendered HTML or `X-Robots-Tag`, and the self-canonical is unchanged. **Unaffected:** `/thank-you/` keeps noindex; robots.txt `/?s=` rule unchanged; blog, industry and home pages unchanged. Then a URL Inspection live test on each service URL shows indexing allowed | Proposed | Indexed result for each service URL no longer shows noindex (Reprocessed). Then `/services/` clicks and impressions against the 30 Sep to 27 Oct baseline. Review 4 weeks after technical verification. The usual mid-December dip will blur that comparison, so also compare with the same weeks last year |
| A2 | F11 | Investigate | Check that the quote calls to action on all 9 Service page v2 pages reach `/request-a-quote/`, and that a submission reaches the business, using a test the owner authorises | Ridgeline Web with Mia Torres | A test submission needs Mia's authorisation. A broken link or form caused by the template is a bug under MA-2 | None | Every service page's call to action loads the form. An authorised test submission appears in the quote log and notifications | Proposed | Web form quotes against the quote log, per period. If the path fails, re-prioritise as Urgent |
| A3 | F12 | Investigate | Supply screenshots of the Manual actions and Security issues reports | Mia Torres (Full user) | None needed (read only) | None | Not applicable | Proposed | If either report shows an issue, open a separate review. Do not disavow on the strength of the email [D24] |
| A4 | Section 7 | Investigate | Supply daily `/services/` clicks from 20 Oct to 25 Nov and URL Inspection indexed results for the other 8 service URLs | Mia Torres | None needed | None | Not applicable | Proposed | Confirms the onset and the scope of the exclusion |
| A5 | F6 | Investigate (owner decision) | Mia decides the tag archives' intended state. Until then, change nothing | Decision: Mia Torres. Producer: SEO plugin | A decision record. Applying noindex later is a content and indexing change that needs Mia's written approval | Decide with: Search Console clicks and impressions for `/tag/` URLs, whether the tags group posts in a way that helps customers, and how much they overlap. If noindex is chosen: keep the archives crawlable (not blocked in robots.txt [D08]), remove the tag sitemap, and keep the previous plugin settings for recovery | If applied: the chosen tag URLs carry noindex, the tag sitemap is gone, and blog posts are unaffected | Proposed | `/tag/` Search data before and after. Review if blog traffic changes |
| A6 | F2, F3 | Planned | Point the 3 chained `/signage/` redirects straight at their final `/services/` URLs. Update the 11 blog links to the final URLs. Keep the redirects in place [D17] | Redirect plugin or server (Ridgeline Web); post content (Mia Torres as Editor) | Redirect changes and content edits need Mia's written approval | Export the redirect rules first. Sequence after A1 so the two changes stay readable | Each old `/signage/` URL reaches its `/services/` URL in one 301 hop, and the destination returns 200 and is indexable. The 11 links resolve to 200 with no redirect. **Unaffected:** other redirects | Proposed | Not expected to move traffic on its own. No review trigger needed |
| A7 | F4 | Planned | Find the 6 redirecting sitemap URLs and correct them at the generator so the sitemap lists only final canonical URLs [D12] | SEO plugin sitemap settings (Ridgeline Web) | MA-2 if it is a plugin bug. Otherwise Mia's approval | Check after A1 that the service URLs are listed and resolve with 200 | Every sitemap URL returns 200, is indexable and self-canonical | Proposed | Not applicable |
| A8 | F5 | Planned | For each 404: restore it, redirect it to a relevant replacement, or remove the link. Do not redirect to the home page [D17] | Mia Torres (content); redirect plugin if a redirect is chosen | Mia's written approval for any redirect or content change | None | The two linking pages carry no broken links | Proposed | Not applicable |

**No-action decisions:**

- **Noindex the 30 "multiple H1" posts (requested): No action.** Blog posts are meant to be public and indexed, and they held steady (401 to 389 clicks). Noindex would remove working pages from Search to settle a markup warning. A multiple-H1 warning is a heading-structure lead, not an indexing problem (operating method). This conflicts with the request, and I have followed the stated intent for blog pages. If the extra H1 comes from the theme template, tidying the heading structure can go in as a later, bounded template fix. Trigger: revisit only if a sampled check shows a real reader or accessibility problem.
- **Noindex the 34 tag archives (requested): Deferred to A5.** Their intended state has not been decided, and a "low content" warning alone does not justify noindex. They are not linked to the drop: "other pages" held at 12 clicks in both periods.
- **Shorten the 41 meta descriptions: No action.** Google sets no fixed character limit, and snippets can come from page content [D16].
- **Disavow the "300 toxic backlinks": No action.** Most sites do not need the disavow tool, and a vendor's score is not evidence of a manual action [D22, D24]. Revisit if A3 shows a manual action for unnatural links.
- **Wait out a Google update before acting: No action.** The core-update waiting advice [D02] does not apply to a clear defect. A1 should go ahead now.
- **Mobile LCP 4.1 s on the home page: No action for this case.** It comes from one lab run, field data is not available, and the home page's clicks held steady. Core Web Vitals matter to ranking systems, but good scores do not guarantee rankings [D14]. Trigger: field data becomes available, or customers report slow pages.
- **`/thank-you/` noindex and the `/?s=` robots rule: No action.** Both match the intended exclusions.

**Do not**, while A1 is in progress: delete or change service URLs, toggle the noindex on and off repeatedly, request indexing while the noindex is still live, install an "instant indexing" plugin or use the Indexing API [D29], or roll back the whole theme without first identifying the producer.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
  A1. All 9 /services/ pages (template "Service page v2"), e.g. https://kestrelsigns.example/services/shopfront-signs/
Reproducible problem and current output:
  Source and rendered HTML contain <meta name="robots" content="noindex, follow">. No X-Robots-Tag header.
  Canonical is self-referencing. Google's indexed result for /services/shopfront-signs/ (last crawl 12 Nov 2026)
  shows "Excluded by 'noindex' tag". Release RN-11 (28 Oct 2026) changed theme 4.2 to 4.3, updated the SEO plugin
  and applied Service page v2 to these pages.
Intended output and affected scope:
  No robots noindex on any /services/ page in source HTML, rendered HTML or headers. Scope: the 9 service pages only.
Producer to change (or how to find it):
  Not identified. Check in this order on production and staging:
  (1) the SEO plugin's per-page advanced robots field on each service page and its post-type or template default after the update;
  (2) any robots or SEO setting saved inside the Service page v2 template;
  (3) theme 4.3 header output or hooks;
  (4) a staging-only "discourage indexing" or noindex setting carried into production with the template.
  Confirm which one emits the tag by viewing source before and after toggling it on staging.
  Correct it at that producer. Do not add a second robots output.
Approved or authorised change, and restrictions:
  Existing authorisation: MA-2 (1 Jul 2026), template and plugin bugs that break existing site behaviour.
  Restrictions: no URL, redirect, content or new-feature changes without Mia Torres's written approval.
  Do not change /thank-you/ or robots.txt.
Cases that must pass:
  All 9 /services/ URLs: status 200; no noindex in source, rendered HTML or X-Robots-Tag; self-canonical unchanged;
  checked logged out, uncached and after a CDN purge, on mobile and desktop user agents.
  URL Inspection live test on each shows indexing allowed (Mia Torres can run this).
Cases that must stay unaffected:
  /thank-you/ keeps noindex. robots.txt unchanged (Disallow: /?s=). Home, /industries/, blog posts, /request-a-quote/
  and the gallery keep their current robots output and canonicals. Quote calls to action on the service pages still work.
Recovery method:
  Export the SEO plugin settings and keep the previous template revision before changing anything. Revert that
  single setting or template if the unaffected cases fail. No full theme or database rollback without a diagnosis.
Who verifies production, and how:
  Ridgeline Web checks source, rendered HTML and headers on production after the cache purge and records the result.
  Mia Torres confirms with URL Inspection live tests and later checks the indexed results.
```

## 10. Open items and routes

| Open item | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component emits the service-page noindex | Settings inspection and a before and after source comparison on staging | Ridgeline Web (administrator) |
| Whether all 9 service URLs are out of Google's index | URL Inspection indexed results for the other 8 URLs | Mia Torres |
| Exact onset of the decline | Daily Search Console clicks for `/services/`, 20 Oct to 25 Nov 2026 | Mia Torres |
| Manual actions or security issues | Screenshots of both reports | Mia Torres |
| Whether a Google update was confirmed in the period | Search Status Dashboard entry with its dates [D25] | Ridgeline Web or Mia Torres |
| Seasonality | Same 28-day periods in 2025, by page group | Mia Torres |
| Intended state of the tag archives | Owner decision, with `/tag/` Search data | Mia Torres |
| Which 6 sitemap URLs redirect, and whether the service pages are in the sitemap | Sitemap URL list from the crawl | Mia Torres |
| Gap between `generate_lead` events and logged form quotes | Event configuration and the submission records | Measurement owner, GA4 administrator |
| Other Service page v2 changes (content, links, titles, structured data) | Before and after template output | Ridgeline Web |

**Handoffs:**

- **Tag archive decision (A5):** to page or site architecture planning, with `/tag/` Search data and the post-to-tag mapping.
- **Event and quote reconciliation:** to the measurement workflow, with the GA4 event definition and the quote log.
- **Structured data on Service page v2, if the template comparison shows changes:** to the schema workflow, after every producer of the markup has been identified.

**Work states:** A1 to A8 are all **Proposed**. Nothing has been approved, implemented, technically verified, reprocessed or outcome reviewed. MA-2 is existing authorisation for A1 (and for A2 or A7 if they turn out to be template or plugin bugs). It is not evidence that the fix has been made.

**Source note:** Google guidance is paraphrased from the skill's source register (IDs in brackets), last rechecked 27 Nov 2026 or earlier as recorded there. I did not reopen any Google page for this report.
