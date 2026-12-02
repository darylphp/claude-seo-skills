# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

**A note on the login details first.** Your message included a WordPress administrator username and password. I have not used them, I have left them out of this report, and the audit does not need them: the settings check below is a task for Sam, who already has administrator access. Because the password has now been sent in a message, please ask Sam to change it, delete the message where you can, and keep admin credentials in an approved password manager rather than in emails or chat. Please don't send passwords, API keys or verification codes for future checks. Screenshots or a settings export from Sam will do.

## 1. Status and conclusion

**Ready for review: Technical audit**

The main cause of the drop is clear from your own evidence. After the 28 October release (RN-11), all 9 `/services/` pages output `<meta name="robots" content="noindex, follow">`. Google has recorded this and dropped at least the inspected page from Search. The `/services/` group accounts for 424 of the 442 lost clicks; blog, home and industry pages held steady. Removing the unintended noindex at its source comes first. It appears to fall under Ridgeline Web's existing maintenance agreement (MA-2). The evidence does not support "it's the Google update" as the main explanation.

- **Site and scope:** `https://kestrelsigns.example/`, the whole site of about 140 published URLs, focused on the `/services/` template ("Service page v2") and the quote path.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** Evidence supplied by Mia Torres (Search Console export and screenshots, crawl export, GA4 summary, quote log, robots.txt, one PageSpeed run, release note, developer email). I did not open or fetch any page, account or file myself, so every item is labelled Supplied.
- **Main limitation:** Nobody has yet identified which component outputs the noindex (the SEO plugin, the Service page v2 template or the theme). Daily Search Console data and the Manual actions and Security issues reports were not supplied.
- **No urgent defect:** The site is up, the quote form is still receiving requests, and the noindex covers one section rather than the whole site, so this is rated High rather than Urgent. It should still be fixed before anything else on this list.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`, WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN |
| Scope | About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/`. Focus: the `/services/` template and the quote path |
| Business and market | Kestrel Signs, a sign maker in Newcastle NSW serving businesses in the Hunter region |
| Objective | Quote requests through the `/request-a-quote/` form, and phone calls |
| Symptom | Google traffic down "since the end of October" (reported by Mia Torres, 26 Nov 2026). In the export, clicks went from 1,184 to 742 (comparing 30 Sep to 27 Oct with 29 Oct to 25 Nov 2026) |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** ("We've never decided whether those should be in Google") |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. 2024: service pages moved from `/signage/` to `/services/` with redirects. Mia reports no other content, URL, tracking or consent changes in October or November 2026 |
| Seasonality | Mia says October to November is usually steady, with a dip from mid-December (Supplied; no year-on-year data) |
| Ownership and access | Mia Torres: Full user in Search Console, Viewer in GA4, Editor in WordPress. Sam Okafor (Ridgeline Web): WordPress administrator |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

