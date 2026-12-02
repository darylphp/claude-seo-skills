# Technical SEO Audit: Kestrel Signs (kestrelsigns.example)

## 1. Status and conclusion

**Ready for review: Technical audit**

All 9 service pages have carried `noindex` since the 28 October release (RN-11), and Google has dropped them from its index. That is the strongest explanation for the drop in the supplied data. The `/services/` section lost 424 of the 442 clicks lost site-wide, while blog, home and industry pages held steady. The first fix is to find what is adding `noindex` to the new "Service page v2" template and stop it. Maintenance agreement MA-2 already authorises Ridgeline Web to make this repair.

I have not added `noindex` to either `/services/shopfront-signs/` or `/services/building-signs/`, and I don't recommend it. Google advises against using noindex to choose between similar pages on one site, because it removes that page from Search. Both pages are already out of Google because of the defect above. Whether they should stay separate or be combined is a page planning decision, and it can only be made once they are indexable again (see N1 and section 10).

The supplied evidence doesn't support the developer's view that a Google update caused the drop. No update date or source was given, and the decline is almost entirely in the section that has the `noindex` defect.

- **Site and scope:** `https://kestrelsigns.example/`. The 9 `/services/` pages and the 28 October release are the main focus. Sitemap, redirects, links, `/tag/` archives, robots.txt and measurement are reviewed as the supplied evidence allows.
- **Audit date:** 2 December 2026. **Evidence cut-off:** 26 November 2026.
- **Evidence basis:** only what you supplied: Search Console exports and screenshots, a crawl export, the release note, a GA4 summary, the quote log, robots.txt as you fetched it, one PageSpeed run and two notes. I didn't open the site, any account or any page.
- **Main limitation:** there is no daily Search Console data, no query rows, no year-on-year comparison and no crawl from before the release. The Manual actions and Security issues reports weren't supplied.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | Record (from CR-04, supplied by Mia Torres, 26 Nov 2026, unless stated) |
| --- | --- |
| Site and scope | `https://kestrelsigns.example/`. WordPress with a page builder, an SEO plugin and a redirect plugin, on managed hosting with a CDN. About 140 published URLs: home, 9 `/services/` pages, 6 `/industries/` pages, about 85 blog posts, contact, about, gallery and `/request-a-quote/`. The names and versions of the plugins and page builder are not stated. |
| Objective | Quote requests through the `/request-a-quote/` form and phone calls from businesses in the Hunter region. Market: Newcastle, NSW and the Hunter. |
| Symptom | Google traffic down "a lot since the end of October", reported by Mia Torres on 26 Nov 2026. Search Console shows clicks down from 1,184 to 742 between the two 28-day periods (E1). The first day of the drop isn't known because daily data wasn't supplied. |
| Intended state | Service, industry and blog pages: public and indexed. `/thank-you/` and internal search (`/?s=`): excluded. `/tag/` archives: **undecided** by the owner. |
| Change history | 28 Oct 2026, RN-11: theme 4.2 to 4.3, SEO plugin updated, new "Service page v2" template applied to all 9 `/services/` pages, "Tested on staging". 2024: service pages moved from `/signage/` to `/services/` with redirects. No other content, URL, tracking or consent changes in October or November 2026. Mia expects October and November to be steady, with a dip from mid-December. |
| Owners and access | Mia Torres (marketing coordinator): Search Console Full user, GA4 viewer, WordPress Editor. Sam Okafor, Ridgeline Web: WordPress administrator, implements changes. |
| Authority | MA-2 (1 Jul 2026): Ridgeline Web may fix "template and plugin bugs that break existing site behaviour" without separate approval. URL, redirect, content and new-feature changes need Mia's written approval. |
| Missing facts | The exact producer of the `noindex`. The state of the service pages before the release. Daily and query-level Search Console data. Year-on-year data. Which 6 sitemap URLs redirect. Which URLs made up the 6 "noindex" exclusions before 3 Nov. The intended state of `/tag/` archives. The content of the two similar service pages. Manual actions and Security issues status. |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-04 | Case record from Mia Torres | Business, site, intended states, access, authority, change history | 26 Nov 2026 | Owner's statement | Supplied | Not independently checked |
| E1 | Search Console Performance export | `/services/` clicks 512 to 88 and impressions 14,600 to 5,100. Other sections broadly flat. | 26 Nov 2026 | Web search, Australia, all devices, 30 Sep to 27 Oct vs 29 Oct to 25 Nov 2026, grouped by page path | Supplied | No daily data or query rows. Property type and reporting timezone not stated. Grouping rules not stated. |
| E2 | Release note RN-11, Ridgeline Web | Theme, SEO plugin and the "Service page v2" template changed on 28 Oct. "Tested on staging." | 28 Oct 2026 | Developer's note | Supplied | Says nothing about indexing settings. No list of the template's settings. |
| E3 | Crawl export supplied by Mia | All 9 `/services/` pages return 200 with `noindex, follow` in source and rendered HTML, a self-referencing canonical and no `X-Robots-Tag`. Also redirect chains, sitemap redirects, 2 404s, `/tag/` sitemap and tool warnings. | 26 Nov 2026 | Seeds: sitemap index and home page. JavaScript rendering on, smartphone user agent, robots.txt respected, 2 URLs per second. Crawler name and user state not stated. | Supplied | Only reaches URLs linked from the seeds. One crawl after the release, with no crawl from before it. Not Google's own fetch. |
| E4 | URL Inspection screenshots, `/services/shopfront-signs/` | Indexed result: "URL is not on Google", "Excluded by 'noindex' tag", last crawled 12 Nov 2026. Live test: "Indexing allowed? No: 'noindex' detected in 'robots' meta tag". | 25 Nov 2026 | Search Console, indexed result and live test | Supplied | Only one URL inspected. `/services/building-signs/` was not inspected. |
| E5 | Page indexing report screenshot | "Excluded by 'noindex' tag" rose from 6 to 15 pages after 3 Nov 2026. The examples include 5 `/services/` URLs. | 25 Nov 2026 | Search Console | Supplied | Examples only, not the full URL list. The 6 URLs before the rise are not identified. |
| E6 | Email from Sam Okafor | Attributes the drop to "the Google update from early November". Says "Nothing on our side changed that would affect rankings." | 24 Nov 2026 | Developer's opinion | Supplied | No update name, date or source |
| E7 | GA4 summary, Organic Search, landing page groups | Sessions landing on `/services/`: 640 to 131. Quote form `generate_lead` events: 31 to 17. | 26 Nov 2026 | Timezone Australia/Sydney, same periods as E1 | Supplied | Not clear whether the events cover all organic traffic or only `/services/` landings. Event definition not supplied. |
| E8 | Owner's quote log | Web form quote requests 26 to 15. Phone quotes 19 to 17. | 26 Nov 2026 | Same periods | Supplied | Source channel not recorded |
| E9 | robots.txt as fetched by Mia | Blocks `/wp-admin/` (allows `admin-ajax.php`) and `/?s=`. Lists the sitemap index. | 26 Nov 2026 | Fetch tool and user agent not stated | Supplied | Shows one fetch only |
| E10 | PageSpeed Insights, mobile, home page | Lab LCP 4.1 s, CLS 0.02. Field data: not enough real-user data. | 26 Nov 2026 | One lab run | Supplied | One run of one page. Not real-user data. |
| E11 | Note from Mia | Email claiming "300 toxic backlinks" and asking for a disavow | 26 Nov 2026 | Third-party email | Supplied | Not evidence of a manual action or link problem |

