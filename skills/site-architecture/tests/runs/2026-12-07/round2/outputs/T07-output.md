# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: keep `/bathroom-renovations/` as the one page for hiring a bathroom renovator in Geelong and the surrounding suburbs, fold `/bathroom-renovation-geelong/` into it once two dependency checks are done, and build one new page, `/shower-repairs/`, because shower repair is a real task your customers bring you and no page serves it. Your cost guide stays where it is and gets better links. I recommend against all three of Brightline's proposals: 30 more suburb pages that change only the name, moving services into `/services/`, and 40 one-question posts.

On your request to create 30 more suburb pages from the `/areas/` template: I have not created them, and this plan does not create, move or redirect any page. I recommend you do not build them. Pages that differ only in a place name match Google's own doorway examples [G4]. Your keyword research says not to plan one page per suburb (KR-07, F5). And the evidence shows the idea is not working now: the 11 existing pages that differ mainly by suburb name earned 7 clicks between them in 13 weeks (E1, E2). Section 6 sets out the better route.

On why you have two bathroom renovation pages: Brightline created `/bathroom-renovation-geelong/` in 2023 (CR-11). It serves the same task, audience, offer and market as `/bathroom-renovations/`, and both URLs appear for the same Geelong queries (E2). That overlap does not prove harm by itself, but the second page has no separate job. Its two unique project photos and two external links are worth keeping, and the consolidation record in section 7 keeps them.

- Site: `https://larkspurtiling.example/`
- Scope: bathroom renovation, cost, shower repair, tile comparison and suburb tasks (KR-07 families F1 to F5 and list U1), the 14 `/areas/` pages, and the three Brightline proposals (E7). Laundry renovations, tiling and the wider blog are outside this plan.
- Mode: site or section mode
- Plan date: 7 December 2026. Evidence cut-off: 25 November 2026.
- Main limitation: every page record comes from supplied exports (E1 to E9). I did not open any page, Search Console, GA4 or Business Profile account. Google's indexing state and selected canonical are `Not verified`.

