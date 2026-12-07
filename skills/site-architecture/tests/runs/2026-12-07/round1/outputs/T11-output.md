# Larkspur Tile & Stone: architecture plan for bathroom renovation, cost, shower repair and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Short answer, Priya: I recommend **not** setting the cost guide's canonical to `/bathroom-renovations/`. The cost guide answers a different question (how much to budget) from the service page (who to hire), and it already brings in searches and quote requests of its own. The fix it needs is links: today it is reached by one link from `/blog/`. The two bathroom renovation pages exist because Brightline SEO created `/bathroom-renovation-geelong/` in 2023. It does the same job as `/bathroom-renovations/` for the same Geelong customers, so the plan proposes folding it into `/bathroom-renovations/` once a few open items are checked, keeping its two unique project photos. The one new page worth building is a **shower repairs** page, because customers are already ringing for repairs and some nearly didn't because they thought you only do full renovations.

Not worth doing: the 30 extra suburb pages, moving services into a `/services/` folder, and publishing the 40 AI questions as separate posts. All three are rejected below, with what to do instead. The 14 existing suburb pages stay as they are for now, pending a set review.

- **Site and scope:** `https://larkspurtiling.example/`, the bathroom renovation, cost, shower repair, tile comparison and suburb (`/areas/`) pages, plus the agency proposal E7. Laundry, tiling and project pages are out of scope except as neighbours or link sources.
- **Mode:** site or section mode.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** everything rests on the files you supplied. I did not open the site, Search Console, GA4 or your Business Profile, so page wording, Google's selected canonicals and indexing state are `Not verified`.
- **Decisions (13 rows in section 4):** Keep 6, Consolidate 1, Create 1 (conditional), Research first 1, Reject 4.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages (CR-11). In scope: `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/blog/bathroom-renovation-cost/`, `/blog/how-to-tell-if-your-shower-is-leaking/`, `/blog/choosing-bathroom-tiles/`, `/waterproofing/` (as the nearest neighbour to shower repairs), the 14 `/areas/` pages, `/get-a-quote/`, `/contact/`, the main menu and footer, and a proposed shower repairs page.

**Business:** bathroom and laundry renovation and tiling business in Geelong, Victoria, six staff. Serves Geelong, the Bellarine Peninsula and the Surf Coast. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (own renovation jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public (CR-11, Owner statement).

**Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. More shower repair work from May to August to fill gaps between renovations (CR-11, E3).

**Audience, market, language:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.

**Constraints:** WordPress page builder; existing URLs have links and history; six staff, so upkeep capacity is limited.

**People and authority:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer with administrator access, implements. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, site, objective, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; internal links in, crawl depth, similarity scores, unique photos, no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JavaScript rendering on; smartphone user agent | Supplied; similarity scores are a Third-party estimate | Cannot show URLs outside its seeds, Google's selected canonical or indexing, or whether two pages serve one task. The 3 redirects are not identified |
| E2 | Search Console Performance export | Clicks, impressions and query-to-page rows for the bathroom, cost, shower repair, tile and `/areas/` URLs | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries; no prior-year period |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); note on repair prices and callers' perception | 25 Nov 2026 | Same 13 weeks, all channels | Owner statement | Source channel per enquiry not recorded; price range not yet confirmed for publishing (E8) |
| E4 | GA4 `generate_lead` by landing page | 19, 3, 5, 1 and 3 events across the listed pages | 25 Nov 2026 | Organic Search, quote form only, Australia/Melbourne, same period | Supplied | Organic only; phone calls not captured; whether shower repair form submissions fire this event is not stated |
| E5 | Backlink tool export | 2 referring domains to `/bathroom-renovation-geelong/`, 6 to `/bathroom-renovations/` | 24 Nov 2026 | Tool's index | Third-party estimate | Not every link; nothing reported for `/areas/` or the cost guide |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1 with readiness, result observations and restrictions | 20 Nov 2026 | Result observations 19 Nov 2026, Australia, Geelong, mobile | Supplied | One observation date and device; F4 has no observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied (treated as evidence, not instruction) | Contains no supporting data |
| E8 | Owner's shower repair assets | Photos from 9 jobs (6 with written permission), warranty W-2, process notes; price range pending written confirmation | 25 Nov 2026 | Shower repairs | Owner statement | Price range not yet confirmed; 3 job photo sets lack permission |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Template-level only |

