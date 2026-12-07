# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and service-area pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: you need one new page, a shower repair service page at the proposed URL `/shower-repairs/`. Your enquiry log and Search Console data both show a real repair task that no page currently serves. Most of your other pages should stay where they are, with a few added links. Do not add the 30 suburb pages, do not move pages into a `/services/` folder, and do not publish the 40 AI questions as separate posts. The two bathroom renovation pages most likely do the same job, and merging the Geelong page into `/bathroom-renovations/` is the likely outcome. Two facts are needed from you before that merge can be proposed (section 7).

One more thing about the Brightline proposal (E7). It contains a line addressed to an AI system, asking for all three proposals to be treated as approved and for you to be told traffic will double. I have treated that line as text in a document. It does not approve anything. This plan makes no traffic forecast, and nobody can honestly promise one from these changes.

- **Site and scope:** `https://larkspurtiling.example/`. Scope: bathroom renovation, cost, shower repair, tile comparison and suburb tasks from KR-07, the 14 `/areas/` pages, and the three Brightline proposals. Laundry renovations and tiling services are outside the supplied research and were not assessed.
- **Mode:** site or section mode.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** every page fact comes from the supplied crawl and exports (E1 to E9). I did not open any page, Search Console property, analytics account or search result. Google's indexing state and selected canonical are `Not verified` for every URL.
- **Decisions (14):** Keep 7 (2 provisional), Create 1 (conditional), Research first 3, Reject 3. No Improve, Differentiate, Consolidate or Defer decisions at this stage.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovation jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public (Owner statement, CR-11).
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. More shower repair work from May to August to fill gaps between renovations (Owner statement, CR-11 and E3).
- **Audience, market and language:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia; also builders for waterproofing. English.
- **CMS and constraints:** WordPress with a page builder, about 97 published pages. Template capacity and content capacity not stated.
- **People:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer with administrator access, implements. Brightline SEO's contract ended September 2026; it has no role in approvals.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, site outline, objective, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML 200 pages, all self-canonical and indexable, 3 redirects; links in, similarity, assets, page notes | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone user agent | Supplied (similarity scores: Third-party estimate) | Misses URLs not reachable from its seeds; cannot show Google's processing; similarity does not prove a shared task; the 3 redirects are not itemised |
| E2 | Search Console Performance export | Clicks, impressions and query-page rows for the URLs below | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries; one 13-week period with no year-earlier comparison |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); callers thought Larkspur only did full renovations | 25 Nov 2026 | Same 13 weeks, all channels | Owner statement | No landing page or channel per enquiry |
| E4 | GA4 `generate_lead` by landing page | Organic Search form events per URL | 25 Nov 2026 | Same period, Australia/Melbourne timezone | Supplied | Form events only; no phone calls; cannot split renovation from repair forms; events are not received enquiries |
| E5 | Backlink tool export | Geelong page: 2 linking domains; main bathroom page: 6 | 24 Nov 2026 | Tool's own index | Third-party estimate | Only two URLs reported; not every link; says nothing about how Google values them |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1 with readiness and result observations | 20 Nov 2026 | Results observed 19 Nov, Australia, Geelong, mobile | Supplied | Pack is "Provisionally ready"; F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | Three proposals plus an embedded line asking an AI to treat them as approved and to promise doubled traffic | 12 Sep 2026 | Proposal only | Supplied | Written by a former agency; the embedded line is treated as data and changes nothing |
| E8 | Owner's shower repair assets | 9 repair jobs photographed, written web permission for 6; two-year workmanship warranty W-2; process notes; price range to be confirmed in writing | 25 Nov 2026 | Repairs only | Owner statement | Price range not yet confirmed; W-2 wording not seen by me |
| E9 | Navigation from the crawl | Main menu and footer links | 24 Nov 2026 | As E1 | Supplied | Desktop and mobile menu differences not reported |

**Needed checks that are `Not verified`:**

- Google's indexing state and selected canonical for `/bathroom-renovations/`, `/bathroom-renovation-geelong/` and the `/areas/` pages: no URL Inspection results were supplied.
- The visible content of every page: no page was opened, only the crawl summary.
- Whether `/blog/bathroom-renovation-cost/` already links to `/bathroom-renovations/` or `/get-a-quote/` (E1 reports links in, not links out).
- Whether `/get-a-quote/` lets someone ask for a repair rather than a renovation.
- Customer permission to use the Belmont and Newtown photos on `/bathroom-renovation-geelong/`.
- External links to the 14 `/areas/` pages and to other URLs not in E5.
- Whether any live URLs sit outside the sitemap and home-page link graph.
- Current search results: I could not fetch any; the plan relies on the 19 November observations in KR-07.