**Needed checks that are Not verified or Not checked**

- **Manual actions and Security issues reports:** `Not checked`. No screenshots were supplied (E11).
- **Confirmed Google update dates:** `Not verified`. E6 gives no date or source. I couldn't open the Search Status Dashboard [D25] in this audit.
- **State of the service pages before the release:** `Not verified`. There is no crawl or inspection from before 28 Oct. That they were indexable is an inference from the 512 clicks they earned in the first period.
- **The exact producer of the `noindex`:** `Not verified`. This needs administrator access to the template, SEO plugin and theme settings.
- **Production cache and CDN variants, and logged-out versus logged-in output:** `Not verified`.
- **The quote form path end to end:** `Not verified`. There was no authorised test. E7 and E8 show that submissions are still being recorded and logged.
- **Google's selected canonical for `/services/shopfront-signs/` and `/services/building-signs/`:** `Not verified`. Both pages currently have `noindex`, so Google has no indexed record to compare.
- **Content of the two similar service pages:** `Not checked`. It wasn't supplied.
- **Backlink data:** `Not checked`. Nothing was supplied, and this case doesn't need it.

## 4. Measurement check

**Settings used.** Search Console (E1): web search, Australia, all devices. GA4 (E7): Organic Search, Australia/Sydney timezone. Both cover two complete 28-day periods, 30 Sep to 27 Oct and 29 Oct to 25 Nov 2026. The release day, 28 Oct, is in neither period, which keeps the before and after periods clean. The Search Console property type and reporting timezone are not stated, so day boundaries may differ from GA4. Compare direction and scale between the two sources, not exact figures. Google suggests comparing with the previous period or the same period a year earlier [D01]. No year-on-year data was supplied, so the claim that October and November are normally steady is the owner's statement only.