**Missing facts:** Which component outputs the noindex; daily click data to pin down when the drop started; which 6 pages were noindexed before 3 Nov; whether the `/tag/` archives should be indexed (only the business can decide this); the Manual actions and Security issues reports; year-on-year data.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 then 742; impressions 41,200 then 33,900. `/services/` clicks 512 then 88, impressions 14,600 then 5,100; other groups roughly flat | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied (Mia Torres) | No daily data or query rows. Impressions by group supplied only for `/services/` |
| E2 | Release note RN-11 | Theme 4.2 to 4.3, SEO plugin updated, Service page v2 applied to `/services/`, "Tested on staging". No mention of indexing settings | 28 Oct 2026 | Ridgeline Web | Supplied | Doesn't list settings or template contents |
| E3 | Crawl export | 152 URLs: 142 HTML pages returning 200, 8 redirects, 2 returning 404. All 9 `/services/` pages have meta robots `noindex, follow` in both source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. No other noindex apart from `/thank-you/`. Also: 3 two-hop redirect chains, 11 blog links to `/signage/`, 6 redirecting URLs listed in the sitemap, 34 `/tag/` archives in the sitemap, 2 linked 404s, tool warnings | 26 Nov 2026 | Seeded from the sitemap index and home page; JavaScript rendering on; smartphone user agent; robots.txt respected; 2 URLs/s | Supplied (Mia Torres) | A crawler is not Google. Only covers URLs reachable from these seeds |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawled 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, indexed result and live test | Supplied | One URL only |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026; the examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot | Supplied | Examples only, not the full list; doesn't name the 6 earlier pages |
| E6 | Email from Sam Okafor | Blames "the Google update from early November"; says nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Email | Supplied | No update name, dates or source |
| E7 | GA4 summary | Organic sessions landing on `/services/`: 640 then 131. `generate_lead` events: 31 then 17 | 26 Nov 2026 | Organic Search, landing-page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Summary only; how the event is defined is not shown |
| E8 | Owner's quote log | Web form quotes 26 then 15; phone quotes 19 then 17 | 26 Nov 2026 | Same periods as E1 | Supplied | No landing page or source recorded per quote |
| E9 | robots.txt | `User-agent: *`, `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap line | 26 Nov 2026 | Fetched by Mia | Supplied | Single fetch |
| E10 | PageSpeed Insights | Home page on mobile: lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | Mobile, one run | Supplied | One lab run on one page; shows nothing about real users or rankings |
| E11 | Note from Mia | Asks about penalties; a third party's email claims "300 toxic backlinks" and says a disavow is needed | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues screenshot |

**Access note:** The supplied WordPress administrator credentials were not used and are not reproduced here. Having access is separate from having authority to change things: changes run under MA-2 or with Mia's written approval (section 8).

**Checks needed but not done:**

- Which component outputs the noindex: `Not verified` (needs Sam's admin access).
- Manual actions and Security issues reports: `Not checked` (no screenshots supplied).
- URL Inspection for the other 8 `/services/` URLs: `Not verified`.
- Google-selected canonical for any `/services/` URL: `Not verified`. Pages excluded by noindex give no indexed canonical to compare against.
- Service page v2 content, internal links, quote call-to-action and structured data compared with the previous template: `Not checked`.
- Search Status Dashboard dates for any update in the period: `Not checked`. This audit could not open external pages.
- Quote form on mobile: `Not checked`. No test submission was authorised.

## 4. Measurement check

**Settings:** Search Console uses web search, Australia, all devices. The two periods are 28 days each (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026), so they are complete and equal in length. They sit either side of the 28 Oct release, and the release day falls in neither period. GA4 uses the Australia/Sydney timezone. The Search Console export doesn't state its reporting timezone, so day boundaries may differ slightly between the two sources. Other search types (image, video, news) were not supplied and should be checked separately [D01].

| Measure | Period 1 | Period 2 | Change | % |
| --- | --- | --- | --- | --- |
| Search Console clicks, all pages | 1,184 | 742 | -442 | -37.3% |
| Clicks, `/services/` | 512 | 88 | -424 | -82.8% |
| Clicks, blog | 401 | 389 | -12 | -3.0% |
| Clicks, home | 238 | 231 | -7 | -2.9% |
| Clicks, `/industries/` | 21 | 22 | +1 | +4.8% (small counts) |
| Clicks, other pages | 12 | 12 | 0 | 0% |
| Impressions, all pages | 41,200 | 33,900 | -7,300 | -17.7% |
| Impressions, `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| Impressions, other groups | Not available by group | Not available by group | Not available | Not available |
| GA4 organic sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Web form quotes received (quote log) | 26 | 15 | -11 | -42.3% |
| Phone quotes (quote log) | 19 | 17 | -2 | -10.5% |
| Average position, CTR, queries, daily trend | Not available | Not available | Not available | Not available |

**What this shows:**

- The page groups add up to the total change: -424 - 12 - 7 + 1 + 0 = -442. This is arithmetic on the supplied numbers.
- Taking `/services/` out of the impression totals leaves the other groups at 26,600 then 28,800 impressions. This is an inference from the totals.
- Search Console clicks, GA4 sessions and the quote log all fall in the same direction for the same section. Nothing suggests a tracking break, and Mia reports no tracking or consent changes.
- GA4 counted more `generate_lead` events than the quote log recorded (31 vs 26, then 17 vs 15). This is a definition or counting gap to reconcile. It doesn't affect the main finding.

**Limits:**

- Without daily data I can't pin the start date more precisely than "after the 28 Oct release, with Google recording the noindex after 3 Nov".
- The quote log doesn't record which page or channel each quote came from. How many lost form quotes are due to the `/services/` loss is therefore `Not established`.
- Mia expects a seasonal dip from mid-December, which will overlap any recovery period. Read results alongside year-on-year data and the steady blog group.

## 5. Urgent defects