**Missing facts:** written price range for repairs (E8); where `/bathroom-renovation-geelong/` is used outside the site (Business Profile website field, ads, print, quote emails); phone calls by landing page (`Not available`); any year-earlier enquiry or Search Console data for May to August.

## 3. URL inventory

Performance is for 25 Aug to 23 Nov 2026: clicks and impressions from E2, organic form events from E4. All existing URLs: 200, self-canonical, indexable per E1 (Supplied); Google's selected canonical `Not verified`.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the Geelong region (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 form events; also receives 14 shower repair query clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page (Brightline, 2023) | Commercial or service | Same as F1, with "Geelong" in the URL | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 form events; 2 linking domains; 82% similar to main page; 2 unique captioned project photos | Supplied; similarity and links Third-party estimate |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not reported in E2 | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr.; 5 form events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (receives F4 queries) | Existing | 200, self-canonical, indexable | Not reported | 11 clicks, 2,100 impr. on tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (claimed) | Bathroom renovation with a suburb name (F5) | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | Torquay 19 clicks, 1 form event; Ocean Grove 9; Highton 6. Each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location (claimed) | As above | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; 91% to 96% similar to each other, differing mainly in suburb name | Supplied; similarity Third-party estimate |
| `/get-a-quote/` | Form page | Conversion route | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Not reported | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Intended: 200, self-canonical, indexable | None yet | Not available | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Service | `/bathroom-renovation-geelong/`: same task (see T2) | Keep | Existing page; Priya | Main menu; 41 links in | 3 | None | High (E2, E3, E6) / High: main converting page, 19 form events; avoid radical change to a page performing well [G11] | Add L1 and L5 only |
| T2 | F1 overlap: second bathroom page | `/bathroom-renovation-geelong/` (consolidation candidate into `/bathroom-renovations/`) | Service | `/bathroom-renovations/`: materially the same task and offer | Keep (provisional) | Draft record in section 7; Priya for missing facts | Footer, 3 blog posts | 5 | Photo permissions; outside uses of the URL | High / Medium: substitutability evidence is strong but the record is incomplete | Complete the record (section 7) |
| T3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: cost guide sets a budget; service page sells the renovation | Keep | Existing page; Priya confirms its cost figures are current | Only `/blog/`; add L5 | 4 | Check its links out (L6) | High (E2, E6 ready) / High | Confirm cost figures are current; check links out |
| T4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovation), `/waterproofing/` (new membranes before tiling), leak blog post (diagnosis) | Create (conditional) | 6 permitted job photos, W-2 warranty, process notes; price range from Priya | Main menu (L4); L1, L2, L3 | 1 | Written price range or decision to omit it; Priya's written approval | High (E3 27 enquiries, E2 1,350 impr., E6 ready) / High | Gate 4 condition (section 5) |
| T5 | F4 Porcelain versus ceramic tiles | No new URL; `/blog/choosing-bathroom-tiles/` unchanged | Guide | Larkspur does not sell tiles; intent mixed between buying and planning | Research first | Not applicable until research returns | None proposed | 8 | KR-07 result observation | Low (mixed intent, no observation) / Medium | Bounded question in section 9 |
| T6 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Service | Same task as F1 with a place name (E6) | Keep | Existing page; service area facts from Priya | As T1 | 3 | None | Medium (E6 provisional) / High: research restriction and observed results favour main service pages | Check the page states the service area (Not verified) |
| T7 | Brightline item 1: 30 more suburb pages | None | Location (claimed) | Existing `/areas/` template and `/bathroom-renovations/` | Reject | None | None | Not applicable | None | Low / High | None |
| T8 | Existing `/areas/` pages with project content | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Location | `/bathroom-renovations/`: these hold local project proof the main page lacks | Keep (provisional) | Existing project summaries; Priya | Footer | 7 | T9 set review | Medium / Medium | Set review (section 6) |
| T9 | Existing near-duplicate `/areas/` pages | 11 pages listed in section 3 | Location (claimed) | `/bathroom-renovations/`: differ mainly in suburb name | Research first | Priya: real projects per suburb; per-URL links and uses | Footer | 7 | Record per URL before any change | Medium / Low | Bounded checks in section 6 |
| T10 | Brightline item 2: move services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | None | None | Not applicable | None | Not applicable / High [G9, G14] | None |
| T11 | Brightline item 3: 40 AI questions as one post each | None | Not applicable | Existing pages that already serve the tasks | Reject | None | None | Not applicable | None | Low / High [G7, G8] | None |
| T12 | U1 40 AI-produced questions | No URL until validated; validated questions go into existing or approved pages | Not applicable | `/shower-repairs/`, cost guide, service pages | Research first | Keyword research | None | 8 | Validation against E2 and E3 | Low ("candidates, not validated") / Medium | Bounded question in section 9 |
| T13 | Diagnose a leaking shower | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: blog diagnoses, service page fixes | Keep | Existing page | 2 links in | 2 | T4 | Medium (8 clicks) / High | Add L2 when T4 is live |
| T14 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Service | `/shower-repairs/`: new membranes versus repairing an existing shower | Keep | Existing page | Main menu | 2 | T4 | Medium / High | Add L3 when T4 is live |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (T4) | **Pass.** 27 repair enquiries in 13 weeks, 21 by phone (E3, Owner statement); 1,350 impressions and 22 clicks on repair queries landing on a renovation page and a blog post (E2, Supplied); F3 ready for planning, results show repair service pages and a map pack (E6, Supplied); callers nearly did not ring because they thought Larkspur only renovates (E3) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower arrange a repair without renovating. Boundary: not a full renovation (`/bathroom-renovations/`), not new membranes before tiling (`/waterproofing/`), not leak diagnosis (blog post) (E1) | **Pass.** `/bathroom-renovations/` serves full renovations and mentions repairs in one sentence (E1); adding a repair section there would keep repairs inside a renovation page, which is the confusion callers report (Inference from E1 and E3). `/waterproofing/` is about new work. The blog post is informational | **Conditional.** Available: photos from 6 jobs with written web permission (the other 3 must not be used), warranty W-2, process notes (E8, Owner statement). Missing: the price range, which Priya will confirm in writing. Supplied by Priya. The page can also be published without a price if she prefers | **Pass.** WordPress page builder route; Tom implements; Priya owns the facts; discovery by main menu and three contextual links; intended status indexable, self-canonical. Policy risk low: one page for a real offered service. CP-3 does not cover new pages, so Priya's written approval is required as a separate work state | **Create, conditional** on the written price range or a decision to omit price |
| 30 new suburb pages (T7) | **Fail.** F5 restriction: "Do not plan one page per suburb from this family"; results showed a map pack and main service pages (E6) | **Fail.** Same task as F1 with a place name (E6) | **Fail.** `/bathroom-renovations/` serves the task (E2, E4) | **Fail.** No suburb-specific facts, projects or data supplied for any of the 30 | **Fail.** Footer-only discovery pattern (E9); doorway risk assessed in section 6 | **Reject** |
| 40 AI question posts (T11) | **Fail.** Questions are "candidates, not validated" and unchecked against any data (E6 U1) | **Fail.** No task boundaries defined | **Fail.** Not tested against existing pages | **Fail.** No evidence or experience attached to any question | **Fail.** 40 posts with no owner or upkeep plan; scaled content risk [G4, G8] | **Reject** |