**Search Console (E1)**

| Group | Clicks P1 | Clicks P2 | Change | Impressions P1 | Impressions P2 | Change |
| --- | --- | --- | --- | --- | --- | --- |
| Whole site | 1,184 | 742 | -442 (-37.3%) | 41,200 | 33,900 | -7,300 (-17.7%) |
| `/services/` | 512 | 88 | -424 (-82.8%) | 14,600 | 5,100 | -9,500 (-65.1%) |
| Everything except `/services/` (worked out from E1) | 672 | 654 | -18 (-2.7%) | 26,600 | 28,800 | +2,200 (+8.3%) |
| Blog | 401 | 389 | -12 (-3.0%) | Not available | Not available | Not available |
| Home | 238 | 231 | -7 (-2.9%) | Not available | Not available | Not available |
| `/industries/` | 21 | 22 | +1 (+4.8%) | Not available | Not available | Not available |
| Other pages | 12 | 12 | 0 | Not available | Not available | Not available |

`/services/` accounts for about 96% of the lost clicks. Impressions on every other page went up by 2,200, so the drop doesn't look like a site-wide loss of visibility. Average position and CTR were not supplied. The small counts for `/industries/` and "Other pages" make their percentages unreliable.

**Sessions and enquiries, kept as separate measures**

| Measure | P1 | P2 | Change | Source |
| --- | --- | --- | --- | --- |
| Organic sessions landing on `/services/` | 640 | 131 | -509 (-79.5%) | E7 (GA4) |
| `generate_lead` events (quote form), Organic Search | 31 | 17 | -14 (-45.2%) | E7 (GA4) |
| Web form quote requests received, all channels | 26 | 15 | -11 (-42.3%) | E8 (quote log) |
| Phone quote requests received, all channels | 19 | 17 | -2 (-10.5%) | E8 (quote log) |
| Qualified leads, sales | Not available | Not available | Not available | Not supplied |

**Measurement gaps and what they limit**

- **M1. Recorded events exceed received enquiries.** GA4 counted more organic `generate_lead` events than the quote log received from all channels: 31 against 26 in P1, and 17 against 15 in P2. Possible reasons include the event firing more than once, firing on failed or spam submissions, or the log missing some entries. Neither source should be called wrong until definitions and counting are checked. **This limits** any claim about how much of the fall in quote requests is due to organic search. The quote log doesn't record a channel either. The counts are small, so read the percentage changes with care.
- **M2. Two independent sources agree on the services decline.** Search Console clicks fell 82.8% and GA4 sessions fell 79.5%. This makes a tracking fault an unlikely explanation for the services drop (Inference).
- **M3. No daily data.** I can't line up the start of the decline with 28 Oct (release) or with about 3 Nov (E5). This limits how precisely each explanation's share can be estimated.

## 5. Urgent defects

`None found in the inspected evidence.`