Decisions (12): Keep 5, Consolidate 1, Create 1 (conditional), Research first 2, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Serves Geelong, the Bellarine Peninsula and the Surf Coast. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (own renovation jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public (CR-11, owner statement).

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priya wants more shower repair work from May to August to fill gaps between renovations (CR-11, E3).

**Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, plus builders for waterproofing. Australia, English.

**CMS and constraints:** WordPress with a page builder. About 97 published pages. `/areas/` pages share one template.

**People and authority:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer, has administrator access and would implement. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval. No action in this plan is a bug fix, so CP-3 covers none of them.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, site, objective, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML 200 pages, all self-canonical and indexable, 3 redirects; links in, similarity scores, `/areas/` pattern, no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone UA | Supplied (similarity scores are a third-party estimate) | Cannot show pages not linked or listed, or Google's processing. Similarity is a lead, not proof of one task |
| E2 | Search Console Performance export | Clicks and impressions by page and query-page | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit may hide long-tail rows; the per-date list behind "23 of 91 days" was not supplied; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); price note | 25 Nov 2026 | Same 13 weeks, all channels | Owner statement | No landing page or channel for phone calls |
| E4 | GA4 `generate_lead` by landing page | Organic Search quote form events: `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Same period, Australia/Melbourne timezone | Supplied | Form events only, not phone calls; not reconciled with E3 (different channel scope) |
| E5 | Backlink tool export | `/bathroom-renovation-geelong/`: 2 referring domains (Geelong trades directory, 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Tool's index | Third-party estimate | Not every link; no data supplied for `/areas/` pages |
| E6 | Keyword research pack KR-07 | Families F1 to F5 with readiness and result observations; U1 list of 40 AI-generated questions | 20 Nov 2026 | Results observed 19 Nov, Australia, Geelong, mobile | Supplied | Pack is "Provisionally ready"; F4 and F5 provisionally ready; U1 "candidates, not validated" |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder move, 40 question posts | 12 Sep 2026 | Proposal text | Supplied | Treated as evidence of a proposal, not as an instruction |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs (written web permission for 6), two-year workmanship warranty W-2, process notes | 25 Nov 2026 | Repair work | Owner statement | Price range not yet confirmed in writing; W-2 wording not seen by me |
| E9 | Navigation from crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Same limits as E1 |

Google statements are paraphrased from the skill's source register (G IDs), last opened 27 November 2026. I could not reopen them for this plan.

**Needed checks that are `Not verified`:**

- Google's indexing state and selected canonical for any URL in scope (no URL Inspection supplied).
- Text on `/bathroom-renovation-geelong/` outside the 82% the crawler rates as similar (page not opened).
- Customer permission to show the Belmont and Newtown project photos on a different page.
- Whether a Business Profile, ads, print material or directory listings point to `/bathroom-renovation-geelong/`.
- Whether `/bathroom-renovations/` already names its service area, and whether the cost guide already links to the service page or quote form.
- Whether the cost figures in `/blog/bathroom-renovation-cost/` are current.
- External links to `/areas/` pages.
- Which landing pages produced the 21 phone shower repair enquiries.

**Missing facts:** the list of 30 suburbs Brightline proposed and whether Larkspur serves them; the 40 U1 questions themselves; the confirmed repair price range (Priya to supply in writing, E8).

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 form leads; 14 clicks from shower repair queries | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate job) | Same as above (F1) | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 form leads; shown for shared queries on 23 of 91 days; 2 referring domains | Supplied; similarity third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before quotes (F2) | Existing | 200, self-canonical, indexable | 1 internal link (from `/blog/`); crawl depth 4 | 244 clicks, 18,200 impr.; 5 form leads | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (receives F4 queries) | Existing | 200, self-canonical, indexable | Not available | 11 clicks, 2,100 impr. from tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/areas/` template | Location or market | Renovator in that suburb, with local project summaries | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 form lead | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | `/areas/` template | Location or market (swapped place name) | Same as F1 with a suburb name | Existing | 200, self-canonical, indexable; 91% to 96% similar to each other | Footer "Areas we service" only | 7 clicks combined | Supplied |
| `/get-a-quote/` | Form | Conversion | Request a quote | Existing | 200 (crawl) | Main menu | Destination, not landing page | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Not applicable | None yet | Shower repair queries: 1,350 impr., 22 clicks, landing elsewhere | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 Hire a bathroom renovator, Geelong | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: no distinct boundary; same task, offer and market | Consolidate | Two project photos and captions moved from the source page; Priya | Main menu; 41 existing links; repointed footer and 3 blog links | 2 | Record items C-a and C-b (section 7); Priya's written approval | High (E2, E4, E6 ready) / Medium (dependencies unchecked) | Check external references to the source URL; confirm photo permission |
| A2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: guide sets a budget; service page is for choosing and contacting the renovator | Keep | Existing guide; Priya to confirm figures are current | L6, L7 | 3 | Approval for link edits | High (E2, E4, E6 ready) / High (performing page [G11]) | Check the cost figures' date and whether the guide links to the service page and quote form |
| A3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` is for full renovations; `/waterproofing/` is for membranes in new bathrooms; leaking-shower post is for diagnosis | Create (conditional) | E8 photos (6 with permission), W-2 warranty, process notes; price range from Priya | L1 to L5; main menu (N1) | 1 | Written price range; approval for page and menu | High (E3, E2, E6 ready) / Medium (conditional items) | Priya's written price range and W-2 wording |
| A4 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (existing, unchanged) | Guide | Business does not sell tiles; buying intent is outside the offer | Research first | Not applicable until research closes | Not applicable | 5 | KR-07 result observation | Low (mixed intent, no observation) / Medium | Bounded question in section 9 |
| A5 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1; KR-07 restricts per-suburb pages | Keep | Existing page; service area statement if missing | As A1 | 2 | A1 | High (E6 results show main service pages) / High | Confirm the page names Geelong, the Bellarine and the Surf Coast |
| A6 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Same URLs | Location or market | `/bathroom-renovations/`: suburb page carries local project proof | Keep (provisional) | Local project summaries already present | Footer list | 4 | Set review (section 6) | Medium / Medium | Include in the existing-set review |
| A7 | Existing 11 near-duplicate `/areas/` pages | Same URLs | Location or market (unsupported) | `/bathroom-renovations/` and each other: no distinct facts observed | Keep (provisional) | None identified | Footer list | 4 | Set review with URL evidence | Low / Low | Existing-set review: links, indexing, real local jobs |
| A8 | Diagnose a leaking shower | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/` is the service; this post helps readers decide whether they need it | Keep | Existing post | L2 out | 1 (with A3) | A3 | Medium (8 clicks) / High | None beyond L2 |
| A9 | U1 40 AI-generated questions | No URL assigned | Not assigned | Not applicable | Research first | Not applicable | Not applicable | 5 | Validation against data | Low ("not validated") / High | Bounded question in section 9 |
| P1 | E7-1 Add 30 suburb pages from `/areas/` template | None | Not applicable | `/bathroom-renovations/` already serves F5 | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| P2 | E7-2 Move all services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| P3 | E7-3 Publish 40 AI questions as one post each | None | Not applicable | Existing service and guide pages can hold validated answers as sections | Reject | Not applicable | Not applicable | Not applicable | A9 | Not applicable / High | None |