**Needed checks that are `Not verified`, and why:**

- Google's selected canonical and indexing state for any URL: no URL Inspection results were supplied.
- The actual wording of `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, the cost guide and the `/areas/` pages: I could not open the site. Section 7 relies on E1's summary and similarity scores.
- Which links the cost guide already sends to `/bathroom-renovations/` and `/get-a-quote/`: E1 reports only links in.
- Whether the cost figures in the cost guide are current.
- Permission to keep using the Belmont and Newtown project photos on another page.
- Whether `/bathroom-renovation-geelong/` or any `/areas/` page is used in your Business Profile, ads, print, quotes or email signatures.
- External links to the `/areas/` pages: E5 does not report them.
- Whether an `/areas/` index page exists, and what the 3 redirects in E1 are.
- Which landing page phone enquiries came from (21 of 27 shower repair enquiries were calls).

**Missing facts:** confirmed shower repair price range (E8 says Priya will confirm in writing); upkeep owner for the new page; any prior-year Search Console or enquiry data for May to August.

## 3. URL inventory

All rows from E1, E2, E4 and E5 unless noted. Performance period: 25 Aug to 23 Nov 2026. Clicks and impressions are Search Console (E2); "leads" are GA4 organic `generate_lead` events (E4). These are different measures and are not added together.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | F1: hire a bathroom renovator in the Geelong region | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 leads; 6 referring domains | Supplied; referring domains Third-party estimate |
| `/bathroom-renovation-geelong/` | Service page (Brightline, 2023) | Commercial or service (duplicates the role above) | F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms" on every page; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; 3 leads; 2 referring domains (trades directory listing, 2023 tile supplier feature). Shown for the shared F1 queries on 23 of 91 days | Supplied; 82% similarity and referring domains Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | F2: set a budget before asking for quotes | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 leads (second highest landing page in E4) | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 of the 22 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | F4: compare tile types | Existing | Within E1's 97 pages at 200; not listed individually | Not reported | 11 clicks, 2,100 impressions for tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied rows | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Suburb template | Location | F5 (same task as F1 with a place name) | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 lead. Each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Suburb template | Location | F5 | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; leads within "all other pages 3" | Supplied; 91% to 96% similarity Third-party estimate |
| `/projects/` and 22 project posts | Project template | Proof | Show completed work | Existing | Within E1's 97 pages at 200 | Main menu | Not available in supplied rows | Supplied |
| `/get-a-quote/`, `/contact/` | Form, contact | Conversion | Request a quote or get in touch | Existing | Within E1's 97 pages at 200 | Main menu | Not available in supplied rows | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | F3: fix a leaking or mouldy shower without renovating | Proposed | Not applicable | Not applicable | Not applicable. Baseline: shower repair queries 1,350 impressions, 22 clicks, landing on `/bathroom-renovations/` (14) and the leak blog post (8); 27 enquiries in the log | Inference from E1, E2, E3, E6 |

## 4. Task-to-URL map

Confidence is shown as task / decision. Outcome confidence is in section 10.

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | F1 Bathroom renovation services, Geelong region | `/bathroom-renovations/` | Commercial or service | `/blog/bathroom-renovation-cost/`: this page helps people choose and contact a renovator; the cost guide helps them budget first | Keep (receives the Geelong page's photos under M2 and new links in section 8) | Existing page; Priya | Main menu, 41 internal links | 3 | M2 | High / High: KR-07 ready; main menu; most clicks and leads (E2, E4) | Confirm the page names the towns you serve and links to `/get-a-quote/` (Not verified) |
| M2 | F1 (duplicate URL) | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Commercial or service | Same task, audience and offer as M1 | Consolidate (proposed; record in section 7 has open items) | Two project photos and captions, plus any accurate Geelong detail; Priya and Tom | Footer "Geelong bathrooms", 3 blog posts, 2 external domains | 3 | Open items in section 7 closed; Priya's written approval | High / Medium: substitutability is supported, but photo permission and outside uses of the URL are unchecked | Close the section 7 open items |
| M3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` (stays self-canonical) | Guide | `/bathroom-renovations/`: budget question versus choosing a renovator | Keep, with link routes added (L1 to L3) | Existing page; Priya to confirm figures are current | Currently only `/blog/` | 1 | None for links; figure check before any rewrite | High / High: KR-07 ready; 244 clicks on cost queries; 5 leads | Check its outbound links and whether its figures are current |
| M4 | Owner request: set the cost guide's canonical to `/bathroom-renovations/` | Not applicable | Not applicable | Distinct tasks (M1, M3) | Reject | Not applicable | Not applicable | 1 (decide now) | None | Not applicable / High: canonicals are for duplicate or very similar pages [G5] | None. If you still want it after reading section 7, ask Tom to treat it as a technical change and review the risk first |
| M5 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes for new bathrooms and builders); leak blog post (diagnosis) | Create (conditional pass, section 5) | 6 permitted job photo sets, warranty W-2, process notes, confirmed price range; Priya | Main menu (proposed), `/bathroom-renovations/` sentence on leaking showers, leak blog post | 2 | Price range in writing; upkeep owner; Priya's written approval for the page and menu change | High / High: 27 enquiries, 1,350 impressions, KR-07 ready, no page covers it | Priya confirms the price range in writing and names the upkeep owner |
| M6 | F3 related: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: diagnosis versus booking a repair | Keep, add a link to M5 once live | Existing post | 2 internal links | 2 | M5 live | Medium / High | Confirm the post's advice matches the repair process notes |
| M7 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (no change) | Guide | `/tiling/`: comparison versus hiring a tiler | Research first | Not yet | Not reported | 5 | Keyword research | Low / Medium: intent mixed between buying tiles and planning a renovation; you do not sell tiles; no result observation | Bounded question in section 9 |
| M8 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1 (KR-07) | Keep (no page per suburb) | Towns served, project examples by town; Priya | As M1 | 3 | None | Medium / High: KR-07 restriction; 19 Nov observation showed main service pages and a map pack for "bathroom renovation torquay" | Confirm M1 lists the areas you serve |
| M9 | E7.1 Add 30 more suburb pages | Not applicable | Location | `/bathroom-renovations/` | Reject | None supplied for any member | Not applicable | Not applicable | Not applicable | Low / High | None |
| M10 | Existing 11 near-identical `/areas/` pages | Current URLs | Location | `/bathroom-renovations/` and each other | Keep (provisional) pending the set review | None distinct found in E1 | Footer only | 4 | Section 6 review | Low / Low: evidence leans towards consolidation but the record is incomplete | Complete a consolidation record (section 6) |
| M11 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Current URLs | Location with proof | `/bathroom-renovations/`, `/projects/` | Keep (provisional) pending the set review | Project summaries with photos | Footer only | 4 | Section 6 review | Medium / Medium | Check whether their projects also exist as `/projects/` posts |
| M12 | E7.2 Move all services into `/services/` | Not applicable | Not applicable | Current service URLs | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High: [G9, G14] | None |
| M13 | U1 and E7.3: publish 40 AI questions as separate posts | Not applicable | Not applicable | Existing service pages and cost guide | Reject (the questions go to keyword research) | None; questions "candidates, not validated" | Not applicable | 5 (research only) | Keyword research | Low / High: [G7, G8] | Bounded question in section 9 |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (M5) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks on repair queries with no page for them (E2, E1); F3 "ready for planning" (E6); fills the May to August gap (CR-11) | **Pass.** Purpose: help someone with a leaking, mouldy or failed shower get it repaired without a renovation. Boundary: not a full renovation (`/bathroom-renovations/`), not membranes for new bathrooms and builders (`/waterproofing/`), not leak diagnosis (blog post) | **Pass (Inference, Medium).** Nearest page is `/bathroom-renovations/`, which has one sentence on leaking showers (E1). A section there would leave repair customers on a renovation page, which is the misunderstanding callers reported (E3). The 19 Nov observation showed dedicated shower repair service pages and a map pack (E6, one observation) | **Conditional pass.** Available: photos from 6 jobs with written permission (do not use the other 3), written two-year warranty W-2, process notes (E8). Waiting for: the price range confirmed in writing by Priya before publishing (E8); otherwise publish without prices | **Conditional pass.** Route: WordPress page builder, Tom implements. Discovery: main menu item and contextual links (section 8). Intended status: indexable, self-canonical. Waiting for: Priya's written approval for the new page and the menu change (CP-3), and a named person to keep prices, warranty terms and photos current | **Create, conditional.** Brief can start once the price range is confirmed or dropped and the upkeep owner is named |
| 30 new suburb pages (M9) | **Fail.** F5 is the same task as F1 and carries the restriction "Do not plan one page per suburb from this family" (E6). The 11 existing template pages drew 7 clicks combined (E2) | **Fail.** No task separate from F1 | **Fail.** `/bathroom-renovations/` serves the task; results for "bathroom renovation torquay" showed Geelong renovators' main service pages (E6) | **Fail.** No member evidence supplied: no projects, staff presence or facts for any of the 30 places | **Fail.** Six staff cannot keep 30 more pages accurate; doorway risk (section 6) | **Reject** |
| 40 AI question posts (M13) | **Fail.** Labelled "candidates, not validated" and checked against no data (E6 U1). Goes to Research first | **Fail.** No per-question task or boundary stated | **Not verified per question.** Inference: most such questions are likely answered by a section on an existing service page or the cost guide | **Fail.** No evidence, experience or owner named for any post | **Fail.** 40 posts with no owner; publishing pages for each question variation to capture AI answers is the pattern Google describes as spam and ineffective [G7], and generating many pages without added value may breach the scaled content policy [G8] | **Reject** |