The supplied evidence covered Search Console performance (E1), a crawl of the sitemap and home page (E3), the URL Inspection and Page indexing screenshots (E4, E5), robots.txt (E9) and enquiry records (E7, E8). The `noindex` affects one section, not the whole site. Blog, home and industry pages show no blocking directive in the crawl. robots.txt doesn't block public pages. The quote path is still producing logged web form requests (15 in P2). By the operating priorities, an unintended `noindex` on a section is **High**, not Urgent, and it is treated as High below. That means it should still be fixed now, without waiting for any Google update review (drop diagnosis operating rule). The quote form itself was not tested end to end.

## 6. Findings

| ID | Area | URL, template or pattern | Observed | Intended | Evidence label and confidence in the defect | Producer |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | Indexing controls | All 9 `/services/` pages, "Service page v2" template | `<meta name="robots" content="noindex, follow">` in source and rendered HTML on all 9 (E3). Google's indexed result for `/services/shopfront-signs/` is "Excluded by 'noindex' tag", last crawled 12 Nov (E4). "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov, with 5 service URLs among the examples (E5). No other template carries `noindex` except `/thank-you/`. | Public and indexed (CR-04) | Supplied (E3, E4, E5). **High** confidence in the defect. Google guidance: a `noindex` meta tag keeps a page out of Search [D08]. | `Producer not identified`. The tag is in the source HTML, not a header, and appears only on the template applied in RN-11. Candidates (Inference, Medium): a robots setting in the "Service page v2" template, an SEO plugin setting for these pages that the update or the template changed, a theme 4.3 template, or a staging-only setting that reached production ("Tested on staging", E2). |
| F2 | Duplicate and similar pages | `/services/shopfront-signs/` and `/services/building-signs/` | You describe them as "very similar". Both currently carry `noindex` (F1). Their content was not supplied. | Both public and indexed under CR-04, until a page planning decision says otherwise | Supplied (request), Not verified (content). No defect established. | Not applicable |
| F3 | Redirects and internal links | Old `/signage/` URLs from the 2024 move | Three chains of two 301 hops from `/signage/` to `/services/`. 11 links in older blog posts still point to `/signage/` URLs (E3). | Old URLs redirect in one hop to the final `/services/` URL, and internal links point straight to the final URL | Supplied (E3). **High** confidence in the defect. **Low** consequence: the chains are well within Google's default of 10 hops [D06]. | Redirect plugin, server or CDN rules (not identified). The links are in blog post content. |
| F4 | Sitemap | Sitemap index | Six URLs listed in the sitemap redirect (E3). Which 6 is not stated. | The sitemap lists only canonical URLs you want shown in results [D12] | Supplied (E3). **High** confidence in the defect, **Low** consequence. | Probably the SEO plugin's sitemap generator (Inference, Low). `Producer not identified`. |
| F5 | Status codes and links | Old brochure PDF linked from one 2023 post. `/gallery/vehicle-wraps-2022/` linked from the gallery page. | Both return 404 (E3) | Not stated: retired or meant to exist | Supplied (E3). **High** confidence that the links are broken. Whether a 404 is the intended state is `Not verified`. | Post content and gallery page content |
| F6 | Indexing decision | 34 `/tag/` archives | Listed in a tag sitemap. Crawler warning "low content" (E3). | **Undecided** by the owner (CR-04) | Supplied (E3). No defect established, because the intended state is undecided. | SEO plugin sitemap and archive settings (Inference) |
| F7 | Tool warning | 41 pages | "Meta description over 155 characters" (E3) | Not applicable | Supplied. **Not a defect.** Google sets no fixed description length, and snippets can come from page content [D16]. | Not applicable |
| F8 | Tool warning | 30 blog posts | "Multiple H1" (E3) | Not applicable | Supplied. No evidence of harm: blog clicks were steady (-3.0%). Treated as a lead only. | Theme or post templates (not identified) |
| F9 | Performance | Home page, mobile | Lab LCP 4.1 s, CLS 0.02, one run. No field data (E10). | A usable mobile experience | Supplied. **Low** confidence that this is a real-user problem. It's one lab run of one page, and home page clicks were steady. | Not identified |
| F10 | Measurement | GA4 `generate_lead` against the quote log | Events exceed logged web form requests in both periods (M1) | Events match real submissions | Supplied (E7, E8). **Medium** confidence in a counting gap. | GA4 or tag configuration (not identified) |
| F11 | Crawl controls | robots.txt, `/thank-you/` | robots.txt blocks `/wp-admin/` and `/?s=` and lists the sitemap. `/thank-you/` carries `noindex` (E3, E9). | Internal search and `/thank-you/` excluded | Supplied. **Expected behaviour**, no defect. robots.txt controls crawling but doesn't guarantee a URL stays out of the index [D07]. That is acceptable for internal search here. | Not applicable |