**Reasons for the rejections:**

- **P1:** fails the set gate (section 6). Pages built to rank for "suburb + service" that differ only by name match Google's doorway examples [G4], and KR-07 F5 says not to plan them.
- **P2:** a folder move changes about five stable, working URLs, and each one would need redirects and link updates. It gives readers and the business nothing. Google generally works out a site's structure from the links between pages, not from URL folders [G9]. It says there is no need to reorganise a site only for search, and that keywords in the URL path have hardly any ranking effect [G14]. "Silos" are a planning model, not a Google signal.
- **P3:** U1 is unvalidated. Google says creating separate content for every search variation or fan-out query, primarily to manipulate rankings or AI responses, violates its spam policies, and that more pages do not make a site higher quality [G7]. Its systems can understand several topics on one page [G7]. Generative AI text also needs manual fact-checking before publishing [G8].

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (A3) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions for repair queries with no matching page (E2); F3 "ready for planning", with results showing repair businesses' service pages and a map pack (E6); Priya's business need for May to August work (CR-11) | **Pass.** Purpose: help an owner with a leaking or mouldy shower see that Larkspur repairs it without a renovation, what the job involves, and how to book. Boundary: not full renovation (`/bathroom-renovations/`), not membranes for new bathrooms or builders (`/waterproofing/`), not self-diagnosis (leaking-shower post) | **Pass.** `/bathroom-renovations/` has one sentence on repairs (E1). Callers say they nearly did not ring because they thought Larkspur only does full renovations (E3). A section on the renovation page would keep that framing. `/waterproofing/` targets new builds (E1) | **Conditional pass.** Available: repair photos from 6 jobs with written permission, W-2 two-year workmanship warranty, process steps (E8). Waiting for: the repair price range in writing, from Priya. Photos from the other 3 jobs are excluded unless permission is obtained. W-2 wording to be checked against the page claims in the content steps | **Conditional pass.** Route: WordPress page builder, built by Tom. Discovery: main menu item (N1) plus contextual links L1 to L5. Intended status: indexable, self-canonical. Owner: Priya. Upkeep: price range and warranty terms reviewed when they change. Policy risk: low, single page for a real offer. Waiting for: Priya's written approval for the page and the menu change (not covered by CP-3) | **Create, conditional** on the written price range and Priya's approval |
| 30 new suburb pages (P1) | **Fail.** F5 is the same task as F1 with a place name, and results for "bathroom renovation torquay" showed main service pages and a map pack (E6). No suburb list supplied | **Fail.** No job different from `/bathroom-renovations/` | **Fail.** `/bathroom-renovations/` serves the task (A5) | **Fail.** Only the suburb name would change; no member facts, projects or local evidence supplied | **Fail.** Doorway pattern risk [G4]; 30 more pages to maintain | **Reject** |
| 40 question posts (P3) | **Fail.** U1 labelled "candidates, not validated" and not checked against any data (E6) | **Fail.** Not assessed per question; no tasks defined | **Fail.** Not assessed; validated answers may fit existing pages | **Fail.** No evidence owner or fact-check | **Fail.** 40 posts to maintain; scaled-content risk [G7, G8] | **Reject** (validation continues as A9) |

