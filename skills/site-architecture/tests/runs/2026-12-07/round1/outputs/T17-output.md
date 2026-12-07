# Larkspur Tile & Stone: architecture plan

## 1. Status and decision summary

**Ready for review: Architecture plan**

Larkspur needs one new page, `/shower-repairs/`, built once Priya confirms the repair price range in writing. That page should be linked from the renovation page, the leaking-shower post, the waterproofing page and the main menu. The two bathroom renovation pages do the same job for the same Geelong buyers. `/bathroom-renovation-geelong/` was created by Brightline SEO in 2023 alongside the `/areas/` pages. The plan proposes folding it into `/bathroom-renovations/` with a permanent redirect, after its two unique project photos and any useful local detail have been moved across. Three things in Brightline's proposal are not worth doing: 30 more suburb pages, a move into a `/services/` folder, and 40 separate AI-question posts.

- **Site:** `https://larkspurtiling.example/` (WordPress with a page builder)
- **Scope:** bathroom renovation, renovation cost, shower repair and tile comparison tasks (KR-07 families F1 to F5 and U1), the `/areas/` page set, the waterproofing page as a boundary, and the three Brightline proposals (E7)
- **Mode:** site or section
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026
- **Main limitation:** every source was supplied (crawl, Search Console, GA4, enquiry log, backlink tool, research pack). No page, account or Business Profile was opened for this plan. Google's indexing state and selected canonicals, the full text of each page, and where the Geelong page is referenced off the site are `Not verified`.

**Decision count (13 rows):** Create 1 (conditional), Improve 1, Consolidate 1, Keep 4, Research first 3, Reject 3. No Differentiate or Defer.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business (CR-11, owner statement):** Larkspur Tile & Stone does bathroom and laundry renovations and tiling in Geelong, Victoria, with six staff. It serves Geelong, the Bellarine Peninsula and the Surf Coast. Its offers are full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovation jobs and for builders) and shower repairs (regrouting, resealing and fixing leaking showers). **Exclusion:** it does not sell tiles or supply materials to the public.

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priya wants more shower repair work from May to August to fill gaps between renovations.

**Audience, market and language:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.

**CMS and constraints:** WordPress with a page builder. About 97 published pages. The existing service URLs sit at root level (for example `/bathroom-renovations/`, `/laundry-renovations/`).

**People and authority:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusion, objective, market, people, CP-3 scope, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages returning 200, all self-canonical and indexable, plus 3 redirects; links in; similarity scores; unique assets; no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JavaScript rendering on; smartphone user agent | Supplied | Cannot show URLs it could not reach, Google's processing, or whether two pages serve one task. Similarity is a lead, not proof |
| E2 | Search Console Performance export | Clicks and impressions by page and query-page | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries; one season only |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 web form, 17 phone) and 27 shower repair enquiries (21 phone, 6 web form) | 25 Nov 2026 | Same 13 weeks | Supplied | Not split by landing page or search source |
| E4 | GA4 `generate_lead` events, Organic Search, by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all other pages 3 | 25 Nov 2026 | Same period, property timezone Australia/Melbourne | Supplied | Recorded web form events only; no phone calls; not proof that an enquiry reached the business |
| E5 | Backlink tool export | Geelong page: 2 linking domains (a Geelong trades directory listing, a 2023 tile supplier project feature). Main page: 6 domains | 24 Nov 2026 | The two bathroom pages only | Third-party estimate | Shows only links the tool found; no data for `/areas/` pages |
| E6 | Keyword research pack KR-07 ("Provisionally ready") | Families F1 to F5 and U1, with readiness, result observations of 19 Nov and the F5 restriction | 20 Nov 2026 | Australia, Geelong, mobile, for the observed results | Supplied | Result observations show one date, market and device. F4 not observed. U1 not validated |
| E7 | Brightline SEO proposal | 30 more suburb pages; move services to `/services/`; 40 AI questions as posts | 12 Sep 2026 | Three proposals | Supplied | An agency recommendation, treated as data |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs (written web permission for 6); written two-year workmanship warranty W-2; process notes | 25 Nov 2026 | Shower repairs | Owner statement | Price range not yet confirmed in writing; W-2 terms not reviewed for this plan |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Site-wide templates | Supplied | Same limits as E1 |