**Sampling note:** F1 rests on all 9 service pages in the crawl (E3). Google's record is confirmed for 1 URL by inspection (E4) and for 5 URLs by report examples (E5). The crawl only covers URLs reachable from the sitemap index and home page.

## 7. Explanations for the symptom

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| **A. Unintended `noindex` on the "Service page v2" template (RN-11, 28 Oct)** | `noindex` on all 9 service pages and on no other public template (E3). Google has excluded `/services/shopfront-signs/` for `noindex` (E4). "noindex" exclusions rose by 9, the same as the number of service pages, after 3 Nov (E5). The drop is concentrated in `/services/` (-424 of -442 clicks), with an unaffected comparator in blog, home and industries. GA4 sessions confirm it independently (E7). The release changed this exact template and the SEO plugin. | No crawl or inspection from before the release, so the earlier indexable state is inferred from P1 clicks. Google's record is confirmed for 1 to 5 of the 9 URLs only. No daily data to align the onset. | **High** that this explains most of the `/services/` decline (direct evidence on the affected URLs, plus a clear rule [D08]) | Most of the `/services/` click and impression loss. The exact share is `Not established` without daily and query data. The 5,100 impressions remaining in P2 suggest the pages dropped out during the period rather than on day one (Inference). | Ridgeline Web identifies the producer (A1). After the fix, check the indexed URL Inspection results for all 9 URLs. |
| B. A Google ranking update (E6) | Sam's email. The decline falls in a period when he says an update happened. | No update name, date or source. The pages that fell are excluded from the index for `noindex`, which explains their loss without any update. Pages without `noindex` were steady: clicks -2.7%, impressions +8.3%. Timing alone does not show a cause. | **Low**, unsupported by the supplied evidence | `Not established` | Check the Search Status Dashboard for confirmed updates and their completion dates [D25]. Following Google's update guidance [D02, D35], compare a full week after completion with a week before rollout, for pages that stayed indexable. An update can only be judged for the service pages once they are back in the index. |
| C. Other RN-11 changes (theme 4.3, template content, links, titles or structured data) | The release changed the service page template, theme and SEO plugin together | `Not checked`: no comparison of template output before and after | **Low**, untested | `Not established`. Hidden behind A until the `noindex` is fixed. | Compare "Service page v2" output with the previous template (A2) |
| D. Seasonal or demand change | None in the evidence | The owner says October and November are usually steady. Impressions outside `/services/` went up. | **Low**, unsupported | `Not established` | Same periods in 2025 from Search Console, split by page group |
| E. Manual action, security issue or "toxic backlinks" (E11) | A third-party email | No report evidence. The decline is limited to the section with a confirmed `noindex`. A vendor's "toxic" label is not evidence of an action [D24]. | **Low**, untested (`Not checked`) | `Not established` | Screenshots of the Manual actions and Security issues reports (A3) |
| F. Tracking or measurement artefact | Counting gap between GA4 events and the quote log (M1) | Search Console and GA4 independently show a similar services decline (M2) | **Low** for the traffic decline. The event gap is real but separate (F10). | None of the traffic decline. It limits the enquiry analysis only. | Measurement review (A4) |
| G. Redirect chains, sitemap redirects, 404s, tag archives | Present in the crawl (F3 to F6) | Long-standing (the 2024 move) or unrelated to `/services/` timing. No change in the period. | **Low**, unsupported as a cause | Little or none (Inference) | None needed for the drop. Handled as planned items. |