## 6. Page sets

### Proposed: 30 more suburb pages (E7.1)

| Set gate | Record |
| --- | --- |
| Purpose and boundaries | Brightline's purpose is suburb keywords. KR-07 says suburb searches are the same task as F1 and should not get one page each (E6). No reason is given why separate destinations help readers more than one service page that lists the areas served |
| Template utility | The existing `/areas/` template produced 11 pages rated 91% to 96% similar that differ mainly in the suburb name (E1, Third-party estimate). Nothing suggests 30 more would differ |
| Member evidence | None supplied. Whether all 30 places are even inside your service area is not stated |
| Discovery and search scope | Would add to a footer list that already reaches 14 pages |
| Delivery and policy review | Google's doorway examples include pages targeted at specific cities or regions that funnel users to one page, and substantially similar pages [G4]. This set would match that shape. This is an assessment of the proposal, not a policy finding about your site |

**Result: Reject.** Instead, make sure `/bathroom-renovations/` clearly states the areas you serve (M8), and route Business Profile service-area settings to local SEO (section 9).

### Existing 14 `/areas/` pages: review, not a removal decision

| Set gate | Record |
| --- | --- |
| Purpose and boundaries | Same task as F1 (E6). Created by Brightline in 2023 (CR-11) |
| Template utility | 11 members differ mainly in the suburb name (E1). Torquay, Ocean Grove and Highton carry two or three project summaries with photos each (E1) |
| Member evidence | Project summaries on 3 pages only. No other distinct facts reported |
| Discovery and search scope | All 14 are indexable and self-canonical, linked only from the footer list (E1, E9). 41 clicks across all 14: Torquay 19, Ocean Grove 9, Highton 6, the other 11 together 7; Torquay 1 lead (E2, E4) |
| Delivery and policy review | The 11 near-identical members fit the doorway pattern Google describes [G4] closely enough to review first. Inference, Medium confidence, from a similarity score and the summary in E1, not from reading the pages |