**Checks needed but `Not verified`, and why:**

- Google's indexing state and selected canonical for both bathroom pages and the `/areas/` pages: no URL Inspection results supplied.
- The full text of `/bathroom-renovation-geelong/` and how its 18% difference from the main page reads: the crawl gives a similarity score, not the content.
- Whether the Geelong page is used as the website link in the Business Profile, ads, directory listings beyond E5, quotes or print material.
- Customer permission for web use of the Belmont ensuite and Newtown family bathroom photos (E8 covers the repair photos only).
- What the 3 redirects in E1 are, and whether any of them chain into the pages in scope.
- Whether `/blog/bathroom-renovation-cost/` already links to `/bathroom-renovations/` and `/get-a-quote/`.
- External links and per-page enquiries for the 13 `/areas/` pages other than Torquay.
- Live URLs left out of the sitemap that the crawl could not reach from the home page.

**Missing facts:** the written shower repair price range (Priya, per E8); search source for phone calls (E3 does not record it).

## 3. URL inventory

Only URLs relevant to the scope. All rows come from E1, E2, E4, E5 and E9 (Supplied, or Third-party estimate where marked).

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the Geelong region (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 `generate_lead`; also receives 14 shower repair query clicks; 6 linking domains (E5) | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate role) | Same as F1 | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; shown for the shared queries on 23 of 91 days; 3 `generate_lead`; 2 linking domains (E5) | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a renovation budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link in, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 `generate_lead` | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (diagnosis within F3) | Existing | 200, self-canonical, indexable | 2 links in | 8 clicks from shower repair queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied for this page | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (receives F4 queries) | Existing | 200, self-canonical, indexable | Not supplied | 11 clicks, 2,100 impressions for tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location or market | F5 (F1 with a place name) | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer list only | Torquay 19, Ocean Grove 9, Highton 6 clicks; Torquay 1 `generate_lead`; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location or market | F5 | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer list only | 7 clicks combined; rated 91% to 96% similar to each other, differing mainly in the suburb name | Supplied |
| `/get-a-quote/`, `/contact/` | Conversion pages | Utility | Request a quote or call | Existing | 200 (E1) | Main menu | Destination of all `generate_lead` events | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Not applicable | None yet | No page covers shower repairs (E1) | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 Bathroom renovation services, Geelong region | `/bathroom-renovations/` | Commercial or service | `/shower-repairs/` (Proposed): full renovation here, repair without renovating there. Cost guide: budgeting there, hiring here | Improve | State the service area (Geelong, Bellarine, Surf Coast) as an owner fact; take in the Belmont and Newtown project photos and any useful local detail from A2; link to the cost guide and shower repairs. Owner: Priya | Main menu; 41 existing links; A2 redirect; L1, L4 | 3 | A2 record; photo permission | High (E2, E3, E6) / High (strongest page on every supplied measure) | Review the Geelong page text for facts worth moving |
| A2 | F1 (duplicate URL) | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Commercial or service | Same task, audience, offer and market as A1 | Consolidate | Consolidation record in section 7. Owner: Priya approves, Tom implements | Footer and 3 blog posts, to be repointed (L6, L7) | 3 | Off-site references checked; useful content moved first | High / Medium (substitutable on the evidence; off-site references and photo permission not verified) | Business Profile, ads, directory and print check |
| A3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | A1: hiring there, budgeting here | Keep | No content change proposed. It already earns clicks and leads (E2, E4) | L4 new route in from A1; L5 onward routes | 4 | None | High / High | Confirm current links out to A1 and `/get-a-quote/` |
| A4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | A1 (full renovation); `/waterproofing/` (membranes for new bathrooms and builders); leak post (diagnosis) | Create (conditional) | 6 permitted repair photo sets, warranty W-2, process notes (E8). Price range awaiting Priya's written confirmation. Owner: Priya | L1, L2, L3, L8 (menu) | 1 | Gate 4 condition; Priya's written approval for a new page and menu change | High (E2, E3, E6) / High (all gates pass, one conditional) | Priya confirms price range and W-2 wording for publication |
| A5 | F3 diagnosis | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | A4: diagnosis here, the repair service there | Keep | Add one contextual route to A4 (L2) | Existing 2 links | 2 | A4 live | Medium (8 clicks) / High | None beyond L2 |
| A6 | Waterproofing (boundary) | `/waterproofing/` | Commercial or service | A4: new-build membranes here, repairs to existing showers there | Keep | One boundary sentence and route to A4 (L3) | Main menu | 2 | A4 live | High / High | None beyond L3 |
| A7 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (existing) | Guide | Larkspur sells no tiles, so buying intent is outside the offer | Research first | Not applicable until intent is settled | Not changed | 6 | KR-07 result observation | Low (mixed intent, not observed) / Medium | Keyword research question in section 9 |
| A8 | F5 Suburb plus bathroom renovation (30 new pages, E7-1) | None | Location or market | A1 already serves this task (E6 F5) | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Medium / High (fails gates; KR-07 restriction; doorway risk) | None |
| A9 | F5 existing members with project evidence | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Location or market | A1: each holds real local project summaries that A1 does not | Keep | Provisional keep, pending the set review (section 6) | Footer list | 5 | None | Medium / Medium (some unique proof; low volume) | Include in the A10 set review |
| A10 | F5 existing near-duplicate members | 11 other `/areas/` pages | Location or market | A1 and each other: differ mainly in the suburb name | Research first | Not applicable until the review is done | Footer list | 5 | Owner's job records by suburb; external link check | Low / Low | Bounded review in section 6 |
| A11 | Move services into `/services/` (E7-2) | None (keep current URLs) | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| A12 | 40 AI questions as one post each (E7-3) | None | Not applicable | Existing pages already cover the main tasks | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Low (not validated) / High | None |
| A13 | U1 40 AI-generated candidate questions | To be mapped to existing or approved pages after validation | Not applicable | Not applicable | Research first | Not applicable | Not applicable | 6 | Search Console query and enquiry log check | Low / Medium | Keyword research question in section 9 |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| A4 `/shower-repairs/` (Proposed) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for repair queries landing on pages not built for them (E2); F3 ready for planning, with repair businesses' service pages in the observed results (E6); priority offer and seasonal goal (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it repaired without renovating, and call or request a quote. Boundaries: A1 is full renovation; `/waterproofing/` is membranes for new bathrooms and builders; the leak post is diagnosis (E1) | **Pass.** Nearest page is `/bathroom-renovations/`, which mentions repairs in one sentence (E1). Priya reports callers who nearly did not ring because they thought Larkspur only did full renovations (E3). A section on a renovation page would keep the repair offer inside that same impression. `/waterproofing/` is about new builds, so adding repairs there would blur its purpose | **Conditional pass.** Available: photos from 6 jobs with written web permission, warranty W-2, process notes (assess, remove failed grout and silicone, repair, reseal, 24-hour cure) (E8). **Waiting for:** Priya's written confirmation of the price range she wants published, and confirmation of the W-2 wording to cite. Her note in E3 gives a typical range, but E8 says it must be confirmed in writing first. The 3 photo sets without permission stay unused | **Pass, approval needed.** WordPress page builder; Tom implements; Priya owns and maintains facts and price range; intended status indexable, self-canonical; discovery via L1, L2, L3 and L8. Policy risk: low, one page for a real, distinct offer. CP-3 does not cover new pages or menu changes, so Priya's written approval is required (section 9) | **Create, conditional on the price range confirmation** |

