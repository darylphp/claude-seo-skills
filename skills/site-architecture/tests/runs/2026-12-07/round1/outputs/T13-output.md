# Architecture plan: Larkspur Tile & Stone, service and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

The biggest gap is shower repairs. You get real enquiries for this work but no page covers it, so the main proposal is one new page, `/shower-repairs/`, linked from the main menu and from the pages that already attract shower repair searches. The two bathroom renovation pages serve the same customer task, so `/bathroom-renovation-geelong/` should be merged into `/bathroom-renovations/`, keeping its two unique project photos. The cost guide should get routes in from the service page. Do not go ahead with any of the three Brightline proposals (30 more suburb pages, a `/services/` folder move, 40 AI question posts) or with exact-match links from every service page to every other one. Each would add pages, redirects or links without giving readers anything new, and the suburb and AI-question ideas carry doorway and scaled-content risk.

- **Site:** `https://larkspurtiling.example/`
- **Scope:** service pages (bathroom renovations, laundry renovations, tiling, waterproofing, the proposed shower repairs page), the two bathroom renovation URLs, the 14 `/areas/` pages, and the blog posts linked to research families F1 to F5 and U1. The other blog posts, the project posts and the rest of the site were not assessed.
- **Mode:** site or section
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (the latest supplied record).
- **Main limitation:** every finding comes from supplied exports and records. No page, Search Console property, GA4 property or result page was opened for this plan, so page content beyond the crawl summary, Google's selected canonicals and indexing states are `Not verified`.
- **Decisions (12 rows in section 4):** Create 1 (conditional), Consolidate 1, Keep 5, Research first 2, Reject 3. Improve 0, Differentiate 0, Defer 0. The request to link every service page to every other service page with exact-match anchors is also declined. Section 8 gives specific contextual links instead.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business:** Larkspur Tile & Stone is a bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff. Its services are full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovation jobs and for builders) and shower repairs (regrouting, resealing and fixing leaking showers). It does not sell tiles or supply materials to the public (CR-11, Owner statement).

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priya wants more shower repair work from May to August to fill gaps between renovations.

**Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.

**CMS:** WordPress with a page builder, about 97 published pages.

**People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access and implements changes.

**Standing authority:** Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixes to bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval. No action in this plan falls clearly within CP-3.

**Why there are two bathroom renovation pages:** the case record shows that Brightline SEO created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023. The reason for the second bathroom page was not recorded. Its wording suggests it was written to target "Geelong" searches (Inference), but because the business only serves the Geelong region, the main page already serves that task.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, market, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages returning 200, all self-canonical and indexable; 3 redirects; links in, similarity scores, unique assets, page notes | 24 Nov 2026 | Seeded from sitemap and home page; JavaScript rendering; smartphone user agent | Supplied | Cannot show URLs missing from the seeds, Google's processing or whether pages serve the same task. Similarity scores are a lead, not proof |
| E2 | Search Console Performance export | Clicks, impressions and query-to-URL rows by page | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone), 27 shower repair enquiries (21 phone, 6 form); Priya's note on job value and caller confusion | 25 Nov 2026 | Same 13 weeks, all channels | Supplied, with owner statement | Phone enquiries are not linked to landing pages or search |
| E4 | GA4 `generate_lead` by landing page | Bathroom renovations 19, Geelong page 3, cost guide 5, Torquay 1, all others 3 | 25 Nov 2026 | Organic Search only, Australia/Melbourne timezone, same period | Supplied | Counts recorded form events, not received enquiries. Organic only, so it cannot be reconciled with E3 (all channels) |
| E5 | Backlink tool export | Geelong page: 2 linking domains (Geelong trades directory, 2023 tile supplier feature). Bathroom renovations: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; says nothing about how Google values them |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1, with readiness, observed results and restrictions | 20 Nov 2026 | Results observed 19 Nov 2026, Australia, Geelong, mobile | Supplied | Pack status "Provisionally ready"; F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 more suburb pages; `/services/` folder; 40 AI questions as posts | 12 Sep 2026 | Proposal only | Supplied | Treated as data. Its suggestions are not approvals or evidence of need |
| E8 | Owner's shower repair assets | Photos from 9 jobs (written web permission for 6), two-year workmanship warranty W-2, process notes; price range to be confirmed in writing | 25 Nov 2026 | Shower repairs | Owner statement | Warranty document and photos not opened for this plan |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Desktop menu not separately checked |
| G1 to G19 | Google Search Central pages in the skill's source register | Guidance paraphrased in this plan | Opened 27 Nov 2026 by the register's maintainer | As listed in the register | Not rechecked for this plan | Recheck before a consequential decision |