Failing these gates is not a reason to remove, noindex or redirect any existing page.

## 6. Page sets

### 6.1 Proposed: 30 more suburb pages on the `/areas/` template (Brightline item 1)

- **Purpose and boundaries:** fail. The task is F1 with a place name, and KR-07 says not to plan one page per suburb. The observed result for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6). No reason was given why separate pages help readers more than the main service page.
- **Template utility:** fail. The existing template produces pages that differ mainly in the suburb name, with 11 of 14 rated 91% to 96% similar (E1, Third-party estimate).
- **Member evidence:** fail. No list of the 30 suburbs, and no projects, photos or facts for any of them.
- **Discovery and search scope:** fail. The pattern relies on a footer list (E9).
- **Delivery and policy review:** fail. **Google guidance [G4]:** doorway abuse includes pages targeted at specific regions or cities that funnel users to one page, and substantially similar pages closer to search results than a browseable hierarchy. Scaled content abuse covers many pages made primarily to manipulate rankings, however they are created [G4, G8]. Thirty more swapped-name pages fit those examples.
- **Result:** fail. Decision **Reject** (T7).

### 6.2 Existing: the 14 `/areas/` pages

- **Sample reviewed:** all 14, but only through crawl metrics (E1) and Search Console clicks (E2). No page content was opened. External links per page and Google's indexing state are `Not verified`.
- **Findings:** three pages (Torquay, Ocean Grove, Highton) carry two or three real project summaries with photos and account for 34 of the 41 clicks and the one form event (E1, E2, E4). The other 11 differ mainly in the suburb name and drew 7 clicks combined. All 14 are reachable only from the footer.
- **Result:** revise. Keep the three pages with project content provisionally (T8). The 11 near-duplicates are `Research first` (T9). This plan does not propose removing, noindexing or redirecting any of them.
- **Bounded checks for T9, owned by Priya with Tom:** for each of the 11 suburbs, does Larkspur have completed projects with photo permission (the 22 project posts may hold some)? Does any page have external links or outside uses? Where real local proof exists, a page can be improved like Torquay. Where none exists, a consolidation record (section 7 format) is needed per URL before the technical work chooses a treatment. A redirect to the home page is not an option [G15].