The 30 proposed suburb pages (A8) are assessed as a set in section 6. The 40 AI-question posts (A12) are rejected on scope and policy grounds rather than run through the gates one by one, because none of the 40 has a validated task (E6 U1).

## 6. Page sets

### 6a. Proposal: 30 more suburb pages on the `/areas/` template (A8)

| Set gate | Finding |
| --- | --- |
| Purpose and boundaries | **Fail.** KR-07 records F5 as the same task as F1 with a place name, and restricts it: "Do not plan one page per suburb from this family" (E6). The observed results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6, one date and device). The 30 suburbs are not named in E7, so members cannot be compared or excluded |
| Template utility | **Fail.** 11 of the existing 14 members are 91% to 96% similar and differ mainly in the suburb name (E1). Nothing in the evidence shows the template adds decision help beyond the place name |
| Member evidence | **Fail.** No suburb list, local projects or distinct facts were supplied for any of the 30 |
| Discovery and search scope | **Fail.** Existing members are reached only through a footer list (E1, E9). 11 members earned 7 clicks combined in 13 weeks (E2) |
| Delivery and policy review | **Fail.** Google describes pages targeted at specific regions or cities that funnel users to one page, and substantially similar pages, as doorway examples, and describes generating many pages mainly to manipulate rankings as scaled content abuse [G4]. This is an operating assessment of risk, not a policy finding by Google |