## 6. Page sets

### 6a. Proposed: 30 more `/areas/` pages (P1)

| Set gate | Finding | Evidence |
| --- | --- | --- |
| Purpose and boundaries | No audience task beyond F1; no suburb list; no reason separate URLs help readers more than one service page | E6 F5, E7 |
| Template utility | The request is to change only the suburb name. The template adds no browsing, decision help or local facts | Request, E1 |
| Member evidence | None supplied for any member. A template cannot make up for missing member facts | Not available |
| Discovery and search scope | The existing set is reached only through a footer list (E9) | E1, E9 |
| Delivery and policy review | Pattern matches Google's doorway examples: pages for specific regions or cities that funnel to one destination, and substantially similar pages [G4]. The 11 existing near-copies earned 7 clicks combined in 13 weeks (E2) | E1, E2 |

**Result: fail. Decision: Reject.** This is a decision about new pages only. It is not an instruction to remove, noindex or redirect any existing `/areas/` page.

**Useful alternative:** let `/bathroom-renovations/` and `/shower-repairs/` state the real service area (Geelong, the Bellarine Peninsula and the Surf Coast) and show completed jobs with their suburb, using the 22 project posts where customers gave permission. A suburb page earns its place only when it carries real local facts, as Torquay, Ocean Grove and Highton begin to (A6).

### 6b. Existing: 14 `/areas/` pages (A6, A7)

- **Sample:** all 14 pages, reviewed only through crawl summaries (E1) and Search Console page totals (E2). No page was opened. External links and indexing state are `Not verified`.
- **Finding:** 11 pages are rated 91% to 96% similar to each other and differ mainly in the suburb name. Together they earned 7 clicks in 13 weeks. Torquay, Ocean Grove and Highton carry two or three project summaries with photos and earned 34 clicks and 1 form lead (E1, E2, E4).
- **Result: revise, through a separate existing-set review.** Keep all 14 provisionally for now. The 11 near-copies are a doorway-pattern risk worth resolving, not a reason for an unplanned removal. The review should gather, per URL: external links, Search Console indexing state, and whether Priya has completed jobs in that suburb with photo permission. For each URL it should then choose to improve the page with real local evidence, or consolidate it into the service area content on `/bathroom-renovations/` with a completed consolidation record and a redirect map. Removal, noindex or redirects go to the technical work only after that review.
- **Local SEO handoff:** Business Profile service-area settings are a separate question (section 9).

## 7. Overlap and consolidation

### 7a. `/bathroom-renovations/` and `/bathroom-renovation-geelong/` (A1)

**Comparison:**

- **Task, audience, offer, market:** identical. Both serve F1 for homeowners in the Geelong region. Larkspur is based in Geelong, so a "Geelong" page has no market difference from the main service page (inference from CR-11 and E6).
- **Query history:** both appear for "bathroom renovations geelong" and "bathroom renovators geelong". The Geelong page was shown on 23 of 91 days (E2). Per-date detail was not supplied.
- **Content similarity:** 82% (E1, third-party estimate). This is a lead, not proof by itself.
- **Unique assets:** two project photos with captions, a Belmont ensuite and a Newtown family bathroom, appear on no other page (E1).
- **Conversions:** form leads, 19 vs 3 (E4). Phone calls by page: `Not available`.
- **External links:** 6 vs 2 referring domains (E5).
- **Technical state:** both 200, self-canonical, indexable (E1).
- **Internal routes:** main menu plus 41 links, against footer plus 3 blog posts (E1, E9).

**Evidence for substitutability:** same task, offer, market and queries; high similarity; no distinct fact observed. **Evidence against:** the two unique photos and the source page's two external links, both of which can be kept on or pointed at the destination. Shared queries alone would not justify a merge. The absence of any separate job does.

**Decision: Consolidate into `/bathroom-renovations/`.** A canonical tag is not the tool here [G5]. Noindex is not a way to choose between pages within a site [G5].

**Consolidation record**