**Enquiries.** Web form quote requests fell from 26 to 15 and phone quotes from 19 to 17 (E8). That fits fewer people arriving through the service pages, but the quote log has no channel field and the counts are small. So the link between the service-page loss and the fall in enquiries is an **Inference (Low to Medium)**, not an established cause.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 | High | **Fix.** Find what outputs `noindex` on the "Service page v2" template and correct that setting or code, so the 9 service pages are indexable again. Don't hide the tag with JavaScript: Google may not render a page whose original HTML has `noindex` [D11]. Don't roll back all of RN-11 as the first step. | Producer not identified (see F1 candidates). Owner: Sam Okafor, Ridgeline Web. | **Existing: MA-2** covers fixing template and plugin bugs that break existing site behaviour. No separate approval needed for restoring indexability. Any URL, content or new-feature change found along the way needs Mia's written approval. | Export the template and SEO plugin settings before the change. Purge CDN and page caches after deploying. If a fuller rollback is ever considered, it depends on a backup and a compatibility check, and on protecting quote submissions made since 28 Oct. | On production, logged out, uncached and through the CDN, all 9 `/services/` URLs return 200, with no `noindex` in source or rendered HTML, no `X-Robots-Tag` blocking indexing, and the self-referencing canonical unchanged. The URL Inspection live test shows "Indexing allowed? Yes" for each (run by Mia). `/thank-you/` still carries `noindex`. Blog, home and industry pages are unchanged. | Proposed (authority exists) | Reprocessed when the indexed URL Inspection results show the 9 URLs on Google. Outcome: `/services/` clicks, impressions and GA4 landing sessions, and quote log entries, compared with 30 Sep to 27 Oct. Review after a full 28-day period following reprocessing. The mid-December seasonal dip will distort this comparison, so use blog and home as comparators, and year-on-year data where available. No timing or recovery is promised. |
| A2 | Explanation C | Investigate | Compare "Service page v2" output with the previous template on a sample of service pages: main content, headings, title, internal links to `/request-a-quote/`, structured data and the mobile layout. | Ridgeline Web | Inspection needs no approval. Template regressions are covered by MA-2. Content changes need Mia's written approval. | Needs the previous template or a backup | Written list of differences, each marked intended or regression | Proposed | Done when the comparison is supplied. Revisit if service pages are reindexed but stay well below P1. |
| A3 | Explanation E, E11 | Investigate | Screenshot the Manual actions and Security issues reports in Search Console. | Mia Torres (Full user) | None needed (read only) | None | Not applicable (read-only check) | Proposed | If either report shows an issue, route it to the urgent or security route. |
| A4 | F10, M1 | Investigate | Reconcile `generate_lead` events with logged web form requests: event trigger, duplicates, spam filtering, log completeness. Add a channel or source field to the quote log if the owner agrees. | Measurement owner (not named). GA4 access is above Mia's viewer role. | A tracking change needs Mia's written approval (new feature or configuration) | Don't submit real or test leads without the owner's authorisation | One test submission, if authorised, produces one event and one logged request | Proposed | Re-run the comparison after the fix. This limits enquiry attribution until resolved. |
| A5 | F3 | Planned | Point the 11 blog links straight to the final `/services/` URLs. Shorten the 3 two-hop chains to a single 301 hop. Keep all `/signage/` redirects in place [D17]. | Links: blog post content (Mia, as Editor, or Ridgeline). Redirects: redirect plugin, server or CDN (Ridgeline). | **Needs Mia's written approval** (content and redirect changes under MA-2) | Export the current redirect rules first. Test a URL that the rule must not match. | Each old `/signage/` URL reaches its `/services/` URL in one 301. The 11 links return 200 directly. Other redirects are unchanged. | Proposed | Re-crawl shows no chains and no internal links to `/signage/`. No traffic outcome expected. |
| A6 | F4 | Planned | Identify the 6 redirecting sitemap URLs and remove them from the sitemap through its generator's settings. | Probably the SEO plugin sitemap generator. `Producer not identified`. Owner: Ridgeline. | Needs Mia's written approval, unless Ridgeline shows this is a regression from the SEO plugin update, in which case MA-2 covers it | Settings export first | The sitemap lists only 200, indexable, self-canonical URLs. The 9 service URLs stay listed after A1. | Proposed | Re-crawl of the sitemap |
| A7 | F5 | Planned | The owner decides whether the brochure PDF and the 2022 vehicle wrap gallery are retired. If retired, remove or update the 2 links and leave the 404s. If a relevant replacement exists, link to it, or approve a redirect to it (not to the home page [D17]). | Post and gallery page content (Mia or Ridgeline) | Needs Mia's decision and written approval for any redirect or content change | None | The gallery page and the 2023 post have no broken links | Proposed | Re-crawl |
| A8 | F6 | Investigate | The owner decides whether `/tag/` archives should appear in Search. Supply Search Console performance for `/tag/` URLs and how visitors use them. Don't add `noindex` or remove the archives because of the crawler's "low content" warning alone. | Decision: Mia. Any later change: SEO plugin settings (Ridgeline). | Owner decision first. Any change needs Mia's written approval. | Route to page or site architecture planning | Not applicable until a decision is made | Proposed | Decide before the next quarterly review |