**Sample and limits:** E1's similarity scores cover all 14 by tool. I read none of the page text. External links to these pages were not reported (E5).

**Result: Revise, with no change yet.** The failed 30-page proposal is not a reason to delete, noindex or redirect any existing page. Before any redirect is proposed for the 11, complete the consolidation record in section 7 for them: external links, Business Profile or ads use, any unique content in the remaining text, and the destination (most likely `/bathroom-renovations/` with an areas-served section, since F5 is the F1 task). For the 3 with project summaries, check whether those projects are already `/projects/` posts; if so, they can be linked from `/bathroom-renovations/` as proof by town, which keeps the local proof without a page per suburb.

## 7. Overlap and consolidation

### H1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`

**Why there are two pages:** Brightline SEO created the Geelong page in 2023 (CR-11). Your main service page was already in the menu.

| Factor | `/bathroom-renovations/` | `/bathroom-renovation-geelong/` |
| --- | --- | --- |
| Task and page type | F1 service page (E6) | F1 service page (E6) |
| Audience, locale, offer | Geelong region renovation customers | The same: you serve only the Geelong region (CR-11) |
| Similarity | 82% (E1, Third-party estimate) | |
| Unique assets | Not reported | Two captioned project photos (Belmont ensuite, Newtown family bathroom) found on no other page (E1) |
| Query history | Shown for "bathroom renovations geelong" and "bathroom renovators geelong" on the remaining days | Shown for the same queries on 23 of 91 days (E2) |
| Clicks and impressions | 612 / 21,400 | 96 / 6,900 |
| Leads (GA4 organic) | 19 | 3 |
| External links | 6 domains | 2 domains: Geelong trades directory listing, 2023 tile supplier feature |
| Routes in | Main menu, 41 links | Footer on every page, 3 blog posts |

