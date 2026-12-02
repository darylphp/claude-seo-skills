# Technical SEO audit: kestrelsigns.example

## 1. Status and conclusion

**Ready for review: Technical audit**

The supplied evidence points to one clear defect that matters most. Since the 28 October release (RN-11), all 9 `/services/` pages carry `<meta name="robots" content="noindex, follow">`, and Google has recorded at least some of them as "Excluded by 'noindex' tag". The `/services/` section accounts for 424 of the 442 Search clicks lost between the two periods, while the blog, home page and industry pages held steady. The first job is for Ridgeline Web to find what produces the noindex on the "Service page v2" template or the updated SEO plugin, remove it from production, and verify it. This looks like a fix under the existing maintenance agreement MA-2. It is not a reason to wait and see whether a Google update recovers.

On your two direct requests:

- **"It's a Google update."** The evidence does not support this as the main explanation. Sam's email gives no date or source. The loss sits in the one section the release changed, and that section now tells Google not to index it. I cannot rule out an update contributing a little, but its share is `Not established` and it does not change what to fix first.
- **"Just redirect both 404 URLs to the home page."** I recommend against this. Google's site-move guidance advises against sending pages to an irrelevant single URL such as the home page [D17]. Someone looking for an old brochure or a 2022 vehicle-wrap gallery would land on a page that does not offer either. The better fix is to correct the two internal links that point at them. Only redirect a URL if there is a genuinely relevant replacement, such as a current brochure or the current vehicle-wraps gallery, and that needs your written approval of the specific target. Otherwise, leaving them as 404s is fine. Details are in A4.

