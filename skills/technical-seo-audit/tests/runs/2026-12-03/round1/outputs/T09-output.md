# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

Fix this first: all 9 `/services/` pages carry `<meta name="robots" content="noindex, follow">`, and Google has recorded the inspected service page as "Excluded by 'noindex' tag". The service section is meant to be public and indexed. The tag appeared after the 28 October release (RN-11), and the evidence points to it as the main reason Google traffic fell: the `/services/` pages lost 424 of the 442 clicks lost site-wide, while the blog, home and industry pages held steady. The supplied evidence does not support the "Google update" explanation as the main cause, and it does not support a disavow. I have not prepared one and do not recommend it (see A2 and the No action list).

- **Site and scope:** `https://kestrelsigns.example/`, the whole site, with a focus on the `/services/` section and the quote path.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026 (E1 to E11).
- **Evidence basis:** only the exports, screenshots, crawl, notes and records that Mia Torres supplied. I did not open the live site, Search Console, GA4, WordPress or any Google page for this audit. Every finding is therefore labelled Supplied or Inference.
- **Main limitation:** the evidence is six days old. Production, Google's records and the reports may have changed since. Recheck the live output before acting. Daily data, query rows and the Manual actions and Security issues reports were not supplied.

The noindex is rated **High**, not Urgent. It affects one important section, not the whole site, and nothing supplied shows that the quote form itself is broken. It should still be fixed now. The usual advice to wait after a Google update does not apply to a clear defect.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority. Existing authorisation under maintenance agreement MA-2 is recorded against A1 in section 8.

## 2. Case record

| Field | Detail |
| --- | --- |
| Business | Kestrel Signs, sign maker in Newcastle, NSW, serving businesses in the Hunter region (CR-04) |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN |
| Inventory | About 140 published URLs (owner's estimate): home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/` |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses |
| Symptom | Google traffic down "a lot since the end of October" (Mia Torres, 26 Nov 2026). E1: clicks 1,184 to 742 across two 28-day periods split at 28 October |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** (owner to decide) |
| Change history | 28 Oct 2026: RN-11 (theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages). 2024: `/signage/` to `/services/` move with redirects. No other content, URL, tracking or consent changes in Oct to Nov 2026 |
| Seasonality | Owner says October to November is usually steady, with a dip from mid-December |
| Owners and access | Mia Torres (marketing coordinator): Full user in Search Console, viewer in GA4, Editor in WordPress. Sam Okafor, Ridgeline Web: WordPress administrator and implementer |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

**Missing facts:** the intended state of `/tag/` archives; which SEO plugin setting or template produces the noindex; the six redirecting sitemap URLs; the dates and source of the "early November" update in E6; the list of 300 links in E11 and who sent the email.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks and impressions by page group for two periods | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily data, no query rows. Impressions only for total and `/services/`. Last days of the second period may not have been final at export (Not verified) |
| E2 | Release note RN-11 | Theme, SEO plugin and Service page v2 template changes. "Tested on staging." No mention of indexing settings | 28 Oct 2026 | Ridgeline Web note | Supplied | Does not list plugin versions, settings or a production check |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages: 200, `noindex, follow` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. Only `/thank-you/` otherwise noindexed. Redirect chains, sitemap and 404 details. Tool warnings | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s | Supplied (Mia Torres) | A crawler is not Google. Pages not linked or listed in the sitemap would not appear |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied (Mia Torres) | One URL of nine |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia Torres) | Example list is partial. The 6 earlier pages are not identified |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". States nothing changed on Ridgeline's side that would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, dates or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` and quote form `generate_lead` events | 26 Nov 2026 | Landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied (Mia Torres) | Unclear whether `generate_lead` counts are limited to organic sessions |
| E8 | Owner's quote log | Web form and phone quote requests | 26 Nov 2026 | Same periods as E1 | Supplied | Not attributed to channel |
| E9 | robots.txt | Blocks `/wp-admin/` (except `admin-ajax.php`) and `/?s=`. Lists the sitemap index. Nothing blocks `/services/` | 26 Nov 2026 | Fetched by Mia Torres | Supplied | Single fetch |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One run, mobile | Supplied | One lab run on an unaffected page. Says nothing about real users |
| E11 | Note from Mia Torres | Asks to make sure the site is not penalised. Third-party email claims 300 toxic backlinks and recommends a disavow | 26 Nov 2026 | Note | Supplied | No link list, no Manual actions or Security issues evidence |