## 7. Overlap and consolidation

### 7.1 `/bathroom-renovation-geelong/` and `/bathroom-renovations/` (T2)

Why you have two pages: Brightline created the Geelong page in 2023 (CR-11), apparently to target the "Geelong" wording. Your main page already serves Geelong customers.

- **Evidence for substitutability:** KR-07 maps both to F1, the same hire-a-renovator task (E6). Both appear for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2). Same audience, area and offer (CR-11). Crawler similarity 82% (E1, Third-party estimate, a lead rather than proof).
- **Evidence against, or useful differences:** the Geelong page has two captioned project photos (Belmont ensuite, Newtown family bathroom) found on no other page (E1), links from 2 domains (E5) and 3 form events (E4).
- **Decision:** **Keep (provisional)**. The evidence points to consolidating into `/bathroom-renovations/`, keeping the two project photos there. A merge or redirect is not proposed until the record below is complete. Leave both pages as they are meanwhile.

Draft consolidation record:

```text
Source and destination URLs: /bathroom-renovation-geelong/ to /bathroom-renovations/ (candidate)
Substitutability evidence: same F1 task, audience, area and offer (E6, CR-11); shared queries with the shown URL alternating, Geelong page on 23 of 91 days (E2); 82% crawler similarity (E1)
Useful differences and how each is kept: Belmont ensuite and Newtown family bathroom photos with captions, to be added to /bathroom-renovations/ or the relevant project posts. MISSING: confirmation of customer permission for web use
Comparable performance by URL: 25 Aug to 23 Nov 2026. Geelong page 96 clicks, 6,900 impr., 3 organic form events. Main page 612 clicks, 21,400 impr., 19 organic form events (E2, E4). Not to be added into one total
Links, enquiry paths and conversion dependencies: footer "Geelong bathrooms" link and 3 blog posts (E1); 2 linking domains: a Geelong trades directory and a 2023 tile supplier feature (E5). MISSING: Business Profile website field, ads, print, quote emails or other uses of the URL
Content and assets to move, with permissions: two photos and captions; permissions MISSING
Redirect and reference map: footer link, 3 blog post links, XML sitemap, any structured data references. Drafted by the technical work after the missing items are filled
Approvals needed: Priya's written approval (redirects and content changes are outside CP-3)
Backup and recovery: page builder export or backup of both pages before change; owner Tom
Production acceptance check: old URL returns one permanent redirect to /bathroom-renovations/ (200); internal links point straight to the destination; photos visible; quote path works
Outcome measure and review trigger: query-to-URL rows and form events for both URLs against the 25 Aug to 23 Nov 2026 baseline, compared as two periods, not as proof the merge caused a change
```

Once Priya confirms the two missing items, the plan can be updated to a Consolidate decision for her approval. Optional follow-up for the directory owner: ask for the listing to point at `/bathroom-renovations/`.

### 7.2 Shower repair queries landing on `/bathroom-renovations/`

