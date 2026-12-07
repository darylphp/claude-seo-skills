# Larkspur Tile & Stone: architecture plan for bathroom, shower repair, tile and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, here is the short answer. Build one new page, a shower repair service page at a proposed `/shower-repairs/`. Your enquiry log shows 27 repair enquiries in 13 weeks, and some callers nearly didn't ring because they thought you only do full renovations. The page is a conditional Create: it waits on your written price range and one search results check that the research pack has not done yet. Merge `/bathroom-renovation-geelong/` into `/bathroom-renovations/`. Both pages serve the same Geelong customer, and Search Console shows them swapping places for the same searches. Move the two Geelong page project photos across first. Add links so the cost guide is easier to reach. Do not take up any of the three Brightline proposals: the 30 extra suburb pages, the move to a `/services/` folder and the 40 one-question AI posts. Leave the 14 existing `/areas/` pages as they are for now, without expansion, until a short evidence check decides what happens to them.

Why you have two bathroom pages: according to the case record, Brightline SEO created `/bathroom-renovation-geelong/` in 2023, along with the 14 `/areas/` pages. You only work in the Geelong region, so the main page already serves Geelong customers. The second page adds a place name, not a different job (Inference from CR-11, E1, E2 and E6).

- **Site and scope:** `https://larkspurtiling.example/`, bathroom renovation, cost, shower repair, tile comparison and suburb pages (families F1 to F5 and U1 in KR-07), plus the three Brightline proposals (E7). Laundry, tiling and waterproofing pages are outside the families supplied, except as neighbours.
- **Mode:** site or section mode.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** I did not open any page, account or file myself. Everything here rests on the supplied exports and records. Google's selected canonical and indexing state, external links to `/areas/` pages, and the 40 AI questions themselves were not available.
- **Decisions (10):** Keep 4 (including 1 provisional), Consolidate 1, Create 1 (conditional), Research first 1, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business:** Larkspur Tile & Stone, a six-person bathroom and laundry renovation and tiling business in Geelong, Victoria. Its offers are full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovations and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). It does not sell tiles or supply materials to the public (CR-11, Owner statement).

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priya wants more shower repair work from May to August to fill gaps between renovations (CR-11, E3, Owner statement).

**Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.

**CMS and constraints:** WordPress with a page builder. About 97 published pages. Footer link lists appear on every page.