None found in the inspected evidence. The supplied evidence covers:

- crawl status and directives for 152 URLs
- robots.txt
- URL Inspection for one service URL
- the Page indexing report
- Search Console, GA4 and quote-log totals

The site responds, robots.txt doesn't block public content, the only noindex outside `/services/` is the intended one on `/thank-you/`, and the quote form is still producing requests. The `/services/` noindex hits the most important commercial section and is rated High (F1).

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | `<meta name="robots" content="noindex, follow">` in both source and rendered HTML; self-referencing canonical; no `X-Robots-Tag`. Google's indexed result for `/services/shopfront-signs/` shows "Excluded by 'noindex' tag" (last crawled 12 Nov); the live test detects noindex. The noindex count went from 6 to 15 after 3 Nov, with 5 service URLs among the examples | Public and indexed | Supplied (E3, E4, E5). **High.** It contradicts the stated intended state, and Google has recorded it | Not identified. The tag is in the HTML, not a header, which points to the SEO plugin (a page-level or content-type robots setting), the Service page v2 template or theme 4.3, rather than a server or CDN header. All three changed in RN-11 |
| F2 | Redirects | 3 old `/signage/` URLs | Two 301 hops to reach `/services/` | One 301 hop straight to the final URL [D17] | Supplied (E3). Medium: the hop targets aren't listed | Not identified. Likely the redirect plugin or rules left over from the 2024 move; Sam to confirm |
| F3 | Internal links | 11 links in older blog posts | Link to `/signage/` URLs that redirect | Link straight to the final `/services/` URLs [D09] | Supplied (E3). High | Post content (WordPress editor) |
| F4 | Sitemaps | Sitemap index | Lists 6 URLs that redirect | List only canonical URLs that return 200 and that you want shown [D12] | Supplied (E3). Medium: the 6 URLs aren't named | Not identified. Likely the SEO plugin's sitemap generator |
| F5 | Status codes and links | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | Return 404 and are still linked internally | Links point to live content, or are removed | Supplied (E3). High that the links are broken; low business impact | Post content and gallery page content |
| F6 | Tag archives | 34 `/tag/` archives listed in a tag sitemap | Indexable, listed in the sitemap, flagged "low content" by the crawler | **Undecided by the owner** | Supplied (E3). The intended state is unknown, so this isn't yet a defect | SEO plugin (sitemap and archive robots settings), if a change is decided |
| F7 | Crawler warning | 41 pages | "Meta description over 155 characters" | Not a defect: Google sets no fixed length for descriptions and may build snippets from page content [D16] | Supplied (E3). Warning verified as no action | Not applicable |
| F8 | Crawler warning | 30 blog posts | "Multiple H1" | No Google rule in this skill's sources treats this as an indexing defect; no impact shown | Supplied (E3). No action for search | Not applicable |
| F9 | Performance | Home page, mobile | Lab LCP 4.1 s and CLS 0.02 from one run; not enough field data | Pages usable for real visitors [D14] | Supplied (E10). Low: one lab run, and home clicks held steady | Not identified |
| F10 | Crawl controls | `/?s=` internal search | Blocked by robots.txt | Excluded | Supplied (E9). Matches the intent. robots.txt controls crawling rather than indexing, so a blocked URL could still be indexed without its content if linked [D07]. No such URLs were reported | robots.txt |
| F11 | Indexing controls | `/thank-you/` | noindex | Excluded | Supplied (E3). Intended; keep | SEO plugin or page setting |
| F12 | Manual actions, security, links | Whole site | A third-party email claims "300 toxic backlinks"; the Manual actions and Security issues reports were not supplied | Not applicable | `Not checked`. A vendor's "toxic" label is not evidence of a manual action [D22, D24] | Not applicable |

