# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

Mia, I can't confirm this was a Google update, and the supplied evidence points somewhere else. All 9 `/services/` pages now carry `noindex`, and Google's own URL Inspection reports the sampled service page as "URL is not on Google" because of it. The `/services/` section accounts for 424 of the 442 clicks lost (about 96%), while the blog, home page and industry pages held steady. The first fix is for Ridgeline Web to find what is adding the `noindex` to the "Service page v2" template output and remove it at the source. Then check production and confirm in Search Console that indexing is allowed.

For your boss, in plain terms: after the 28 October site update, the service pages started telling Google not to show them, and Google stopped showing them. A Google update has not been ruled out as a smaller factor, but there is no dated evidence for one yet. Its effect on the service pages can't be judged until those pages are back in Google's index.

- **Site and scope:** `https://kestrelsigns.example/`. Main scope is the 9 `/services/` pages on the "Service page v2" template. The rest of the crawled site (about 140 published URLs) was reviewed for blocking defects using the supplied crawl.
- **Audit date:** 2 Dec 2026. **Evidence cut-off:** 26 Nov 2026 (case record CR-04 and evidence E1 to E11).
- **Evidence basis:** a supplied Search Console Performance export, URL Inspection and Page indexing screenshots, a crawl export, GA4 and quote-log summaries, robots.txt, one PageSpeed Insights run, the release note and emails. I didn't open, fetch or render any page or account myself.
- **Main limitation:** I couldn't check anything independently, so every finding rests on supplied evidence. There were no daily or query-level Search Console data, no Manual actions or Security issues screenshots, and the quote form path was not inspected.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Detail |
| --- | --- |
| Site | `https://kestrelsigns.example/`: WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN |
| Business and market | Kestrel Signs, a sign maker in Newcastle, NSW, serving businesses in the Hunter region |
| URLs in scope | 9 service pages under `/services/` (main). For the comparator and defect review: home, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery, `/request-a-quote/`, `/tag/` archives |
| Objective and customer action | Quote requests through the `/request-a-quote/` form, and phone calls from Hunter businesses |
| Symptom | Google traffic down "since the end of October" (reported by Mia Torres, 26 Nov 2026). E1: clicks 1,184 to 742 when 30 Sep to 27 Oct 2026 is compared with 29 Oct to 25 Nov 2026. Exact onset date: `Not available` (no daily data) |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** ("We've never decided whether those should be in Google") |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages. In 2024, service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in Oct or Nov 2026. Mia says Oct to Nov is usually steady, with a dip from mid-December |
| Access | Mia Torres: Search Console Full user, GA4 viewer, WordPress Editor. Sam Okafor (Ridgeline Web): WordPress administrator |
| Authority | MA-2 (1 Jul 2026) lets Ridgeline Web fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval |

**Missing facts:**
- The exact onset date, from daily data.
- Whether the `noindex` was present before 28 Oct, from a pre-release backup or staging comparison.
- Which component outputs the `noindex`.
- Which 6 sitemap URLs redirect.
- What the 6 pages excluded by noindex before 3 Nov were.
- A dated source for the update Sam mentions.
- The state of the Manual actions and Security issues reports.
- Whether the quote form works on the new template.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Search Console Performance export | Clicks 1,184 to 742. Impressions 41,200 to 33,900. `/services/` clicks 512 to 88, impressions 14,600 to 5,100. Other groups stable | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path. Supplied by Mia | Supplied | No daily or query rows. No impressions by group outside `/services/`. Export timezone not stated. Other search types not supplied |
| E2 | Release note RN-11 | Theme, SEO plugin and new Service page v2 template. "Tested on staging." Indexing settings not mentioned | 28 Oct 2026 | Written by Ridgeline Web | Supplied | Doesn't list the settings or template output that changed. Staging tests don't certify production |
| E3 | Crawl export | 152 URLs. All 9 `/services/` pages return 200 with `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. The only other noindex is on `/thank-you/`. 3 two-hop redirect chains, 11 blog links to `/signage/`, 6 redirecting URLs in the sitemap, a tag sitemap with 34 `/tag/` URLs, 2 404s, tool warnings | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs/s. Supplied by Mia | Supplied | A crawler isn't Google. Misses URLs not linked or listed. Robots-blocked URLs not crawled. CDN variant and user state not stated |
| E4 | URL Inspection, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawl 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag" | 25 Nov 2026 | Screenshots, both indexed result and live test. Supplied by Mia | Supplied | One URL of 9 |
| E5 | Page indexing report | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. Examples include 5 `/services/` URLs | 25 Nov 2026 | Screenshot. Supplied by Mia | Supplied | Example list is partial. The 6 earlier pages are not identified |
| E6 | Email from Sam Okafor | Says it is "the Google update from early November" and that nothing on Ridgeline's side would affect rankings | 24 Nov 2026 | Email | Supplied | No dates or source for the update. Forum discussion isn't corroboration |
| E7 | GA4 summary | Organic Search sessions landing on `/services/` 640 to 131. Quote form `generate_lead` events 31 to 17 | 26 Nov 2026 | Organic Search, landing page groups, Australia/Sydney timezone, same periods as E1 | Supplied | Covers all organic search engines, not only Google. Event definition and de-duplication not supplied |
| E8 | Owner's quote log | Web form quote requests 26 to 15. Phone quotes 19 to 17 | 26 Nov 2026 | Same periods as E1 | Supplied | Source or channel of each quote not recorded in the supplied summary |
| E9 | robots.txt | `Disallow: /wp-admin/`, `Allow: /wp-admin/admin-ajax.php`, `Disallow: /?s=`, sitemap index declared | 26 Nov 2026 | Fetched by Mia | Supplied | One fetch. CDN variants not checked |
| E10 | PageSpeed Insights, mobile, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data | 26 Nov 2026 | One lab run, mobile | Supplied | One run on one page. Network and cache conditions not stated |
| E11 | Note from Mia | Asks about penalties. Received a "300 toxic backlinks, need a disavow" email | 26 Nov 2026 | Note | Supplied | No Manual actions or Security issues evidence supplied |

**Needed checks that are `Not verified` or `Not checked`:**

- **Manual actions and Security issues reports:** `Not checked`, because no screenshot was supplied.
- **The other 8 `/services/` URLs in URL Inspection:** `Not verified`. Only `/services/shopfront-signs/` was supplied.
- **Whether the `noindex` existed before 28 Oct 2026:** `Not verified`. No pre-release snapshot was supplied.
- **The component producing the `noindex`:** `Not verified`. No template, SEO plugin or theme settings were supplied.
- **The quote path on the Service page v2 template:** `Not verified`. That covers the call-to-action links to `/request-a-quote/`, form submission, storage and delivery. The crawl doesn't test forms.
- **The Google-selected canonical for any service page:** `Not verified`. The pages aren't indexed.
- **Search Status Dashboard entries for Oct and Nov 2026 [D25]:** `Not checked`. No web access in this audit, and Sam gave no date.
- **Whether the 9 `/services/` URLs are in the sitemap:** `Not verified`. The crawl summary doesn't say.
- **CDN or cached variants of the service pages:** `Not verified`.

## 4. Measurement check

**Settings used:**
- **Search Console (E1):** web search only, Australia, all devices, grouped by page path. Two complete periods of 28 days each (30 Sep to 27 Oct and 29 Oct to 25 Nov 2026). Each period has the same weekday mix, and they sit either side of the 28 Oct release, which is excluded.
- **GA4 (E7):** Organic Search, Australia/Sydney timezone, same periods.
- **Quote log (E8):** same periods.

The Search Console export's timezone isn't stated, so day boundaries may not match GA4 exactly. With 28-day periods, this doesn't change the conclusions.

**Search Console clicks (E1, Supplied):**

| Page group | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | % change |
| --- | --- | --- | --- | --- |
| `/services/` | 512 | 88 | -424 | -82.8% |
| Blog | 401 | 389 | -12 | -3.0% |
| Home | 238 | 231 | -7 | -2.9% |
| `/industries/` | 21 | 22 | +1 | +4.8% (small count) |
| Other pages | 12 | 12 | 0 | 0% |
| **Total** | **1,184** | **742** | **-442** | **-37.3%** |
| All except `/services/` (derived) | 672 | 654 | -18 | -2.7% |

The group rows add up to the stated totals.

**Search Console impressions (E1, Supplied):**

| Page group | 30 Sep to 27 Oct | 29 Oct to 25 Nov | Change | % change |
| --- | --- | --- | --- | --- |
| `/services/` | 14,600 | 5,100 | -9,500 | -65.1% |
| All except `/services/` (derived) | 26,600 | 28,800 | +2,200 | +8.3% |
| **Total** | **41,200** | **33,900** | **-7,300** | **-17.7%** |

Impressions for each other group: `Not available`.

**GA4 and business records (E7 and E8, Supplied):**

| Measure | Period 1 | Period 2 | Change | % change |
| --- | --- | --- | --- | --- |
| GA4 Organic Search sessions landing on `/services/` | 640 | 131 | -509 | -79.5% |
| GA4 quote form `generate_lead` events | 31 | 17 | -14 | -45.2% |
| Quote log: web form quote requests | 26 | 15 | -11 | -42.3% |
| Quote log: phone quotes | 19 | 17 | -2 | -10.5% |
| Quote log: all quotes | 45 | 32 | -13 | -28.9% |

**What this shows:**
- **The loss is concentrated, not site-wide.** Clicks and impressions both fell sharply in `/services/` only. The rest of the site is the unaffected comparator. Its clicks held steady and its impressions rose.
- **The measures are kept separate.** Search Console clicks (Google only), GA4 sessions (all organic search engines), `generate_lead` events and logged quotes measure different things and aren't expected to match. GA4 events exceed logged web quotes in both periods (31 vs 26, 17 vs 15). That could come from the event definition, duplicate firing, spam or test submissions, or quotes logged under another source. Investigate before calling either source wrong.
- **The fall in sessions isn't a tracking artefact.** Search Console clicks, which GA4 tagging doesn't affect, fell by a similar proportion.

**Gaps that limit conclusions:**
- **No daily data**, so the onset date and the pace of decline can't be confirmed.
- **No query rows**, so I can't separate the services decline into query groups.
- **No year-on-year comparison**, so seasonality rests on Mia's account.
- **Image and other search types** weren't supplied, so they can't be checked separately [D01].
- **Last days may be incomplete.** The second period ends the day before the export, so its last days could still be filling in (`Not verified`).

## 5. Urgent defects

None found in the inspected evidence. The supplied evidence covered:
- the crawl of 152 URLs seeded from the sitemap index and home page
- robots.txt
- URL Inspection for one service page
- the Page indexing report summary
- Performance, GA4 and quote-log summaries.

There is no sign of an outage, a security incident, or a site-wide noindex, crawl block or redirect. Web form quotes are still arriving (15 in the second period), so there is no evidence that the main enquiry path is fully broken. The quote path itself was `Not verified` (see A2).

The `/services/` noindex is a section-level defect. It is rated **High** under this skill's operating priorities and is the first action in section 8.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages (Service page v2 template) | 200 status with `<meta name="robots" content="noindex, follow">` in source and rendered HTML; no `X-Robots-Tag`; self-referencing canonical (E3). Google: "Excluded by 'noindex' tag", live test "Indexing allowed? No" for `/services/shopfront-signs/` (E4). Noindex exclusions rose from 6 to 15 after 3 Nov, with 5 `/services/` examples (E5) | Public and indexed, with no blocking directive | Supplied (E3, E4, E5). **High** confidence the defect exists on all 9 pages in the crawl and on the inspected URL. The other 8 URLs in URL Inspection: `Not verified` | `Producer not identified`. Candidates, all changed in RN-11: the Service page v2 template or its page-level settings, the updated SEO plugin's settings or defaults for these pages, theme 4.3, or a staging-only setting carried into production. **Inference:** the noindex only appears on the 9 pages that received the new template, which points to RN-11, but only the before-and-after output can confirm it |
| F2 | Customer path | Quote calls to action on Service page v2, `/request-a-quote/` form | Not inspected. Web form quotes fell from 26 to 15 (E8), in line with lost service-page traffic | Every service page links to a working quote form, and submissions reach the business | `Not verified`. No defect shown | `Producer not identified` (page builder template and form) |
| F3 | Redirects | 3 old `/signage/` URLs | Two 301 hops each to their `/services/` destination (E3). The destinations are currently noindexed (F1) | One hop to the final, indexable `/services/` URL | Supplied (E3). **High** for the chains. Impact low: **Google guidance [D06]** says Google's crawlers follow up to 10 hops, and **[D17]** advises redirecting old URLs straight to their final destination | Redirect plugin, server or CDN rule: `Producer not identified` |
| F4 | Internal links | 11 links in older blog posts | Point to `/signage/` URLs that redirect | Links point directly to the final `/services/` URLs | Supplied (E3). **High** for the defect, low impact | Blog post content (WordPress editor) |
| F5 | Sitemaps | 6 URLs in the sitemap | They redirect (E3). Which 6: `Not available` | **Google guidance [D12]:** list the canonical URLs you want shown in results | Supplied (E3). **Medium**: the URLs aren't identified | Sitemap generator, probably the SEO plugin: `Producer not identified` |
| F6 | Status codes | Old brochure PDF (linked from one 2023 post); `/gallery/vehicle-wraps-2022/` (linked from the gallery page) | 404 (E3) | A working link to current content, or the link removed if the content has retired | Supplied (E3). **High** for the broken links, low SEO impact. The gallery link is visible to customers | Post content and gallery page content |
| F7 | Indexing controls, intended state | 34 `/tag/` archives listed in a tag sitemap | Listed in the sitemap. Crawler warns "low content" (E3) | **Undecided** by the owner | Supplied (E3). Not a defect until an intended state is set. The warning is a lead only | SEO plugin sitemap and archive settings: `Producer not identified` |
| F8 | Crawl controls | `/?s=` internal search | Disallowed in robots.txt (E9) | Excluded | Supplied (E9). Matches intent. **Google guidance [D07, D08]:** robots.txt controls crawling, not indexing, and a blocked URL can still be indexed without its content if linked. No evidence of that here | robots.txt (producer not identified: host, CMS or plugin) |
| F9 | Indexing controls | `/thank-you/` | `noindex` (E3) | Excluded | Supplied (E3). As intended: keep unchanged | Not needed |
| F10 | Tool warning | 41 pages, "meta description over 155 characters" | Warning only | Not applicable | Supplied (E3). Not a defect: **Google guidance [D16]** says snippets may come from page content or the description, and there's no fixed length limit | Not needed |
| F11 | Tool warning | 30 blog posts, "multiple H1" | Warning only. Blog clicks stable (-3.0%) | Not applicable | Supplied (E3). No evidence of a search or customer impact in this case | Not needed |
| F12 | Performance | Home page, mobile | One lab run: LCP 4.1 s, CLS 0.02. No field data (E10) | Pages load and work well for real visitors | Supplied (E10). **Low**: one lab run on one page. **Google guidance [D14]:** Core Web Vitals are used by ranking systems, but good scores don't guarantee rankings. Home clicks are stable | `Producer not identified` |
| F13 | Spam and policy signals | Whole site | "300 toxic backlinks" email (E11). No Manual actions or Security issues evidence | Not applicable | Manual actions and Security issues: `Not checked`. The email isn't evidence of an action | Not applicable |

The sample was the whole crawled set (152 URLs) for directives, status codes and redirects, under the E3 settings. Google-side evidence covers one inspected service URL plus the report-level summary in E5.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Unintended `noindex` on the 9 `/services/` pages, live since around the RN-11 release (F1) | **Direct:** noindex on all 9 pages (E3). Google excludes the inspected page for noindex (E4). Noindex exclusions rose by 9 after 3 Nov, with service examples (E5). Clicks and impressions fell almost entirely in `/services/` (E1). GA4 service sessions fell 79.5% (E7). **Context:** the pages earned 512 clicks before the release, and the only October change (RN-11) touched exactly these pages | The other 8 URLs aren't inspected in URL Inspection. The noindex isn't yet shown to be absent before 28 Oct. Without daily data, the onset can't be dated exactly | **Supported, High** for the mechanism (Google reports exclusion by noindex). Medium on attributing it to RN-11 until before-and-after output is compared | Most of the loss. `/services/` accounts for 424 of 442 net clicks lost and 9,500 lost impressions. The exact share is `Not established` without daily data | Ridgeline compares pre-release and current service-page output. Mia runs URL Inspection on all 9 service URLs. Supply daily Performance data for `/services/` |
| A Google update in early November (E6) | Sam's email. A drop after late October | No date, name or source supplied. Search Status Dashboard `Not checked`. The unaffected comparators (blog, home, industries) held steady, and impressions outside `/services/` rose 8.3%. The affected section is the one that changed on 28 Oct and is excluded by noindex | **Unsupported** by the supplied evidence. Low. Timing alone doesn't establish a cause | `Not established`. It can't be assessed for `/services/` while those pages are excluded from the index | Sam supplies the update's name and dates. Check the Search Status Dashboard for confirmed updates [D25]. After the service pages are indexed again, and at least a full week after any confirmed update completes, compare `/services/` impressions and positions on comparable queries with the pre-release baseline [D02, D35] |
| Other output changes in Service page v2 (titles, main content, internal links, structured data, calls to action) | The template was replaced on all 9 pages on 28 Oct (E2) | No evidence of any such change was supplied | **Untested** | `Not established`. It may matter after reindexing | Ridgeline compares source and rendered output, old against new, for title, canonical, main content, links, structured data and the quote call to action |
| Seasonal or demand change | None | Mia says Oct to Nov is usually steady. The rest of the site was stable. A demand shift wouldn't usually remove a section's impressions while related pages grow | **Unsupported**. Low | `Not established` | Year-on-year Performance data for the same periods, if available |
| Manual action, security issue or harmful links (E11) | None. A vendor's "toxic backlinks" email isn't evidence of an action | The loss is confined to one section, and Google reports a noindex reason for the inspected page | **Untested** (reports `Not checked`). Low | `Not established` | Mia screenshots the Manual actions and Security issues reports. Don't disavow from the email alone [D24] |
| Tracking or measurement change | None. No tracking or consent changes were recorded | Search Console clicks, which GA4 tagging doesn't affect, fell in the same section | **Unsupported** | None of the Search Console loss | No further check for the traffic drop |
| 2024 redirects, internal links to `/signage/`, 404s | They exist (E3) | Unchanged since well before the drop, and not on the affected pages' own status | **Unsupported** as a cause | None evidenced | None for the drop. Handle as Planned work |

**Quote requests:** web form quotes fell 42.3% and phone quotes fell 10.5%.
- **Supported inference (Medium):** fewer service-page visits mean fewer form quotes, because service pages lead to the quote form.
- **Untested:** whether the new template changed or broke the quote call to action or the form (A2).
- **`Not established`:** the share of the quote fall due to lost traffic. The quote log doesn't record the source of each quote.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find the component that outputs `noindex` on the 9 `/services/` pages and correct it at that source, so the server HTML no longer carries it. Don't change URLs, redirects or content | Producer to identify: Service page v2 template, SEO plugin settings or defaults, theme 4.3 or a leftover staging setting. Owner: Ridgeline Web (Sam Okafor) | **Existing: MA-2** covers fixing "template and plugin bugs that break existing site behaviour". The pages were indexable and earning clicks before the release. If the fix needs a URL, redirect, content or new-feature change, Mia's written approval is needed for that part | Before changing anything, export the current template and SEO plugin configuration. Keep the previous template version for recovery. Prefer a scoped repair to a full rollback of RN-11 | All 9 `/services/` URLs (logged out, through the CDN, after a cache purge): 200, no `noindex` in source or rendered HTML, no `X-Robots-Tag` noindex, self-referencing canonical unchanged. **Must stay unaffected:** `/thank-you/` keeps `noindex`; robots.txt unchanged; blog, home, industry and quote pages unchanged. Mia then runs a URL Inspection live test on each service URL and records "Indexing allowed? Yes" | Proposed | Search Console clicks and impressions for `/services/` against the 30 Sep to 27 Oct baseline. Indexed URL Inspection results for the 9 pages. Quote log. First review when indexed inspections show the pages back on Google, then after a full 28-day period |
| A2 | F2 | Investigate | Check that every service page links to `/request-a-quote/` and that a submission is stored and reaches the business. Reconcile `generate_lead` events with the quote log | Page builder template and form: `Producer not identified`. Owners: Ridgeline Web for the check, Mia for business records | A test submission needs Mia's authorisation and must be clearly marked as a test. Read-only checks need no approval | None | One authorised test from a service page reaches the quote inbox and log. Each service page's quote link resolves to the form with a 200 response | Proposed | Web form quotes per period, with source where recorded. If the path is broken, it becomes Urgent: report it to Ridgeline immediately |
| A3 | F13 | Investigate | Screenshot the Manual actions and Security issues reports. Take no disavow action | Search Console. Owner: Mia (Full user) | None needed (read-only) | None | Not applicable | Proposed | If either report shows an issue, re-open this audit with that evidence |
| A4 | Explanation 3 | Investigate | Compare old and new service-page output (title, canonical, main content, internal links, structured data, quote call to action) using a pre-release backup or staging copy | Ridgeline Web | None needed (read-only) | Needs a pre-release backup or the previous template | Not applicable | Proposed | Any regression found becomes its own action with an acceptance check |
| A5 | Explanation 2 | Investigate | Get the update's name and dates from Sam. Check the Search Status Dashboard [D25]. Defer judging any update effect until the service pages are indexed again | Sam Okafor (source), Mia (records) | None needed | Depends on A1 being technically verified and the pages being reprocessed | Not applicable | Proposed | `/services/` impressions and positions on comparable queries, at least a full week after any confirmed update completes [D02, D35] |
| A6 | F3 | Planned | Point the 3 old `/signage/` URLs straight to their final `/services/` URLs in one hop. Keep the redirects in place [D17] | Redirect plugin, server or CDN: `Producer not identified`. Owner: Ridgeline Web | **Needs Mia's written approval** (redirect change) | Export the current redirect rules first. Best done after A1, so the destinations are indexable | Each of the 3 sources returns one 301 to its final URL, which returns 200 and is indexable. **Must stay unaffected:** all other redirects | Proposed | Crawl shows no chains. No outcome promise |
| A7 | F4 | Planned | Update the 11 blog links to the final `/services/` URLs | Blog post content. Owner: Mia (WordPress Editor) or Ridgeline | **Needs Mia's written approval** if Ridgeline does it (content change). Mia can make the edits herself | Keep the `/signage/` redirects | Recrawl shows 0 internal links to `/signage/` | Proposed | Recrawl |
| A8 | F5 | Planned | Identify the 6 redirecting sitemap URLs and fix the generator rule or source, so the sitemap lists only canonical, indexable URLs. After A1, confirm the 9 service URLs are listed | SEO plugin sitemap (to confirm). Owner: Ridgeline Web | MA-2 if it turns out to be a plugin bug. Otherwise Mia's written approval | After A1 | Sitemap contains no redirecting, noindexed or 404 URLs, and includes the 9 service URLs | Proposed | Recrawl |
| A9 | F6 | Planned | For each 404: link to a current relevant page, restore the file, or remove the link. Don't redirect it to the home page [D17] | Post and gallery content. Owner: Mia or Ridgeline | Mia's written approval for any redirect or content change by Ridgeline | None | Recrawl shows no internal links to 404 URLs | Proposed | Recrawl |
| A10 | F7 | Investigate | Mia decides the intended state of `/tag/` archives, based on whether they help visitors and their Search Console clicks and impressions. Don't noindex or delete because of the "low content" warning | Decision: Mia. Implementation later: Ridgeline | The decision is Mia's. Any change needs her written approval | Changes only after the decision | Set when the decision is made | Proposed | Search Console data for `/tag/` URLs |
| A11 | F12 | Investigate | Repeat mobile lab tests on the home page, one service page and `/request-a-quote/`, recording network and cache conditions. Act only on a consistent, user-facing problem | Ridgeline Web | None needed for testing | Test forms, menus and layout before and after any optimisation | Not applicable | Proposed | Field data when available |

**No-action decisions:**
- **F10, meta description length:** no fixed length limit [D16]. Trigger: none.
- **F11, multiple H1 in blog posts:** no evidence of search or customer impact, and blog traffic is stable. Trigger: review during normal content editing if headings confuse readers.
- **F8, robots.txt `Disallow: /?s=`:** matches the intended exclusion. Trigger: if the Page indexing report shows `/?s=` URLs as "Indexed, though blocked by robots.txt", revisit.
- **F9, `/thank-you/` noindex:** intended. Keep unchanged.
- **Disavow (E11):** a vendor's "toxic" count isn't a reason to disavow, and most sites don't need the tool [D24].
- **Crawl budget:** not relevant for a site of about 150 URLs [D18].

**Don't do while A1 is in progress:**
- Don't request indexing while the `noindex` is still live.
- Don't remove the noindex with JavaScript. **Google guidance [D11]:** Google may skip rendering when noindex is in the original HTML.
- Don't toggle settings repeatedly.
- Don't install an "instant indexing" plugin or use the Indexing API [D29].
- Don't delete or rewrite service pages.
- Don't roll back the whole theme or database without a diagnosis and a backup that protects quotes received since 28 Oct.

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
A1. All 9 /services/ pages, "Service page v2" page-builder template (RN-11, 28 Oct 2026).

Reproducible problem and current output:
Each /services/ URL returns 200 with <meta name="robots" content="noindex, follow"> in the source HTML and the rendered HTML. There is no X-Robots-Tag header. Search Console URL Inspection for /services/shopfront-signs/ (25 Nov 2026): indexed result "Excluded by 'noindex' tag"; live test "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". (Supplied crawl E3, screenshots E4 and E5.)

Intended output and affected scope:
No noindex on any /services/ page, in source HTML, rendered HTML or headers. Scope: the 9 /services/ pages only.

Producer to change (or how to find it):
Not identified. Check, in this order, and record which component writes the tag:
(1) the template's and each service page's SEO plugin advanced or robots settings;
(2) SEO plugin defaults changed by the update for this page type or template;
(3) theme 4.3 or Service page v2 template code that writes a robots meta tag;
(4) settings carried over from staging with the template.
Fix the source so the server HTML is clean. Don't override it with JavaScript.

Approved or authorised change, and restrictions:
Covered by maintenance agreement MA-2 (template and plugin bugs that break existing site behaviour). Restrictions: no URL, redirect, content or new-feature changes without Mia Torres's written approval. No full RN-11 rollback without a diagnosis, a backup that protects quotes received since 28 Oct, and a compatibility check.

Cases that must pass:
All 9 /services/ URLs, fetched logged out through the CDN after a cache purge, and on a smartphone user agent: 200 status, no noindex in source or rendered HTML, no X-Robots-Tag noindex, self-referencing canonical unchanged.

Cases that must stay unaffected:
/thank-you/ keeps noindex.
robots.txt unchanged, including Disallow: /?s=.
Home, /industries/, blog posts, /request-a-quote/, contact and about keep their current robots output.
The quote calls to action and form still work.

Recovery method:
Export the template and SEO plugin configuration, and keep the previous template version, before changing anything. Restore the export if unaffected pages change.

Who verifies production, and how:
Ridgeline Web checks the production source, rendered output and headers for all 9 URLs plus the unaffected cases. Mia Torres runs a URL Inspection live test on each service URL and records "Indexing allowed? Yes". Requesting indexing afterwards is optional and has a daily limit; validating the fix in the Page indexing report is also optional [D04, D05]. Record "technically verified" only after production passes, and "reprocessed" only when the indexed result shows each page on Google.
```