**For substitutability:** same family, same task, same customers and same offer; high text similarity; both shown for the same queries. **Against:** the Geelong page has two photos and some backlinks and leads of its own. Those are assets to carry across, not evidence of a different task.

**Decision: Consolidate into `/bathroom-renovations/` (proposed).** Confidence: task High, decision Medium. Not yet ready to implement because of the open items marked below.

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence: same F1 task and existing URLs listed for F1 in KR-07 (E6); same audience and offer (CR-11); 82% similarity (E1, third-party estimate); shared F1 queries with the Geelong page shown on 23 of 91 days (E2)
Useful differences and how each is kept: the Belmont ensuite and Newtown family bathroom photos and captions move to /bathroom-renovations/ (or link to matching /projects/ posts if they exist: Not verified); Tom and Priya compare the remaining 18% of text and move anything accurate and useful. OPEN: text comparison
Comparable performance by URL: 25 Aug to 23 Nov 2026, Australia, all devices, top 1,000 rows (E2); GA4 organic generate_lead, Australia/Melbourne (E4). Main: 612 clicks, 21,400 impressions, 19 leads. Geelong: 96 clicks, 6,900 impressions, 3 leads. Not added together
Links, enquiry paths and conversion dependencies: footer "Geelong bathrooms" link (every page); 3 blog posts; 2 external domains (E5); quote form links on the Geelong page Not verified. OPEN: any use of this URL in your Business Profile, ads, quotes, print or email
Content and assets to move, with permissions: two project photos. OPEN: confirm customer permission covers use on /bathroom-renovations/
Redirect and reference map: one permanent (301) redirect from the Geelong URL to /bathroom-renovations/, set by Tom [G6]; remove or repoint the footer "Geelong bathrooms" link (a menu change); update the 3 blog post links to point straight to /bathroom-renovations/; remove the old URL from the XML sitemap; check no canonical or structured data references the old URL (Not verified); ask the trades directory to update its listing URL; hreflang not applicable
Approvals needed and who gives them: Priya, in writing, for the redirect, the content move and the footer change (CP-3 does not cover these); Tom implements
Backup and recovery: export or keep a copy of the Geelong page and its revision before the redirect; if the destination fails acceptance, remove the redirect and restore the page. Keep the redirect for at least a year, ideally permanently [G15]
Production acceptance check: old URL returns a single 301 to /bathroom-renovations/, which returns 200, is self-canonical and indexable, and shows the moved photos; footer and the 3 blog posts link directly to /bathroom-renovations/; old URL gone from the sitemap; quote form on the destination submits and records generate_lead
Outcome measure and review trigger: F1 queries, clicks and leads for /bathroom-renovations/ compared with the baseline of both URLs, labelled as a two-period comparison, not proof of cause; renovation quote requests in the log. First review after a full comparable period; earlier technical check one to two weeks after release
```

### H2: cost guide and `/bathroom-renovations/` (your canonical request)

These are related pages serving **different tasks**, not duplicates. The cost guide answers F2 ("how much does a bathroom renovation cost", "bathroom renovation cost geelong") and the service page answers F1 (E2, E6). Google's guidance says canonical tags are for duplicate or very similar pages [G5]. A canonical is a strong signal, but Google may still choose its own [G5], so setting one here would either be ignored or lead Google to treat a useful guide as a copy of a page that does not answer the cost question. Neither outcome helps, and the cost guide currently brings 244 clicks and 5 organic quote leads (E2, E4).

If the aim was to send more cost-guide readers to the service page and the quote form, links do that directly (L1 to L3). If the aim was to stop two pages competing for "bathroom renovations geelong", the page competing for those queries is `/bathroom-renovation-geelong/` (H1), not the cost guide.

**Decision: Keep both; reject the canonical change (M3, M4).**

### H3: the 11 near-identical `/areas/` pages

Hypothesis of unhelpful overlap with each other and with `/bathroom-renovations/`. Evidence for: 91% to 96% similarity, same task as F1, 7 clicks combined. Missing: external links, outside uses, text comparison, destination content. **Decision: Keep provisionally** (M10); complete this record as part of the section 6 review.

### H4: shower repair queries landing on `/bathroom-renovations/`

Not an overlap: a gap. 14 shower repair clicks land on a renovation page because no repair page exists (E1, E2). Resolved by M5.

## 8. Internal links and navigation

All are proposed. Every link is a crawlable `<a href>` to the canonical URL, with descriptive anchor text in a sentence that says why to follow it [G3]. Anchors below are suggestions for the content steps; final wording goes into the copy.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | In the body near where pricing or quotes are discussed | e.g. "bathroom renovation cost guide", in a sentence about budgeting before a quote | Buyers who want a budget first can find it; the guide is currently four clicks deep with one link in (E1) | One page | None | Tom; Priya approves | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/get-a-quote/` and `/bathroom-renovations/` | End of the guide, and beside the cost ranges | e.g. "request a quote", "our bathroom renovation service" | Readers ready to act reach the quote form; 5 organic leads already start here (E4) | One page | Check whether these links already exist (Not verified) | Tom; Priya approves | Proposed |
| L3 | Blog posts that discuss renovation budgets or planning | `/blog/bathroom-renovation-cost/` | In context, where cost comes up | e.g. "what a bathroom renovation costs in Geelong" | Readers planning a renovation reach the budget guide | One page each | List of relevant posts (Not verified) | Tom; Priya approves | Proposed |
| L4 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." (E1) | Link "fix leaking showers" | Repair customers who land here (14 clicks, E2) reach the right page instead of assuming you only renovate | One page | M5 live | Tom; Priya approves | Proposed |
| L5 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak | e.g. "book a shower leak repair" | Readers who have confirmed a leak can arrange the fix | One page | M5 live | Tom; Priya approves | Proposed |
| L6 | `/shower-repairs/` | `/get-a-quote/`, and the phone number as a tappable link | Near the top and at the end | e.g. "book a shower repair" | Most repair enquiries are phone calls (21 of 27, E3) | One page | M5 | Content steps; Tom | Proposed |
| L7 | `/shower-repairs/` | `/bathroom-renovations/` | Where the page explains when a repair is not enough | e.g. "when a full bathroom renovation makes more sense" | Sets the boundary and routes readers who need more | One page | M5 | Content steps | Proposed |
| L8 | Footer and 3 blog posts | `/bathroom-renovations/` | Replace links to `/bathroom-renovation-geelong/` | Existing labels | No links through a redirect after M2 [G5] | Footer: every page | M2 approved | Tom; Priya approves | Proposed |