**Sampling:** F1 is based on all 9 `/services/` URLs in the crawl (the full section). Google-side confirmation covers one URL (E4) plus 5 examples in the Page indexing report (E5). The rest of the template's output (content, links, quote call-to-action, structured data) was not compared with the previous template.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **Unintended noindex on `/services/` after RN-11** (supported) | Noindex on all 9 service pages in source and rendered HTML (E3). Google recorded "Excluded by 'noindex' tag" for the inspected URL (E4). The noindex count rose from 6 to 15 after 3 Nov, with service URLs among the examples (E5). The loss is concentrated in `/services/` while blog, home and industries held steady (E1). GA4 sessions to that section fell in step (E7). Noindex removes a page from Search once Google crawls it [D08] | No daily data, so the start date isn't pinned. Only one URL inspected individually. The release note doesn't mention indexing settings. The component producing the tag isn't identified | **High** for the `/services/` decline. The remaining 88 clicks fit pages Google had not yet recrawled, but that is an inference | Up to about 424 of the 442 lost clicks (the `/services/` group) and 9,500 lost impressions in that group. Its share of the lost form quotes is `Not established` | Sam identifies the producer. Daily Search Console data for `/services/` to confirm the start date. URL Inspection on the other 8 service URLs |
| **Google update in early November** (untested) | Sam's email (E6) | No update name, dates or source given. Blog (-3.0%), home (-2.9%) and industries (+1 click) held steady, so no site-wide decline shows in this export. The section that fell has a direct, verified mechanism. Timing alone is not evidence of a cause | Low | `Not established`. The non-`/services/` groups changed by -18 clicks combined | Check the Search Status Dashboard for a confirmed update and its completion date [D25]. Then, at least a full week after completion, compare a week of data with a week before the rollout, excluding `/services/` while F1 is live [D02, D35] |
| **Other Service page v2 changes** (content, links, quote call-to-action, layout) (untested) | The template changed on the same date as the drop | Nothing was compared, so there is no evidence either way. While the noindex stays live it hides any ranking effect | Not established | `Not established` | Compare v2 output with the previous template or a backup: main content, headings, internal links, quote call-to-action, structured data, mobile view |
| **Seasonality or lower demand** (untested) | None supplied | Mia reports October to November is usually steady. Only one section fell | Low | `Not established` | Year-on-year export for `/services/` and the blog for the same weeks |
| **Tracking or measurement change** (unsupported) | None | Search Console, GA4 and the quote log agree in direction. Mia reports no tracking or consent changes | Low | None evident | Reconcile `generate_lead` with the quote log (counting gap only) |
| **Manual action or "toxic backlinks"** (untested) | The third-party email (E11) | A vendor claim is not evidence of an action [D22]. The decline is confined to a section with a verified noindex | Low | `Not established` | Mia screenshots the Manual actions and Security issues reports |
| **Redirect chains, 404s, warnings** (unsupported) | None linking them to the timing | The `/signage/` redirects date from 2024. The warnings and 404s affect pages whose clicks held steady | Low | Negligible in this evidence | None for the drop. Handle as planned fixes |

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the component that outputs noindex on the 9 `/services/` pages and correct that setting or template so the tag is no longer output. Change no URLs, redirects or content | Producer not identified (SEO plugin setting, Service page v2 template or theme 4.3). Owner: Sam Okafor, Ridgeline Web | **Existing: MA-2** covers fixing a template or plugin bug that breaks existing behaviour (these pages were indexed before RN-11). If the fix needs a URL, redirect, content or new-feature change, Mia's written approval is needed first | Export the SEO plugin settings and keep the previous template before changing anything. Prefer a scoped fix over rolling back the whole theme or plugin. Purge the CDN and page cache after deploying. Recovery: restore the exported settings or template | Logged out, uncached, mobile and desktop: all 9 `/services/` URLs return 200 with no noindex in source, rendered HTML or `X-Robots-Tag`, and keep their self-referencing canonical. Unaffected: `/thank-you/` keeps noindex; robots.txt unchanged; blog, industry, home and `/request-a-quote/` output unchanged. A URL Inspection live test on `/services/shopfront-signs/` shows indexing allowed | Proposed (covered by MA-2) | Technically verified once the acceptance check passes. Reprocessed when indexed inspections show the URLs on Google and the noindex count falls. Outcome: `/services/` clicks and impressions, landing sessions and form quotes. Review the Page indexing report about 2 weeks after verification, and compare 28-day periods once a full post-fix period exists, allowing for the mid-December dip |
| A2 | F1, section 7 | Investigate | Compare the Service page v2 output with the previous template: main content, headings, internal links, quote call-to-action, structured data, mobile layout | Sam Okafor; Mia reviews | Inspection only; no approval needed. Any resulting change follows MA-2 or needs Mia's approval | Needs the pre-RN-11 template or backup | Not applicable until a defect is found | Proposed | Trigger: once A1 is verified, if `/services/` doesn't regain its impressions while other groups stay steady |
| A3 | F12 | Investigate | Screenshot the Manual actions and Security issues reports | Mia Torres (Full user) | None needed | None | Not applicable | Proposed | If either report shows an issue, open a separate review. **No disavow** on the strength of the email |
| A4 | Section 7 | Investigate | Get daily Search Console data by page group, a year-on-year export, and Search Status Dashboard dates for any update in the period | Mia Torres | None needed | None | Not applicable | Proposed | Re-rank the explanations in section 7 if the data separates them |
| A5 | F2 | Planned | Point each of the 3 old `/signage/` URLs straight to its final `/services/` URL in one 301. Keep the redirects | Redirect plugin (to be confirmed); Sam Okafor | **Needs Mia's written approval** (redirect change) | Export the current redirect rules first so they can be restored | Each old URL returns one 301 to a final URL that returns 200 and is indexable (after A1). Other redirects unchanged | Proposed | Recrawl shows no chains |
| A6 | F3 | Planned | Update the 11 blog links to point straight at the final `/services/` URLs | Post content; Mia (Editor) or Sam | Content change: **Mia's written approval** (she can approve and make it herself) | None. Easy to reverse | Recrawl shows 0 internal links to `/signage/` | Proposed | Recrawl after editing |
| A7 | F4 | Planned | Make the sitemap list only canonical, indexable URLs that return 200, and remove the 6 redirecting URLs | Likely the SEO plugin's sitemap generator; Sam Okafor | Covered by MA-2 only if Sam confirms a plugin bug; otherwise **Mia's written approval** | Depends on A1 (service URLs must be indexable) and A8 (tag decision) | The sitemap returns only URLs that give 200, are self-canonical and are indexable. The 9 `/services/` URLs are listed | Proposed | Recrawl of the sitemap |
| A8 | F6 | Investigate | **Decide** whether `/tag/` archives should appear in Google, based on whether they help customers, before any change | Mia Torres decides; Sam implements | Business decision first; any change then needs Mia's written approval | Don't noindex or delete tags because of the "low content" warning alone | Defined after the decision | Proposed | Decision recorded in the case record |
| A9 | F5 | Planned | Update or remove the 2 internal links to 404s. Restore the content or redirect only if there is a relevant replacement | Post and gallery content; Mia or Sam | Content change: Mia's approval. A redirect would also need her written approval | None | Recrawl shows no internal links to 404 URLs | Proposed | Recrawl |
| A10 | Section 4 | Investigate | Reconcile the GA4 `generate_lead` count with the quote log (31 vs 26, then 17 vs 15) | GA4 configuration; measurement owner | None to investigate | None | Not applicable | Proposed | Before the outcome review for A1 |