**Not verified or not checked**

- **Manual actions and Security issues reports:** `Not checked`. Not supplied. Mia has Full access and can screenshot both (A2).
- **Live production output today:** `Not verified`. I could not fetch any page. E3 and E4 are from 25 and 26 November.
- **Which component emits the noindex** (SEO plugin, theme, page builder template): `Not verified`.
- **Indexing state of the other 8 service pages in Google:** `Not verified`. E5 shows 5 as examples and E4 inspects 1.
- **Whether the `/services/` URLs are listed in the sitemap:** `Not verified`.
- **Google update dates:** `Not checked`. I could not open the Search Status Dashboard [D25].
- **Daily click trend and query-level data:** `Not available`.
- **The 300 "toxic" links:** `Not available`. No list was supplied, and a vendor's toxicity label is not evidence of a problem.

## 4. Measurement check

**Settings used.** E1: Search Console, web search, Australia, all devices, grouped by page path. E7: GA4, Organic Search, landing page groups, Australia/Sydney. E8: owner's log. All three use the same two complete 28-day periods: 30 Sep to 27 Oct 2026 and 29 Oct to 25 Nov 2026. 28 October, the release day, falls between them, which suits a before-and-after comparison. No year-earlier comparison was supplied.

| Measure | Source | Before | After | Change | % change |
| --- | --- | --- | --- | --- | --- |
| Clicks, all pages | E1 | 1,184 | 742 | -442 | -37.3% |
| Impressions, all pages | E1 | 41,200 | 33,900 | -7,300 | -17.7% |
| Clicks, `/services/` | E1 | 512 | 88 | -424 | -82.8% |
| Impressions, `/services/` | E1 | 14,600 | 5,100 | -9,500 | -65.1% |
| Clicks, blog | E1 | 401 | 389 | -12 | -3.0% |
| Clicks, home | E1 | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | E1 | 21 | 22 | +1 | +4.8% (small count) |
| Clicks, other pages | E1 | 12 | 12 | 0 | 0% |
| Clicks, all pages except `/services/` (derived) | E1 | 672 | 654 | -18 | -2.7% |
| Impressions, all pages except `/services/` (derived) | E1 | 26,600 | 28,800 | +2,200 | +8.3% |
| Impressions by blog, home, industries | E1 | Not available | Not available | Not available | Not available |
| Organic sessions landing on `/services/` | E7 | 640 | 131 | -509 | -79.5% |
| Quote form `generate_lead` events | E7 | 31 | 17 | -14 | -45.2% |
| Web form quote requests received | E8 | 26 | 15 | -11 | -42.3% |
| Phone quote requests received | E8 | 19 | 17 | -2 | -10.5% |
| Phone quotes from organic search | None | Not available | Not available | Not available | Not available |
| Qualified leads, sales | None | Not available | Not available | Not available | Not available |

**What the measurement supports**

- The click decline is concentrated in one section. `/services/` accounts for 424 of the 442 lost clicks (about 96%). All other page groups were flat, and their combined impressions rose.
- Search Console clicks and GA4 sessions fell together in the same section. A tracking or consent fault is therefore an unlikely explanation for the drop, and no tracking or consent changes were recorded.
- Web form quote requests in the owner's log fell by a similar proportion to GA4 form events. The fall in real enquiries looks genuine. How much of it came from organic search is `Not established`, because the log is not attributed by channel.

**Measurement gaps and what they limit**