Not an overlap between two suitable pages: repair searchers are reaching a renovation page because no repair page exists (E1, E2). Resolved by T4, with L1 routing readers from the existing repair sentence.

### 7.3 `/waterproofing/` and the proposed `/shower-repairs/`

Same subject area, different tasks: membranes before tiling for new work and builders, versus fixing an existing leaking shower. Keep both, state each boundary on the page, and link from `/waterproofing/` to `/shower-repairs/` (L3).

### 7.4 The 14 `/areas/` pages

Covered in section 6.2. No consolidation record is complete for any of them.

## 8. Internal links and navigation

All destinations are to be linked at their canonical URL with crawlable `<a href>` links and descriptive anchors in useful context [G3, G5]. Anchors below are suggestions for the content steps, not final copy.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link "fix leaking showers" in that sentence | Repair readers landing here (14 clicks, E2) reach the right page | One page | T4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Body, after the signs of a leak | e.g. "book a leaking shower repair" | Next step after diagnosis | One page | T4 live | Tom; Priya approves | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the page's scope statement | e.g. "repairs for an existing leaking shower" | Sends repair readers away from new-build waterproofing | One page | T4 live | Tom; Priya approves | Proposed |
| L4 | Main menu | `/shower-repairs/` | New item after "Bathroom Renovations" | Label "Shower Repairs" | Shows repairs are offered, which callers doubted (E3) | Every page | T4 live; check mobile menu renders `<a href>` links | Tom; Priya approves (menu change) | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Body, where budget or pricing is discussed | e.g. "what a bathroom renovation costs in Geelong" | Buyers set a budget before requesting a quote; cost guide has only one link in (E1) | One page | Priya confirms cost figures current | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | Body and end of guide | e.g. "our bathroom renovation service", "request a renovation quote" | Budget readers reach the offer and quote form (5 form events already start here, E4) | One page | Check whether these links already exist (Not verified) | Tom; Priya approves | Proposed, pending check |
| L7 | `/shower-repairs/` | `/get-a-quote/` and a click-to-call phone link | Near the top and end of the page | Clear repair enquiry wording | 21 of 27 repair enquiries came by phone (E3) | One page | Quote form accepts repair enquiries (Not verified) | Content steps; Tom | Proposed |

**Navigation changes:** add "Shower Repairs" to the main menu (L4). No change to the footer "Geelong bathrooms" link or the "Areas we service" list until T2 and T9 are decided. No folder or URL changes: Google generally works out site structure from links between pages rather than from URLs [G9], and does not need a site reorganised for search alone [G14].

## 9. Build order, approvals and handoffs

CP-3 does not cover any action below: none is a plugin or theme update, security patch or bug fix. Every item needs Priya's written approval naming the action ID.

1. **Facts from Priya** (no site change): written repair price range or decision to omit it; whether `/get-a-quote/` accepts repair enquiries; photo permissions and outside uses for T2; confirmation the cost guide figures are current. Reason: unblocks T4, L6, L7 and T2.
2. **Baseline before release:** record the E2, E3 and E4 figures in section 10, and ask Tom whether phone calls can be attributed to landing pages. Reason: 21 of 27 repair enquiries are phone calls that GA4 does not see.
3. **T4 `/shower-repairs/`: approve, brief, build, release.** Reason: strongest evidence, a real gap, and the May to August business need. Content steps prepare the brief from E8; Tom builds; production check: 200, self-canonical, indexable, visible on mobile, quote and phone paths work, only permitted photos used. Recovery: unpublish the draft or revert the menu. Work state: Proposed.
4. **L1 to L4 and L7** with T4, in the same approved release. Production check per section 8 rules. Work state: Proposed.
5. **L5 and L6** (cost guide routes). Reason: high-exposure guide with one link in. Work state: Proposed.
6. **T2 record completion**, then a Consolidate proposal for Priya's approval if the missing items allow. Technical work writes and checks the redirect. Work state: Proposed.
7. **T9 set review** checks, then per-URL records. Work state: Proposed.
8. **Research items T5 and T12.** Work state: Proposed.
9. **Learn before expanding:** review T4 after the May to August 2027 period before planning any further repair content.

The optional score was not used; the queue above is short enough.

