# Larkspur Tile & Stone: architecture plan for bathroom, shower repair and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: keep `/bathroom-renovations/` as the one page for hiring a bathroom renovator anywhere in your service area, and fold `/bathroom-renovation-geelong/` into it once a few pre-release checks are done. Create one new page, `/shower-repairs/`, because your enquiry log and Search Console both show a real repair task that no page serves. Give the cost guide better routes in and out. I recommend against all three of Brightline's proposals: 30 more suburb pages, a `/services/` folder move and 40 one-question posts.

I have not written the `/shower-repairs/` page copy. This plan decides which page should exist, what job it does and what evidence it needs. The copy comes next, through a content brief, once you confirm the repair price range in writing and approve the page. Section 9 has the handoff that the brief starts from.

- **Site and scope:** `https://larkspurtiling.example/`, bathroom renovation, shower repair, cost, tile comparison and suburb tasks, plus the three Brightline proposals (E7) and the 40 AI questions (U1). Laundry, tiling and project pages are only included where they carry links.
- **Mode:** site or section mode.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** I could not open the site or any account. Everything rests on the exports and notes you supplied (E1 to E9, CR-11). Google's selected canonicals, indexing state, rendered page content and your Business Profile settings are `Not verified`.
- **Decisions (13 rows in section 4):** Keep 5, Consolidate 1, Create 1 (conditional), Research first 3, Reject 3, Improve 0, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages (CR-11, E1). In scope: `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/blog/bathroom-renovation-cost/`, `/blog/how-to-tell-if-your-shower-is-leaking/`, `/blog/choosing-bathroom-tiles/`, `/waterproofing/`, the 14 `/areas/` pages, `/get-a-quote/`, the main menu and footer, and the proposed `/shower-repairs/`.
- **Business (Owner statement, CR-11):** bathroom and laundry renovations, floor and wall tiling, waterproofing on its own jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). Six staff. **Does not** sell tiles or supply materials to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access and implements.
- **Standing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, site, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not checked against the live site |
| E1 | Crawl export | 97 HTML pages 200, self-canonical, indexable; 3 redirects; internal links in; 82% similarity between the two bathroom pages; 11 of 14 `/areas/` pages 91% to 96% similar; no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JavaScript rendering on; smartphone user agent | Supplied | Cannot show URLs outside its seeds or Google's processing. Similarity is a lead, not proof of one task |
| E2 | Search Console Performance export | Clicks and impressions by page and query | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries; one season only |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); price note and caller comment | 25 Nov 2026 | Same 13 weeks | Owner statement | No landing page or search source for phone calls |
| E4 | GA4 `generate_lead` events, Organic Search, by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Same period; timezone Australia/Melbourne | Supplied | Quote form only; phone calls not recorded; recorded events, not received enquiries |
| E5 | Backlink tool export | `/bathroom-renovation-geelong/`: 2 linking domains (trades directory, 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Two URLs only | Third-party estimate | Tool's own index; nothing for `/areas/` pages |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, with readiness, observations and the F5 restriction | 20 Nov 2026 | Results observed 19 Nov (Australia, Geelong, mobile) for F1, F2, F3, F5 | Supplied | F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages; `/services/` folder; 40 AI questions as posts | 12 Sep 2026 | Proposal only | Supplied | Treated as evidence of what was proposed, not as instructions |
| E8 | Shower repair assets | 9 job photo sets (written web permission for 6); two-year workmanship warranty W-2; process notes | 25 Nov 2026 | Repair work only | Owner statement | Price range not yet confirmed in writing |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Not opened by me |
| G1 to G19 | Google documentation in the skill's source register | Paraphrased guidance cited as [G#] | Register check 27 Nov 2026 | Pages listed in the register | Supplied (register) | Not reopened for this plan; recheck before a consequential change |

**Needed checks that are `Not verified`, and why:**

- Google's selected canonical and indexing state for any URL: no URL Inspection results were supplied.
- Rendered content of any page: I did not open the site. Descriptions come from E1.
- Whether `/blog/bathroom-renovation-cost/` already links to `/bathroom-renovations/` and `/get-a-quote/`: E1 reports links in only.
- External links, Business Profile links, ads, print material or directory listings pointing at `/bathroom-renovation-geelong/` or any `/areas/` page, beyond the two domains in E5.
- Web-use permission for the two project photos on `/bathroom-renovation-geelong/` if they move to another page.
- Search Console rows outside the top 1,000, and any period other than 25 Aug to 23 Nov 2026.
- Which page phone callers came from.

**Missing facts:** the written shower repair price range (E8); who maintains the new page after launch; what the 3 redirects in E1 are (not in scope unless they touch these URLs); whether an `/areas/` index page exists.

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the service area (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 form leads; 14 clicks from shower queries; 6 linking domains | Supplied (E1, E2, E4, E5) |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (same as above) | Same as F1, with "Geelong" | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 form leads; shown for "bathroom renovations geelong" on 23 of 91 days; 2 linking domains; 2 unique project photos | Supplied (E1, E2, E4, E5) |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr.; 5 form leads | Supplied (E1, E2, E4) |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied (E1, E2) |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles | Existing | Inference: 200 and self-canonical, as E1 reports for all 97 pages | Not available | 11 clicks, 2,100 impr. from tile comparison queries | Supplied (E2); Inference (status) |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in E2 extract | Supplied (E1, E9) |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/areas/` template | Location or market | Renovator for that suburb, with 2 or 3 local project summaries | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 form lead | Supplied (E1, E2, E4) |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | `/areas/` template | Location or market | Same as F1 with a suburb name; 91% to 96% similar, differ mainly in the name | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; leads within "all other pages" (3) | Supplied (E1, E2, E4) |
| `/get-a-quote/` | Form | Conversion | Request a quote | Existing | Inference: 200 (E1 summary) | Main menu | Destination of all form leads | Supplied (E1, E9) |
| `/shower-repairs/` | Service page (page builder) | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Does not exist | None | Not available | Inference |

Not in scope: `/laundry-renovations/`, `/tiling/`, `/projects/` and its 22 posts, the other blog posts, `/about/`, `/contact/`. No family in KR-07 maps to them.

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | F1 Hire a bathroom renovator, Geelong region | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: same task (see M2). `/shower-repairs/`: repairs without renovating | Keep | Existing page performs (E2, E4); receives the two project photos under M2; Priya | Main menu; 41 internal links | 3 (via M2) | M2 record | High (E2, E3, E6) / High (E1, E4, E5) | Production check after M2 and L1 |
| M2 | F1 (overlap) | `/bathroom-renovation-geelong/` consolidated into `/bathroom-renovations/` | Same as M1 | Substitutable with M1 on task, offer and market (section 7) | Consolidate (conditional on pre-release checks) | Two project photos and captions move to `/bathroom-renovations/`; Priya for permissions; Tom for redirect | Footer and 3 blog posts to be repointed | 3 | Pre-release checks P1 to P3 in section 7; Priya's written approval | High / Medium (references and permissions unverified) | P1 to P3 |
| M3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: hiring, not budgeting | Keep (with link changes L6, L7) | Existing guide; 5 form leads (E4); Priya | `/blog/` only today; add from `/bathroom-renovations/` | 2 | Check its current outbound links | High (E2, E4, E6) / Medium | Confirm outbound links to service page and quote form |
| M4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/`: full renovations. `/waterproofing/`: membranes for new bathrooms and builders. Leaking-shower blog post: diagnosis, not hiring | Create (conditional) | 6 permitted photo sets, warranty W-2, process notes (E8); price range from Priya | L1, L2, L3, N1 | 1 | Gates 4 and 5 conditions (section 5); Priya's written approval | High (E2, E3, E6) / High | Priya confirms price range in writing |
| M5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (provisional; no new URL) | Guide | Business does not sell tiles (CR-11); intent mixed (E6) | Research first | Not assessed | Not assessed | 6 | Bounded question in section 9 | Low / Low | Dated result observation and enquiry check |
| M6 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1 with a place name (E6) | Keep (no new pages) | Service area named on the existing page; Priya | As M1 | 3 (with M2) | None | Medium (provisionally ready) / High (E6 restriction and 19 Nov observation) | Confirm the service-area wording on `/bathroom-renovations/` is accurate |
| M7 | E7 item 1: 30 more suburb pages | None | Location or market | `/bathroom-renovations/` serves the task | Reject | None | None | Not applicable | None | Not applicable / High | None |
| M8 | Existing 11 near-duplicate `/areas/` pages | Unchanged for now | Location or market | `/bathroom-renovations/` and each other | Research first (URL evidence for the existing set) | Not available; no local facts beyond the name (E1) | Footer only | 5 | Per-URL evidence in section 6 | Low (7 clicks combined) / Medium | Section 6 checks |
| M9 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Unchanged | Location or market | `/bathroom-renovations/`: these carry local project summaries | Keep (provisional) | Local project summaries with photos (E1) | Footer only | 5 | Decided with M8 | Medium / Medium | Revisit after section 6 review |
| M10 | E7 item 2: move services into `/services/` | Current URLs stay | Not applicable | Not applicable | Reject | None | None | Not applicable | None | Not applicable / High | None |
| M11 | U1 40 AI-generated questions | Existing or approved pages, as sections, if validated | Guide or service sections | Depends on each question | Research first | Not validated (E6) | Not applicable | 6 | Bounded question in section 9 | Low / High | Validate against E3 and E2 |
| M12 | E7 item 3: 40 questions as separate posts | None | Not applicable | Existing pages | Reject | None | None | Not applicable | None | Not applicable / High | None |
| M13 | F3 (secondary): is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: hiring a repairer | Keep (with link L2) | Existing post; Priya | 2 internal links | 1 (with M4) | M4 live | Medium (8 clicks from repair queries) / High | Production check of L2 |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (M4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for repair queries with no dedicated page (E2); F3 ready, results showed repair businesses' service pages and a map pack on 19 Nov (E6); repairs fill May to August gaps (E3) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it fixed without renovating. Boundary: not a full renovation (`/bathroom-renovations/`), not membranes for new builds (`/waterproofing/`), not self-diagnosis (leaking-shower post) | **Pass.** `/bathroom-renovations/` holds one sentence on leaks (E1) and answers a $300 to $900 urgent repair with a full-renovation page; callers say they nearly didn't ring because they thought you only do renovations (E3). A section on the renovation page would keep that impression. `/waterproofing/` is for new bathrooms and builders | **Conditional.** Available: 6 photo sets with written permission, warranty W-2, process notes (E8). Waiting for: Priya's written price range. The 3 photo sets without permission are excluded. Warranty wording must match W-2 | **Conditional.** WordPress page builder; Tom implements; intended indexable and self-canonical; discovery via L1 to L3 and N1. Waiting for: Priya's written approval (CP-3 does not cover new pages or menu changes) and a named person to keep the price range and warranty current | **Create, conditional** on the price range, approval and an upkeep owner |
| 30 new suburb pages (M7) | **Fail.** F5 is the same task as F1 with a place name, and research says "Do not plan one page per suburb" (E6). The 11 existing name-swap pages drew 7 clicks combined (E2) | **Fail.** Same job as `/bathroom-renovations/` | **Fail.** For "bathroom renovation torquay", results on 19 Nov showed a map pack and renovators' main service pages (E6) | **Fail.** No suburbs named and no local facts, projects or presence per suburb; the template differs mainly in the name (E1) | **Fail.** Matches the doorway examples (section 6); 30 more pages to maintain with six staff | **Reject** |
| 40 one-question posts (M12) | **Fail.** U1 is labelled "candidates, not validated" and was not checked against any data (E6) | **Not verified.** No question has been compared with existing pages | **Fail as a pattern.** Inference: many questions are likely answerable inside existing pages or the cost guide; each needs checking | **Not verified.** No evidence or experience assigned to any question | **Fail.** 40 posts to fact-check and maintain; scaled-content risk [G4, G7, G8] | **Reject** the pattern; questions go to Research first (M11) |

**Google guidance [G7]:** creating separate content for every variation of how people might search, including fan-out queries, primarily to manipulate rankings or AI responses violates Google's spam policies; a high number of pages does not make a site higher quality, and Google's systems can understand several topics on one page. **Google guidance [G8]:** AI-generated content, including titles and descriptions, should be fact-checked and reviewed manually before publishing.

## 6. Page sets

**A. Proposed: 30 new `/areas/` members (Brightline, E7 item 1). Result: Reject.**

| Set gate | Record |
| --- | --- |
| Purpose and boundaries | Task is F1 with a place name (E6). No member list, no exclusions, no reason separate destinations help readers more than one service page that names the service area |
| Template utility | Existing template differs mainly in the suburb name for 11 of 14 members (E1). No browsing, decision help or local function shown |
| Member evidence | None supplied. No member list, and no stated presence, projects or facts for any proposed suburb. Nothing may be invented to fill the template |
| Discovery and search scope | Existing members are reached only from a site-wide footer list (E1, E9) |
| Delivery and policy review | **Google guidance [G4]:** doorway abuse includes pages targeting specific regions or cities that funnel users to one page, and substantially similar pages closer to search results than a browseable hierarchy. Scaled content abuse is many pages made primarily to manipulate rankings. A shared template alone does not prove either, but this proposal matches the examples and has no member evidence |

**B. Existing: the 14 `/areas/` pages. Result: revise, after URL evidence (M8, M9).**

Kept apart from the proposal above. Coverage: all 14 members as described in the crawl (E1) and Search Console (E2). I did not open any member, so this is not a sample review of rendered pages.

- **Torquay, Ocean Grove, Highton (M9):** carry two or three local project summaries with photos (E1) and 34 of the 41 clicks (E2). Keep provisionally.
- **The other 11 (M8):** 91% to 96% similar, differ mainly in the suburb name (E1), 7 clicks combined (E2). This is the strongest policy concern on the site. It does not by itself justify deleting, redirecting or noindexing anything, and the failed creation gate for new members is not an instruction to remove existing ones.
- **Evidence needed before deciding each of the 11:** per-URL external links (E5 did not cover them); any Business Profile, directory, ad or print reference to them; per-URL query rows and form leads; whether you have real projects or facts for that suburb. With that, each member goes one of three ways: improve with genuine local projects (as Torquay does), consolidate into `/bathroom-renovations/` with a completed consolidation record, or keep. Local SEO should check the service-area settings in your Business Profile at the same time.
- **Footer list:** leave "Areas we service" unchanged until this review decides the members.

## 7. Overlap and consolidation

**A. `/bathroom-renovations/` and `/bathroom-renovation-geelong/` ("why do we have two bathroom pages?")**

Brightline created the Geelong page in 2023 (CR-11). Both serve the same task for the same offer in the same market: your service area is Geelong and surrounds, so "Geelong" does not mark a different audience. Search Console shows both URLs for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2). That alternation is a reason to investigate, not proof of harm on its own.

| Factor | `/bathroom-renovations/` | `/bathroom-renovation-geelong/` |
| --- | --- | --- |
| Task, page type, offer | F1, service page | F1, service page; 82% similar text (E1) |
| Unique assets | Not stated | Belmont ensuite and Newtown family bathroom photos with captions, on no other page (E1) |
| Clicks, impressions (E2) | 612 / 21,400 | 96 / 6,900 |
| Form leads (E4) | 19 | 3 |
| External links (E5) | 6 domains | 2 domains: Geelong trades directory, 2023 tile supplier feature |
| Internal routes (E1, E9) | Main menu, 41 links | Footer "Geelong bathrooms", 3 blog posts |
| Technical state (E1) | 200, self-canonical | 200, self-canonical |

**Decision: Consolidate into `/bathroom-renovations/`, conditional on checks P1 to P3.** Confidence: Medium. A canonical tag is not the tool here, and noindex is not a way to choose between your own pages [G5].

```text
Source and destination URLs: /bathroom-renovation-geelong/ to /bathroom-renovations/
Substitutability evidence: same task (F1), audience, offer and market (E6, CR-11); 82% text similarity (E1); both shown for the same queries (E2)
Useful differences and how each is kept: the two project photos and captions move to /bathroom-renovations/ as a short local projects section; any Geelong-specific fact not on the destination is checked and kept if accurate
Comparable performance by URL: E2 and E4 above, 25 Aug to 23 Nov 2026, top 1,000 rows, form leads only; combined figures are a scenario, not a result
Links, enquiry paths and dependencies: 2 linking domains (E5); 3 form leads (E4); phone calls by page Not available. P1: Priya confirms whether the Business Profile, ads, print or quote templates use this URL. P2: Priya asks the trades directory to update its link
Content and assets to move, with permissions: two project photos and captions. P3: Priya confirms web-use permission covers their new location
Redirect and reference map: one server-side 301 from /bathroom-renovation-geelong/ to /bathroom-renovations/ [G6]; repoint the footer "Geelong bathrooms" link (or remove it, see N2) and the 3 blog post links to /bathroom-renovations/; remove the old URL from the XML sitemap; destination keeps its self-referencing canonical; no structured data references known (Not verified)
Approvals needed: Priya's written approval for the content change, the redirect and the footer change (CP-3 does not cover them)
Backup and recovery: Tom exports both pages before changes; if the destination breaks or the photos are lost, restore from the export. A rollback plan does not make the redirect temporary
Production acceptance check: old URL returns one 301 hop to /bathroom-renovations/, which returns 200 and is self-canonical; photos render on mobile; no internal links to the old URL in a fresh crawl; old URL gone from the sitemap; /get-a-quote/ path works
Outcome measure and review trigger: query rows for the F1 family by URL, form leads and logged renovation enquiries, compared with the same weeks a year earlier where available (Aug to Nov 2026 is one season); review when Search Console first reports the redirect and again after a comparable 13-week period
```

**Google guidance [G15]:** keep redirects for as long as possible, generally at least a year, and update internal links and sitemaps to the new URL.

**B. `/shower-repairs/` (proposed), `/waterproofing/`, `/bathroom-renovations/` and the leaking-shower post.** No overlap: the boundaries in section 5 separate repair, new-build membranes, renovation and diagnosis. Cross-links L1 to L3 carry readers across them.

**C. The 11 near-duplicate `/areas/` pages.** Overlap hypothesis open; evidence insufficient for a record. See section 6B.

**D. `/blog/bathroom-renovation-cost/` and `/bathroom-renovations/`.** Different tasks (budgeting versus hiring). No overlap; linked under L6 and L7.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link the words "fix leaking showers" in that sentence | Repair callers who land here (14 clicks, E2) find the repair page | One page | M4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post concludes the shower is leaking | Descriptive anchor about getting a leaking shower repaired | Moves a reader from diagnosis to booking a repair | One page | M4 live | Tom; Priya approves | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the page's scope statement | Anchor naming shower repairs for existing bathrooms | Homeowners with a leak in an existing shower are pointed away from new-build membranes | One page | M4 live | Tom; Priya approves | Proposed |
| L4 | `/shower-repairs/` | `/get-a-quote/`, phone number, leaking-shower post | In the page body | Decided in the brief | Clear next step; most repair enquiries are phone calls (E3) | One page | M4 brief | Content steps | Proposed |
| L5 | `/shower-repairs/` | `/bathroom-renovations/` | Where a repair is not enough | Decided in the brief | Reader whose shower needs replacing finds the renovation page | One page | M4 brief | Content steps | Proposed |
| L6 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Near pricing or quote content | Anchor about bathroom renovation costs | Readers set a budget before quoting; guide currently at depth 4 with one link in (E1) | One page | None | Tom; Priya approves | Proposed |
| L7 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | In context after the cost guidance | Descriptive anchors to the service and the quote form | Budget readers move to hiring; add only if absent (Not verified) | One page | Outbound link check | Tom; Priya approves | Proposed |
| L8 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing links | Keep existing anchors if accurate | Links point at the canonical destination, not a redirect [G5] | 3 pages | M2 approved | Tom | Proposed |

**Navigation changes:**

- **N1:** add "Shower Repairs" to the main menu after "Bathroom Renovations". Reason: callers think you only do full renovations (E3), and the menu reaches every page. Template reach: every page. Needs Priya's written approval. Confirm the rendered menu uses crawlable `<a href>` links on mobile [G3].
- **N2:** with M2, remove the footer "Geelong bathrooms" link or repoint it to `/bathroom-renovations/`. Template reach: every page. Needs Priya's written approval.
- **No change** to the footer "Areas we service" until section 6B is decided.

## 9. Build order, approvals and handoffs

**Approvals:** CP-3 covers plugin and theme updates, security patches and bug fixes in existing pages. None of the actions below falls within it: each is a new page, redirect, menu change or content change, so each needs Priya's written approval naming its action ID. No confirmed technical blocker appears in the supplied crawl (all in-scope pages 200, indexable, self-canonical).

| Order | Action | Reason | Approval | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- |
| 1 | Record baselines (section 10) | Needed before any change can be judged | None needed | Baseline saved with dates and filters | Proposed |
| 2 | M4 `/shower-repairs/`: secure price range, select the 6 permitted photo sets, check W-2 wording, name an upkeep owner; then brief, draft, review | Strongest supported gap and Priya's seasonal priority. Aim to have it live and verified before May so the first season can be measured; this is a delivery target, not a visibility promise | Priya, written, for the page | 200, self-canonical, indexable, in the sitemap, renders on mobile, quote and phone paths work | Proposed |
| 3 | L1, L2, L3, N1 released with M4 | Gives the new page routes in from day one | Priya, written | Each link visible in production with the correct `href`, reaching a 200 page; menu checked on mobile | Proposed |
| 4 | L6, L7 | Cost guide leads to quotes (5 leads, E4) but is hard to reach | Priya, written | As above | Proposed |
| 5 | M2 consolidation with L8 and N2 | Removes a duplicate service page; lower urgency than repairs and depends on P1 to P3 | Priya, written; recovery by restoring the exported page | Section 7 acceptance check | Proposed |
| 6 | M8, M9 `/areas/` review | Main policy concern; needs per-URL evidence first | None for the review; Priya for any later change | Not applicable until a decision | Proposed |
| 7 | M5, M11 research | Not ready for a URL decision | None | Not applicable | Proposed |
| None | M7, M10, M12 | Rejected | Not applicable | Not applicable | Not applicable |

**Why not the `/services/` move (M10):** your current URLs work, `/bathroom-renovations/` has 41 internal links and 6 linking domains, and the move would need redirects and link updates across the site for no reader benefit. **Google guidance [G9, G14]:** Google generally works out a site's structure from the links between pages rather than from URLs, keywords in the URL path have hardly any ranking effect, and there is no need to reorganise a site for search alone. A "silo" folder is not a signal this plan relies on.

```text
To the content steps (M4): URL /shower-repairs/ (Proposed); role Commercial or service; task F3 (secondary M13); audience homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, English, Australia; boundary: repairs to existing showers (regrouting, resealing, fixing leaks) without renovating, nearest URLs /bathroom-renovations/, /waterproofing/ and the leaking-shower post; owned topics: signs a repair is enough, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), warranty per W-2, price range once confirmed, service area, how to book; excluded: full renovations, new-build membranes, tile supply, DIY instructions; contribution: 6 permitted photo sets and W-2 (E8), price range from Priya (pending); links in L1 to L3 and N1, out L4 and L5; decision status Create, conditional, awaiting approval
To the content steps (M2 destination): /bathroom-renovations/; add the two project photos and captions and any verified Geelong-specific facts from the old page; keep the page's existing role; status Consolidate, conditional
To the technical work (Tom): M2 redirect and reference map and acceptance check (section 7); sitemap update; L1 to L8, N1, N2 production checks; per-URL evidence for the 11 /areas/ pages (section 6B)
To keyword research: M5: on a dated observation (Australia, Geelong, mobile) for "porcelain vs ceramic tiles", do results serve renovation planning or tile buying, and do enquiries (E3) show customers asking it? If planning, consider a section in /blog/choosing-bathroom-tiles/, not a new URL. M11: which of the 40 U1 questions appear in the enquiry log or Search Console rows, and which existing or approved page answers each
To schema review: /shower-repairs/ after approval (Service markup is project policy; no rich result or ranking effect is assumed)
To local SEO: which URL the Business Profile links to; service-area settings for Geelong, the Bellarine and the Surf Coast; whether any /areas/ page is referenced from the profile or citations
```

## 10. Open items, measurement and review

**Open items and who resolves them:**

- Written shower repair price range: Priya.
- Upkeep owner for `/shower-repairs/`: Priya.
- P1 to P3 for the consolidation: Priya.
- Per-URL evidence for the 11 `/areas/` pages: Tom (crawl and Search Console), Priya (Business Profile, directories, local projects).
- Outbound links on the cost guide: Tom.
- A way to record which page or search phone callers came from, since 21 of 27 repair enquiries were calls (E3) and GA4 records form leads only (E4): Priya and Tom.

**What would change a decision:**

- M2: a print, ad or Business Profile dependency on the old URL, or evidence the Geelong page serves a different audience, would move it to Keep and Differentiate.
- M8: real local projects or facts for a suburb would move that member to Improve.
- M5: a planning-intent observation would allow an Improve on the tiles post.

**Baselines (25 Aug to 23 Nov 2026, Australia, web, top 1,000 rows; GA4 timezone Australia/Melbourne):**

| Task or URL | Search exposure (E2) | Form leads (E4) | Logged enquiries (E3) |
| --- | --- | --- | --- |
| F3 shower repairs (across 2 URLs) | 1,350 impr., 22 clicks | Not available by query | 27 (21 phone, 6 form) |
| `/bathroom-renovations/` | 612 clicks, 21,400 impr. | 19 | 48 renovation quotes, all sources |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr. | 3 | Included above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impr. | 5 | Not available |
| `/areas/` (14 pages) | 41 clicks | Torquay 1; others within "all other pages" (3) | Not available |

Keep these measures separate; do not add the two bathroom pages into one total.

**Outcome measures and review:**

- **M4:** repair query impressions and clicks by URL, repair enquiries by channel in the log, and form leads from `/shower-repairs/`. Compare May to August 2027 with the nearest comparable period, and note that the baseline above is a different season. Outcome confidence: Low before release.
- **M2:** as in the consolidation record. Outcome confidence: Low to Medium.
- **L6, L7:** cost guide internal routes in a fresh crawl, and form leads from the guide. Outcome confidence: Low.
- Before reading any result, check seasonality, demand, measurement changes, competitors and result layout. **Google guidance [G11]:** traffic changes have several possible causes, compare similar periods, and avoid radical changes to pages already performing well.

Nothing here promises rankings, traffic, indexing or timing. Each action stays Proposed until Priya approves it in writing, Tom records the release and production is checked.
