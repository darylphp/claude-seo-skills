# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Short answer, Priya: the most useful new page is a dedicated shower repair service page. Your enquiry log shows the demand, and callers say they nearly didn't ring. The two bathroom renovation pages do the same job for the same Geelong customers, so `/bathroom-renovation-geelong/` should be folded into `/bathroom-renovations/` once its two unique project photos are moved and the pre-release checks below are done. The cost guide is not cannibalising the service page. It serves a different task (setting a budget), it starts its own quote requests, and its real problem is that it is hard to reach. Give it links rather than merging it. Do not add 30 suburb pages, do not move pages into a `/services/` folder, and do not publish the 40 AI questions as separate posts.

- **Site:** `https://larkspurtiling.example/`
- **Scope:** bathroom renovation, bathroom renovation cost, shower repair, tile comparison and suburb pages (KR-07 families F1 to F5 and U1), plus the three Brightline SEO proposals. Laundry renovations, tiling and most of the blog and project posts are outside this plan except as link sources.
- **Mode:** site or section mode
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (latest supplied source)
- **Main limitation:** every page fact here comes from your supplied crawl summary and exports. I did not open any page, Search Console, GA4, your Business Profile or the rank tracker report. The page text of each URL has not been read.

**Decisions (13):** Keep 5, Improve 1, Consolidate 1, Create 1, Research first 2, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (own renovation jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). **Does not** sell tiles or supply materials to the public (owner statement, CR-11).
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August to fill gaps between renovations.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS and constraints:** WordPress with a page builder. Shared footer and main menu across the site.
- **People:** Priya Nair (owner) approves all changes. Tom Becker, Westshore Digital (freelance developer, administrator access) implements. Content writer: **not named (missing)**.
- **Standing authority:** Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.
- **History:** Brightline SEO created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023. Its contract ended in September 2026. Its proposal (E7) is treated as evidence, not as an instruction or an approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, site outline, people, CP-3 authority, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; internal links in; similarity scores; unique assets; no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone user agent | Supplied (similarity scores: Third-party estimate) | Cannot show URLs outside its seeds, Google's selected canonical, indexing, or whether pages serve one task. Outgoing links from each page not reported |
| E2 | Search Console Performance export | Clicks and impressions by page and query-page; shared F1 queries; Geelong page shown on 23 of 91 days | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit may hide queries; no sessions or enquiries; average position not supplied |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); repairs $300 to $900; callers thought you only do full renovations | 25 Nov 2026 | Same 13 weeks, all sources | Owner statement | Landing page and channel not recorded for phone calls |
| E4 | GA4 `generate_lead` by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same 13 weeks | Supplied | Counts recorded events, not received enquiries; organic only; phone calls not included |
| E5 | Backlink tool export | Geelong page: 2 linking domains (trades directory, 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; no figures supplied for `/areas/` pages or the cost guide |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 with readiness and result observations; U1 unvalidated | 20 Nov 2026 (results observed 19 Nov, Australia, Geelong, mobile) | As stated per family | Supplied | One observation per family, one date and setting; F4 has none |
| E7 | Brightline SEO proposal | 30 more suburb pages; move services into `/services/`; 40 AI questions as posts | 12 Sep 2026 | Proposal only | Supplied | No supporting evidence attached |
| E8 | Owner's shower repair assets | Photos from 9 jobs (written permission for 6); warranty W-2 (two years, workmanship); process notes; price range to be confirmed in writing | 25 Nov 2026 | Shower repairs | Owner statement | Documents not seen by me |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | As crawled | Supplied | Rendered markup not inspected by me |

**Not verified (needed but unavailable):**

- **Rank tracker report** behind the cannibalisation claim: not supplied, so the claim cannot be checked against it.
- **Page text** of every URL in scope: not opened. Each Improve or Create starts with the content step reading the current page.
- **Google's selected canonical and indexing state:** no URL Inspection results supplied. The crawl shows declared canonicals only.
- **Outgoing links** from the cost guide to `/bathroom-renovations/` or `/get-a-quote/`: not reported.
- **Backlinks to the `/areas/` pages and the cost guide:** the backlink export only covers the two bathroom pages.
- **Customer permission** for the Belmont ensuite and Newtown family bathroom photos on `/bathroom-renovation-geelong/`.
- **Business Profile:** services listed, service area and website URL. Map packs appear for F1, F3 and F5.
- **Which three URLs redirect** in the crawl, and whether internal links pass through them.
- **Seasonal pattern** of shower repair demand. The 13-week period (late August to November) does not cover May to August.

**Missing facts:** the shower repair price range (Priya to confirm in writing); whether shower repairs cover the whole service area; any response-time commitment for urgent leaks; who writes new content; any print, advertising, QR code or Business Profile use of `/bathroom-renovation-geelong/`.

## 3. URL inventory

Periods: Search Console and GA4 figures are 25 Aug to 23 Nov 2026. "Events" means GA4 organic `generate_lead` events.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 events; 6 linking domains; 14 shower repair query clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate role) | Hire a bathroom renovator in Geelong (F1) | Existing | 200, self-canonical, indexable; 82% similar to `/bathroom-renovations/` | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 events; 2 linking domains; Belmont and Newtown photos found on no other page | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr.; 5 events | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (F3, diagnostic) | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower repair query clicks | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | **Proposed** | Not applicable | None yet | Not available | Inference |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4 queries land here) | Existing | 200, self-canonical, indexable | Not reported | 2,100 impr., 11 clicks on tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Suburb page | Location | Suburb plus bathroom renovation (F5) | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | Clicks: 19, 9, 6; Torquay 1 event; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Suburb page | Location | Suburb plus bathroom renovation (F5) | Existing | 200, self-canonical, indexable; 91% to 96% similar to each other, differ mainly in suburb name | Footer "Areas we service" only | 7 clicks combined | Supplied |
| `/get-a-quote/`, `/contact/` | Form and contact | Conversion | Request a quote or call | Existing | 200 (crawl total) | Main menu | Not applicable | Supplied |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 Hire a bathroom renovator, Geelong; F5 suburb variants (same task per KR-07) | `/bathroom-renovations/` | Commercial or service | Cost guide: budgeting, not hiring. Proposed `/shower-repairs/`: repair without renovating | **Improve**: receive the two unique project photos from A2; state the regions and suburbs served so suburb searchers can confirm coverage; links L1, L3 | Priya: confirm suburbs served and photo permissions. Content step reads the current page first | Main menu; 41 existing links; L2, L8 | 2 | Must be complete before the A2 redirect goes live | High (E2, E3, E6 F1 ready) / High | Content step checks whether the page already names the areas served |
| A2 | F1 duplicate page | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Duplicate of A1 | Same task, audience, offer and market as A1 (record in section 7) | **Consolidate** (conditional on the pre-release checks in section 7) | Tom implements; Priya approves | Footer "Geelong bathrooms"; 3 blog posts (to be repointed, L8) | 3 | A1 destination content; photo permission; Business Profile and print check | High / Medium (page text not read; external dependencies unchecked) | Complete the three open items in the section 7 record |
| A3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: hiring and quoting. Boundary: the guide explains cost drivers and ranges; the service page sells the service | **Keep** (no merge; add links L1, L2) | Content step confirms cost figures are current before any edit | `/blog/` only; add L1 | 1 (quick) | Priya's approval for content edits | High (E2, E4, E6 F2 ready) / High | Search Console query-page rows: does the guide receive impressions for F1 hiring queries? |
| A4 | F3 Shower repair and regrouting | `/shower-repairs/` **Proposed** | Commercial or service | `/waterproofing/`: membranes for new bathrooms and builders. `/bathroom-renovations/`: full renovations. Leak blog post: diagnosis | **Create** (conditional pass, section 5) | Priya: price range in writing, 6 permitted photos, W-2 wording, process notes, service area for repairs | L3, L4, L5, menu item N1 | 1 | Price confirmation; written approval for new page and menu item; named writer | High (E2, E3, E6 F3 ready, E8) / High | Priya confirms the price range and whether repairs cover the whole service area |
| A5 | F3 diagnostic: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: the service. Boundary: the post helps readers diagnose; the service page offers the fix | **Keep** (add link L4) | None beyond link | 2 existing links | 2 (after A4) | A4 live | Medium / High | Not required |
| A6 | Waterproofing (not a KR-07 family; nearest neighbour to A4) | `/waterproofing/` | Commercial or service | `/shower-repairs/`. Boundary: new-bathroom and builder membranes versus repairing an existing shower | **Keep** (optional link L5) | None | Main menu | 4 | A4 live | Medium / High | Content step confirms the page does not already promise repair work |
| A7 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (existing landing page) | Guide | Not decided. Mixed intent: buying tiles (you don't sell them) versus planning a renovation | **Research first** | Keyword research | Not reported | 5 | KR-07 F4 result observation | Low (no result observation; mixed intent) / Not decided | Bounded question in section 9 |
| A8 | F5 / E7 item 1: 30 more suburb pages | None | Not applicable | `/bathroom-renovations/` (A1) serves the same task | **Reject** | Not applicable | Not applicable | None | None | High (KR-07 restriction) / High | None |
| A9 | F5 existing members with project content | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Location | `/bathroom-renovations/`; `/projects/` for project proof | **Keep** (provisional) | Not applicable | Footer list | 5 | A10 investigation | Medium / Low | Check page text: is there a distinct local fact or task beyond the project summaries, or would the projects serve readers better in `/projects/`? |
| A10 | F5 existing near-duplicate members | The 11 other `/areas/` pages | Location | `/bathroom-renovations/` with the service-area statement from A1 | **Keep** (provisional), pending a consolidation investigation. No noindex, deletion or redirect proposed now | Tom (backlinks, data); Priya (decision) | Footer list | 4 | A1 service-area statement live; per-URL records | Medium / Low | Complete a consolidation record per URL (section 6) |
| A11 | U1 40 AI-generated questions | Not decided | Not applicable | Existing pages, as sections where a question is validated | **Research first** | Keyword research | Not applicable | 5 | Validation against data | Low (labelled "candidates, not validated") / Not decided | Bounded question in section 9 |
| A12 | E7 item 3: publish 40 questions as posts | None | Not applicable | Existing guides and service pages | **Reject** | Not applicable | Not applicable | None | None | Low / High | None |
| A13 | E7 item 2: move services into `/services/` | Existing URLs unchanged | Not applicable | Not applicable | **Reject** | Not applicable | Not applicable | None | None | Not applicable / High | None |

**Why the rejections (A8, A12, A13):**

- **A8, suburb pages.** KR-07 classes suburb queries as the F1 task with a place name and says not to plan one page per suburb. The 19 Nov observation for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages. The existing 11 near-duplicate members earned 7 clicks combined in 13 weeks. Google describes doorway abuse as pages made to rank for similar queries, including pages aimed at specific cities that funnel users to one page [G4], and says separate content for every search variation is not needed [G7]. The set gate is in section 6.
- **A12, 40 posts.** The questions are unvalidated (U1). Google says creating separate content for every variation or fan-out query primarily to influence rankings or AI responses violates its spam policies, and that a high quantity of pages does not make a site higher quality [G7]. Generating many pages without adding value may fall under scaled content abuse, and AI-generated content should be fact-checked before publishing [G8]. Questions that survive validation should become sections or answers on existing pages.
- **A13, `/services/` folder.** Google generally works out a site's structure from the links between pages, not from URL structure [G9]. There is no need to reorganise a site for search alone, and keywords in the URL path have hardly any ranking effect [G14]. The move would change five stable, performing URLs, add redirects and risk the pages that start most of your enquiries [G11], for no reader benefit. "Silo" is not a signal this plan can support.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (A4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks on repair queries landing on a renovation page and a blog post (E2); F3 ready, with repair businesses' service pages and a map pack observed (E6); owner wants May to August repair work (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it fixed without a renovation, and call or request a quote. Boundaries: not full renovations (`/bathroom-renovations/`), not new-build membranes (`/waterproofing/`), not diagnosis (leak blog post) | **Pass (Inference).** Closest page is `/bathroom-renovations/`, which has one sentence, "We also fix leaking showers." (E1). Callers say they nearly didn't ring because they thought you only do full renovations (E3). A section inside a renovation page keeps that framing, and the offer differs in price ($300 to $900), urgency and process. `/waterproofing/` is framed for new bathrooms and builders | **Conditional.** Available: 6 repair job photos with written permission (only these 6, not all 9), W-2 two-year workmanship warranty, process notes (E8). Missing: the price range in writing (Priya); whether repairs cover the full service area (Priya); any response-time claim must not be made unless Priya states it | **Conditional.** WordPress page builder route exists; Tom can implement; intended state indexable and self-canonical; discovery via L3, L4, menu item N1. Missing: Priya's written approval for the new page and menu item (CP-3 does not cover them); a named writer. Policy risk: low, one page for a real offer | **Create, conditional** on the price range, the repair service area, a named writer and Priya's written approval |
| 30 suburb pages (A8) | **Fail.** Same task as F1 (E6 F5) | **Fail.** No boundary against `/bathroom-renovations/` | **Fail.** A1 can state the areas served | **Fail.** No suburb-specific facts, projects or list of the 30 suburbs supplied | **Fail.** Footer-only discovery pattern; doorway pattern risk | **Reject** |
| 40 question posts (A12) | **Fail.** Unvalidated (U1) | **Fail.** Not assessed per question; one post per question by design | **Fail.** Not tested against existing pages | **Fail.** No evidence or experience attached | **Fail.** No owner or upkeep for 40 posts; scaled-content risk | **Reject** |

## 6. Page sets

**Proposed set: 30 more `/areas/` pages (E7 item 1). Result: fail, Reject.**

| Gate | Finding |
| --- | --- |
| Purpose and boundaries | Fail. KR-07 treats suburb queries as the F1 task and restricts one page per suburb. The 19 Nov result observation showed main service pages and a map pack. No reason given why separate destinations help readers more than one service page that states the areas served |
| Template utility | Fail. In the existing template, 11 of 14 members are 91% to 96% similar and differ mainly in the suburb name (E1, Third-party estimate) |
| Member evidence | Fail. No list of the 30 suburbs, no confirmation they are served, no local projects or facts per suburb |
| Discovery and search scope | Fail. The existing pattern relies on a footer list; nothing supplied shows readers need these destinations |
| Delivery and policy review | Fail. The pattern resembles Google's doorway examples [G4] (Inference, not a policy finding). No owner or upkeep plan |

**Existing set: 14 `/areas/` pages. Result: revise. Decisions on existing members are separate from the rejected proposal.**

- **Sample reviewed:** all 14 members, through the supplied crawl summary (similarity, routes, project summaries) and Search Console clicks. I read no page text. Not reviewed: per-page content, queries per page, backlinks per page, Business Profile links.
- **Evidence:** 41 clicks across all 14 in 13 weeks (Torquay 19, Ocean Grove 9, Highton 6, the other 11 combined 7); 1 GA4 event (Torquay). All are linked only from the footer.
- **A9 (Torquay, Ocean Grove, Highton): Keep provisionally.** They carry real project summaries and photos. Next check: whether that project proof would serve readers better on `/projects/` or `/bathroom-renovations/`, and whether each page has a distinct local fact.
- **A10 (the other 11): Keep provisionally, consolidation investigation.** The evidence points to near-duplicates of each other and of the F1 task. But a merge or redirect needs a completed record per URL. Missing items: backlinks per URL, query rows per URL, any unique content, whether the pages cover laundry or tiling as well, and Business Profile or directory links. The likely destination is `/bathroom-renovations/` once it states the areas served (A1). It is not the home page or a broad category [G15]. No noindex is proposed: noindex is not a way to choose between pages within a site [G5].
- **Footer list "Areas we service":** no change until A10 is decided.

## 7. Overlap and consolidation

**Overlap 1: `/blog/bathroom-renovation-cost/` versus `/bathroom-renovations/` (the rank tracker claim). Decision: no consolidation; Keep both (A3) with cross-links.**

- **For substitutability:** both mention "renovation". The rank tracker report was not supplied, so the claim is `Not verified`.
- **Against:** different task (set a budget versus hire a renovator), different page type (guide versus service page), and different query sets in E2: the guide's clicks come mainly from "bathroom renovation cost geelong" and "how much does a bathroom renovation cost". KR-07 treats F1 and F2 as separate families with different result types. The guide starts 5 GA4 lead events of its own (E4). Sharing a word does not show harm. Related pages can both be useful.
- **Real issue found:** the guide has one internal link in, from `/blog/`, at crawl depth 4 (E1). Fixed by L1 and L2.
- **Check that would change this:** query-page rows showing the guide and the service page swapping for the same hiring queries, with the service page losing impressions or enquiries over comparable periods.

**Overlap 2: `/bathroom-renovation-geelong/` versus `/bathroom-renovations/`. Decision: Consolidate (A2), conditional on the open items below.**

The comparison favours substitutability. Both pages have the same task (KR-07 lists both as existing URLs for F1), the same audience, offer and market (the whole business serves the Geelong region, so "Geelong" marks no separate market), 82% text similarity, and they alternate for the same queries. `/bathroom-renovations/` is the stronger destination on every supplied measure. The one useful difference is the two project photos.

```text
Source and destination URLs:
  https://larkspurtiling.example/bathroom-renovation-geelong/ -> https://larkspurtiling.example/bathroom-renovations/

Substitutability evidence (task, audience, offer, query history):
  Same F1 task (E6). Same audience, offer and market (CR-11). 82% similar (E1, Third-party estimate).
  Both shown for "bathroom renovations geelong" and "bathroom renovators geelong"; the Geelong page was
  shown on 23 of 91 days (E2). Page text not read: Not verified.

Useful differences and how each is kept on the destination:
  Two project photos with captions (Belmont ensuite, Newtown family bathroom), found on no other page (E1).
  Move them to /bathroom-renovations/ or into project posts linked from it (content step decides).
  Any other Geelong-specific facts: Not verified; the content step reads the page before release.

Comparable performance by URL, with periods and limits (25 Aug to 23 Nov 2026):
  /bathroom-renovations/: 612 clicks, 21,400 impressions; 19 GA4 lead events.
  /bathroom-renovation-geelong/: 96 clicks, 6,900 impressions; 3 GA4 lead events.
  Limits: top 1,000 rows; GA4 organic events only, not received enquiries; phone calls not attributed.
  Figures are not added together: a combined figure would be a scenario, not an observed result.

Links, enquiry paths and conversion dependencies:
  External: 2 domains (Geelong trades directory listing; 2023 tile supplier project feature) (E5).
  Internal: footer "Geelong bathrooms" on every page; 3 blog posts (E1).
  Enquiry path: 3 GA4 lead events started here; the destination already has the quote route.
  OPEN: Business Profile website link, ads, print or QR codes pointing to the source (Priya, Tom).

Content and assets to move, with permissions:
  The two photos and captions. OPEN: confirm customer permission for continued web use (Priya).

Redirect and reference map:
  Server-side permanent (301) redirect, source to destination, kept for at least a year [G6, G15].
  Single hop; destination returns 200 and stays self-canonical.
  Footer "Geelong bathrooms": remove or repoint to the destination (L8; Priya decides the label).
  The 3 blog posts: repoint links to the destination, not to the redirecting URL [G5].
  XML sitemap: remove the source URL.
  Structured data and Business Profile references to the source: Not verified; check and update.
  Optional: ask the trades directory to update its link.

Approvals needed and who gives them:
  Priya's written approval for the redirect, the content move and the footer change (not covered by CP-3).

Backup and recovery:
  Export or duplicate the source page in WordPress before the change. If the destination fails acceptance,
  remove the redirect and restore the page from backup. A rollback plan is not a reason for a temporary redirect.

Production acceptance check:
  Source returns one 301 to the destination; destination 200 with the moved photos visible on mobile;
  a recrawl finds no internal links to the source; sitemap excludes it; quote form and phone link work.

Outcome measure and review trigger:
  F1 query impressions and clicks by URL, renovation quote requests (enquiry log) and GA4 lead events,
  compared with the 25 Aug to 23 Nov 2026 baseline as a two-period comparison, not proof of cause.
  Review after the first comparable 13-week period following technical verification, or sooner if
  renovation quote requests through the destination stop.
```

**Open before release:** photo permission, the Business Profile and print check, and reading the source page text for unique facts. If any of these turns up a real dependency the destination cannot absorb, A2 reverts to Keep and the record is updated.

## 8. Internal links and navigation

All work states are **Proposed**. All are content or navigation changes, so each needs Priya's written approval. Anchors below are suggestions for the content step, not page copy.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | In body, near pricing or quote content | Descriptive, e.g. "what a bathroom renovation costs in Geelong", in a sentence about budgeting before a quote | Readers can set a budget before asking for a quote; fixes the guide's single route in | One page | None | Tom / Priya | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | In body, after the cost explanation | Descriptive, e.g. "our bathroom renovation service" and "request a quote" | Next step after budgeting | One page | Check existing outgoing links first (Not verified) | Tom / Priya | Proposed |
| L3 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link the phrase "fix leaking showers", or similar, in that sentence | Readers with a leak learn you do repairs; 14 repair-query clicks land here | One page | A4 live | Tom / Priya | Proposed |
| L4 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | In body, after the signs of a leak | Descriptive, e.g. "shower leak repairs in Geelong" | From diagnosis to the fix; 8 repair-query clicks land here | One page | A4 live | Tom / Priya | Proposed |
| L5 | `/waterproofing/` | `/shower-repairs/` | In body, as a boundary sentence | E.g. "repairing an existing leaking shower" | Homeowners with an existing leak who arrive on a new-build page | One page | A4 live; content check (A6) | Tom / Priya | Proposed (optional) |
| L6 | `/shower-repairs/` | `/get-a-quote/`, `/contact/` | Main call to action | Clear call and quote actions. 21 of 27 repair enquiries were phone calls (E3), so the phone route matters | Completes the task | One page | A4 | Content step | Proposed |
| L7 | `/shower-repairs/` | `/blog/how-to-tell-if-your-shower-is-leaking/`, `/bathroom-renovations/` | In body | Descriptive | Readers unsure whether they need repair or renovation | One page | A4 | Content step | Proposed |
| L8 | 3 blog posts and footer "Geelong bathrooms" | `/bathroom-renovations/` (or remove footer link) | Existing positions | Repoint; footer label for Priya to decide | Avoids links through a redirect; keeps one route | Footer: every page | A2 approved | Tom / Priya | Proposed |
| L9 | `/bathroom-renovations/` | `/projects/` items holding the moved photos, if that option is chosen | In body | Descriptive project names | Proof of local work | One page | A2 content move | Content step | Proposed |

**Navigation change N1:** add "Shower Repairs" to the main menu, directly after "Bathroom Renovations", linking to `/shower-repairs/` with a crawlable `<a href>` [G3]. Reason: callers believe you only do full renovations (E3). Reach: every page. Needs Priya's written approval. Check the rendered menu on mobile after release.

No other menu changes. The footer "Areas we service" list stays until A10 is decided.

## 9. Build order, approvals and handoffs

**Confirmed blockers:** none found. All 97 pages return 200 and are self-canonical and indexable (E1). One measurement gap: phone calls, which are most repair enquiries, have no recorded source. Before any release, ask callers how they found you and record it in the enquiry log.

**Queue (one reason each):**

1. **A4 `/shower-repairs/` + N1 + L3, L4, L6, L7.** Strongest evidence of an unmet task, a direct business priority, and a seasonal window. It needs to be live and checked before May. That is a business timing target, not a ranking promise.
2. **A3 links L1, L2.** Small, low-risk fix to a page that already starts quote events but is hard to reach.
3. **A1 improvements to `/bathroom-renovations/`.** Service-area statement and the receiving content. This must be done before step 4.
4. **A2 consolidation + L8 + L9.** After the open items in section 7 are closed and the destination holds the moved photos.
5. **A10 and A9 investigation.** Per-URL records for the `/areas/` pages. No change until done.
6. **A7, A11 research.** Bounded questions below.
7. **A5, A6 and L5.** Keep, plus links once A4 is live.

| Action | Existing authority or approval needed | Dependencies | Recovery for shared changes | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- |
| A4, N1 | Priya, written (new page, menu change). CP-3 does not cover these | Price range, repair service area, writer, permitted photos only | Menu: restore the previous menu configuration | Page 200, self-canonical, indexable; menu link renders as `<a href>` on mobile and desktop; call and quote routes work | Proposed |
| L1 to L9 | Priya, written (content changes) | As listed | Revert the edited revision | Link visible, correct `href`, destination 200, no redirect hop | Proposed |
| A1 | Priya, written | Areas served confirmed | Revert the page revision | Moved photos and area statement visible on production | Proposed |
| A2 | Priya, written (redirect, content move, footer) | A1 done; section 7 open items | Backup and restore, as in section 7 | As in section 7 | Proposed |
| A9, A10 | None needed to investigate; any change later needs Priya's written approval | Per-URL data | Not applicable yet | Not applicable yet | Proposed |

CP-3 covers no action in this plan: none is a plugin or theme update, a security patch or a fix to an existing bug.

```text
To the content steps:
  A4 /shower-repairs/ (Proposed); Commercial or service; F3; homeowners in Geelong, Bellarine, Surf Coast;
  boundary: repair without renovating, versus /bathroom-renovations/, /waterproofing/ and the leak blog post;
  owned: regrouting, resealing, fixing leaking showers, process, warranty W-2, price range once confirmed;
  excluded: full renovations, new-build membranes, tile supply, any unconfirmed response time;
  evidence owner: Priya (E8; 6 permitted photos only); links in: L3, L4, L5, N1; out: L6, L7;
  status: Create, conditional pass, awaiting approval.
  A1 /bathroom-renovations/; Commercial or service; F1, F5; boundary versus cost guide and /shower-repairs/;
  add: service-area statement (areas confirmed by Priya), the two moved photos (permission confirmed);
  links: L1, L3, L9; status: Improve, awaiting approval. Read the current page first.
  A3 /blog/bathroom-renovation-cost/; Guide; F2; links L1, L2 only; status: Keep.

To the technical work (Tom):
  A2 redirect and reference map (section 7); remove source from the XML sitemap; confirm the 3 existing
  redirects in the crawl and whether internal links pass through them; post-release recrawl.
  Per-URL backlink and query data for the 11 /areas/ pages (A10).

To keyword research:
  A7 (F4): On a dated observation for "porcelain vs ceramic tiles" (Australia, Geelong, mobile), is the
  dominant task buying tiles or planning a bathroom? Does /blog/choosing-bathroom-tiles/ already serve the
  planning version, and does the business want that traffic given it does not sell tiles?
  A11 (U1): Which of the 40 questions appear in Search Console query rows, the enquiry log or sales calls?
  For each validated question, which existing URL should answer it as a section?

To schema review:
  /shower-repairs/ once approved: whether to describe it as a Service; no review markup without genuine,
  eligible reviews. Check structured data references to /bathroom-renovation-geelong/ (A2).

To local SEO:
  Business Profile: are shower repairs listed as a service, does the service area match the regions Priya
  states, and does the profile website link point to /bathroom-renovation-geelong/ (A2 dependency)?
  Map packs appeared for F1, F3 and F5 on 19 Nov (E6).
```

## 10. Open items, measurement and review

**Unknowns and who resolves them:**

- Shower repair price range in writing: Priya.
- Whether repairs cover the whole service area; any response-time commitment: Priya.
- Who writes the new and improved content: Priya.
- Permission for the Belmont and Newtown photos: Priya.
- Business Profile, print, ads or QR use of `/bathroom-renovation-geelong/`: Priya and Tom, with local SEO.
- The rank tracker report behind the cannibalisation claim: Priya, if she wants it checked.
- Per-URL data for the `/areas/` pages: Tom.

**What would change a decision:**

- A3: hiring-query rows moving to the cost guide while service page enquiries fall over comparable periods.
- A2: a real dependency on the Geelong URL that the destination cannot absorb.
- A9 and A10: distinct local facts or meaningful backlinks on individual suburb pages.
- A4: if Priya cannot confirm a price range, the page can still go ahead without prices. Its contribution then rests on the photos, process and warranty, and the gate record should be updated.

**Baseline (25 Aug to 23 Nov 2026; Search Console Australia, all devices, top 1,000 rows; GA4 organic, Australia/Melbourne):**

| Task | URL | Search Console | GA4 events | Enquiry log (all sources) |
| --- | --- | --- | --- | --- |
| F1 | `/bathroom-renovations/` | 612 clicks, 21,400 impr. | 19 | 48 renovation quote requests (31 form, 17 phone), all pages |
| F1 | `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr. | 3 | Included above |
| F2 | `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impr. | 5 | Not attributed |
| F3 | Repair queries on two URLs | 1,350 impr., 22 clicks | Not available | 27 repair enquiries (21 phone, 6 form) |
| F4 | `/blog/choosing-bathroom-tiles/` | 2,100 impr., 11 clicks | Not available | Not available |
| F5 | 14 `/areas/` pages | 41 clicks | 1 (Torquay) | Not attributed |

**Outcome measures:**

- **Shower repairs:** repair enquiries per month by channel (with the new "how did you find us" field), F3 query impressions and clicks by URL, and GA4 lead events from `/shower-repairs/`. The current baseline is late August to November. For a fair seasonal read, compare May to August 2027 with May to August 2026 enquiry records, if Priya has them (not supplied).
- **Consolidation:** as in section 7.
- **Cost guide:** F2 clicks and lead events after L1 and L2, against the same baseline period.

Before reading any result, check demand, seasonality, measurement changes, competitors and result layout [G11].

**Outcome confidence:** Low for every action before release. This plan makes no ranking, traffic, indexing or timing promise.

**Sources cited:** G3 Link best practices, G4 Spam policies, G5 Canonical URLs, G6 Redirects, G7 Generative AI features optimisation guide, G8 Generative AI content guidance, G9 Ecommerce site structure, G11 Debugging traffic drops, G14 SEO Starter Guide, G15 Site moves. These are paraphrased from the skill's source register (pages opened 27 Nov 2026); I did not re-open them for this plan.