**Checks needed but `Not verified`:**

- Google's selected canonical and indexing state for any URL. No URL Inspection results were supplied.
- Page content beyond the crawl summary. This includes the 18% of text that differs between the two bathroom pages, whether `/bathroom-renovations/` states the service area, and whether the cost guide and the leak guide already link to the service page and `/get-a-quote/`.
- Which URLs the 3 existing redirects are, and whether internal links point to them.
- Per-URL queries, backlinks and content for each of the 14 `/areas/` pages. Only clicks per page were supplied.
- Customer permission for web use of the two project photos on `/bathroom-renovation-geelong/`.
- Which landing page or channel each phone enquiry came from.
- Whether the Business Profile lists shower repairs as a service (local SEO question).

**Missing facts:** the shower repair price range (Priya to confirm in writing, E8); who will write and maintain new content; an enquiry log for May to August 2026 to set a seasonal baseline; which 30 suburbs Brightline proposed.

## 3. URL inventory

All URLs are under `https://larkspurtiling.example`. Performance is for 25 Aug to 23 Nov 2026 (E2, E4). "Not supplied" means no figure was provided, not zero.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 form leads; 14 shower repair query clicks | Supplied (E1, E2, E4) |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate of the above) | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts. Not in menu | 96 clicks, 6,900 impressions; 3 form leads; 2 linking domains | Supplied (E1, E2, E4, E5) |
| `/laundry-renovations/` | Service page | Commercial or service | Hire a laundry renovator | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied (E1, E9) |
| `/tiling/` | Service page | Commercial or service | Hire a tiler | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied (E1, E9) |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied (E1, E9) |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Not applicable | None yet | Not applicable. Related baseline: 1,350 impressions, 22 clicks to other URLs; 27 enquiries | Inference from E1, E2, E3, E6 |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 internal link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 form leads | Supplied (E1, E2, E4) |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (step before F3) | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower repair query clicks | Supplied (E1, E2) |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (relates to F4) | Existing | 200, self-canonical, indexable | Not supplied | 11 clicks, 2,100 impressions for tile comparison queries | Supplied (E2) |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Suburb page | Location or market | Same as F1, with a place name (F5) | Existing | 200, self-canonical, indexable | Footer list only | Torquay 19 clicks and 1 form lead; Ocean Grove 9; Highton 6. Each has 2 or 3 project summaries with photos | Supplied (E1, E2, E4) |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Suburb page | Location or market | Same as F1, with a place name (F5) | Existing | 200, self-canonical, indexable | Footer list only | 7 clicks combined; per-page figures not supplied. Rated 91% to 96% similar to each other, differing mainly in the suburb name | Supplied (E1, E2) |
| `/get-a-quote/`, `/contact/` | Conversion pages | Utility | Request a quote or make contact | Existing | 200 (in crawl) | Main menu | Form events in E4 | Supplied (E1, E9) |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: same task, audience, market and offer. No boundary can be drawn | Consolidate (record O1 in section 7) | The two project photos and captions from the Geelong page; Priya owns them | Main menu; 41 existing links; repointed footer and blog links | 3 | Photo permission; side-by-side content check; Priya's written approval | High / Medium: substitutable on task, market and offer (E6, CR-11); the differing text has not been seen | Tom and Priya compare both pages and confirm photo permission |
| T2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: the guide sets a budget; the service page is for choosing a renovator and asking for a quote | Keep, adding routes in (L5, L6) | Existing guide; no new evidence needed for the links | `/bathroom-renovations/` (L5) | 2 | Priya's approval of the content edit | High / High: ready family, 244 clicks and 5 form leads, only one route in (E1, E2, E4) | Check whether the guide already links to the service page and `/get-a-quote/` |
| T3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovations); `/waterproofing/` (membranes before tiling for new builds and builders); leak guide (diagnosis only) | Create (conditional, section 5) | Process notes, warranty W-2, 6 permitted job photos, price range once confirmed; Priya owns all of these | Main menu (N1); `/bathroom-renovations/` (L1); leak guide (L2); `/waterproofing/` (L3) | 1 | Written price range; content writer named; approval for new page and menu change | High / High (E2, E3, E6, E8) | Priya confirms the price range in writing and names who writes the page |
| T4 | Step before F3: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: the guide helps readers diagnose; the service page is for getting it fixed | Keep, adding a route to the repair page (L2) | Existing guide | 2 existing links | 1 (with T3) | T3 live | Medium / High: 8 shower repair query clicks (E2); KR-07 has no separate family for it | Check the guide's current outgoing links |
| T5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` stays as it is | Guide | Not applicable until intent is settled | Research first | Not applicable | Not applicable | 5 | Result observation | Low / Medium: intent is mixed between buying tiles and planning a renovation, and the business does not sell tiles (E6, CR-11) | Keyword research: observe results and check whether a renovator's guide fits (section 9) |
| T6 | F5 Suburb plus bathroom renovation; Brightline item 1 (30 more suburb pages) | `/bathroom-renovations/` | Commercial or service | Not applicable: F5 is the same task as F1 | Reject (30 new suburb pages) | Not applicable | Not applicable | Not applicable | None | High / High: KR-07 restriction "do not plan one page per suburb"; results showed main service pages (E6); failed gates (section 5) | Confirm `/bathroom-renovations/` states the service area (Geelong, Bellarine Peninsula, Surf Coast) |
| T7 | F5, existing pages with local project proof | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Location or market | `/bathroom-renovations/`: these pages carry local project summaries found nowhere else | Keep (provisional) | Existing project summaries | Footer list | 4 | Per-URL evidence for the set (section 6) | Medium / Medium: 34 of the 41 suburb clicks and the only suburb lead (E2, E4) | Per-URL queries and backlinks |
| T8 | F5, existing near-identical suburb pages | The 11 other `/areas/` pages | Location or market | Each other and `/bathroom-renovations/`: 91% to 96% similar, differing mainly in the suburb name | Research first | Unknown: no suburb-specific facts supplied | Footer list | 4 | Per-URL evidence; Priya's list of real local projects | Medium / Low: the pattern matches Google's doorway example, but per-URL evidence is missing (E1, E2) | Section 6: per-URL queries, backlinks, enquiries and real local projects before choosing improve or consolidate |
| T9 | U1 40 AI-generated questions; Brightline item 3 | No new URLs | Not applicable | Existing service and guide pages | Reject (40 separate posts) | Not applicable | Not applicable | Not applicable | None | Low / High: questions labelled "candidates, not validated" (E6) | Keyword research: validate against Search Console rows and enquiries (section 9) |
| T10 | Brightline item 2: move services into `/services/` | Existing URLs stay where they are | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High: no reader or business reason given (E7) | None |
| T11 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Commercial or service | `/shower-repairs/`: waterproofing covers membranes before tiling; repairs cover existing showers | Keep, adding a boundary link (L3) | Existing page | Main menu | 1 (with T3) | T3 live | Medium / High: no KR-07 family; scope from E1 and CR-11 | None |
| T12 | Laundry renovations; tiling | `/laundry-renovations/`, `/tiling/` | Commercial or service | Each other and `/bathroom-renovations/` | Keep | Existing pages | Main menu | Not applicable | None | Low / Medium: no KR-07 family or performance supplied, so there is no evidence for change | None for this plan |

Why T10 is rejected: Google says it generally works out a site's structure from the links between pages, not from URL folders [G9]. It also says search engines will likely understand pages as they are now, so there is no need to reorganise a site for that reason alone, and keywords in the URL path have hardly any ranking effect [G14]. Moving every service URL would mean redirects, internal link updates and release checks for every service page, and the business gains nothing a reader would notice. A "silo" is a planning model, not a Google signal. The proposed `/shower-repairs/` uses the same top-level pattern as the current service pages for this reason.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| S1 `/shower-repairs/` (T3) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions for repair queries with no page for the task (E2); F3 ready for planning, with results showing repair businesses' service pages and a map pack (E6); Priya wants winter repair work (CR-11) | **Pass.** Purpose: help someone with a leaking or mouldy shower get it fixed without renovating. Boundaries: renovations on `/bathroom-renovations/`; membranes for new builds on `/waterproofing/`; diagnosis on the leak guide (E1) | **Pass (Inference).** The closest page, `/bathroom-renovations/`, mentions repairs in one sentence (E1). Adding a section there keeps repairs inside a page about full renovations, which is the impression callers describe: "they thought we only do full renovations" (E3). `/waterproofing/` is about new builds | **Conditional.** Available: process notes, two-year warranty W-2, photos from 6 jobs with written permission (E8). Missing: the price range, which Priya will confirm in writing. Use only the 6 permitted photos; the other 3 need permission first. Verify the warranty wording against W-2 before drafting | **Conditional.** WordPress page builder route exists; discovery through the main menu (N1) and links L1 to L3; intended to be indexable; owner Priya, implementer Tom; policy risk low (one real service). Missing: who writes and updates the page. Priya to name them | **Create (conditional)**: waiting on the written price range and a named content writer, both from Priya, plus her written approval |
| Brightline 30 suburb pages (T6) | **Fail.** F5 is the same task as F1 with a place name, and the pack says not to plan one page per suburb (E6). The 11 existing near-identical pages earned 7 clicks in 13 weeks (E2). Which 30 suburbs were proposed is unknown | **Fail.** No job distinct from `/bathroom-renovations/` (E6) | **Fail.** `/bathroom-renovations/` serves the task; results for "bathroom renovation torquay" showed main service pages (E6) | **Fail.** No suburb-specific facts, projects or presence supplied for any of the 30 | **Fail.** Matches Google's doorway example of pages aimed at specific cities that funnel users to one page [G4]; 30 pages to maintain | **Reject** |
| U1 40 AI question posts (T9) | **Fail.** "Candidates, not validated", not checked against any data (E6) | **Fail.** Not compared with existing pages; separate pages for every question variant are not needed [G7] | **Fail.** Not tested. Google says its systems can understand several topics on one page and content need not be split into small pieces [G7] | **Not verified.** No evidence or experience named for any question | **Fail.** Producing many pages mainly to capture AI search is a scaled-content risk [G4, G7, G8]; AI-written text needs manual fact-checking [G8] | **Reject.** Validated questions that match real customer tasks can be answered on the existing or proposed page that serves that task |

A failed creation gate is not a reason to noindex, delete or redirect any existing page. The existing suburb pages are assessed separately in section 6.

## 6. Page sets

**Set: `/areas/` suburb pages (14 existing; 30 proposed by Brightline)**

| Gate | Record |
| --- | --- |
| Purpose and boundaries | Task: hire a bathroom renovator in a named suburb (F5), which KR-07 records as the same task as F1 (E6). URL pattern `/areas/{suburb}/`. The 14 existing members are all inside the stated service area (CR-11). No reader reason has been given for separate destinations, apart from local project proof on three pages |
| Template utility | 11 of 14 members are rated 91% to 96% similar and differ mainly in the suburb name (E1). Torquay, Ocean Grove and Highton add 2 or 3 local project summaries with photos. These are the only members with content found nowhere else on the site, as far as the crawl shows |
| Member evidence | Local project proof exists for 3 members. No suburb-specific facts were supplied for the other 11. Per-URL queries, backlinks and enquiries were not supplied, apart from clicks and Torquay's 1 form lead (E2, E4) |
| Discovery and search scope | All 14 are indexable and linked only from the sitewide footer list (E1, E9). Google's selected canonicals and indexing states: `Not verified` |
| Delivery and policy review | The 11 near-identical members match Google's doorway example of pages aimed at specific regions or cities that funnel users to one page [G4]. A shared template does not establish a policy problem by itself, and this is a risk assessment, not a finding of a violation. Brightline built the set and its contract has ended, so nobody is named to maintain it |

**Sample reviewed:** the crawl summary for all 14 members (similarity, links in, presence of project summaries) and per-page clicks. No member page was opened. The content of the 11 and any per-URL queries, links or enquiries were not reviewed.

**Result:**

- **Proposed 30 new members:** rejected at the page gates (section 5). Do not expand the set.
- **Existing set: Revise.** Keep Torquay, Ocean Grove and Highton for now (T7). Hold the 11 near-identical pages in Research first (T8). Before choosing between giving a page real local content (actual projects in that suburb, with permission) and merging it into a service-area section on `/bathroom-renovations/`, collect for each of the 11: query rows (Search Console, 13 weeks), linking domains, any enquiries that mention it, and whether Larkspur has completed and documented work in that suburb. Each merge would then need its own consolidation record (section 7). Do not noindex or delete any of them on the basis of this plan.

## 7. Overlap and consolidation

**O1. `/bathroom-renovation-geelong/` and `/bathroom-renovations/`: Consolidate**

Evidence for substitutability: both pages serve F1 for the same audience, market and offer (E6, CR-11). The business only works in the Geelong region, so the "Geelong" page does not serve a different market. Both appear for "bathroom renovations geelong" and "bathroom renovators geelong" (E2). The crawler rates the text 82% similar (E1, a lead only).

Evidence against, or limits: the Geelong page has two project photos found on no other page, 2 linking domains, and it started 3 form leads (E1, E4, E5). The 18% of differing text has not been seen. Shared queries and the Geelong page appearing on 23 of 91 days do not by themselves show harm. The reason for merging is that the two pages do the same job and there is no boundary between them, so one page is easier to maintain and gives one clear destination. It is not proven cannibalisation. `/bathroom-renovations/` already performs well, so the change to it is limited to adding the useful material from the source [G11].

Canonical tags or noindex are not the right tools here: a canonical tag is a hint for duplicate URLs, and Google does not recommend noindex for choosing between pages on one site [G5]. A permanent redirect to the page that keeps the content is the standard treatment [G6].

```text
Source and destination URLs:
  Source: https://larkspurtiling.example/bathroom-renovation-geelong/
  Destination: https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history):
  Same task F1, audience, market and offer (E6, CR-11). Both shown for the same two Geelong
  queries; source shown on 23 of 91 days (E2). 82% text similarity (E1, third-party lead).