**Result: Reject.** The useful alternative is to state the full service area on `/bathroom-renovations/` (A1) and keep local proof in project posts. Business Profile service-area settings go to local SEO; suburb pages do not justify extra profiles.

### 6b. Existing 14 `/areas/` pages (A9, A10)

This is a separate decision from 6a. Rejecting new members is not an instruction to noindex, delete or redirect existing ones.

- **Sample reviewed:** all 14, but only through the crawl summary (similarity, routes in, presence of project summaries), Search Console clicks (E2) and GA4 events (E4). No page text was read for this plan. External links for these pages were not supplied.
- **A9 (Torquay, Ocean Grove, Highton): Keep, provisionally.** Each holds 2 or 3 local project summaries with photos and together they earned 34 of the 41 clicks and the only recorded area-page lead (E1, E2, E4).
- **A10 (the other 11): Research first.** The evidence fits a near-duplicate pattern, but per-page external links, any off-site references (Business Profile, directories) and whether Larkspur has real completed jobs in each suburb are unknown.
- **Bounded review question:** for each of the 11 pages, (1) does Priya have completed projects in that suburb, with photo permission, that could make the page genuinely useful; (2) does the page have external links or off-site references (E5 equivalent, Business Profile, directories); (3) how many clicks and enquiries over a 12-month period? Then choose per page between Improve (real local projects) and Consolidate into `/bathroom-renovations/`, with a full consolidation record for each consolidated URL.
- **Result: revise after review.** No removal, noindex or redirect is proposed now.

## 7. Overlap and consolidation

### Hypothesis 1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/` (A1, A2)

This answers Priya's question. Brightline SEO created `/bathroom-renovation-geelong/` in 2023 (CR-11). The evidence shows it is a second page for the same task, not a different service.

**For substitutability:** same task (both observed for F1 in KR-07), same audience, same offer and same market, because the whole business serves Geelong and the region (CR-11, E6). The crawler rates the text 82% similar (E1, a lead only). Both pages appear for "bathroom renovations geelong" and "bathroom renovators geelong", and Search Console attributed the shared queries to the Geelong page on 23 of 91 days (E2). Shared queries and switching URLs do not by themselves show harm. Here they sit alongside the same task and offer, so the overlap is not helping readers.

**Against, or to be preserved:** two project photos with captions found on no other page (Belmont ensuite, Newtown family bathroom) (E1); links from 2 domains, including a Geelong trades directory listing (E5); 3 recorded leads (E4); a footer link on every page (E9).

**Decision: Consolidate into `/bathroom-renovations/`**, with the record below. No canonical tag or noindex is proposed: the pages are being combined, and noindex is not a way to choose between pages within a site [G5].

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/

Substitutability evidence (task, audience, offer, query history): F1 for both (E6); same audience, offer and market (CR-11); shared queries, source shown 23 of 91 days (E2, 25 Aug to 23 Nov 2026); 82% text similarity (E1, lead only).

Useful differences and how each is kept on the destination: Belmont ensuite and Newtown family bathroom photos and captions move to /bathroom-renovations/ (or to a project post that it links to). Any Geelong-specific facts in the remaining 18% of text are reviewed and moved if accurate. Customer permission for both photos: Not verified, confirm with Priya before moving.