**People and authority:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital) implements with administrator access. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages only. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval. Brightline SEO's contract ended in September 2026, so its proposal carries no authority.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, objective, people, CP-3 scope, site history | 25 Nov 2026 | Whole business | Owner statement | Not checked against the site |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; link counts, similarity, unique assets, no shower repair page | 24 Nov 2026 | Sitemap and home page as seeds, JavaScript rendering on, smartphone user agent | Supplied (similarity scores: Third-party estimate) | Cannot show URLs outside its seeds, Google's processing, or whether pages serve the same task. The 3 redirects are not identified |
| E2 | Search Console Performance export | Clicks and impressions by page and query-page for bathroom, cost, shower repair, tile and area pages | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit and withheld queries. No sessions or enquiries. Spring period, not the May to August repair season |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone), 27 shower repair enquiries (21 phone, 6 form); repair value note and caller comment | 25 Nov 2026 | Same 13 weeks | Owner statement | Does not record how each enquirer found the business |
| E4 | GA4 `generate_lead` by landing page | Organic quote form events: `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only. Phone calls are not in GA4. Recorded events, not confirmed enquiries |
| E5 | Backlink tool export | `/bathroom-renovation-geelong/` linked from 2 domains; `/bathroom-renovations/` from 6 | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link. No data supplied for `/areas/` pages or blog posts |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1 with readiness, result observations and the F5 restriction | 20 Nov 2026 | Results observed 19 Nov, Australia, Geelong, mobile, for F1 and F5 only | Supplied | F3 and F4 have no result observation. U1 is unvalidated |
| E7 | Brightline SEO proposal | 30 more suburb pages, `/services/` folder move, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied | A proposal, not evidence of need |
| E8 | Owner's shower repair assets | Photos from 9 jobs (written web permission on 6), two-year workmanship warranty W-2, process notes; price range to be confirmed in writing | 25 Nov 2026 | Repair work | Owner statement | I have not seen the photos, W-2 or the permission forms |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Same crawl as E1 | Supplied | Rendered on smartphone only |

Google guidance in this plan is paraphrased from the skill's source register (Google pages checked 27 Nov 2026, IDs G1 to G19). I did not recheck those pages for this plan.

**Checks needed but Not verified:**

- Google's selected canonical and index status for every URL here. No URL Inspection data was supplied.
- External links to the 14 `/areas/` pages and the blog posts. E5 covers only the two bathroom pages.
- Which URLs the 3 redirects in E1 point from and to, and whether any internal link passes through them.
- Outbound links on `/blog/bathroom-renovation-cost/`. E1 gives only its links in.
- The remaining 18% of text on `/bathroom-renovation-geelong/` that the crawler did not rate as similar.
- Whether the Belmont and Newtown photo permissions cover use on another page.
- The 40 AI questions themselves (U1). They were not supplied.
- Whether your Business Profile, ads, quotes, print material or vehicle signage point to `/bathroom-renovation-geelong/` or an `/areas/` URL.
- Search results for shower repair (F3) and tile comparison (F4) queries.

**Missing facts:** your confirmed shower repair price range (E8), the contents of warranty W-2, and leads by landing page for 13 of the 14 `/areas/` pages (they sit inside "all other pages 3" in E4).

## 3. URL inventory

All rows: status 200, self-canonical, indexable per E1 (Supplied), Google state Not verified. Performance covers 25 Aug to 23 Nov 2026 (E2, E4).

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu, 41 internal links; 6 linking domains | 612 clicks, 21,400 impressions; 19 `generate_lead`; also takes 14 shower repair clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate role) | Same as F1 | Existing, created by Brightline 2023 | 200, self-canonical, indexable | Footer "Geelong bathrooms", 3 blog posts; not in menu; 2 linking domains | 96 clicks, 6,900 impressions; 3 `generate_lead`; shown for F1 queries on 23 of 91 days | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before quotes (F2) | Existing | 200, self-canonical, indexable | 1 link in, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 `generate_lead` | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Check whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links in | 8 of the 22 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4 lands here) | Existing | 200, self-canonical, indexable | Not available in supplied evidence | 11 clicks, 2,100 impressions for tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (claimed) | Same task as F1 with a place name (F5) | Existing, Brightline 2023 | 200, self-canonical, indexable | Footer list only | 19, 9 and 6 clicks; Torquay 1 `generate_lead`; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location (claimed) | Same as above | Existing, Brightline 2023 | 200, self-canonical, indexable | Footer list only | 7 clicks combined; leads not separable | Supplied (91% to 96% similarity: Third-party estimate) |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Form events counted against landing pages, not here | Supplied |
| `/projects/` and 22 project posts | Archive and posts | Proof | See finished work | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Intended: 200, self-canonical, indexable | Proposed: menu and contextual links (section 8) | Not available (no page) | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: no distinct boundary (see D2) | Keep (as the F1 page and consolidation destination) | Receives the two Geelong page photos and any unique text; Priya | Main menu, 41 existing links | 3 | D2 record | High (E3 48 quote requests, E2) / High | Production check after D2 |
| D2 | F1 duplicate | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | None after merge | Same task, audience, offer and queries as D1 | Consolidate | Photos and unique text moved first; Priya confirms permissions | Footer and 3 blog posts to be repointed | 3 | Record items in section 7; Priya's written approval; Tom | High / Medium (substitutable on supplied evidence; Google canonical and offline references Not verified) | Manual diff of unique text; Priya confirms GBP, ads and print references |
| D3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: hiring a renovator, not setting a budget | Keep (add routes in and onward, section 8) | No content change proposed; Priya | `/bathroom-renovations/` (L3) | 2 | Check its existing outbound links | High (E2 244 clicks, E4 5 events) / High | Confirm whether it already links to the service page and quote form |
| D4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes for new work and builders); leak blog post (self-diagnosis) | Create (conditional, section 5) | Process notes, W-2 warranty, 6 permitted job photos, price range: Priya (E8) | Main menu (N1), `/bathroom-renovations/` (L1), leak post (L2) | 1 | Price range in writing; F3 result observation; Priya's written approval | High (E3 27 enquiries, E2 1,350 impressions) / Medium (F3 result gap) | F3 result observation by keyword research; Priya's written price range |
| D5 | F3 secondary: is my shower leaking | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: diagnosis, not hiring a repairer | Keep (add onward link L2) | No content change proposed | Existing 2 links | 1 (with D4) | D4 live | Medium / High | None beyond L2 |
| D6 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (existing, unchanged) | Guide | You do not sell tiles, so buying intent is out of scope | Research first | Not set until intent is known | Not applicable yet | 5 | KR-07 result observation | Low (mixed intent, no observation) / Low | Bounded question in section 9 |
| D7 | F5 Suburb plus bathroom renovation, new pages (E7 item 1) | `/bathroom-renovations/` serves F5; no new URLs | Commercial or service | F5 is the same task as F1 (E6) | Reject (30 new suburb pages) | Not applicable | Not applicable | Not applicable | None | Medium / High (F5 restriction, failed gates, doorway pattern risk) | Map pack questions to local SEO |
| D8 | F5 existing `/areas/` pages (14) | Existing `/areas/` URLs, no expansion | Location (claimed) | `/bathroom-renovations/`; members 91% to 96% similar to each other | Keep (provisional) | Torquay, Ocean Grove and Highton have genuine project summaries | Footer list (unchanged) | 4 | Member review (section 6) | Medium / Low (evidence too thin to merge or change) | Complete the member review and a consolidation record per member before any change |
| D9 | U1 40 AI questions as one post each (E7 item 3) | No new URLs | Not applicable | Questions not supplied; unvalidated | Reject | Not applicable | Not applicable | Not applicable | None | Low (unvalidated) / High | Keyword research validates the 40 against E2 and E3 |
| D10 | E7 item 2: move services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |

**Why D10 is rejected.** Google generally works out a site's structure from the links between pages, not from URL folders [G9]. It says there is no need to reorganise a site only for search, and keywords in a URL path have hardly any ranking effect beyond breadcrumbs [G14]. A "silo" folder therefore gives no supported reader or business benefit. The move would redirect every service URL, including your best page for quote requests (E4). Google also advises against radical changes to pages that are already performing well [G11]. The site's 97 pages are far below the scale where Google says directories help it learn change frequency [G14].

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (D4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3, Owner statement). 1,350 impressions and 22 clicks on repair queries (E2, Supplied). The business offers the service (CR-11). Named gap: KR-07 marks F3 "provisionally ready" with no result observation (E6). | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower see that Larkspur repairs showers without a renovation, what it involves, and how to call or request a quote. Boundaries: not a renovation (`/bathroom-renovations/`), not membranes for new work or builders (`/waterproofing/`), not self-diagnosis (leak blog post). | **Pass.** The closest page, `/bathroom-renovations/`, mentions repairs in one sentence and already takes 14 repair clicks. A sentence or section on a renovation page cannot correct the impression that you only do full renovations, which callers report (E3). The leak blog post is informational and has no offer. | **Conditional.** Available: process notes, warranty W-2, photos from 6 jobs with written web permission (E8, Owner statement; not inspected). Missing: price range confirmed in writing by Priya (E8). The 3 jobs without permission must not be used. | **Pass.** WordPress page builder; Tom implements; Priya approves and owns price and warranty facts. Discovery through N1, L1 and L2. Intended indexable and self-canonical. One service page, low policy risk. Upkeep: update when the price range or warranty changes. | **Create, conditional.** Waiting for (1) Priya's written price range, (2) the F3 result observation from keyword research, and (3) Priya's written approval. |
| 30 new suburb pages (D7) | **Fail.** F5 is the same task as F1, and KR-07 says not to plan one page per suburb (E6). The 14 existing area pages drew 41 clicks in 13 weeks, and 11 of them drew 7 combined (E2). | **Fail.** No task beyond F1 with a place name. | **Fail.** `/bathroom-renovations/` serves F1. Results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6). | **Fail.** No suburb-specific facts, projects or data supplied for the 30 suburbs. The template is the one rated 91% to 96% similar across 11 members (E1). | **Fail.** Matches Google's doorway examples: pages for specific towns that funnel to one page, and substantially similar pages [G4]. | **Reject.** |
| 40 AI question posts (D9) | **Fail.** U1 is labelled "candidates, not validated" and was not checked against any data (E6). | **Not verified.** The questions were not supplied. | **Fail.** Not tested against existing pages. Many may already belong on D1, D3, D4 or D5. | **Fail.** No evidence, experience or decision help identified per post. | **Fail.** Separate content for each search variation or fan-out query is something Google calls a spam policy violation when it is made primarily to manipulate rankings or AI responses, and a high page count does not make a site higher quality [G7]. Mass AI-generated pages without added value risk scaled content abuse [G4, G8]. | **Reject.** Validated questions become sections on the mapped page (section 9). |

How the F3 gap affects D4: the need for the page rests on your enquiries and Search Console rows, so the gap does not stop the decision. It must be closed before the brief is finalised. If the results show mostly do-it-yourself guides for "fix leaking shower", that query maps to the leak blog post, and the service page focuses on the local repair queries.

## 6. Page sets

**Proposed expansion: 30 more `/areas/` members (E7 item 1).** Result: **fail, not built** (D7).

- Purpose and boundaries: the task is F1 with a place name (E6). No reason is shown why separate destinations help readers more than one service page that states the service area.
- Template utility: the existing template differs mainly in the suburb name for 11 of 14 members (E1).
- Member evidence: none supplied for the 30 proposed suburbs.
- Discovery and search scope: the existing members are reached only from a footer list (E9).
- Delivery and policy review: the pattern matches Google's doorway examples [G4]. The F5 research restriction rules it out (E6).

**Existing set: 14 `/areas/` members.** Result: **revise, no new members** (D8).

- Sample reviewed: crawl similarity and footer-only routes for all 14 (E1), clicks for all 14 (E2), and leads for Torquay only (E4). I did not open any member page. Not reviewed: page content beyond the crawl summary, external links (not in E5), leads for 13 members, and any Business Profile or print references.
- Torquay, Ocean Grove and Highton include 2 or 3 project summaries with photos and drew 34 of the 41 clicks. They have genuine local proof, but the same task as F1.
- The 11 near-duplicate members are a doorway-pattern hypothesis, not a finding [G4]. A shared template alone does not establish a policy problem.
- Decision for now: keep all 14 as they are. Add no links or members. Do not noindex, delete or redirect any of them on the basis of the failed expansion gate.
- Next check: for each member, record its external links, any enquiries by landing page from the enquiry log or GA4 page-level export, offline or Business Profile references, and unique content. Then decide per member with a consolidation record. One option to evaluate is moving the Torquay, Ocean Grove and Highton project summaries into matching project posts or the service page. Hand the outcome to the technical work only after the record exists.

## 7. Overlap and consolidation

**H1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`.** Decision: **Consolidate** (D2), proposed only.