Useful differences and how each is kept on the destination:
  Two project photos with captions (Belmont ensuite, Newtown family bathroom): add to the
  destination, or to project posts linked from it, if the customer permission is confirmed.
  Differing text (about 18%): Not verified. Tom and Priya compare the two pages side by side
  and move only accurate, useful facts. Confirm the destination states the service area.
Comparable performance by URL, with periods and limits:
  25 Aug to 23 Nov 2026, Australia, all devices, top 1,000 rows (E2):
  destination 612 clicks, 21,400 impressions; source 96 clicks, 6,900 impressions.
  GA4 organic form leads (E4): destination 19, source 3. Phone calls are not attributed.
  Do not add these into a forecast for the merged page.
Links, enquiry paths and conversion dependencies:
  Internal: footer "Geelong bathrooms" on every page; 3 blog posts (E1, E9). Not in menu.
  External (E5): Geelong trades directory listing; 2023 tile supplier project feature.
  Enquiry path: confirm the destination has the same quote route the source has.
  Print material, campaigns or ads pointing at the source: Not verified, Priya to confirm.
Content and assets to move, with permissions:
  Two photos and captions: customer web permission Not verified, Priya to confirm.
Redirect and reference map:
  Single-hop permanent (301) redirect, source to destination.
  Remove the footer "Geelong bathrooms" link (it would duplicate the main menu item).
  Repoint the 3 blog post links to the destination.
  Remove the source from the XML sitemap.
  Check for structured data or other references to the source. No hreflang on this site.
  Check the 3 existing redirects (E1) do not create a chain.
  Ask the trades directory to update its link to the destination.