## 10. Open items and routes

**Unknowns:**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| Exact onset of the services decline | Daily Performance data for `/services/`, 1 Oct to 25 Nov 2026 | Mia |
| Whether the `noindex` existed before 28 Oct | Pre-release backup or staging output, and old page source | Ridgeline Web |
| Component producing the `noindex` | Template, SEO plugin and theme settings, plus deployed HTML after each check | Ridgeline Web |
| Indexing state of the other 8 service URLs | URL Inspection screenshots, indexed result and live test | Mia |
| The 6 pages excluded by noindex before 3 Nov | Full example list from the Page indexing report | Mia |
| The 6 redirecting sitemap URLs, and whether service URLs are listed | Sitemap files or the crawl's sitemap detail | Mia or Ridgeline |
| Manual actions and Security issues | Report screenshots | Mia |
| The update Sam refers to | Name, dates and source. Search Status Dashboard entries | Sam Okafor |
| Quote path on Service page v2, and the gap between GA4 events and logged quotes | Authorised test submission, event definition, quote source records | Ridgeline Web and Mia |
| Seasonality | Same-period data from 2025 | Mia |
| Intended state of `/tag/` archives | Owner decision | Mia |

**Handoffs to other workflows:**
- **Measurement workflow:** reconcile `generate_lead` with the quote log, and record the source of each quote, so future reviews can separate Google traffic from other enquiries. Needs the GA4 event definition and the quote log fields.
- **Content workflow:** only if A4 finds changes to service-page content in v2, or if the service pages still underperform after they are indexed again. Needs the before-and-after output.
- **Strategy:** not needed now. The findings don't change what the business should prioritise beyond restoring the service pages.

**Action states:** A1 to A11 are all **Proposed**. Nothing has been approved, implemented, technically verified, reprocessed or outcome reviewed based on the supplied evidence. MA-2 is existing authorisation for A1, but the input doesn't show that the fix has been made.