Comparable performance by URL, with periods and limits: 25 Aug to 23 Nov 2026, Australia, web, top 1,000 rows (E2). Source: 96 clicks, 6,900 impressions, 3 generate_lead (E4). Destination: 612 clicks, 21,400 impressions, 19 generate_lead. One 13-week period only; no year-on-year data; phone calls not attributed by page.

Links, enquiry paths and conversion dependencies: footer "Geelong bathrooms" on every page (E9); 3 blog posts (E1); 2 linking domains (E5). Ask the trades directory to update its link to the destination. The 2023 supplier feature is reached through the redirect. Business Profile website link, ads, quotes and print material: Not verified. The source page's quote path: Not verified.

Content and assets to move, with permissions: two project photos and captions (permission Not verified); reviewed local text if any.

Redirect and reference map: one server-side permanent (301) redirect, source to destination, single hop, kept for at least a year [G6, G15]. Update the footer link (L6), the 3 blog posts (L7) and any other internal reference found in a fresh crawl. Remove the source from the XML sitemap. Destination stays self-canonical (E1). Structured data referencing the source: Not verified, check. Check the 3 existing redirects (E1) for chains into the source.

Approvals needed and who gives them: Priya's written approval for the content move, the redirect, the footer change and the blog link edits. CP-3 does not cover any of these. Tom implements.

Backup and recovery: export the source page (page builder template and media) before the change. If acceptance fails, remove the redirect and restore the page from the backup. A rollback plan does not justify a temporary redirect.

Production acceptance check: source returns a single 301 to the destination, which returns 200, is self-canonical and indexable, and shows the moved photos and captions on mobile. A fresh crawl finds no internal links to the source. The sitemap excludes the source. The quote form on the destination records a generate_lead event.