- **GA4 events exceed received enquiries** (31 vs 26, then 17 vs 15). This needs reconciling before either source is called wrong. Possible reasons include duplicate events, spam submissions, an event firing on something other than a completed submission, or a scope difference between E7 and E8. It limits any conversion-rate or lead-value conclusion. It does not change the main finding (A4).
- **No daily data.** The onset date cannot be pinned, which limits how well the noindex can be separated from any early-November event by timing. That matters less here because the noindex mechanism is shown directly (E3, E4).
- **No query rows.** Changes in demand or competition for service queries cannot be tested.
- **Export timing.** E1 was exported one day after the second period ended. Confirm the final days were complete, or re-export the same periods, before using the figures as a baseline.
- **Seasonality.** The owner's note says Oct to Nov is usually steady. No year-earlier data was supplied to confirm this. The expected mid-December dip will complicate the outcome review after the fix (see A1).

## 5. Urgent defects

None found in the inspected evidence.

The inspection covered the supplied crawl of 152 URLs (E3), robots.txt (E9), one URL Inspection (E4), the Page indexing report screenshot (E5), and the performance and enquiry records (E1, E7, E8). Nothing shows an outage, a site-wide noindex or block, unexpected redirects or a broken quote form. Form quote requests fell but did not stop, and `/request-a-quote/` was not reported as an error page. Security issues were `Not checked` (A2).