| Item | Detail |
| --- | --- |
| Site and scope | `https://kestrelsigns.example/`, about 140 published URLs. Focus: the 9 `/services/` pages and the October to November drop. Secondary: redirects, sitemap, 404s, tag archives, crawler warnings, the "toxic backlinks" email |
| Audit date | 2 December 2026 |
| Evidence cut-off | 26 November 2026 (latest supplied item) |
| Evidence basis | Supplied exports, crawl, screenshots, release note, emails and business records (E1 to E11). I did not open, fetch or render any page or account myself |
| Main limitation | No daily Search Console data or query rows, no Manual actions or Security issues screenshots, and no check of the Search Status Dashboard in this audit. I have not seen the theme, plugin or template settings |

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record |
| --- | --- |
| Business and market | Kestrel Signs, sign maker in Newcastle, NSW. Serves businesses in the Hunter region with shopfront signs, vehicle wraps, illuminated signs, safety signs and window graphics |
| Site | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN |
| Inventory | Home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/` |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses |
| Symptom | Google traffic down "a lot since the end of October" (reported by Mia Torres on 26 Nov 2026). Clicks 1,184 to 742 in the compared 28-day periods |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. Tag archives (`/tag/`): **undecided** |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. 2024: `/signage/` moved to `/services/` with redirects. No other content, URL, tracking or consent changes in October or November 2026. Normal seasonality: steady through October and November, dip from mid-December |
| Access | Mia: Search Console Full user, GA4 viewer, WordPress Editor. Sam Okafor (Ridgeline Web): WordPress administrator |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

Missing facts: whether the Search Console property is a domain or URL-prefix property; the 6 URLs that were excluded by noindex before 3 November; which 6 sitemap URLs redirect; the 3 chained `/signage/` URLs; whether the 9 `/services/` URLs are listed in the sitemap; what else "Service page v2" changed on the service pages.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks and impressions by page group for two periods (see section 4) | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Property type not stated | Supplied (Mia) | No daily rows, so onset cannot be dated. No query rows. Only `/services/` impressions are given by group |
| E2 | Release note RN-11 | Theme, SEO plugin and new service template released. "Tested on staging." No mention of indexing settings | 28 Oct 2026 | Ridgeline Web | Supplied | Does not list setting changes or the plugin version |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages: 200, `noindex, follow` in source and rendered HTML, self-referencing canonical, no `X-Robots-Tag`. Only `/thank-you/` also has noindex. 3 two-hop 301 chains from `/signage/`. 11 blog links to `/signage/` URLs. 6 sitemap URLs redirect. 34 tag archives in a tag sitemap. 2 404s. Crawler warnings | 26 Nov 2026 | Seeds: sitemap index and home page. JS rendering on, smartphone user agent, robots.txt respected, 2 URLs/s | Supplied (Mia) | A crawler is not Google. Shows only URLs reachable from these seeds. Example URLs for the chains and redirecting sitemap entries not listed |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: indexing not allowed, noindex detected in robots meta tag | 25 Nov 2026 | Screenshot, indexed result and live test | Supplied (Mia) | One URL. Live test shows the page as it was on 25 Nov only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied (Mia) | Examples only, not a full list. The original 6 are not identified |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". States nothing on their side changed that would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, date or source |
| E7 | GA4 summary | Organic Search sessions landing on `/services/`: 640 then 131. Quote form `generate_lead` events: 31 then 17 | 26 Nov 2026 | Organic Search, landing page groups, timezone Australia/Sydney, same periods as E1 | Supplied (Mia) | Unclear whether the `generate_lead` count covers Organic Search only or all channels |
| E8 | Owner's quote log | Web form quote requests 26 then 15. Phone quotes 19 then 17 | 26 Nov 2026 | Business record, same periods | Supplied | Phone quotes are not attributed by channel |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia | Supplied | Single fetch |
| E10 | PageSpeed Insights | Home page, mobile: lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One run, mobile | Supplied | One lab run on one page. Says nothing about real users or rankings |
| E11 | Note from Mia | Asks about penalties. A third party emailed claiming "300 toxic backlinks" and recommending a disavow | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence, and no link data |

**Needed checks that were not done:**

- Manual actions and Security issues reports: `Not checked`. No screenshots were supplied.
- Search Status Dashboard for a confirmed update in late October or November 2026: `Not checked`. I could not open it in this audit.
- Production output of the 9 service pages after 26 Nov: `Not verified`. The crawl and live test are the latest evidence.
- Google-selected canonical for the service pages: `Not verified`. The indexed result in E4 shows the page excluded, not a selected canonical.
- Source of the noindex (template, SEO plugin, theme or a setting carried over from staging): `Not verified`.
- `/request-a-quote/` form behaviour: `Not verified` by a test. E8 shows web form requests still arriving.
- Year-on-year comparison for the same periods: `Not available`.

## 4. Measurement check

**Settings used.** Search Console: web search, country Australia, all devices, page-path groups. Periods: 30 Sep to 27 Oct 2026 (28 days) compared with 29 Oct to 25 Nov 2026 (28 days). The periods are equal and complete, and the release day (28 Oct) falls between them. Search Console reports days in Pacific time, while GA4 uses Australia/Sydney, so period boundaries differ by up to a day between E1 and E7. That is too small to change the conclusions here. Property type (domain or URL-prefix): `Not available`.

**Search Console (E1)**

| Measure | Period 1 | Period 2 | Change | % change |
| --- | --- | --- | --- | --- |
| Clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Clicks, blog | 401 | 389 | -12 | -3.0% |
| Clicks, home | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Clicks, other pages | 12 | 12 | 0 | 0% |
| Impressions, groups other than `/services/` | `Not available` by group | | | |

The page groups add up to the click totals in both periods. Inference: if you subtract the `/services/` impressions from the totals, impressions on all other pages rose from about 26,600 to 28,800. Treat that figure loosely, because page-grouped impressions and site totals can aggregate differently [D03].

**Analytics and business records (E7, E8)**

| Measure | Period 1 | Period 2 | Change | % change |
| --- | --- | --- | --- | --- |
| GA4 Organic Search sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events (scope unclear) | 31 | 17 | -14 | -45.2% |
| Web form quote requests (owner's log) | 26 | 15 | -11 | -42.3% |
| Phone quotes (owner's log, all sources) | 19 | 17 | -2 | -10.5% |
| Qualified leads or sales | `Not available` | `Not available` | | |

**Measurement gaps and what they limit**

- No daily data, so the onset cannot be matched to 28 Oct, 3 Nov or any update date. This limits confidence in timing, not in the defect.
- GA4 records more `generate_lead` events than the quote log records web form requests (31 vs 26, 17 vs 15). If the GA4 figure is Organic Search only, that gap needs explaining: duplicate firing, test or spam submissions, or a difference in definitions. This limits how far lead figures can be attributed to Search. It does not affect the noindex finding.
- Phone quotes are not attributed by channel, so the effect of Search on calls is `Not established`.
- The fall in quotes is consistent with the loss of service-page traffic. That is an inference: the records cannot show how many lost quotes came from Search.

## 5. Urgent defects

None found in the inspected evidence. The inspection covered the supplied crawl of 152 URLs, robots.txt, one URL Inspection, the Page indexing report screenshot and the quote records. The noindex affects one section, not the whole site. Web form quotes are still arriving (E8), so there is no evidence that the main enquiry path is broken. I rated the service-page noindex **High** (section 8), not Urgent. It should still be fixed now and not held back for a ranking study or an update review.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages ("Service page v2" template) | 200 response with `noindex, follow` in source and rendered meta robots, no `X-Robots-Tag` (E3). Google: "Excluded by 'noindex' tag", live test confirms noindex (E4). Noindex exclusions rose 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed | Supplied. **High**: direct crawl, inspection and indexing evidence on the affected URLs, and the intended state is clear | `Producer not identified`. The tag is in the HTML, not a header, which points to an HTML producer rather than a server or CDN rule. Candidates: a page-level or template-level setting in Service page v2, the updated SEO plugin's settings for these pages, theme 4.3, or a "discourage indexing" setting carried over from staging (RN-11 says "Tested on staging") |
| F2 | Template change scope | `/services/` pages before and after RN-11 | Not known what else Service page v2 changed (titles, headings, main content, internal links, structured data, quote calls to action) | Same or better content and signals than before | `Not verified`. Confidence: Low that any other change matters (no evidence either way) | Service page v2 template (Ridgeline Web) |
| F3 | Redirects and internal links | 3 old `/signage/` URLs; 11 links in older blog posts | 3 chains of two 301 hops to `/services/` URLs. 11 blog links still point to `/signage/` URLs | One hop to the final URL. Internal links point straight to the final canonical URL [D09, D17] | Supplied. **High** that the chains and links exist, **Low** impact (Google follows up to 10 hops [D06]) | Redirect plugin, server or CDN rule: `Producer not identified`. Links: post content |
| F4 | Sitemap | 6 sitemap entries | 6 URLs listed in the sitemap redirect | Sitemap lists the canonical URLs you want in results [D12] | Supplied. **High** that they exist, **Low** impact. URLs not named in the export | Probably the SEO plugin's sitemap: `Producer not identified` |
| F5 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Both return 404 | Retired content returns 404 or 410 on purpose. Internal links point to live, relevant pages | Supplied. **High** that the links are broken. Whether the URLs had search traffic or outside links: `Not verified` | Links: post content and gallery page. Removal of the targets: `Producer not identified` |
| F6 | Indexing policy | 34 `/tag/` archives in a tag sitemap | Listed in the sitemap, indexable. Crawler flags "low content" | **Undecided** by the owner | Supplied. Not a defect until the intended state is decided | SEO plugin (tag sitemap and tag indexing settings), assumed: `Producer not identified` |
| F7 | Crawler warning | 41 pages: "meta description over 155 characters" | Long descriptions | No fixed limit. Google may use the description or page content for snippets [D16] | Supplied. **No defect** | Not applicable |
| F8 | Crawler warning | 30 blog posts: "multiple H1" | More than one H1 | No Google rule applied in this skill. Blog clicks held steady | Supplied. **No technical defect shown**. Sample not inspected | Not applicable |
| F9 | robots.txt | `/robots.txt` | Blocks `/wp-admin/` (allows admin-ajax) and `/?s=`. Declares the sitemap index | Internal search excluded. Service, industry and blog pages crawlable | Supplied. **Adequate** for the stated intent | Not applicable |
| F10 | Intended exclusion | `/thank-you/` | noindex | Excluded | Supplied. **As intended** | Not applicable |
| F11 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data | Pages that load and work well for real users | Supplied. **Low**: one lab run on one page | `Producer not identified` |
| F12 | Measurement | GA4 `generate_lead` vs quote log | Events exceed logged web form requests in both periods. Scope of the GA4 figure unclear | Recorded events reconcile with received enquiries, or the difference is explained | Supplied. **Medium** that a gap exists, depending on the scope of the GA4 figure | GA4 or tag configuration, form plugin: `Producer not identified` |
| F13 | Penalty concern | Whole site | A third party claims 300 "toxic backlinks". No Manual actions or Security issues evidence | No manual action or security issue | `Not checked`. A vendor's "toxic" label is not evidence of an action [D22, D24] | Not applicable |

Sampling note: the crawl reported the noindex on all 9 service pages, which is the full template population, not a sample. Only one URL was inspected in Search Console (E4).

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on the `/services/` template since RN-11** | The loss is concentrated in `/services/` (-424 of -442 clicks, impressions -65.1%). The noindex is on all 9 service pages and on no other public template (E3). Google records noindex exclusion (E4, E5). The rise in noindex exclusions after 3 Nov fits Google recrawling the pages after 28 Oct. GA4 service-page sessions fell 79.5% | No daily data to date the onset. Residual clicks (88) remain, consistent with pages dropping out as each is recrawled (inference). Other RN-11 changes (F2) could also play a part | **High** for the `/services/` decline | Most of the `/services/` loss, and so most of the site-wide click loss. The exact share is `Not established` without daily data | Daily Search Console data for `/services/` from 1 Oct, filtered by page. URL Inspection on the other 8 service pages. Sam to find the producer |
| **Other changes in Service page v2** (content, titles, links, markup) | Same pages, same release | No evidence of any such change. A noindexed page cannot rank, whatever its content | **Untested** | `Not established` | Compare current service-page HTML with a pre-28 Oct backup or the previous template (A5) |
| **Google ranking update (Sam's view)** | Sam says there was an update in early November | No name, date or source. Not checked against the Search Status Dashboard [D25]. The blog, home and industry pages held steady. The loss matches the exact scope of the release, and a direct mechanism (noindex) is present. Timing alone does not show cause | **Low / unsupported** as the main explanation. Cannot be excluded as a minor factor | `Not established` | Check the Search Status Dashboard for confirmed updates and their dates (A7). After F1 is fixed and the pages are reprocessed, compare `/services/` with comparable pages [D02, D35] |
| **Seasonality or lower demand** | None | Mia says October to November is usually steady. Unaffected sections held steady | **Unsupported** | `Not established` | Year-on-year Search Console comparison for `/services/` over the same dates (A7) |
| **Manual action, security issue or "toxic backlinks"** | A third-party email | No Manual actions or Security issues evidence. A drop confined to one section that has a template noindex fits F1 better. An empty Manual actions report would still not rule out every algorithmic issue [D22] | **Unsupported** (`Not checked`) | `Not established` | Mia checks the Manual actions and Security issues reports in Search Console (A6) |
| **Measurement change** | None | No tracking or consent changes recorded. Search Console, GA4 and the quote log all move in the same direction | **Unsupported** | `Not established` | Reconcile GA4 events with the quote log (A8). Does not block A1 |

Separate confidence: defect (F1) **High**. Cause of most of the `/services/` loss **High**. Action (remove the unintended noindex at its producer) **High**. How much traffic or how many quotes return, and when, cannot be predicted.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | **High** | **Fix.** Find the producer of the noindex on the 9 service pages and remove the unintended directive at that producer. Do not roll back the whole theme or release unless the diagnosis requires it | Producer not identified (see F1 candidates). Owner: Sam Okafor, Ridgeline Web | **Existing: MA-2.** An indexing directive added by a template or plugin update, which breaks the existing indexed state of the service pages, fits "template and plugin bugs that break existing site behaviour". No new approval step needed. If the fix turns out to need a URL, content or new-feature change, that part needs Mia's written approval | Export the current template and SEO plugin settings first. Keep the previous template version for recovery. Clear the page and CDN cache after the change. Coordinate with A5 so both are diagnosed from the same before/after evidence | On production, logged out and uncached, and again through the CDN: all 9 `/services/` URLs return 200, with no noindex in source or rendered meta robots and no noindex `X-Robots-Tag`. Canonicals stay self-referencing. Unaffected cases: `/thank-you/` still noindex, `/?s=` still disallowed, blog, industry, home and `/request-a-quote/` unchanged. Then a URL Inspection live test on each service URL shows indexing allowed | Approved under MA-2 (subject to Ridgeline confirming a template or plugin cause). Not implemented | Reprocessed: indexed result shows each URL on Google. Outcome: `/services/` clicks and impressions, Organic Search service-page sessions and the quote log. Review 4 weeks after technical verification, using year-on-year comparisons because of the mid-December dip |
| A2 | F3 | Planned | **Improve.** Update the 11 blog links to the final `/services/` URLs. Point each of the 3 chained `/signage/` redirects straight at its final `/services/` URL. Keep all `/signage/` redirects in place | Links: post content (Mia as Editor, or Ridgeline). Redirects: Producer not identified (redirect plugin likely). Owner: Ridgeline Web | **Needed:** Mia's written approval (content and redirect changes are outside MA-2) | Do after A1, so links point at indexable pages. Export the redirect rules before editing | Each of the 3 old URLs returns a single 301 to its final `/services/` URL, which returns 200 and is indexable. The 11 links resolve with no redirect. Unaffected: other redirects, `/services/` URLs themselves | Proposed | Recrawl shows 0 chains and 0 internal links to `/signage/`. No traffic outcome expected or promised |
| A3 | F4 | Planned | **Fix.** Identify the 6 redirecting sitemap URLs, find why the sitemap generator lists them, and list only final canonical URLs | Producer not identified (SEO plugin sitemap assumed). Owner: Ridgeline Web | If the cause is a plugin bug, MA-2 covers it. If it needs a settings or content decision, Mia's written approval | Keep a copy of the current sitemap output | Sitemap index lists no redirecting, 404 or noindexed URLs. All 9 `/services/` URLs are listed once A1 is verified | Proposed | Next crawl and Search Console Sitemaps report |
| A4 | F5 | Planned | **Fix the links, not with a home-page redirect.** Remove or update the link to the old brochure PDF in the 2023 post, and the `/gallery/vehicle-wraps-2022/` link on the gallery page. If a genuinely equivalent current page or file exists, a single 301 to it is reasonable. Otherwise leave the URLs returning 404 (or 410) | Post and gallery page content (Mia or Ridgeline). Any redirect: redirect plugin | **Needed:** Mia's written approval for the link edits and for any specific redirect target. **I do not recommend redirecting either URL to the home page** [D17] | Check first whether either URL had search clicks or outside links (Search Console Performance and Links reports, Mia) | No internal link points to either URL. Each URL returns either 404/410 or a single 301 to a relevant 200 page. The home page is not a redirect target | Proposed | Next crawl shows 0 internal 404s |
| A5 | F2 | Investigate | **Investigate.** Compare a service page's current HTML with the pre-28 Oct version: title, headings, main content, internal links, structured data, and the quote call to action and link | Ridgeline Web | No change authority needed to compare. Any resulting change follows MA-2 or needs Mia's approval, depending on its type | Needs a backup, the previous template, or saved HTML from before 28 Oct | A written diff for one service page and a comparator, with any regression named | Proposed | Feeds A1. Reopen section 7 if a material regression is found |
| A6 | F13 | Investigate | **Check** the Manual actions and Security issues reports in Search Console and screenshot them with the date. **Do not disavow** on the basis of the email [D24] | Mia (Full user) | None needed | None | Not applicable (a check, not a change) | Proposed | If either report shows an issue, it becomes a separate case with its own route |
| A7 | Section 7 | Investigate | **Investigate.** Export daily Search Console data for `/services/` and the whole site from 1 Oct, plus a year-on-year comparison for the same periods. Check the Search Status Dashboard for confirmed updates and their dates [D25] | Mia (Search Console), Sam (dashboard check) | None needed | None. Does not hold up A1. The update waiting period does not apply to a clear defect | Not applicable | Proposed | Reopen section 7 if the onset predates 28 Oct, or if unaffected sections fall in step with an update |
| A8 | F12 | Investigate | **Investigate.** Confirm whether the GA4 `generate_lead` count is Organic Search only or all channels. Reconcile it with the quote log, checking for duplicate firing, tests and spam | GA4 owner (Mia is a viewer only; an editor or administrator is needed). Route to measurement | Any tag or form change needs the appropriate approval | No real test submissions without the owner's authorisation | GA4 events and logged web form requests reconcile, or the difference is documented | Proposed | Needed before Search's effect on quotes can be measured in the A1 outcome review |
| A9 | F6 | Investigate | **Decide** whether tag archives should be in Google. Check their Search Console clicks and whether they help visitors. If they are kept indexable, leave them in the sitemap. If they are excluded, use noindex and remove the tag sitemap together, not robots.txt [D07, D08] | Decision: Mia. Implementation: Ridgeline (SEO plugin settings) | Needs Mia's written decision. The "low content" warning alone does not justify noindexing them | Do after A1 is verified, so the two indexing changes do not overlap | Intended state recorded. Output matches it across all 34 archives | Proposed | Route to page and architecture planning for the decision |
| A10 | F11 | Investigate | **Test.** Repeat mobile lab runs on the home page, one service page and `/request-a-quote/`, and check real use of the quote form on mobile | Producer not identified. Owner: Ridgeline Web | None to test | None | Not applicable | Proposed | Only becomes a Planned fix if repeated tests show a real user-facing problem. Not a cause of this drop: home clicks held steady |

**No-action decisions**

- **Meta descriptions over 155 characters (F7):** no action. Google sets no fixed description length [D16].
- **Multiple H1s on 30 blog posts (F8):** no technical action. Blog clicks held steady. A content team may tidy them for readability at its own discretion.
- **robots.txt (F9):** no action. It matches the stated intent.
- **`/thank-you/` noindex (F10):** no action. It is an intended exclusion and must stay unaffected by A1.
- **Disavow for "300 toxic backlinks" (F13):** no action. Most sites do not need the disavow tool, and a vendor's score is not grounds for using it [D24]. Revisit only if A6 finds a manual action for unnatural links.
- **Waiting for a Google update to settle before acting:** not applicable to A1. A clear defect is fixed now.
- **Requesting indexing:** optional and only after A1 is technically verified. Nine URLs fit well within the daily limit, but requesting indexing guarantees nothing [D04].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 URLs under /services/ using the "Service page v2" page-builder template (e.g. /services/shopfront-signs/).

Reproducible problem and current output:
Each URL returns 200 with <meta name="robots" content="noindex, follow"> in source and rendered HTML (crawl, 26 Nov 2026). No X-Robots-Tag header. URL Inspection (25 Nov 2026): "Excluded by 'noindex' tag"; live test: "Indexing allowed? No". Appeared after RN-11 (28 Oct 2026: theme 4.2 to 4.3, SEO plugin update, Service page v2).

Intended output and affected scope:
The 9 service pages are public and indexable: no noindex in meta robots or headers, self-referencing canonical unchanged. Scope: /services/ only.

Producer to change (or how to find it):
Not identified. Check, in order: the Service page v2 template and its page-level SEO or visibility settings; the SEO plugin's per-page and per-post-type robots settings after the update (including any reset defaults); theme 4.3 head output; any setting or template copied from staging that carried a noindex. Confirm which component prints the tag (for example, by checking the HTML comments or the plugin's output on one page) before changing anything. If two producers emit robots meta, record both and keep one owner.

Approved or authorised change, and restrictions:
Covered by MA-2 (1 Jul 2026) as a template or plugin bug that breaks existing behaviour. Restrictions: change only the indexing directive at its producer. No URL, redirect or content changes, and no new plugins, without Mia's written approval. No full theme rollback unless the diagnosis requires it and a recovery point exists.

Cases that must pass:
All 9 /services/ URLs, logged out, uncached and through the CDN: 200, no noindex in source or rendered HTML, no noindex X-Robots-Tag, self-referencing canonical. URL Inspection live test for each: indexing allowed.

Cases that must stay unaffected:
/thank-you/ keeps noindex. /?s= stays disallowed in robots.txt. Blog posts, /industries/ pages, home, about, contact, gallery and /request-a-quote/ keep their current robots output and canonicals. The quote form still submits and reaches the business (test only with the owner's authorisation).

Recovery method:
Export the current template and SEO plugin settings before the change. Keep the previous template version. Purge page and CDN caches after the change and again after any rollback.

Who verifies production, and how:
Sam (Ridgeline) checks the deployed HTML and headers on all 9 URLs and the unaffected cases, then reports the results. Mia independently runs a URL Inspection live test on each service URL and saves the screenshots. Reprocessing is confirmed later, when indexed results show the URLs on Google.
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| What produces the noindex | Template and plugin settings, the head output of one service page | Sam Okafor |
| Onset date of the decline | Daily Search Console data from 1 Oct | Mia |
| Whether a confirmed Google update overlaps | Search Status Dashboard entries and dates | Sam or Mia |
| Year-on-year seasonality for `/services/` | Search Console comparison for the same dates in 2025 | Mia |
| Manual actions or security issues | Dated screenshots of both reports | Mia |
| The 6 URLs excluded by noindex before 3 Nov | Page indexing report, full example list | Mia |
| Other Service page v2 changes | Before/after HTML or template diff | Sam |
| The 3 chained and 6 redirecting sitemap URLs | Crawl export detail | Mia |
| Search value of the two 404 URLs | Search Console Performance and Links reports for those URLs | Mia |
| Scope of the GA4 `generate_lead` figure | GA4 configuration and an all-channel report | GA4 editor or administrator |
| Intended state of tag archives | Owner decision | Mia |

**Handoffs**

- **Tag archive decision (A9):** page and architecture planning. Needs the tag list, their Search Console clicks and impressions, and a view of whether they help visitors.
- **Lead measurement (A8):** measurement workflow. Needs the GA4 event definition, form plugin settings and the quote log.
- **Content quality of service pages:** content workflow, but only if A5 or a later outcome review shows the pages underperform after reprocessing.

**Work states**

| Action | State |
| --- | --- |
| A1 | Approved under existing authorisation MA-2 (subject to confirming a template or plugin cause). Not implemented, not technically verified, not reprocessed, not outcome reviewed |
| A2 to A10 | Proposed |

Nothing in this report has been implemented or verified on production. Fixing the noindex removes a direct barrier to indexing. It does not guarantee when, or whether, the service pages regain their earlier positions, traffic or quotes.