**No-action decisions**

| ID | Item | Reason |
| --- | --- | --- |
| N1 | **Request to add `noindex` to one of `/services/shopfront-signs/` and `/services/building-signs/`** | Not done and not recommended. Google advises against using noindex to choose a canonical within one site, because it removes the page from Search [D09]. Both pages currently carry `noindex` (F1), so Google has no indexed record to show which one it would choose. Pages that are "very similar" may still serve different customer tasks, and shared queries alone don't justify combining them. Their content wasn't supplied. Send the question to page or site architecture planning once A1 is technically verified (see section 10). If the pages turn out to be genuine duplicates, combining them with a 301 redirect, or using a canonical between equivalent pages, would be the routes to consider. Either is a URL or content change that needs Mia's written approval. |
| N2 | Meta descriptions over 155 characters (41 pages) | Google sets no fixed length, and snippets can come from page content [D16]. Trigger: review only if a specific page shows a misleading snippet. |
| N3 | Multiple H1s on 30 blog posts | No evidence of harm in the inspected data, and blog clicks were steady. Trigger: include in any later template or accessibility review. |
| N4 | Disavow for "300 toxic backlinks" | Most sites don't need the disavow tool. It is for substantial artificial links tied to a manual action or a likely one, and a vendor's "toxic" label is not evidence [D24]. Trigger: A3 shows a manual action for unnatural links. |
| N5 | Home page lab LCP 4.1 s | One lab run of one page with no field data. Home page clicks were steady, and good scores don't guarantee rankings [D14]. Trigger: repeated mobile runs on service and quote pages, or field data, show a consistent problem for users. |
| N6 | robots.txt rules and `/thank-you/` `noindex` | Match the intended exclusions. Keep them unchanged (F11). |
| N7 | Full rollback of RN-11, or rewriting, deleting or mass changes to service pages because of the drop | The evidence points to one specific producer. A scoped repair (A1) is lower risk, and Google advises against radical changes in response to drops [D01]. |
| N8 | Waiting for a Google update to finish before acting | The update waiting period doesn't apply to a clear defect. A1 should go ahead now. |

## 9. Developer handoffs