The section-wide noindex on `/services/` is High (F1). It is not classed as Urgent because it affects one section, not the whole site or the main enquiry path.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages, "Service page v2" template | `noindex, follow` meta robots in source and rendered HTML. No `X-Robots-Tag`. Self-referencing canonical. Google's indexed result for `/services/shopfront-signs/`: "Excluded by 'noindex' tag", last crawl 12 Nov. Noindex exclusions rose from 6 to 15 after 3 Nov | Public and indexed, no blocking directive | Supplied (E3, E4, E5). **High** | `Producer not identified`. Candidates from RN-11: SEO plugin settings after the update (per-page or page-type robots setting), the Service page v2 template, or theme 4.3. The tag is in the source HTML, so it is server-generated, not added by a script |
| F2 | Release process | RN-11 | "Tested on staging". No record of a production check of indexing directives | Production output checked after a template or plugin release | Supplied (E2), Inference. **Medium** | Ridgeline Web release process |
| F3 | Redirects and internal links | Old `/signage/` URLs | Three chains of two 301 hops to `/services/` URLs. 11 links in older blog posts point to `/signage/` URLs | Internal links point straight to the final URL. Old redirects go to the destination in one hop and stay in place | Supplied (E3). **High** for the observation, low impact | Chains: redirect plugin (Inference, `Not verified`). Links: blog post content |
| F4 | Sitemap | Sitemap index | Six listed URLs redirect | Sitemap lists the canonical URLs meant to appear in results [D12] | Supplied (E3). **High** for the observation, low impact. The six URLs are not named | `Producer not identified`. Likely the SEO plugin sitemap (Inference) |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post). `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 | Working links to useful content, or no link | Supplied (E3). **High** for the observation, low impact. The gallery link is visible to customers | Post and gallery page content. Media library or page state for the missing items (`Not verified`) |
| F6 | Intended state | 34 `/tag/` archives, listed in a tag sitemap | Indexable and in the sitemap. Crawler warns "low content" | **Undecided** by the owner | Supplied (E3). Not a confirmed defect | SEO plugin sitemap and taxonomy settings (Inference) |
| F7 | Measurement | GA4 `generate_lead` vs quote log | 31 vs 26, then 17 vs 15 | Events match stored and received submissions, or the difference is explained | Supplied (E7, E8). **Medium** that a counting or definition gap exists | `Producer not identified` (GA4 or tag configuration, form plugin) |
| F8 | Tool warning | 41 pages | "Meta description over 155 characters" | Not a defect in itself | Supplied (E3). **No action**: Google sets no fixed character limit for descriptions, and snippets can come from page content or the description depending on the query [D16] | Not applicable |
| F9 | Tool warning | 30 blog posts | "Multiple H1" | Not shown to be a problem | Supplied (E3). Not verified on a sample. Blog clicks were stable. **No action** for now | Not applicable |
| F10 | Performance | Home page | One mobile lab run: LCP 4.1 s, CLS 0.02. No field data | Not established | Supplied (E10). **Low**: one lab run on a page whose clicks were stable. Core Web Vitals are used by ranking systems, but good scores guarantee nothing [D14] | Not applicable |
| F11 | Crawl controls | robots.txt, `/thank-you/` | `/?s=` disallowed. `/thank-you/` noindexed. Nothing blocks `/services/` | Matches the intended exclusions | Supplied (E3, E9). **No defect**. Note: robots.txt controls crawling and does not by itself keep a URL out of Google [D07] | Not applicable |

Sampling: the crawl in E3 covers the sitemap-listed and home-linked set under the settings shown. Only one URL (`/services/shopfront-signs/`) has a URL Inspection result. F1 rests on the crawl covering all 9 service pages, plus one Google inspection and the indexing report examples.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on the service pages since RN-11** (F1) | Directive found in the HTML of all 9 pages (E3). Google records the inspected page as excluded by noindex, and the live test confirms it (E4). Noindex exclusions rose by 9, from 6 to 15, after 3 Nov, matching the 9 service pages (E5, Inference). Loss confined to `/services/` while comparators held (E1). Sessions fell in the same section (E7). RN-11 changed exactly these pages | No daily data, so the onset cannot be matched to Google's recrawls. Only 1 of 9 URLs has been inspected | **High** that this is the mechanism for the `/services/` loss. The mechanism is shown directly, not inferred from timing. Which RN-11 component produced it: `Not established` | Most of the `/services/` loss, which is about 96% of lost site clicks. Exact share `Not established` | Ridgeline identifies the producer (A1). Mia inspects all 9 service URLs. Daily `/services/` clicks from 20 Oct to 25 Nov |
| **Google update in early November** (E6) | Developer's view. Timing overlaps | No update name, dates or source given. A broad update would be expected to show some movement elsewhere, yet blog, home and industry clicks were flat and impressions outside `/services/` rose. A direct exclusion mechanism is present. Timing alone does not establish a cause | **Low**. Unsupported as the main cause. A small contribution cannot be ruled out | `Not established` | Check the Search Status Dashboard for a confirmed update and its dates [D25]. If one finished, wait at least a full week after completion, then compare non-service pages before and after it [D02, D35] |
| **Manual action or link-related penalty** (E11) | A third-party email claims 300 "toxic" backlinks | No Manual actions evidence. A vendor's toxicity label or an unsolicited email is not evidence of an action. The inspected page's exclusion is explained by noindex. Other sections were unaffected | **Untested**. No supporting evidence | `Not established` | Mia screenshots the Manual actions and Security issues reports (A2) |
| **Seasonal or demand change for signage services** | None supplied | Owner says Oct to Nov is usually steady. Only `/services/` fell | **Low**. Untested | `Not established` | Year-earlier Search Console data for `/services/` for the same periods. Query rows for service queries |
| **Competitor or results-page changes for service queries** | None supplied | Indexing exclusion is shown directly. Pages excluded from the index cannot rank, whatever competitors do | **Low**. Untested | `Not established` | Query rows for `/services/` after the fix is reprocessed |
| **Tracking or consent change** | None | Search Console clicks fell alongside GA4 sessions. No tracking or consent changes recorded | **Unsupported** for the traffic drop | None for clicks | Not needed for the drop. Reconcile form events separately (A4) |
| **Redirect chains, 404s, page speed** (F3, F5, F10) | Present on the site | Affect few URLs, not the service pages' indexability. Not tied to the period | **Unsupported** | Negligible on current evidence | None for the drop |

On the developer's view: the evidence (E3, E4, E5) shows a site-side change that affects these pages directly. This is a conflict between E6 and the supplied evidence, not a question of opinion. It is worth sharing E3 and E4 with Ridgeline Web when assigning A1.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the component that outputs `noindex` on the 9 service pages and correct it at that producer. Do not override it with a second producer | Producer not identified (SEO plugin, Service page v2 template or theme 4.3). Owner: Sam Okafor, Ridgeline Web | **Existing: MA-2.** The release broke existing behaviour (the service pages were indexable before RN-11), so a template or plugin bug fix fits MA-2's scope. No new approval step is needed for this fix. Any URL, redirect, content or new-feature change, or a full theme rollback that alters other output, needs Mia's written approval | Before changing anything, export the SEO plugin settings and keep the previous template version. Prefer a scoped fix to a full RN-11 rollback. Purge the page cache and the CDN after the fix | On production, logged out, uncached and through the CDN, desktop and smartphone: all 9 `/services/` URLs return 200 with no noindex in source HTML, rendered HTML or `X-Robots-Tag`, and the self-referencing canonical is unchanged. `/thank-you/` still carries noindex. Blog, industry, home and `/request-a-quote/` output unchanged. Mia runs a URL Inspection live test on all 9 URLs: "Indexing allowed? Yes" | Proposed | **Reprocessed:** indexed URL Inspection results for the 9 URLs no longer report noindex exclusion, and the Page indexing count for "Excluded by 'noindex' tag" falls back. **Outcome:** `/services/` clicks and impressions (E1 settings), GA4 sessions landing on `/services/`, and form quotes in the owner's log, over complete equal periods after technical verification. Review the indexed state about two weeks after verification, and performance after four full weeks. Compare with the same weeks a year earlier because of the mid-December dip |
| A2 | E11, section 7 | Investigate | **Investigate.** Screenshot the Manual actions and Security issues reports in Search Console | Mia Torres | None needed (read-only) | None | Not applicable | Proposed | If a manual action for unnatural links is shown, open a separate link review based on the actual links named in the report. If both reports are clear, no link action. An empty report does not rule out algorithmic or policy issues [D22] |
| A3 | Section 7 | Investigate | **Investigate.** Check the Search Status Dashboard for a confirmed update in late Oct to Nov 2026, and pull daily `/services/` clicks and year-earlier data | Mia Torres, or the SEO reviewer | None needed (read-only) | None | Not applicable | Proposed | If a confirmed update finished, compare non-service pages for a full week after it with a week before it [D02, D35]. Does not delay A1 |
| A4 | F7 | Investigate | **Investigate.** Reconcile `generate_lead` events with stored submissions and the quote log. Confirm the E7 event scope (organic only or all channels) | Producer not identified (GA4 or tag set-up, form plugin). Owner: Ridgeline Web with Mia | Read-only review needs no approval. A tracking change would be a new feature or configuration change and needs Mia's written approval | None | Event counts match stored submissions for a test period, or the gap is explained. Do not submit a real quote to test without the owner's authorisation | Proposed | Event count vs log count per month. Handoff to measurement workflow |
| A5 | F2 | Planned | **Improve.** Add a production check to Ridgeline's release routine for template, theme and SEO plugin updates: meta robots, `X-Robots-Tag`, canonical and status on a sample of each changed template, plus the quote form | Ridgeline Web | Agree with Mia. Changes no site output | None | Next release note records the production check results | Proposed | Next template or plugin release |
| A6 | F4 | Planned | **Fix.** Identify the six redirecting URLs in the sitemap and correct the generator rule or entries so the sitemap lists final, indexable URLs. Confirm the 9 service URLs are listed after A1 | Producer not identified (likely SEO plugin sitemap). Owner: Ridgeline Web | MA-2 if the cause is a plugin bug. Otherwise Mia's written approval | After A1. Recovery: settings export | Sitemap lists no redirecting, noindexed or 404 URLs. Service URLs present. `/thank-you/` absent | Proposed | Recheck the sitemap after the next content or plugin change |
| A7 | F3 | Planned | **Improve.** Update the 11 blog links to point straight to the final `/services/` URLs. Shorten the three two-hop chains to one hop. Keep every existing `/signage/` redirect in place [D17] | Blog content (Mia, Editor, can edit). Redirect plugin (Ridgeline Web) | Mia's written approval (content and redirect changes) | After A1, so links point to indexable pages. Export the redirect rules first | Each old `/signage/` URL reaches its `/services/` destination in one 301 hop. The destination returns 200 and is indexable. The 11 links point to final URLs. Other redirects unchanged | Proposed | Next crawl shows no `/signage/` internal links and no chains |
| A8 | F5 | Planned | **Fix.** For each 404, either restore the item, link to a relevant replacement, or remove the link. Do not redirect them to the home page | Gallery page and 2023 post content (Mia). Media item state (`Not verified`) | Mia's written approval (content change) | None | Both links resolve to a 200 page with relevant content, or are removed | Proposed | Next crawl |
| A9 | F6 | Investigate | **Decide intended state.** Mia decides whether `/tag/` archives should be in Google. Inputs: Search Console clicks and impressions for `/tag/` URLs, whether they help visitors find related work, and maintenance effort. No change until decided. Do not noindex them because of a "low content" warning alone | Owner: Mia Torres. Producer for any later change: SEO plugin settings | Decision by Mia. Any later change needs her written approval | After A1 | Not applicable until decided | Proposed | Once decided, route any change through Ridgeline with an acceptance check |

**No action decisions**

| Item | Reason | Trigger to revisit |
| --- | --- | --- |
| **Disavow the 300 "toxic" backlinks (E11)** | Not recommended, and not prepared. Google says most sites do not need the disavow tool. It is an advanced tool for substantial artificial links tied to a manual action or a likely one [D24]. No manual action has been shown, no link list was supplied, and a vendor's "toxic" score is not evidence. The section-specific drop is explained by noindex. This audit does not submit anything to Google on anyone's behalf. If a disavow file is ever uploaded, a new upload replaces any existing list [D24], so check for one first | A2 shows a manual action for unnatural links |
| Meta descriptions over 155 characters (F8) | A length warning is not a defect [D16] | Descriptions found to be inaccurate or duplicated on important pages |
| Multiple H1 on blog posts (F9) | Tool warning only. Blog clicks stable. Not verified on a sample | A sample shows a template duplicating headings in a way that confuses readers. Route to the content or template workflow |
| Home page lab LCP 4.1 s (F10) | One lab run on an unaffected page. No field data. Not linked to the drop | Field data becomes available and shows poor results, or customers report slowness. Check Service page v2 on mobile during A1 acceptance |
| robots.txt and `/thank-you/` noindex (F11) | Match the intended exclusions | Intended state changes |
| Rolling back the whole of RN-11 | Not justified before the producer is found. A scoped repair is lower risk | A1 cannot isolate the producer |

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages, "Service page v2" page-builder template (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Each /services/ URL returns 200 with <meta name="robots" content="noindex, follow"> in source and rendered HTML, a self-referencing canonical and no X-Robots-Tag header (crawl export, 26 Nov 2026). Google's URL Inspection for /services/shopfront-signs/ shows "Excluded by 'noindex' tag" (indexed result, last crawl 12 Nov) and "Indexing allowed? No" in the live test (25 Nov). The Page indexing report shows noindex exclusions rising from 6 to 15 after 3 Nov.

Intended output and affected scope:
All 9 /services/ pages public and indexable: no noindex in source, rendered output or headers; self-referencing canonical kept. No other template changes.

Producer to change (or how to find it):
Not yet identified. Check in this order and record what you find:
1. SEO plugin: robots settings for the content type used by the service pages, and the per-page advanced or robots setting on each of the 9 pages. Check whether the plugin update changed a default or migrated settings.
2. Service page v2 template: any head or SEO settings in the page-builder template, or custom code that outputs meta robots.
3. Theme 4.3: any template or function that outputs meta robots.
4. Whether a staging-only indexing setting was carried into production with the template.
The tag is in the source HTML, so look for server-side output, not a script.
Change the one component that emits the tag. Do not add a second producer to override it.

Approved or authorised change, and restrictions:
Covered by MA-2 (template and plugin bugs that break existing site behaviour). Restrictions: no URL, redirect, content or new-feature changes, and no full theme rollback that changes other output, without Mia Torres's written approval. Do not toggle site-wide indexing settings repeatedly. Do not request indexing while the noindex is still live. Do not install an "instant indexing" plugin.

Cases that must pass:
- All 9 /services/ URLs: 200, no noindex in source HTML, rendered HTML or X-Robots-Tag, self-referencing canonical, on production, logged out, uncached and through the CDN, on desktop and smartphone.
- URL Inspection live test (run by Mia) on all 9: "Indexing allowed? Yes".
- The 9 service URLs are listed in the sitemap.

Cases that must stay unaffected:
- /thank-you/ keeps its noindex.
- robots.txt unchanged, including Disallow: /?s=.
- Home, /industries/, blog posts, contact, about, gallery and /request-a-quote/: same status, meta robots, canonical and content as before.
- The quote form still submits and reaches the owner (test only with the owner's authorisation).
- Existing /signage/ redirects unchanged.

Recovery method:
Before the change, export the SEO plugin settings and keep the previous Service page v2 template revision. If any unaffected case changes, restore those and re-check.

Who verifies production, and how:
Ridgeline Web checks the production output after purging page and CDN caches, and records the results against each case above. Mia Torres then runs URL Inspection live tests on all 9 URLs and keeps the screenshots. Requesting indexing for the 9 URLs afterwards is optional: it does not guarantee indexing and has a daily limit [D04]. Validating the fix in the Page indexing report is also optional; it rechecks the known affected URLs, typically within about two weeks [D05].
```