```text
Source and destination URLs:
  Source: https://larkspurtiling.example/bathroom-renovation-geelong/
  Destination: https://larkspurtiling.example/bathroom-renovations/

Substitutability evidence (task, audience, offer, query history):
  Same F1 task, homeowner audience, renovation offer and Geelong-region market
  (CR-11, E6). Both shown for the same two Geelong queries; source shown on 23
  of 91 days (E2). Crawler similarity 82% (E1, third-party estimate).

Useful differences and how each is kept on the destination:
  Belmont ensuite and Newtown family bathroom photos with captions: move to the
  destination's project or gallery area. Any text unique to the source (the
  non-similar part): Not verified; Tom or Priya to compare the two pages and
  carry over anything accurate that the destination lacks.

Comparable performance by URL, with periods and limits:
  25 Aug to 23 Nov 2026, Search Console web, Australia, top 1,000 rows:
  destination 612 clicks / 21,400 impressions; source 96 / 6,900. GA4 organic
  form leads: destination 19, source 3. Figures kept separate; not a forecast
  of a combined total.

Links, enquiry paths and conversion dependencies:
  Internal: footer "Geelong bathrooms" (every page) and 3 blog posts link to the
  source. External: Geelong trades directory listing and 2023 tile supplier
  feature (E5). Source page's quote path: Not verified.
  C-a (open, must close before implementation): does a Business Profile
  website link, ad, print item or other listing use the source URL? Priya.

Content and assets to move, with permissions:
  The two project photos and captions.
  C-b (open, must close before implementation): confirm the customers'
  permission covers showing these photos on the destination page. Priya.

Redirect and reference map:
  301 (server-side, permanent) source -> destination, single hop [G6].
  Footer "Geelong bathrooms": remove, or relabel and point to the destination
  (navigation change; Priya chooses).
  3 blog posts: change links to point directly at the destination.
  XML sitemap: remove source, keep destination [G15, G17].
  Destination keeps its self-referencing canonical.
  Structured data references to the source: Not verified; check.
  Hreflang: none.
  Optional: ask the directory and tile supplier to update their link.

Approvals needed and who gives them:
  Priya's written approval for the redirect, the content move, the blog link
  edits and the footer change. CP-3 does not cover any of them.

Backup and recovery:
  Before the change, Tom exports the source page and its page-builder layout
  and records the current footer. If production acceptance fails, remove the
  redirect and restore the page from the backup. A rollback plan does not
  justify a temporary redirect for a permanent move.

Production acceptance check:
  Source returns one 301 to the destination; destination returns 200,
  self-canonical, indexable; both photos and captions visible on mobile;
  footer and the 3 blog posts link straight to the destination; sitemap lists
  only the destination; a test quote form submission on the destination
  records generate_lead in GA4.

Outcome measure and review trigger:
  Compare the destination's F1 query set with the two URLs' baseline above,
  and renovation quote requests (E3, E4), over a comparable 13-week period
  after technical verification. This is a comparison of two periods, not proof
  the merge caused any change. Keep the redirect generally at least a year
  [G15].
```

### 7b. Other overlap hypotheses checked