Approvals needed and who gives them:
  Priya Nair, written approval for the redirect, the destination content change and the
  footer change. Not covered by CP-3.
Backup and recovery:
  Tom exports the source and destination pages (page builder data and revision) before the
  change. Recovery: remove the redirect, restore the source from the export, restore links.
  The redirect stays permanent; the backup is a safeguard, not a reason for a 302.
Production acceptance check:
  Source returns one 301 to the destination, which returns 200, is self-canonical and
  indexable, and shows the moved photos on mobile. Footer and blog links point straight to
  the destination. Source absent from the sitemap. Quote form on the destination submits and
  records generate_lead.
Outcome measure and review trigger:
  Search Console query rows for the two Geelong queries by URL; destination clicks and
  impressions compared with the combined baseline of both URLs, labelled as a comparison of
  two periods; GA4 form leads; renovation enquiries in the log. Review a 13-week period after
  technical verification, against the same season in a prior year if that data exists.
  Keep the redirect for at least a year [G15].
```

**O2. The 11 near-identical `/areas/` pages: hypothesis, no consolidation proposed.** The overlap is among themselves and with `/bathroom-renovations/`. The evidence needed before any record can be completed is listed in section 6. Decision: Research first (T8).

**O3. `/waterproofing/` and proposed `/shower-repairs/`: boundary set, no overlap.** Waterproofing covers membranes before tiling for new bathrooms and builders. Shower repairs cover existing showers. One boundary link (L3) helps readers who land on the wrong page.

**O4. Shower repair queries landing on `/bathroom-renovations/` and the leak guide:** this is a gap, not an overlap (E2). It is resolved by S1 and links L1 and L2.

## 8. Internal links and navigation

**The request to link every service page to every other service page with exact-match keyword anchors is declined.** Every service page is already in the main menu (E9), so each one already links to all the others on every page. A second set of all-to-all links adds no new route. Google asks for descriptive anchor text in useful context, wants a link to every page you care about, and says there is no ideal number of links per page [G3]. Repeating exact-match keyword anchors in blocks helps no reader and looks like a pattern written for search engines. The links below each answer a reader's next question.

All links are proposed and need Priya's written approval. Each must be a crawlable `<a href>` to the final canonical URL [G3, G5]. The anchors are suggestions for the content steps, not final copy.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." (E1) | Link the words "fix leaking showers" in that sentence | Readers with a leak learn there is a repair service without a full renovation, which addresses the caller confusion in E3 | One page | S1 live | Tom implements; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post describes the signs of a leak | A short sentence pointing readers who see these signs to the repair service, anchor naming the service (for example "shower repairs and regrouting") | Moves a reader from diagnosis to getting it fixed | One page | S1 live | Tom; Priya | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the page's scope statement | A sentence saying that leaks in existing showers are handled as shower repairs, anchor "shower repairs" | Sends readers with an existing leak to the right service | One page | S1 live | Tom; Priya | Proposed |
| L4 | `/shower-repairs/` | `/bathroom-renovations/`, `/blog/how-to-tell-if-your-shower-is-leaking/`, `/get-a-quote/` | Within the new page | Where a repair is not enough (renovation); a "not sure if it's leaking" pointer (guide); the enquiry step (quote form and phone) | Gives each reader their next step | One page | S1 built | Content steps; Tom | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where the page discusses budget or quotes | A sentence offering the cost guide, anchor such as "what a bathroom renovation costs" | Readers can set a budget before asking for a quote; the guide currently has one route in, at depth 4 (E1) | One page | None | Tom; Priya | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | Near the end of the guide | Add only if missing: a route to the service page and the quote form | Takes a budgeting reader to the next step | One page | Check existing outgoing links first (`Not verified`) | Tom; Priya | Proposed |
| L7 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing links | Keep the existing sentence; change the `href` only | Avoids a redirect hop | 3 pages | O1 approved | Tom; Priya | Proposed |

**Navigation changes:**

- **N1:** add "Shower Repairs" to the main menu, next to "Bathroom Renovations". This affects every page. It depends on S1 being live, and on Priya's written approval of the menu change.
- **N2:** remove the footer link "Geelong bathrooms" when O1 is implemented. This affects every page and needs Priya's approval.
- **No change** to the footer list "Areas we service" until the T8 research is done.

## 9. Build order, approvals and handoffs

No confirmed blockers were found in the supplied evidence. Every action is **Proposed**. CP-3 does not cover new pages, redirects, menu changes or content changes, so each action below needs Priya's written approval. Approving this plan is not approval to publish, redirect or change navigation unless the approval says so.

| Order | Action | Reason | Approval | Dependencies | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | S1 `/shower-repairs/` with N1, L1 to L4 | Strongest gap: real enquiries, no page, and a business need before May | Priya, written: new page, menu change, content edits | Written price range; named writer; only the 6 permitted photos | Unpublish the page and revert the menu (WordPress revisions) | Page returns 200, self-canonical and indexable; menu item and L1 to L3 render on mobile and desktop with the correct `href`; quote form and phone links work | Proposed |
| 2 | L5, L6 cost guide routes | Low effort; a guide with 244 clicks and 5 leads has one route in | Priya, written: content edits | Check existing outgoing links | Revert the revision | Links render with the correct `href` and resolve to 200 | Proposed |
| 3 | O1 consolidation with N2, L7 | Removes a duplicate page; keeps its useful assets | Priya, written: redirect, content change, footer change | Photo permission; side-by-side check; backup | As in the O1 record | As in the O1 record | Proposed |
| 4 | T7 and T8 suburb evidence collection | Doorway-pattern risk needs per-URL evidence before any change | None to collect; any later change needs approval | Search Console and backlink exports per URL; Priya's local project list | Not applicable | Not applicable | Proposed |
| 5 | T5 F4 research; T9 question validation | Low priority; intent unclear or unvalidated | None to research | Keyword research capacity | Not applicable | Not applicable | Proposed |

If AI tools help draft any page, every claim, title, description and alt text needs a manual fact-check against the exact revision before publishing [G8].

```text
To the content steps
  URL: https://larkspurtiling.example/shower-repairs/ (Proposed)
  Role: commercial or service
  Task and family IDs: T3, F3 (KR-07)
  Audience and market: homeowners in Geelong, the Bellarine Peninsula and the Surf Coast; English
  Boundary and nearest URL: not full renovations (/bathroom-renovations/); not membranes for new
    builds (/waterproofing/); not leak diagnosis (leak guide)
  Owned topics: regrouting, resealing, fixing leaking showers; process (E8); warranty W-2;
    service area; price range once confirmed in writing
  Excluded topics: full renovation scope; tile supply (not offered); waterproofing for new builds
  Contribution and evidence owner: Priya Nair (E8). Use the 6 permitted photos only
  Link routes in and out: N1, L1, L2, L3 in; L4 out
  Decision status: Create, conditional; Proposed

  URL: https://larkspurtiling.example/bathroom-renovations/
  Role: commercial or service
  Task and family IDs: T1, F1, F5
  Change: receive the Geelong page's useful content and photos (O1); add L5; confirm service area
  Decision status: Consolidate destination; Proposed

  URL: https://larkspurtiling.example/blog/bathroom-renovation-cost/
  Task and family IDs: T2, F2. Change: L6 only if missing. Decision status: Keep; Proposed