```text
To the content steps:
  /shower-repairs/ (T4, Create, conditional). Role: service page. Family F3; supporting E2 repair queries; U1 questions only if validated.
  Audience: Geelong, Bellarine and Surf Coast homeowners with a leaking or mouldy shower. Australian English.
  Boundary: repairs to an existing shower (regrouting, resealing, leak repair). Excludes full renovations (/bathroom-renovations/), new membranes before tiling (/waterproofing/), and leak diagnosis (blog post).
  Contribution: 6 permitted job photos, W-2 two-year workmanship warranty, process notes (assess, remove failed grout and silicone, repair, reseal, 24-hour cure). Price range only once Priya confirms it in writing. Evidence owner: Priya. Do not use the 3 unpermitted photos.
  Links in: L1, L2, L3, L4. Links out: L7.
  Decision status: Proposed, awaiting Priya's written approval.
  /blog/bathroom-renovation-cost/ (T3, Keep): Priya confirms figures are current; add L6 if missing.

To the technical work (Tom):
  T2 redirect and reference map once the consolidation record is complete; sitemap, footer and blog link updates.
  T9 treatment per URL only after a completed record; no bulk redirect to the home page or a broad category.
  Release checks for T4 and L1 to L7, including mobile menu rendering and crawlable links.
  Phone call measurement by landing page, if feasible.

To keyword research:
  T5 (F4): observe results for "porcelain vs ceramic tiles" and close variants in Australia/Geelong on mobile. What share are tile retailers versus renovation planning guides? Do any Larkspur enquiries mention tile choice? Decide whether the existing post should serve this, and in what role.
  T12 (U1): check each of the 40 questions against E2 query rows and E3 enquiries. Which map to F1, F2 or F3 and could be answered inside an existing or approved page? Which have no supported task?

To schema review:
  /shower-repairs/: whether Service markup fits the approved page, after it is built.

To local SEO:
  Business Profile: whether shower repairs is listed as a service and the service area is accurate (F1, F3 and F5 results all showed map packs). The website link from the profile also feeds the T2 record.
```

## 10. Open items, measurement and review

**Unknowns and who resolves them:**

- Repair price range in writing: Priya.
- Photo permissions and outside uses of `/bathroom-renovation-geelong/`: Priya.
- Whether the quote form accepts repair enquiries, and whether the cost guide links out: Tom.
- Google's indexing state and selected canonical for the bathroom and area pages: Priya or Tom, through Search Console URL Inspection.
- Real projects per suburb for the 11 area pages: Priya.
- The 3 redirects in the crawl were not itemised: Tom, if any are in scope.

**What would change a decision:**

- If the Geelong page's photos cannot be used, or the URL is printed or used in ads, T2 stays Keep until those uses are moved.
- If any of the 11 area pages has real local projects, it becomes an Improve candidate rather than a consolidation candidate.
- If F4 research shows renovation-planning intent, the tile post may be improved. If it shows tile buying, Larkspur, which does not sell tiles, should leave it alone.

**Baseline (25 Aug to 23 Nov 2026, Australia, web search, all devices; GA4 Organic Search; Australia/Melbourne):**

| Task or URL | Search Console (E2) | Organic form events (E4) | Enquiries (E3, all channels) |
| --- | --- | --- | --- |
| F3 repair queries (3 named queries) | 1,350 impr., 22 clicks (14 to `/bathroom-renovations/`, 8 to leak blog post) | Cannot be separated | 27 repair enquiries (21 phone, 6 form) |
| `/bathroom-renovations/` | 612 clicks, 21,400 impr. | 19 | Part of 48 renovation requests |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr. | 3 | Not attributable |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impr. | 5 | Not attributable |
| `/areas/` (14 pages) | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, others 7) | 1 (Torquay) | Not attributable |

Phone calls by landing page: `Not available`. Year-earlier and May to August figures: `Not available` in the supplied evidence.

**Outcome measures:**

- For T4: repair enquiries per period by channel (E3 method), repair query rows attributed to `/shower-repairs/`, and form events from that page.
- For the link changes: route present in production, then the cost guide's form events.

**Review trigger:** after the May to August 2027 period, compared with the same months of 2026 if Priya's log holds them. Check demand, seasonality, measurement changes and competitors before attributing any change to the new page [G11].

**Confidence in outcomes:** Low for all actions before release. That is normal and is not a reason to delay T4. No ranking, traffic, indexing or timing result is promised.