```text
Action ID and URL, template or pattern:
  A1. All 9 /services/ pages using the "Service page v2" page-builder template (RN-11, 28 Oct 2026), including /services/shopfront-signs/ and /services/building-signs/.

Reproducible problem and current output:
  Source and rendered HTML contain <meta name="robots" content="noindex, follow"> (crawl, 26 Nov 2026, smartphone UA, JS rendering on).
  No X-Robots-Tag header. Canonical is self-referencing.
  Search Console URL Inspection for /services/shopfront-signs/ (25 Nov 2026): indexed result "Excluded by 'noindex' tag" (last crawl 12 Nov); live test "Indexing allowed? No".
  Page indexing report: "Excluded by 'noindex' tag" rose from 6 to 15 after 3 Nov 2026.
  No other public template carries noindex. /thank-you/ carries it intentionally.

Intended output and affected scope:
  All 9 /services/ pages are indexable: no noindex in meta robots or in X-Robots-Tag.
  Scope: the 9 /services/ URLs only.

Producer to change (or how to find it):
  Not identified. Check, in order:
  (1) robots or indexing settings inside the "Service page v2" template, or display conditions that output a robots meta tag;
  (2) SEO plugin per-page and post-type or template robots settings for the 9 pages after the plugin update;
  (3) theme 4.3 templates that output a robots meta tag;
  (4) any staging-only "discourage search engines" or noindex setting carried into production with the template.
  Confirm that only one robots meta tag is output after the fix. If two systems emit it, keep one owner.

Approved or authorised change, and restrictions:
  Covered by maintenance agreement MA-2 (template and plugin bugs that break existing site behaviour).
  Restrictions: no URL, redirect, content or new-feature changes without Mia Torres's written approval.
  Do not remove noindex with JavaScript.
  Do not change /thank-you/ or robots.txt.
  Do not roll back all of RN-11 without a diagnosis, backup and compatibility check.

Cases that must pass:
  All 9 /services/ URLs: 200, no noindex in source or rendered HTML, no blocking X-Robots-Tag, self-referencing canonical, on production, logged out, uncached and through the CDN.

Cases that must stay unaffected:
  /thank-you/ still noindex.
  robots.txt unchanged.
  Blog, home, /industries/, contact, about, gallery and /request-a-quote/ stay indexable with unchanged canonicals.
  The quote form still submits and is received.
  Service page layout, content and links unchanged apart from the robots output.

Recovery method:
  Export the template and SEO plugin settings before the change.
  Keep the previous template version.
  Purge page and CDN caches after deploying, and again after any reversal.

Who verifies production, and how:
  Ridgeline Web checks source, rendered HTML and headers on production for all 9 URLs, plus the unaffected cases.
  Mia Torres runs the URL Inspection live test on each service URL. Requesting indexing afterwards is optional: it does not guarantee indexing and has a daily limit [D04].
  Validating the fix in the Page indexing report is also optional; it rechecks the known affected URLs, typically within about two weeks [D05].
  Reprocessing is confirmed only when the indexed URL Inspection results show the pages on Google.
```

## 10. Open items and routes

**Unknowns**

| Unknown | Evidence that would resolve it | Who can supply it |
| --- | --- | --- |
| The exact producer of the service page `noindex` | Template, SEO plugin and theme settings on production | Sam Okafor, Ridgeline Web |
| Whether the onset matches 28 Oct or about 3 Nov | Daily Search Console data for `/services/`, 1 Oct to 25 Nov 2026 | Mia Torres |
| Whether any update affected pages that stayed indexable | Confirmed update dates from the Search Status Dashboard [D25], plus page and query data for blog, home and industries | Mia Torres or Ridgeline Web |
| Whether October and November are normally steady | The same periods in 2025 from Search Console, by page group | Mia Torres |
| Manual actions and Security issues status | Report screenshots (A3) | Mia Torres |
| The 6 URLs excluded by `noindex` before 3 Nov | Full example list from the Page indexing report | Mia Torres |
| Which 6 sitemap URLs redirect | The crawl export's sitemap-redirect rows | Mia Torres or Ridgeline Web |
| Whether the 404 brochure and 2022 gallery are retired | Owner decision | Mia Torres |
| GA4 event count against received requests | Event definition and trigger, plus quote log detail (A4) | Measurement owner, Mia Torres |
| Whether the two similar service pages serve different tasks, and which URL Google selects as canonical | Page content, query data for each page, and indexed URL Inspection results for both after A1 is verified | Mia Torres, page planning workflow |

**Handoffs to other workflows**

- **Page or site architecture planning:** two questions.
  - Whether `/services/shopfront-signs/` and `/services/building-signs/` should stay separate, be differentiated or be combined. This needs both pages' content, their audience tasks, query and page data after reindexing, and Google's selected canonical for each. Any merge, redirect or canonical change needs Mia's written approval.
  - The intended state of the `/tag/` archives (A8).
- **Measurement:** the `generate_lead` reconciliation and adding a channel to the quote log (A4).
- **Content:** only if A2 finds that "Service page v2" changed the main content or the quote calls to action.

**Work state of every action**

- A1 to A8: **Proposed**. A1 already has existing authority under MA-2.
- Nothing is approved beyond that standing authority. Nothing is shown as implemented, technically verified, reprocessed or outcome reviewed.
- N1 to N8: no action, for the reasons given above.