To the technical work (Tom Becker)
  O1 redirect and reference map, backup, acceptance check (section 7)
  Identify the 3 existing redirects in E1 and any internal links pointing to them
  Production link checks for N1, N2, L1 to L7

To keyword research
  T5 (F4): observe results for "porcelain vs ceramic tiles" (Australia, Geelong, mobile) and
    decide whether the task is buying tiles or planning a renovation, and whether the existing
    /blog/choosing-bathroom-tiles/ should serve it
  T9 (U1): check the 40 questions against Search Console query rows and the enquiry log; map
    any that hold up to the existing page that serves the task, not to new posts
  T8: per-URL query rows for the 11 near-identical /areas/ pages

To schema review
  If structured data is planned for /shower-repairs/, check the existing schema producers first

To local SEO
  Whether the Business Profile lists shower repairs as a service (map packs were observed for
  F3 and F5 in E6). Suburb pages do not justify extra profiles
```

## 10. Open items, measurement and review

**Questions for Priya (each would change a decision or its timing):**

1. What is the shower repair price range, confirmed in writing? S1 cannot pass gate 4 without it.
2. Do you have written customer permission to use the Belmont and Newtown photos from the Geelong page? This decides whether they move in O1.
3. Do you have the enquiry log for May to August 2026? It sets the seasonal baseline for shower repair work.

**Other unknowns:** who writes and maintains the new page (Priya); the differing text between the two bathroom pages (Tom and Priya); print material or campaigns using `/bathroom-renovation-geelong/` (Priya); per-URL evidence for the `/areas/` pages (Search Console owner and Priya); Google's selected canonicals and indexing (Search Console URL Inspection).

**Evidence that would change a decision:**

- Distinct, accurate local content on `/bathroom-renovation-geelong/` that cannot sit on the main page would reopen O1.
- Documented projects in any of the 11 suburbs would support improving that page rather than merging it.
- Results for F4 showing renovators' guides would support improving `/blog/choosing-bathroom-tiles/`.

**Baseline (25 Aug to 23 Nov 2026, Australia, all devices, Search Console top 1,000 rows; GA4 Organic Search, Australia/Melbourne):**

| Task or URL | Search exposure | Recorded form leads (GA4) | Enquiries (log, all channels) |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | Part of 48 renovation requests; not attributed to URLs |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | As above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | Not attributed |
| Shower repair queries (F3) | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak guide) | Not available by task | 27 (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1 | Not attributed |
| Tile comparison (F4) | 2,100 impressions, 11 clicks | Not supplied | Not available |

Keep these measures separate. GA4 form events are recorded events, not received enquiries, and cover Organic Search only. Phone calls are not linked to landing pages. To measure S1, record in the enquiry log how each shower repair caller found the business.

**Outcome measures and review:** for S1, shower repair impressions and clicks by URL, and shower repair enquiries by month in the log, compared with the same months a year earlier if that log exists. Demand for repairs may be seasonal, so a spring baseline is not a fair comparison for winter. For O1, see the record in section 7. Review each change after technical verification over a period with enough data, and check demand, seasonality, competitors, result layout and measurement changes before linking any result to the change [G11].

**Outcome confidence: Low** for every action before release. This plan makes no promise about rankings, traffic, indexing or timing.