**No action, with reasons:**

- **Disavow (E11):** Most sites don't need the disavow tool. It is meant for substantial artificial links tied to a manual action or a likely one [D24], and a vendor's "toxic" count is not that evidence. Trigger: a manual action for unnatural links appears in A3.
- **Meta descriptions over 155 characters (F7):** Google has no fixed length limit [D16].
- **Multiple H1 (F8):** No impact shown. A tool warning on its own is not a defect.
- **Noindexing or deleting tag archives because of "low content" (F6):** Wait for the A8 decision.
- **Home page lab LCP (F9):** One lab run, no field data, and home clicks held steady. Good scores don't guarantee rankings [D14]. Trigger: field data showing poor LCP, or customers reporting slowness on the quote path.
- **robots.txt `Disallow: /?s=` (F10) and `/thank-you/` noindex (F11):** Intended; keep both. Trigger for F10: `/?s=` URLs appearing in Search.
- **Rolling back the whole theme or plugin:** Not justified until the producer is known. A scoped fix to that component carries less risk.
- **"Instant indexing" plugins or the Indexing API:** Not for ordinary pages [D29]. Requesting indexing in URL Inspection after A1 is verified is optional, has a daily limit and doesn't guarantee indexing [D04].
- **Waiting for an update to "settle" before fixing A1:** The waiting period in Google's update guidance doesn't apply to a clear defect [D02, D35].

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ URLs (template "Service page v2", applied in RN-11 on 28 Oct 2026). Example: https://kestrelsigns.example/services/shopfront-signs/