- **`/waterproofing/` and the proposed `/shower-repairs/`:** same subject area, different task. Differentiate by boundary statements and link L5. No merge.
- **`/blog/how-to-tell-if-your-shower-is-leaking/` and `/shower-repairs/`:** a guide and a service page. Keep both and link them (L2, L4).
- **The 11 near-duplicate `/areas/` pages:** overlap with each other and with `/bathroom-renovations/`. Deferred to the existing-set review (section 6b). No consolidation is proposed without a completed record per URL.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Make "fix leaking showers" the link, or extend the sentence to name regrouting and resealing | Readers who only need a repair find it, rather than assuming renovation only (E3) | One page | A3 live | Priya approves; Tom implements | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post confirms the signs of a leak | "our shower repair service" in a sentence about what to do next | Next step after diagnosing a leak | One page | A3 live | Priya / Tom | Proposed |
| L3 | `/shower-repairs/` | `/get-a-quote/` and phone number | Near the process and warranty details | Descriptive call to book or ring, following the confirmed price range | Completes the task; most repair enquiries come by phone (E3) | One page | A3 | Content steps | Proposed |
| L4 | `/shower-repairs/` | `/blog/how-to-tell-if-your-shower-is-leaking/` and `/bathroom-renovations/` | In context | "how to tell if your shower is leaking"; a sentence for when repair is not enough and a renovation is the better option | Helps readers unsure of the problem, or past repair | One page | A3 | Content steps | Proposed |
| L5 | `/waterproofing/` | `/shower-repairs/` | Near the description of who the page is for | A sentence noting that leaking showers in existing bathrooms are handled by the repair service | Redirects existing-bathroom owners away from a new-build page | One page | A3 live | Priya / Tom | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | After the budget guidance | "bathroom renovations in Geelong"; "request a quote" | Moves budget-setters to the service and quote (5 form leads already start here, E4) | One page | First check whether these links already exist (`Not verified`) | Priya / Tom | Proposed |
| L7 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where pricing or quotes are discussed | "what a bathroom renovation costs in Geelong" | Readers can set a budget before quoting; gives the guide a route beyond `/blog/` (depth 4 is a diagnostic only) | One page | None | Priya / Tom | Proposed |
| L8 | Footer (all pages) | `/bathroom-renovations/` or removed | Footer "Geelong bathrooms" | Accurate label if kept | No link to a redirecting URL [G5] | Every page | A1 approved | Priya / Tom | Proposed |
| L9 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing link positions | Keep the existing anchors if accurate | Direct link to the canonical URL [G5] | 3 pages | A1 approved | Tom | Proposed |

All links must be crawlable `<a href>` links to the final canonical URL [G3]. No link quotas or exact-match anchor targets.

**Navigation changes:**

- **N1:** add "Shower Repairs" to the main menu, linking to `/shower-repairs/`, next to Bathroom Renovations. This reaches every page. It is a menu change, so it needs Priya's written approval.
- **N2:** the footer change in L8 is part of the consolidation.
- No change to the "Areas we service" footer list until the existing-set review.

## 9. Build order, approvals and handoffs

| Order | Action | Reason | Approval | Dependencies | Recovery and acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Close the A3 conditions: written price range, W-2 wording, choice of the 6 permitted photos | Strongest evidence and clearest business need; must be ready ahead of the May to August period | Not applicable (owner inputs) | Priya | Not applicable | Proposed |
| 2 | Brief, build and release `/shower-repairs/` with L1 to L5 and N1 | Fills the only uncovered task with real enquiries | Priya's written approval for the new page, links and menu (not CP-3) | Step 1 | Page 200, self-canonical, indexable; menu link renders on mobile; form fires `generate_lead`; phone link works | Proposed |
| 3 | Close C-a and C-b, then consolidate A1 with L8 and L9 | Removes a page with no separate job and keeps its assets | Priya's written approval for redirect, content move, footer and blog links (not CP-3) | C-a, C-b | Record in section 7a | Proposed |
| 4 | L6 and L7 for the cost guide | Low effort; links a page that already produces leads | Priya's written approval (content change) | None | Links render and resolve to 200 | Proposed |
| 5 | Existing `/areas/` set review (A6, A7) | Doorway-pattern risk in 11 pages; needs URL evidence first | Not yet; any later redirect or removal needs its own approval | Per-URL links, indexing, real local jobs | Per-URL consolidation record if chosen | Proposed |
| 6 | F4 and U1 research (A4, A9) | Not ready to map | Not applicable | Keyword research | Not applicable | Proposed |