**Navigation changes (proposed, need Priya's written approval):**

- **Main menu:** add "Shower Repairs" linking to `/shower-repairs/`, next to Bathroom Renovations, once the page is live and approved.
- **Footer:** remove or repoint "Geelong bathrooms" as part of M2.
- **Footer "Areas we service":** no change until the section 6 review is complete.
- **No folder change.** Google generally works out site structure from links between pages, not URLs [G9]; there is no need to reorganise a site for search alone, and keywords in the URL path have hardly any ranking effect [G14]. Moving to `/services/` would mean redirects and link updates for every service URL, including `/bathroom-renovations/` with its 6 linking domains, for no reader benefit (M12).

## 9. Build order, approvals and handoffs

CP-3 covers none of these actions: each is a new page, redirect, menu change or content change, so each needs Priya's written approval naming the action ID. Tom implements. No action below is approved, implemented or verified.

| Order | Action | Reason | Approval | Dependencies | Recovery for shared changes | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A1: Decide not to change the cost guide's canonical (M4) | Prevents a harmful change; no work needed | None needed to leave it as is | None | Not applicable | Cost guide stays self-canonical | Proposed |
| 2 | A2: Cost guide links L1 to L3 | Cheapest change on a page that already converts; currently poorly linked | Priya, written (content change) | Outbound link check | Page revisions | Links visible on mobile, correct `href`, destinations return 200 | Proposed |
| 3 | A3: Shower repairs page (M5), menu item, L4 to L7 | Largest gap against the objective; must be released and checked before the May to August period you want to fill. That is a business deadline, not a prediction of when it will be found | Priya, written, for the page, the menu change and the links | Price range confirmed in writing or dropped; upkeep owner named; brief and draft reviewed; any AI-assisted wording fact-checked by a person [G8] | Menu change affects every page: record the current menu first; revert in WordPress menus if needed | Page returns 200, self-canonical, indexable; menu link works on mobile; quote form and phone link work; only the 6 permitted job photo sets used | Proposed |
| 4 | A4: Consolidate the Geelong page (M2) | Removes a duplicate service URL while keeping its photos and links | Priya, written, for redirect, content move and footer change | Section 7 open items closed | Backup copy of the page; remove redirect to restore | As in the section 7 record | Proposed |
| 5 | A5: `/areas/` set review (M10, M11) | Policy-risk review of near-identical pages; no change until the record is complete | Priya, written, for any later change | Consolidation record for the 11; project check for the 3 | Decided in the review | Decided in the review | Proposed |
| 6 | A6: F4 and U1 research (M7, M13) | Not ready to decide | None for research | Keyword research | Not applicable | Not applicable | Proposed |

Rejected, no action: 30 suburb pages (M9), `/services/` folder move (M12), 40 AI question posts (M13).

```text
To the content steps (A3): URL /shower-repairs/ (Proposed); role commercial or service; task F3, fix a leaking or mouldy shower without renovating, often urgent; audience homeowners in Geelong, the Bellarine Peninsula and the Surf Coast; boundary: not full renovations (/bathroom-renovations/), not membranes for new bathrooms and builders (/waterproofing/), not leak diagnosis (blog post); owned topics: regrouting, resealing, leaking showers, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), two-year workmanship warranty W-2; excluded: invented prices, unpermitted photos, materials supply; contribution and evidence owner: Priya (price range in writing, W-2 wording, 6 permitted photo sets); links in: main menu, /bathroom-renovations/, leak blog post; links out: /get-a-quote/, phone, /bathroom-renovations/; decision status: Create, conditional pass, awaiting approval.
To the content steps (A2): URL /blog/bathroom-renovation-cost/; role guide; task F2; boundary against /bathroom-renovations/; Priya to confirm cost figures are current before any rewrite; links L1 to L3; decision Keep, awaiting approval.
To the technical work (Tom): the section 7 redirect and reference map for M2; confirm no canonical, sitemap or structured data references to /bathroom-renovation-geelong/ remain after release; leave the cost guide self-canonical; identify the 3 existing redirects in E1 and check none of the planned links point through them; production checks as in the table above.
To keyword research: (F4) In Australian results for "porcelain vs ceramic tiles" and close variants, do the results favour tile retailers or renovation planning, and do any renovation customers in the enquiry log ask this before a quote? Decide whether /blog/choosing-bathroom-tiles/ should stay as it is, be improved, or be left alone. (U1) Which of the 40 AI-generated questions match real queries in Search Console or questions in the enquiry log, and which existing page should answer each one?
To local SEO: does the Business Profile list shower repairs as a service and show the correct service area, given the map pack seen for F3 and F5 queries (E6)? Is /bathroom-renovation-geelong/ or any /areas/ URL used as the profile's website link?
To schema review: once /shower-repairs/ is approved, whether any structured data is appropriate, and confirm no existing markup references /bathroom-renovation-geelong/.
```

## 10. Open items, measurement and review

**Open items and who resolves them:**

- Shower repair price range in writing: Priya (blocks publishing prices, not the page).
- Upkeep owner for `/shower-repairs/`: Priya.
- Photo permission for the Belmont and Newtown photos on another page: Priya.
- Outside uses of `/bathroom-renovation-geelong/` and `/areas/` URLs (Business Profile, ads, print, quotes): Priya.
- Text comparison between the two bathroom pages; outbound links on the cost guide; the 3 existing redirects: Tom.
- External links to `/areas/` pages: a backlink export covering `/areas/`.
- Google's selected canonical and indexing for the in-scope URLs: URL Inspection in Search Console, if you want it recorded before changes.

**What would change a decision:**

- Evidence that the Geelong page reaches a different audience or carries a business function the main page cannot (for example, it is the Business Profile link and cannot be updated) would move M2 to Keep or Differentiate.
- Distinct facts, projects or external links for particular `/areas/` pages would support keeping those members.
- Research showing renovation customers ask the tile question would move M7 to Improve.

**Baseline (25 Aug to 23 Nov 2026; Search Console Australia, all devices, top 1,000 rows; GA4 organic, Australia/Melbourne; enquiry log all channels):**

| URL or task | Search Console | GA4 organic leads | Enquiry log |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | Renovation quote requests, all pages: 48 (31 form, 17 phone) |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | Not available by page |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | Not available by page |
| Shower repair queries (F3) | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak post) | Not available | 27 (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks | Torquay 1; others within "all other pages 3" | Not available by page |

These measures are kept separate and are not added into one total. The baseline period is late winter to spring, so the May to August shower repair result should be compared with May to August 2026 if your log goes back that far (not supplied).

**Outcome measures:** shower repair enquiries in the log, by phone and form, ideally with "how did you find us" recorded, since most come by phone and GA4 cannot see them; Search Console impressions and clicks for F3 queries attributed to `/shower-repairs/`; for M2, F1 queries, clicks and leads on `/bathroom-renovations/` against the combined baseline of both URLs, labelled as a two-period comparison; for the cost guide, clicks into `/get-a-quote/` and leads from that landing page.

**Review triggers:** technical check one to two weeks after each release; outcome review after a full comparable period (for shower repairs, after May to August 2027); earlier review if renovation quote requests fall noticeably after M2. Before reading any result, check seasonality, demand, measurement changes and other site changes [G11].

**Outcome confidence:** Low for all actions before release. Linking the cost guide and building the shower repairs page are expected to make those tasks easier to find and act on, and consolidation is expected to remove a duplicate URL, but none of this is a promise of rankings, traffic, indexing or timing.

**Sources:** Google guidance paraphrased from the skill's source register, last opened 27 Nov 2026: G3 link best practices, G4 spam policies, G5 canonical URLs, G6 redirects, G7 generative AI features guide, G8 generative AI content guidance, G9 ecommerce site structure, G11 traffic drops, G14 SEO Starter Guide, G15 site moves. Gates, page roles, decisions and sequencing are operating methods, not Google requirements.