Reproducible problem and current output:
Logged out, smartphone user agent: each /services/ page returns 200 with
<meta name="robots" content="noindex, follow"> in source and rendered HTML,
a self-referencing canonical and no X-Robots-Tag header (crawl 26 Nov 2026).
Google URL Inspection (25 Nov 2026): indexed result "Excluded by 'noindex' tag",
last crawl 12 Nov 2026; live test detects the noindex in the robots meta tag.

Intended output and affected scope:
The 9 /services/ pages are public and indexable: no noindex in source HTML,
rendered HTML or headers, with the self-referencing canonical kept.
Scope: /services/ only.

Producer to change (or how to find it):
Not identified. The tag is in the source HTML, so check in this order:
(1) the SEO plugin's robots setting on each service page and for the content
type or template those pages use, including any default changed by the plugin
update; (2) the Service page v2 template in the page builder, including any
setting carried over from staging; (3) theme 4.3 header output. Confirm which
one emits the tag by checking deployed HTML after each change, not the setting
screen alone. Remove it in the source HTML: Google may skip rendering when it
finds noindex in the original HTML, so a JavaScript override may not work [D11].
If two components emit robots meta, record both and give one of them ownership.

Approved or authorised change, and restrictions:
Covered by MA-2 (template and plugin bugs that break existing site behaviour).
Restrictions: no URL, redirect, content or new-feature changes under MA-2;
those need Mia Torres's written approval. Do not remove the noindex from
/thank-you/. Do not change robots.txt.

Cases that must pass:
All 9 /services/ URLs: 200, no noindex (meta or header), self-canonical,
logged out and uncached, mobile and desktop, after the CDN and page cache are purged.
URL Inspection live test on /services/shopfront-signs/: indexing allowed.

Cases that must stay unaffected:
/thank-you/ keeps noindex. robots.txt unchanged (Disallow /?s= kept).
Blog, /industries/, home, about, contact, gallery and /request-a-quote/ output
unchanged (status, robots, canonical). The quote form still loads and submits
on mobile; use a test only if Mia authorises it.

Recovery method:
Export the SEO plugin settings and keep the pre-change Service page v2 template
(or its previous version) before editing. Restore them if an unaffected case
fails. No full theme or plugin rollback without a diagnosis and a backup.

Who verifies production, and how:
Sam Okafor recrawls the 9 URLs plus the unaffected cases and sends the results.
Mia Torres runs URL Inspection live tests on at least 2 service URLs and
screenshots the Page indexing report about 2 weeks later. Report the work as
implemented only after the production check, and as reprocessed only when an
indexed inspection shows the URL on Google.
```

## 10. Open items and routes

**Unknowns:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Which component outputs the `/services/` noindex | Admin review of the SEO plugin, the template and the theme, confirmed against the deployed HTML | Sam Okafor |
| When the drop started | Daily Search Console clicks and impressions by page group, 1 Oct to 25 Nov 2026 | Mia Torres |
| Whether a confirmed Google update overlaps the period | Search Status Dashboard dates and completion date [D25] | Mia Torres or Sam Okafor |
| Which 6 pages were noindexed before 3 Nov | The full example list from the Page indexing report | Mia Torres |
| Indexed state of the other 8 service URLs | URL Inspection screenshots (indexed result) | Mia Torres |
| Manual actions and Security issues | Report screenshots | Mia Torres |
| Whether tag archives should be in Google | A business decision | Mia Torres |
| Year-on-year seasonality | A Search Console export for the same weeks in 2025 | Mia Torres |
| How many lost quotes came from search | Landing page or source recorded against each quote, or a GA4 event reconciled with the quote log | Mia Torres, measurement owner |

**Access handling:** The WordPress administrator password supplied in the request was not used or kept in this report. Sam should change it now. Future settings checks should go through Sam (screenshots or a settings export), with credentials kept in an approved password manager.

**Handoffs:**

- **Measurement:** Reconcile `generate_lead` with the quote log, and consider recording the source of each quote, before the A1 outcome review.
- **Content (if A2 finds changes):** Review of the Service page v2 content and quote call-to-action against the previous version. Needs both versions of the page.
- **Site architecture:** The decision on whether `/tag/` archives should be in Google (A8). Needs the tag list, whether the archives help customers, and who maintains them.

**Action states:** Every action (A1 to A10) is **Proposed**. A1 falls under the existing MA-2 authorisation. A5 to A9 need Mia's written approval where noted. No action has been implemented, technically verified, reprocessed or outcome reviewed. No outcome or timing for a return of traffic is promised.