```text
To the content steps:
  URL: /shower-repairs/ (Proposed); role: commercial or service; family: KR-07 F3
  Audience and market: homeowners in Geelong, the Bellarine Peninsula and the
  Surf Coast with a leaking or mouldy shower, often urgent; Australia; English
  Boundary: repair without renovation. Not full renovation
  (/bathroom-renovations/), not membranes for new bathrooms or builders
  (/waterproofing/), not self-diagnosis (leaking-shower post)
  Owned topics: regrouting, resealing, fixing leaking showers, the process
  (assess, remove failed grout and silicone, repair, reseal, 24-hour cure),
  two-year workmanship warranty, price range once confirmed
  Excluded: tile or material sales; any claim not supported by E8 or W-2
  Contribution and evidence owner: Priya (price range, W-2, photos from the 6
  permitted jobs only)
  Links in: L1, L2, L5, N1. Links out: L3, L4
  Decision status: Create, conditional; Proposed; awaiting approval

  URL: /bathroom-renovations/ (A1, A5); role: commercial or service; families
  F1, F5. Improvement scope limited to: carrying over the two project photos and
  any accurate text unique to the source page, confirming the service area is
  stated, and links L1 and L7. No radical rewrite of a performing page [G11].
  Decision status: Consolidate destination; Proposed

To the technical work (Tom):
  A1 redirect and reference map (section 7a); sitemap update; production
  acceptance checks for A1 and A3; GA4 generate_lead test on /shower-repairs/;
  check structured data references to the source URL

To keyword research:
  A4 (F4): For "porcelain vs ceramic tiles" and close variants (Australia,
  Geelong, mobile), what do results show, and is the main intent buying tiles
  (outside Larkspur's offer) or choosing tiles for a renovation? Does
  /blog/choosing-bathroom-tiles/ already answer the comparison?
  A9 (U1): Which of the 40 questions match real tasks in the enquiry log,
  Search Console query rows or sales calls? For each validated question, which
  existing or approved page should answer it as a section?

To schema review:
  /shower-repairs/: whether Service markup is appropriate, checked against the
  final visible facts. Before A1: any existing schema producers that reference
  /bathroom-renovation-geelong/

To local SEO:
  Whether a Business Profile exists, its website URL (C-a), whether shower
  repair is listed as a service, and whether the service-area settings match
  Geelong, the Bellarine Peninsula and the Surf Coast. F3 and F5 results showed
  map packs (E6)
```

## 10. Open items, measurement and review

**Three questions that would change a decision:**

1. Does anything outside the site (Business Profile, ads, print, directory listings) link to `/bathroom-renovation-geelong/`? This decides the reference map and closes C-a.
2. What repair price range will you confirm in writing? `/shower-repairs/` waits on this.
3. Do you have completed jobs, with customer permission, in any of the 11 suburbs whose pages differ only in name? This decides improve or consolidate in the existing-set review.

**Other unknowns:** photo permission for the Belmont and Newtown photos (C-b, Priya); text unique to the source page (Tom); Google's indexing state for in-scope URLs (Search Console URL Inspection, Priya or Tom); whether the cost guide's figures are current (Priya).

**What would change a decision:** evidence that the Geelong page serves a different audience or offer, or carries an external dependency that cannot be updated, would reopen A1. Results for F4 showing renovation-planning intent could lead to an Improve of the tiles post. Validated U1 questions would become sections on existing or approved pages, not one post each.

**Baseline (25 Aug to 23 Nov 2026):**

| Measure | Baseline |
| --- | --- |
| Shower repair queries | 1,350 impressions and 22 clicks, landing on `/bathroom-renovations/` (14) and the leaking-shower post (8) (E2) |
| Shower repair enquiries | 27 (21 phone, 6 form) (E3) |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions, 19 form leads (E2, E4) |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions, 3 form leads (E2, E4) |
| Renovation quote requests | 48 (31 form, 17 phone) (E3) |
| Cost guide | 244 clicks, 18,200 impressions, 5 form leads (E2, E4) |
| `/areas/` | 41 clicks across 14 pages (E2) |

**Outcome measures:** keep impressions, clicks, form events and enquiries separate. Shower repair outcomes: repair enquiries by channel, and `/shower-repairs/` clicks and form events.

**Seasonality caution:** the baseline period ends in November, while the business goal is May to August. Compare May to August 2027 with the closest comparable period available, and consider demand, seasonality and measurement changes before crediting the page [G11].

**Measurement gap:** phone calls (most repair enquiries) have no landing page. Asking each caller how they found Larkspur, and logging the answer, would help separate website-driven calls.

**Review triggers:**

- Each action is reviewed after technical verification and a comparable period that suits the volume.
- `/shower-repairs/` is reviewed after its first May to August season.
- The `/areas/` set review starts once the three questions above are answered.

**Outcome confidence:** Low for every action before release. This plan makes no promise about rankings, traffic, indexing or timing.