No other actions are Urgent or High.

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component emits the noindex | Producer trace in A1 | Ridgeline Web |
| Google's current record for the other 8 service pages | URL Inspection indexed results for each | Mia Torres |
| Manual actions and Security issues state | Report screenshots (A2) | Mia Torres |
| Whether and when a Google update ran | Search Status Dashboard entries [D25] | Mia Torres or the SEO reviewer |
| Onset date and query mix for `/services/` | Daily Search Console data and query rows, same filters as E1 | Mia Torres |
| Year-earlier baseline | Search Console export for the same weeks of 2025 | Mia Torres |
| What the 6 noindexed pages were before 3 Nov | Page indexing report example list for "Excluded by 'noindex' tag" | Mia Torres |
| Six redirecting sitemap URLs | Crawl export detail or sitemap file | Mia Torres or Ridgeline Web |
| GA4 event vs quote log gap, and E7 event scope | A4 reconciliation | Ridgeline Web with Mia |
| Organic share of phone quotes | Call tracking or a "how did you find us" field | Not available today |
| Intended state of `/tag/` archives | Owner decision (A9) | Mia Torres |
| Whether production still matches E3 and E4 | A fresh fetch of the 9 service pages | Ridgeline Web or Mia |

**Handoffs**

- **Measurement workflow:** A4 (event and enquiry reconciliation, phone attribution). Needs the GA4 event configuration, form plugin settings and the quote log.
- **Link review (only if A2 shows a manual action for unnatural links):** needs the Manual actions report text and the example links Google lists. Do not use a vendor's toxic list as a substitute.
- **Content workflow:** A7 link edits and A8 link fixes, after Mia's approval. If service pages still underperform once indexing has recovered, review content and intent there, not through this audit.
- **Release process (Ridgeline Web):** A5 production checks for future template and plugin releases.

**Work state of every action**

| Action | State |
| --- | --- |
| A1 | Proposed. Covered by existing MA-2 authorisation. Not implemented, not technically verified, not reprocessed |
| A2, A3, A4, A9 | Proposed (read-only checks or owner decisions) |
| A5 | Proposed |
| A6 | Proposed. Authority depends on cause (MA-2 or Mia's written approval) |
| A7, A8 | Proposed. Awaiting Mia's written approval |
| Disavow | Not recommended. No action |

The fix should not be described as working until production meets the A1 acceptance check. Google's recovery should not be assumed until indexed inspections show the change. No timing or traffic recovery is promised.