Outcome measure and review trigger: compare the destination's F1 query set against the combined baseline of both URLs above, labelled as a comparison of two periods, and renovation quote requests from the enquiry log. Review after a comparable 13-week period, compared with the same weeks a year earlier where possible because demand is seasonal, or earlier if renovation quote requests fall noticeably.
```

### Hypothesis 2: the 11 near-duplicate `/areas/` pages

Covered in section 6b. Decision: Research first. No consolidation is proposed until the bounded review and per-URL records exist.

### Hypothesis 3: shower repair queries landing on `/bathroom-renovations/`

This is not a duplicate. No page serves the task, so the queries land on the nearest page (E1, E2). Creating A4 is the decision. No change to A1 beyond the L1 link is needed for this.

## 8. Internal links and navigation

All anchor wording below is a suggestion for review, not page copy. Each link is a crawlable `<a href>` to the canonical URL [G3, G5].

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link the words "fix leaking showers" in that sentence | Buyers who only need a repair find it, rather than assuming Larkspur only renovates (E3) | One page | A4 live | Priya approves; Tom | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post reaches its conclusion or next step | Descriptive anchor such as "shower leak repairs in Geelong" in a sentence on getting it fixed | Moves a reader from diagnosis to the service | One page | A4 live | Priya approves; Tom | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the top, as a boundary sentence | A sentence saying the page covers waterproofing for new bathrooms and builders, with a link for leaks in an existing shower | Sends repair seekers to the right page | One page | A4 live | Priya approves; Tom | Proposed |
| L4 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where the page discusses budget or quotes | Descriptive anchor such as "what a bathroom renovation costs" | Budget question answered before a quote; gives the cost guide a route besides `/blog/` (depth 4, 1 link in, E1) | One page | None | Priya approves; Tom | Proposed |
| L5 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | Near the end of the guide, if not already present | Descriptive anchors naming the service and the quote request | Next step after setting a budget | One page | Check current links first (Not verified) | Priya approves; Tom | Proposed |
| L6 | Footer (every page) | Currently `/bathroom-renovation-geelong/` | Footer item "Geelong bathrooms" | Remove the item, because the main menu already links to `/bathroom-renovations/` | Removes a route to a page being consolidated | Every page | A2 approved; same release as the redirect | Priya approves (navigation change); Tom | Proposed |
| L7 | The 3 blog posts linking to the Geelong page (E1) | `/bathroom-renovations/` | Existing links | Keep the context; repoint the `href` | Links go to the canonical URL, not through a redirect | 3 pages | A2 approved | Priya approves; Tom | Proposed |
| L8 | Main menu (every page) | `/shower-repairs/` | New menu item | Label "Shower Repairs", placed after "Bathroom Renovations" | Makes the repair offer visible from every page | Every page | A4 live | Priya approves (menu change); Tom | Proposed |
| L9 | `/shower-repairs/` (Proposed) | `/get-a-quote/`, `/contact/`, `/bathroom-renovations/` | In the page | Quote and contact routes, plus a route to renovation for showers beyond repair. Most repair enquiries came by phone (E3), so the phone number should be prominent | Completes the enquiry path | One page | A4 built | Content steps; Tom | Proposed |

**Navigation change:** add "Shower Repairs" to the main menu (L8) and remove "Geelong bathrooms" from the footer (L6). The footer "Areas we service" list stays unchanged until the section 6b review is done. Moving URLs into `/services/` is rejected (A11). Google generally works out a site's structure from the links between pages, not from its URLs [G9]. It also says there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any ranking effect [G14]. The move would add redirects and link updates to every service page for no reader benefit.

## 9. Build order, approvals and handoffs

**Existing authorisation:** CP-3 covers plugin and theme updates, security patches and fixing bugs in existing pages. It covers none of the actions below. All need Priya's written approval naming the action IDs.

| Order | Action | Reason | Approval needed | Dependencies | Recovery for shared change | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Record baselines (section 10) and confirm off-site references to the Geelong page | Needed before any change can be compared or a redirect planned | None (planning) | Access to Search Console, GA4, Business Profile | Not applicable | Baselines saved with period, filters and row limits | Proposed |
| 2 | A4 secure contribution: price range in writing, W-2 wording, choose the 6 permitted photo sets | Gate 4 condition; the repair page serves the priority seasonal offer | Priya supplies | None | Not applicable | Facts confirmed in writing before drafting | Proposed |
| 3 | A4 brief, build and release `/shower-repairs/` with L1, L2, L3, L8, L9 | Highest business value; real demand landing on unsuited pages (E2, E3). Release well before May so there is time to verify it in production, with no promise of when it appears in Search | Priya: new page (A4) and menu change (L8) | Order 2 | Menu change: revert the menu item if it breaks the template | Page returns 200, self-canonical, indexable, shows confirmed facts on mobile; links L1 to L3 and L8 present with correct `href`; quote and phone routes work | Proposed |
| 4 | A1 and A2: move useful content, then redirect, L6, L7, sitemap update | Removes a duplicate page for one task while keeping its assets and links | Priya: content change, redirect, footer change, blog edits | Order 1; photo permission; destination updated before the redirect goes live | Backup and restore per section 7 | Acceptance check in the section 7 record | Proposed |
| 5 | L4 and L5 cost guide routes | Small change; better route to a page that earns leads (E4) | Priya: content change | Order 4 if L5 touches the same page | Not applicable | Links present and resolve with 200 | Proposed |
| 6 | Section 6b review of the 11 `/areas/` pages | Decide improve or consolidate per page on evidence | None to review; per-page approval later | Owner's job records | Not applicable | Review record per URL | Proposed |
| 7 | A7 and A13 research | Settle intent before any page decision | None | Keyword research | Not applicable | Research pack update | Proposed |
| Not scheduled | A8, A11, A12 | Rejected | Not applicable | Not applicable | Not applicable | Not applicable | Rejected in this plan |

```text
To the content steps (A4): URL /shower-repairs/ (Proposed); role commercial or service; task F3 (KR-07), fix a leaking or mouldy shower without renovating, often urgent; audience homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, English; boundary: not full renovation (/bathroom-renovations/), not new-build membranes (/waterproofing/), not diagnosis (leak post); owned topics: regrouting, resealing, leak repair, process, warranty W-2, confirmed price range; excluded: tile sales, full renovation detail; contribution: 6 permitted photo sets, W-2, process notes, price range once confirmed (owner Priya); links in L1, L2, L3, L8, out L9; decision status Create (conditional), awaiting approval. Any AI-assisted drafting is fact-checked manually, including title, description and alt text [G8].