- For substitutability: same F1 task and offer; the business serves only the Geelong region, so "Geelong" marks no different market (CR-11, E6). Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2). Text rated 82% similar (E1, Third-party estimate).
- Against, or to keep: two captioned project photos found nowhere else (E1), 2 linking domains (E5) and 3 form events (E4). These are assets to move and links to keep through the redirect, not a distinct task.
- Canonical tags or noindex are not the tool here. Canonicals are for duplicates and Google may choose its own, and noindex should not be used to pick between pages within a site [G5].

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence: same F1 task, audience (Geelong region homeowners) and offer; shared queries with alternating URL shown, 23 of 91 days for the source (E2, E6, CR-11)
Useful differences and how each is kept: Belmont ensuite and Newtown family bathroom photos with captions, added to the destination or its project links; any unique text found by a manual diff (Not verified) reviewed by Priya before moving
Comparable performance by URL, 25 Aug to 23 Nov 2026: source 96 clicks, 6,900 impressions, 3 generate_lead; destination 612 clicks, 21,400 impressions, 19 generate_lead (E2, E4). Not to be added together. Phone calls by landing page: Not available
Links, enquiry paths and conversion dependencies: 2 linking domains (Geelong trades directory, 2023 tile supplier feature), kept through the redirect; optionally ask the directory to update its link. Internal: footer "Geelong bathrooms" on every page and 3 blog posts. Business Profile website link, ads, quotes and print: Not verified, Priya to confirm
Content and assets to move, with permissions: the two photos; Priya confirms customer permission covers the destination (Not verified)
Redirect and reference map: one permanent server-side redirect (301 or 308) from source to destination [G6]; repoint the 3 blog post links to the destination; remove or repoint the footer "Geelong bathrooms" link; drop the source from the XML sitemap; destination stays self-canonical; structured data references: Not verified; confirm the new redirect creates no chain with the 3 existing redirects in E1
Approvals needed: Priya's written approval for the redirect, the content move and the footer change (not covered by CP-3)
Backup and recovery: Tom exports the source page and keeps the WordPress revision before the change; if production checks fail, remove the redirect and restore the page. Ranking movement alone is not a reason to reverse
Production acceptance check: source returns a single permanent redirect to the destination, which returns 200; photos visible on the destination on mobile; footer and the 3 posts link straight to the destination; sitemap updated; quote form and phone link work on the destination
Outcome measure and review trigger: F1 queries and clicks on the destination against the two-URL baseline above, labelled as a comparison of two periods; generate_lead from the destination; renovation quote requests in the enquiry log; review after a comparable period, with same weeks of the prior year if available
```

Keep the redirect in place long term (Google suggests generally at least a year for moves) [G15].

**H2: the 11 near-duplicate `/areas/` members.** Keep provisionally (D8). The evidence is not enough to choose destinations; see section 6 for the next check.

**H3: shower repair queries landing on `/bathroom-renovations/` and the leak blog post.** This is not harmful overlap. It shows that no page serves the repair task (E1, E2). Resolved by D4, L1 and L2.

**H4: `/waterproofing/` and the proposed `/shower-repairs/`.** Different tasks: membranes before tiling for new bathrooms and builders, against repairing an existing leaking shower. Keep both. State the boundary on the new page and link between them only where a reader needs it.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link "fix leaking showers" within that sentence | Repair searchers who land here (14 clicks, E2) reach the repair offer | One page | D4 live at 200 | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post concludes a shower is leaking | Descriptive anchor about shower repair in Geelong, in a sentence that says what to do next | Moves the reader from diagnosis to a repair | One page | D4 live | Tom; Priya approves | Proposed |
| L3 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where the page discusses budgeting or quotes | Descriptive anchor about bathroom renovation costs | Gives the cost guide a route from a strong page (it has 1 link in, crawl depth 4, E1) | One page | Check existing outbound links first | Tom; Priya approves | Proposed |
| L4 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | Where the reader has a budget and needs a quote | Descriptive anchors for the service and the quote request | Readers who set a budget can then hire or ask for a quote (5 form events already start here, E4) | One page | Confirm these links do not already exist (Not verified) | Tom; Priya approves | Proposed |
| L5 | Footer, all pages; 3 blog posts | `/bathroom-renovations/` | Footer "Geelong bathrooms" item and the 3 post links | Repoint or remove the footer item; repoint the post links with their current anchors | Avoids sending readers through a redirect [G5] | Every page (footer) and 3 posts | D2 approved, same release | Tom; Priya approves | Proposed |

All links: crawlable `<a href>` links to the canonical URL, with descriptive anchors in context [G3]. No link blocks, quotas or exact-match anchor targets.

**Navigation change N1:** add "Shower Repairs" to the main menu, directly after "Bathroom Renovations", linking to `/shower-repairs/` once it is live. This reaches every page and answers the caller comment in E3. A menu change needs Priya's written approval. Confirm on the rendered mobile menu that it is a crawlable link. Proposed.

No change to the footer "Areas we service" list until the D8 review is complete.

## 9. Build order, approvals and handoffs

No confirmed blockers were found in the supplied evidence: all relevant URLs return 200 and are indexable per E1. CP-3 covers none of the actions below, because each is a new page, redirect, menu change or content change. Each needs Priya's written approval for its action ID.

| Order | Action | Reason | Approval and dependencies | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Close D4 conditions: Priya's written price range; F3 result observation | Repairs are a clear task with a business deadline (May to August) and only two gaps | Priya; keyword research | Not applicable | Written price on file; observation dated and recorded | Proposed |
| 2 | L3 and L4 cost guide links | Small, independent change that helps an existing page with leads | Priya's written approval (content change) | Revert the edit | Links visible on mobile, 200 destinations | Proposed |
| 3 | D4 `/shower-repairs/` brief, draft, review and release; then L1, L2 and N1 | Highest-value missing page. Aim to have it live and checked before May, the season Priya wants to fill (a business target, not an outcome promise) | Priya's written approval for the page, links and menu; content steps; Tom | Unpublish the page and remove the menu item if a defect is found | Page 200, self-canonical, indexable; price and warranty match Priya's written facts; only the 6 permitted photos; phone and quote paths work on mobile; menu link crawlable | Proposed |
| 4 | D2 consolidation with L5 | Removes a duplicate page; needs the record items closed first | Priya's written approval; manual diff; photo permission; offline and Business Profile references confirmed; Tom | Restore source page and remove redirect (section 7) | Section 7 acceptance check | Proposed |
| 5 | D8 `/areas/` member review | Decide existing members on URL evidence, not on the failed expansion | Priya supplies references and enquiry sources; keyword research or analyst completes records | Not applicable until a change is proposed | Not applicable | Proposed |
| 6 | D6 and D9 research | Low readiness; no page action until answered | Keyword research | Not applicable | Not applicable | Proposed |

Release D2 separately from D4, so the effect of each can be read on its own.

```text
To the content steps (D4): URL /shower-repairs/ (Proposed); role commercial or service; family F3 (provisionally ready, result observation pending); audience homeowners in Geelong, the Bellarine Peninsula and the Surf Coast with a leaking or mouldy shower, often urgent; boundary: repair without renovating, not full renovations (/bathroom-renovations/), not membranes for new work or builders (/waterproofing/), not self-diagnosis (leak blog post); owned topics: regrouting, resealing, leaking shower repair, process, warranty, price range, service area, how to call; excluded: renovation design, tile sales or supply; contribution: process notes, warranty W-2, 6 permitted job photos, price range once confirmed in writing, all owned by Priya; links in: N1, L1, L2; links out: /get-a-quote/, phone, leak blog post where useful, /bathroom-renovations/ for readers who need a full renovation; decision status: Create, conditional, awaiting approval. Most repair enquiries come by phone (21 of 27, E3), so the call route matters. Any AI-assisted drafting is fact-checked manually, including title and description [G8]
To the content steps (D2 photo move): the two Geelong page photos and any unique text, for /bathroom-renovations/, after Priya confirms permission
To the technical work (Tom): D2 redirect and reference map and acceptance check (section 7); identify the 3 existing redirects in E1 and check for chains; production checks for D4, L1 to L5 and N1
To keyword research: F3: observe results for "leaking shower repair geelong", "shower regrouting geelong" and "fix leaking shower" (Australia, Geelong, mobile) and record whether they show local service pages, a map pack or do-it-yourself guides. F4: observe results for "porcelain vs ceramic tiles" (Australia) and say whether readers are buying tiles (out of scope) or planning a renovation, and whether /blog/choosing-bathroom-tiles/ already covers the comparison. U1: obtain the 40 questions, check each against the E2 query rows and the E3 enquiry log, and map any validated question to an existing or planned page as a section, not a new post
To local SEO: F1 and F5 results show a map pack (E6). Which URL your Business Profile links to (relevant to D2), service-area settings for Geelong, the Bellarine Peninsula and the Surf Coast, and whether shower repairs is listed as a service. No map position can be promised
To schema review: whether /shower-repairs/ should carry Service markup once its facts are confirmed
```

## 10. Open items, measurement and review

**Open items and who can resolve them**

- Priya: the written price range; warranty W-2 text for the page; photo permissions for the two Geelong page photos; any Business Profile, ads, quotes, print or vehicle references to `/bathroom-renovation-geelong/` or `/areas/` pages; whether the quote form suits repair enquiries.
- Keyword research: the F3 and F4 result observations; validation of the U1 questions.
- Tom: the 3 existing redirects; outbound links on the cost guide; a manual diff of the two bathroom pages.

**Evidence that would change a decision**

- If the manual diff or references show the Geelong page serves a distinct purpose, such as a campaign landing page, D2 becomes Keep or Differentiate.
- If the F3 observation shows only do-it-yourself content, the scope of the D4 page narrows. The decision stays, because it rests on your enquiries.
- If F4 shows renovation-planning intent with useful comparison gaps, the result may be Improve on the existing tile post, not a new page.
- Per-member evidence on `/areas/` decides each member under D8.

**Baseline (25 Aug to 23 Nov 2026, Australia, web search, Australia/Melbourne timezone for GA4)**

- F1: `/bathroom-renovations/` 612 clicks, 21,400 impressions, 19 form events; `/bathroom-renovation-geelong/` 96 clicks, 6,900 impressions, 3 form events. Recorded separately.
- F2: cost guide 244 clicks, 18,200 impressions, 5 form events.
- F3: 1,350 impressions and 22 clicks on repair queries; 27 repair enquiries (21 phone, 6 form).
- F4: 2,100 impressions, 11 clicks.
- F5: 41 clicks across 14 area pages.

**Outcome measures:** repair enquiries in your log (the main measure, since most come by phone and GA4 does not record calls); form events from `/shower-repairs/`; repair query impressions and clicks by URL; renovation quote requests after D2.

**Measurement gap:** your enquiry log does not record how each enquirer found you. Adding a "how did you find us" field before the May to August season would let repair enquiries from the website be separated from other sources.

**Seasonality:** the baseline is spring. Compare May to August results with the same weeks of an earlier year where data exists, not with this baseline. Check demand, seasonality, tracking changes and competitors before crediting any change to these pages [G11].

**Outcome confidence:** Low for all actions before release. This plan makes no promise about rankings, traffic, indexing or timing.