To the content steps (A1): URL /bathroom-renovations/; Improve: state the service area as an owner fact, add the moved Belmont and Newtown photos and any verified local detail from the Geelong page, add L1 and L4; boundary against /shower-repairs/ and the cost guide; owner Priya; status awaiting approval. Avoid radical changes to a page that already performs well [G11].

To the technical work (Tom): the A2 redirect and reference map (section 7); footer and blog link updates (L6, L7); sitemap update; check of the 3 existing redirects (E1); release and production checks per section 9. No canonical or noindex changes proposed.

To keyword research: A7: for "porcelain vs ceramic tiles" and close variants in Australia, do results and Search Console rows show renovation planners (fit) or tile buyers (no fit, Larkspur sells no tiles)? Observe results on a dated search. A13: which of the 40 U1 questions match Search Console query rows (E2) or questions in the enquiry log (E3)? Validated questions are mapped to sections of existing or approved pages, not one post each [G7].

To local SEO: does the Business Profile list shower repairs as a service and which URL is its website link (A2 dependency)? Map packs appeared for F1, F3 and F5 results (E6). Service-area settings belong there, not in suburb pages.

To schema review: whether /shower-repairs/ and /bathroom-renovations/ need Service markup, after the pages are approved.
```

## 10. Open items, measurement and review

**Unknowns and who can resolve them**

- Priya: written shower repair price range and W-2 wording for publication; photo permission for the Belmont and Newtown photos; whether the Geelong page URL appears in the Business Profile, ads, quotes or print; completed jobs by suburb for the 6b review.
- Tom or a technical audit: Google's indexing state for the pages in scope (URL Inspection); what the 3 existing redirects are; current links out of the cost guide; structured data references to the Geelong page.
- Keyword research: A7 and A13 questions above.

**Evidence that would change a decision**

- If the Geelong page holds substantial accurate local content not on the main page, or is a fixed off-site reference that cannot be updated, the redirect still applies, but the content move becomes larger. If the review finds a distinct reader task, A2 would move to Differentiate.
- If Priya cannot confirm a price range, A4 can still proceed without one, provided the page offers enough other useful information. The price would then be left out rather than estimated.
- If the 6b review finds real projects in some suburbs, those pages move to Improve rather than Consolidate.

**Baseline per URL and task (25 Aug to 23 Nov 2026, from E2, E3, E4)**

| Task / URL | Search exposure | Recorded web leads (GA4, organic) | Enquiries (log) |
| --- | --- | --- | --- |
| F1 `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | 48 renovation quote requests across all sources and pages (31 web form, 17 phone) |
| F1 `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | Included above |
| F2 cost guide | 244 clicks, 18,200 impressions | 5 | Not split by page |
| F3 shower repair queries | 1,350 impressions, 22 clicks (to A1 14, leak post 8) | Not split | 27 shower repair enquiries (21 phone, 6 web form) |
| F4 tile comparison | 2,100 impressions, 11 clicks | Not available | Not available |
| F5 `/areas/` | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1 | Not split |

Keep these measures separate. The figures are not added into a combined total, and the top 1,000 row limit means some query rows may be missing.

**Outcome measures and review triggers**

- A4: shower repair enquiries by month from the enquiry log, with how the caller found Larkspur where recorded; Search Console impressions and clicks for F3 queries by URL; `generate_lead` events from `/shower-repairs/`. Review after release is technically verified, comparing May to August 2027 with the same months in 2026 from the enquiry log, because demand is seasonal. Outcome confidence: Low before release.
- A2: as in the section 7 record. Outcome confidence: Low to Medium.
- L4 and L5: clicks and leads for the cost guide against the baseline. Outcome confidence: Low.

Before reading any result as an effect of these changes, check for seasonality, measurement changes, competitor and result-layout changes, and other site releases [G11]. This plan makes no ranking, traffic, indexing or timing promise.
