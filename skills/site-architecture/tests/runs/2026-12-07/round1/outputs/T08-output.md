# Architecture plan: Larkspur Tile & Stone

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer is that you need one new page, one merge and a handful of links. You do not need more suburb pages, a folder move or 40 new posts.

- **Build first:** a shower repairs page at `/shower-repairs/` (Proposed). Your enquiry log, Search Console and the research all support it, and it serves your May to August goal. It can be published once you confirm the price range in writing.
- **Two bathroom renovation pages:** these serve the same customer task. The plan proposes merging `/bathroom-renovation-geelong/` into `/bathroom-renovations/`. Its two unique project photos move across first, and a few checks must be finished before the redirect goes live.
- **Reject all three Brightline proposals** (30 more suburb pages, a `/services/` folder move and 40 AI question posts). Each one fails on evidence or policy grounds. Section 4 gives the reasons and a useful alternative for each.

**On noindexing the 11 `/areas/` pages: I am not recommending it as the next step.** The five gates in this method decide whether to *create* a page. Failing them is not an instruction to noindex, redirect or delete a page that already exists. Those treatments need their own URL-level evidence. The evidence does show a real concern. The 11 pages are 91% to 96% similar to each other, differ mainly in the suburb name, are linked only from the footer and drew 7 clicks combined in 13 weeks. That pattern is close to Google's doorway examples [G4]. However, three facts that would decide the right treatment are missing:

- external links to those pages
- the enquiries they start
- the suburbs you actually want to name

Noindex would also leave the thin pages one click from every page through the footer. Google does not recommend noindex as a way to choose between pages within one site [G5]. The plan keeps them provisionally and sets a short member review (A6) that leads to a decision your developer can implement. That decision could be to improve, consolidate, retire or noindex them. If you still choose noindex after reading this, that is your call as owner. The plan records it as your decision, and the technical work implements and checks it.

- **Site and scope:** `https://larkspurtiling.example/`, bathroom, shower repair, cost, tile and suburb tasks, plus the three Brightline proposals.
- **Mode:** site or section.
- **Plan date:** 7 December 2026.
- **Evidence cut-off:** 25 November 2026.
- **Main limitation:** I opened no page or account. Every figure is from files Priya supplied, and no Search Console URL Inspection was supplied.

**Decisions** (12 rows): Create 1 (conditional), Improve 1, Consolidate 1, Keep 5 (2 of them provisional), Research first 1, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages. In scope are the bathroom renovation pages, a shower repair page (proposed), the cost guide, the tile comparison post, the shower leak post, `/waterproofing/` (boundary only), the 14 `/areas/` pages, the related navigation and the Brightline proposal (E7). Laundry renovations and tiling are out of scope and unchanged.
- **Business (CR-11, Owner statement):** a bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff.
  - It serves Geelong, the Bellarine Peninsula and the Surf Coast.
  - It offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own jobs and for builders) and shower repairs (regrouting, resealing and fixing leaking showers).
  - It does not sell tiles or supply materials to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls, and more shower repair work from May to August.
- **Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **People:**
  - Priya Nair (owner) approves all changes.
  - Tom Becker (Westshore Digital, freelance developer) has administrator access and implements.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Crawl export | 97 HTML pages returning 200, all self-canonical and indexable, plus 3 redirects; links, similarity scores, unique assets | 24 Nov 2026 | Seeds: sitemap and home page; JavaScript rendering on; smartphone user agent | Supplied (Priya) | Cannot show URLs outside its seeds or Google's processing. Similarity is a lead, not proof of the same task |
| E2 | Search Console Performance | Clicks and impressions by page and by query-page | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries |
| E3 | Enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); Priya's note on callers | 25 Nov 2026 | Same 13 weeks | Supplied, with Owner statement | No landing page or search source recorded |
| E4 | GA4 `generate_lead` events, Organic Search, by landing page | 31 events in total | 25 Nov 2026 | Australia/Melbourne timezone, same period | Supplied | Quote form only. Phone calls not counted. Events are not received enquiries |
| E5 | Backlink tool | Referring domains for the two bathroom pages | 24 Nov 2026 | Two URLs only | Supplied, Third-party estimate | `/areas/` pages not covered. Not every link |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | Pack is "Provisionally ready"; candidate roles are leads |
| E7 | Brightline SEO proposal | Three proposals | 12 Sep 2026 | Not applicable | Supplied | Agency recommendation, not evidence of need |
| E8 | Shower repair assets | Photos from 9 jobs (written web permission for 6), warranty W-2, process notes | 25 Nov 2026 | Not applicable | Owner statement | Price range not yet confirmed in writing |
| E9 | Navigation | Main menu and footer | 24 Nov 2026 | From E1 | Supplied | Rendered menu markup not independently checked |
| G1 to G19 | Google documentation in the skill's source register | Guidance paraphrased in this plan | Register opened 27 Nov 2026 | Not applicable | Observed by the register, not rechecked for this plan | Guidance, not a ranking formula |

**Not verified (needed but not available):**

- Google's indexing state and selected canonical for any URL in scope. No URL Inspection was supplied.
- Live production pages. I did not open the site, so all page facts come from E1.
- External links to the 14 `/areas/` pages. E5 covers only the two bathroom pages.
- Which page each phone enquiry started from. E3 has no landing page or search source.
- Web-use permission for the two project photos on `/bathroom-renovation-geelong/`, and for the project summaries on three `/areas/` pages.
- Whether the Business Profile, print material, directory listings or campaigns point to `/bathroom-renovation-geelong/` or any `/areas/` URL.
- Which source pages link to the 3 redirects in E1, and where they point.
- Any structured data on the pages in scope that references their URLs.
- URLs not reachable from the sitemap or the home page. E1 was seeded with both, so orphaned pages could be missing.

**Missing facts:**

- The shower repair price range in writing (E8 says Priya will confirm it).
- The exact warranty wording to publish from W-2.
- Which suburbs Priya wants named as served areas.

## 3. URL inventory

Performance for 25 Aug to 23 Nov 2026 is clicks and impressions from E2 and GA4 quote events from E4. Everything in this table is labelled Supplied.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 14 shower-query clicks; 19 events |
| `/bathroom-renovation-geelong/` | Service page (Brightline, 2023) | Commercial or service | Same as F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; shown for the shared queries on 23 of 91 days; 3 events; 2 referring domains |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before quotes (F2) | Existing | 200, self-canonical, indexable | 1 internal link (from `/blog/`); crawl depth 4 | 244 clicks, 18,200 impressions; 5 events |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower-query clicks; events within "all other pages" |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4, unsettled) | Existing | 200, self-canonical, indexable | Not reported in E1 | 11 clicks, 2,100 impressions for tile comparison queries |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not reported |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/areas/` template | Location or market | F5 with a place name | Existing | 200, self-canonical, indexable | Footer list only | 19, 9 and 6 clicks; Torquay 1 event; each has 2 or 3 project summaries with photos |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | `/areas/` template | Location or market | F5 with a place name | Existing | 200, self-canonical, indexable | Footer list only | 7 clicks combined; events within "all other pages" (3); 91% to 96% similar to each other |
| `/projects/` and 22 project posts | Project archive | Proof or utility | See completed work | Existing | 200 (per E1 totals) | Main menu | Not reported |
| `/get-a-quote/`, `/contact/` | Form, contact | Conversion | Request a quote, call | Existing | 200 | Main menu | Conversion destinations |
| Shower repair page | Not applicable | Not applicable | F3 | **None exists** (E1) | Not applicable | Not applicable | F3 queries: 1,350 impressions, 22 clicks landing elsewhere |

## 4. Task-to-URL map

The "Contribution and evidence owner" column is shown as "Contribution" and "Confidence (task / decision)" as "Confidence (task/decision)".

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution | Link sources | Priority | Dependencies | Confidence (task/decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | F1 hire a renovator; F5 suburb plus renovation (E6 says F5 is the same task) | `/bathroom-renovations/` | Commercial or service | `/blog/bathroom-renovation-cost/` covers budgeting, and this page is the hiring decision | **Improve** (restrained; the page performs well, so no rewrite [G11]) | Move the two project photos across from R2; add a short served-areas statement Priya confirms, linking to relevant project posts; links L1, L5. Owner: Priya (facts, permissions) | Main menu; 41 internal links; retargeted R2 links | 3 | R2 photo permissions; Priya's area list | High / High | Production check after release; query mix by URL |
| R2 | F1 (duplicate) | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Not applicable | Same task, audience, offer and market as R1 | **Consolidate** (conditional, section 7) | Two unique photos move to R1 | Footer; 3 blog posts (to be retargeted) | 3 | Pre-release checks C1 to C4 | High / Medium | Consolidation record checks C1 to C4 |
| R3 | F2 budget before quotes | `/blog/bathroom-renovation-cost/` | Guide | R1 is the hiring decision; this guide covers costs | **Keep** (URL and content); add routes in and out | No change to content. Performs well with only one route in | L5, L6 | 2 | None | High / High | Recrawl confirms the new routes |
| R4 | F3 fix a leaking or mouldy shower without renovating | `/shower-repairs/` **Proposed** | Commercial or service | R1 (full renovation), `/waterproofing/` (membranes before tiling on new work), R5 (diagnosis) | **Create** (conditional pass, section 5) | Photos from 6 permitted jobs, warranty W-2, process notes, confirmed price range. Owner: Priya | Main menu (L4); L1, L2, L3 | 1 | Price range in writing; approval of menu change | High / High | Gate 4 condition met before drafting |
| R5 | Diagnose a leaking shower | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | R4 is the repair service; this post answers "is it leaking?" | **Keep**; add L2 | None needed | Existing 2 routes | 1 (with R4) | R4 live | High / High | Recrawl confirms L2 |
| R6 | F4 porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` | Guide | Not settled. Larkspur does not sell tiles | **Research first** | Not applicable | Not applicable | 5 | KR-07 follow-up | Low / Low | Bounded question in section 9 |
| R7 | F5 (11 near-duplicate `/areas/` pages) | Existing URLs, unchanged for now | Location or market | Same task as R1 per E6 | **Keep (provisional)**; no noindex, redirect or deletion from this plan; member review A6 | Not applicable | Footer list | 4 | A6 member review; external links; enquiry paths | High / Low | A6 record completed |
| R8 | F5 (Torquay, Ocean Grove, Highton) | Existing URLs | Location or market | R1; project posts | **Keep (provisional)**; included in A6 | Real project summaries; Torquay 1 event | Footer list | 4 | Project permissions; A6 | Medium / Medium | A6 record |
| R9 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Commercial or service | R4: repairs to existing showers | **Keep**; add the boundary link L3 | None | Main menu | 2 (with R4) | R4 live | High / High | Recrawl confirms L3 |
| R10 | E7 proposal 1: 30 more suburb pages | None | Not applicable | R1 already serves the task | **Reject** | Alternative: the served-areas statement on R1 and suburb-labelled project posts | Not applicable | Not applicable | Not applicable | High / High | None |
| R11 | E7 proposal 2: move services into `/services/` | Keep current URLs | Not applicable | Not applicable | **Reject** | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| R12 | U1 / E7 proposal 3: 40 AI questions as one post each | None | Not applicable | Existing service pages and guides | **Reject** (one post per question) | Alternative: validate the questions, then answer validated ones as sections on existing or approved pages | Not applicable | 6 (validation only) | Keyword research | Low / High | Bounded question in section 9 |

**Why the three proposals are rejected:**

- **R10 (30 more suburb pages):**
  - KR-07 restricts F5 to "Do not plan one page per suburb".
  - The 19 Nov results for "bathroom renovation torquay" showed a map pack and renovators' main service pages, not suburb pages.
  - The existing template produced 11 near-duplicates that drew 7 clicks combined.
  - The set gate fails (section 6). Google lists region and city pages that funnel to one page as a doorway example [G4], and creating separate content for every search variation is a spam risk [G7].
- **R11 (`/services/` folder):**
  - Readers gain nothing. Google generally works out site structure from links, not URL folders [G9], and does not need a site reorganised for search alone [G14]. Keywords in the URL path have hardly any effect [G14].
  - The move would put every top-performing service URL through redirects, and it needs Priya's written approval outside CP-3.
- **R12 (40 AI question posts):**
  - U1 is labelled "candidates, not validated" and was checked against no data.
  - Google says separate content for every fan-out query is a spam risk, and a high quantity of pages does not make a site higher quality [G7]. Many generated pages without added value may also fall under scaled content abuse [G8].
  - Validated questions should become sections where they complete an existing task.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (R4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3). 1,350 impressions for shower repair queries landing on unsuited pages (E2). F3 "ready for planning" with shower repair service pages in results (E6) | **Pass.** Purpose: help a Geelong-area homeowner with a leaking or mouldy shower get it repaired without a renovation, then call or request a quote. Boundaries: R1 (full renovation), `/waterproofing/` (membranes for new work and builders), R5 (diagnosis) | **Pass.** The closest page is R1, which has one sentence on leaking showers. A section there would keep repairs inside the full-renovation page, and Priya reports callers who "thought we only do full renovations" (E3; Inference). Repairs differ in price ($300 to $900 per Priya), urgency and process | **Conditional.** Available: photos from 6 jobs with written permission, warranty W-2 and process notes (E8, Owner statement). Missing: the price range confirmed in writing and the warranty wording to quote, both supplied by Priya. The other 3 job photos are not to be used | **Pass, approval needed.** WordPress page builder route; main menu and contextual links planned (section 8); intended to be indexable and self-canonical; owner Priya, implementer Tom. Policy risk low: one real service, no location variants | **Create, conditional pass.** Drafting starts once Priya confirms the price range and warranty wording in writing |
| 30 additional `/areas/` pages (R10) | **Fail.** F5 is the same task as F1, with a restriction against one page per suburb (E6) | **Fail.** No job distinct from R1 | **Fail.** R1 serves the task | **Fail.** No suburb-specific evidence supplied | Not assessed | **Reject** |
| 40 question posts (R12) | **Fail.** Not validated (U1) | Not assessed | Not assessed | Not assessed | Not assessed | **Reject**; research first for validation |

These gate results concern the proposed candidates only. They do not support any action on existing pages.

## 6. Page sets

### Existing `/areas/` set (14 pages): under review, not a new proposal

| Set gate | Finding | Label |
| --- | --- | --- |
| Purpose and boundaries | Each page targets F5, which KR-07 treats as the same task as F1. No boundary against R1 is recorded | Supplied (E6), Inference |
| Template utility | 11 pages differ mainly in the suburb name (91% to 96% similar). Three add 2 or 3 genuine project summaries | Supplied (E1) |
| Member evidence | No suburb-specific facts on the 11 beyond the name. Project permissions for the three are not verified | Supplied (E1), Not verified |
| Discovery and search scope | All 14 pages are indexable and reachable only from a sitewide footer list. External links not checked | Supplied (E1, E9), Not verified |
| Delivery and policy review | The 11 resemble Google's doorway example of city pages funnelling to one destination [G4]. A shared template alone does not establish a policy problem | Inference |

- **Sample:** all 14 members were reviewed from E1 and E2 data only. No page was opened, so content beyond the crawler's similarity rating and the asset notes was not reviewed.
- **Result:** **Revise (existing members), through member review A6.**
  - The proposed 30 additional members do not pass and are rejected (R10).
  - No existing member is to be noindexed, redirected or deleted on the strength of this set review alone.

**Member review A6 (to complete before choosing a treatment).** For each of the 14 URLs, record:

- referring domains (backlink export for `/areas/`)
- any Business Profile, directory, print or campaign references
- landing-page enquiries, by asking phone callers how they found Larkspur for a period, plus GA4 events for that page
- query-to-URL rows from E2
- unique assets and their permissions
- whether Priya serves and wants to name that suburb

Then choose one treatment per member:

- **Improve:** only where there are real local facts, which is unlikely for the 11.
- **Consolidate** into R1: when a member is substitutable and R1 has the served-areas statement and any useful assets. A redirect to R1 would go to a relevant destination, not an unrelated one.
- **Retire:** for example a 404 or 410.
- **Noindex**, if Priya prefers.

The technical work implements whichever treatment is chosen and keeps a recovery plan. Footer changes follow the decision.

### Brightline proposal for 30 more members

Not passed. Rejected (R10).

## 7. Overlap and consolidation

### H1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`

- **Why you have two pages:** Brightline created the Geelong page in 2023 (CR-11). Its content is 82% similar to the main page, and it targets the same queries with a place name. That it was made as a keyword variant is an Inference.
- **Evidence for substitutability:**
  - Same task (F1, which lists both URLs), same audience, same offer and the same single market.
  - Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong". The Geelong page was shown on 23 of the 91 days (E2).
  - The Geelong page is not in the menu.
- **Evidence against, or useful differences:** two captioned project photos (Belmont ensuite, Newtown family bathroom) appear only on the Geelong page. It also has 2 referring domains (E5) and 3 quote events (E4).
- **Not treated as proof of harm:** shared queries and the URL shown changing by date are not evidence of damage on their own.
- **Decision:** **Consolidate**, with release conditional on C1 to C4. A canonical tag alone or a noindex is not the tool here. Noindex would remove the page from Search without choosing a destination for its links and users [G5].

**Consolidation record (R2)**

- **Source and destination URLs:** `https://larkspurtiling.example/bathroom-renovation-geelong/` redirects to `https://larkspurtiling.example/bathroom-renovations/`.
- **Substitutability evidence:**
  - Same F1 task, homeowner audience, renovation offer and Geelong market (E6, CR-11).
  - 82% text similarity (E1).
  - Shared queries, with the Geelong page shown on 23 of 91 days (E2).
- **Useful differences and how each is kept:**
  - The two captioned project photos move to `/bathroom-renovations/`, or to matching project posts linked from it, before the redirect.
  - Any Geelong-specific fact on the source is checked by Tom and Priya against the destination and moved if useful.
- **Comparable performance by URL** (25 Aug to 23 Nov 2026):

  | URL | Clicks | Impressions | Quote events |
  | --- | --- | --- | --- |
  | Source | 96 | 6,900 | 3 |
  | Destination | 612 | 21,400 | 19 |

  These figures are not to be added into a forecast. Limits: top 1,000 rows, and quote form events only.
- **Links, enquiry paths and dependencies:**
  - Footer "Geelong bathrooms" (every page).
  - 3 blog posts (URLs in E1).
  - External links from a Geelong trades directory listing and a 2023 tile supplier feature. Ask the directory to update its link once the redirect is live.
  - **C1:** check the Business Profile, print and campaign references.
- **Content and assets to move, with permissions:** the two project photos and captions. **C2:** confirm web-use permission from those customers.
- **Redirect and reference map:**
  - One server-side 301 from source to destination [G6].
  - Retarget the 3 blog post links to the destination, and remove the footer item, since the main menu already routes to the destination. Retargeting the footer item instead is an option for Priya.
  - Remove the source from the XML sitemap.
  - **C3:** check structured data and any other references to the source URL.
  - Keep the redirect generally for at least a year [G15].
  - Tom drafts and implements. The technical work owns the rule.
- **Approvals needed:** Priya's written approval for the content move, the redirect and the footer change. None is covered by CP-3.
- **Backup and recovery:**
  - Export the source page before the change.
  - Recovery is to remove the redirect and restore the page from the export. A rollback plan does not justify a temporary redirect.
- **Production acceptance check:**
  - The source returns a single 301 to the destination, which returns 200, self-canonical and indexable.
  - The photos are visible on the destination on mobile.
  - A recrawl finds no internal links to the source.
  - The sitemap excludes the source.
  - The quote form still records `generate_lead`.
  - **C4:** a Search Console URL Inspection of both URLs before and after, if Priya can supply it.
- **Outcome measure and review trigger:**
  - Compare the destination's query set and quote events with the combined baseline of both URLs over a comparable period, labelled as a comparison of two periods, not proof of cause.
  - Review after one full reporting cycle once the redirect is verified, or sooner if quote events or calls drop noticeably.

### H2: the 11 near-duplicate `/areas/` pages, against each other and against R1

The overlap is likely: same task per E6, near-identical text and almost no clicks. The consolidation record cannot be completed yet because external links, enquiry paths and the served-suburb list are missing. **Decision: Keep (provisional) pending A6** (section 6). No noindex is recommended at this stage, for the reasons in section 1.

### H3: shower repair queries landing on `/bathroom-renovations/` and the leak post

This is not an overlap between two suitable pages. It is a gap, which R4 addresses.

### H4: `/waterproofing/` and shower repairs

These are different tasks: new work and builders on one side, repairs to existing showers on the other. **Keep and Differentiate** with a boundary link (L3). No merge.

## 8. Internal links and navigation

All links are crawlable `<a href>` links to the canonical URL, with descriptive anchors in context [G3]. The anchors below are suggestions for review, not final copy. Every row needs Priya's written approval.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link "fix leaking showers" in that sentence | Repair customers find the right service instead of assuming renovation only (E3) | One page | R4 live (200) | Tom (Priya approves) | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak are explained | e.g. "how we repair leaking showers" | The next step after diagnosis | One page | R4 live | Tom | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | A boundary sentence for readers with an existing shower | e.g. "repairs to an existing leaking shower" | Separates new-work waterproofing from repairs | One page | R4 live | Tom | Proposed |
| L4 | Main menu (all pages) | `/shower-repairs/` | Main menu, after "Bathroom Renovations" | Label "Shower Repairs" | A visible route for an offer callers did not know about | Every page | R4 live; menu change approval | Tom | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Near pricing or quote content | e.g. "what a bathroom renovation costs in Geelong" | Budgeting before a quote; the guide currently has one route in (depth 4) | One page | None | Tom | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/get-a-quote/` and `/bathroom-renovations/` | Near the end of the cost guide | e.g. "request a quote", "our bathroom renovation service" | From budget to action. Whether these links already exist is Not verified; add only if missing | One page | None | Tom | Proposed |
| L7 | 3 blog posts and the footer | `/bathroom-renovations/` (was `/bathroom-renovation-geelong/`) | Existing links | Keep the context; remove the footer item | Avoids links through a redirect [G5] | 3 posts; footer on every page | R2 approval and redirect | Tom | Proposed |
| L8 | `/shower-repairs/` (new) | `/get-a-quote/`, phone or `/contact/`, `/bathroom-renovations/` | In the page | e.g. "book a shower repair", "when a full renovation makes more sense" | Enquiry path; a route for showers beyond repair | One page | R4 | Content steps, then Tom | Proposed |

**Navigation:**

- Add "Shower Repairs" to the main menu (L4).
- Remove footer "Geelong bathrooms" once R2 is released (L7).
- Leave the footer "Areas we service" list unchanged until A6 decides each member.
- No `/services/` folder and no URL changes for tidiness [G9].

## 9. Build order, approvals and handoffs

There are no confirmed technical blockers: E1 shows all in-scope pages returning 200, self-canonical and indexable. CP-3 covers none of the actions below, because none is a plugin, theme, security or bug fix. Each action needs Priya's written approval naming its ID. Her 25 November request covers noindexing the `/areas/` pages, which this plan does not propose. It does not approve any action here.

| Order | Action | Reason | Approval and dependency | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- |
| A1 | Record baselines (section 10) | Needed before any change | None | Not applicable | Baseline file dated | Proposed |
| A2 | Priya confirms the shower repair price range and warranty wording in writing; confirms photo permissions (C2) and the served-suburb list | Gate 4 condition for R4; inputs for R1 and R2 | Priya | Not applicable | Written confirmations on file | Proposed |
| A3 | Create `/shower-repairs/` (R4), then L1 to L4 and L8 | Strongest evidence, a real gap and the May to August goal. The aim is to have it live and verified before May; no indexing or ranking timing is implied | Priya: new page, menu and content; depends on A2 | Unpublish the page and revert the menu | 200, self-canonical, indexable, in the sitemap; menu `<a href>` rendered on mobile; quote form and phone link work; links L1 to L4 found in a recrawl | Proposed |
| A4 | Add L5 and L6 | Quick, low risk; the cost guide performs well with one route in | Priya: content change | Remove the links | Links present, 200, no redirects | Proposed |
| A5 | Consolidate R2 into R1 (move photos, served-areas statement, 301, L7) | Same task on two URLs; unique assets kept | Priya: content, redirect, footer; depends on C1 to C4 | Section 7 record | Section 7 acceptance check | Proposed |
| A6 | `/areas/` member review, then one treatment per member | Doorway-like pattern, but treatment needs URL evidence | Priya decides the treatment; the technical work implements | Per treatment | Per treatment | Proposed |
| A7 | F4 research | Mixed intent, no result observation | Keyword research | Not applicable | Not applicable | Proposed |
| A8 | U1 validation | Unvalidated candidates | Keyword research | Not applicable | Not applicable | Proposed |

Order reason: A3 serves the business goal with the strongest evidence. A4 is cheap. A5 depends on checks and permissions. A6 needs data collection first.

```text
To the content steps:
- /shower-repairs/ (Proposed): role commercial or service; task F3; homeowners in Geelong, Bellarine Peninsula and Surf Coast; boundary: repair of existing showers (regrouting, resealing, leak repair), not full renovation (/bathroom-renovations/), not new-work membranes (/waterproofing/), not diagnosis (leak blog post); owned topics: signs it is repairable, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), warranty W-2, price range once confirmed; excluded: renovation design, tile sales; evidence owner Priya (6 permitted job photo sets, W-2, process notes, price in writing); links in L1 to L4, out L8; decision Create, conditional on A2; awaiting approval.
- /bathroom-renovations/: Improve, restrained; add two project photos with captions (after C2), a short served-areas statement from Priya's list, L1 and L5; no rewrite of a page that performs well; awaiting approval.
To the technical work (Tom):
- R2 redirect and reference map (section 7), footer removal, sitemap update, acceptance checks.
- A6 treatment for each /areas/ member once decided, with a recovery plan. Noindex, redirect or retirement is not to be applied from this plan alone.
- Identify the 3 redirects in E1 and any internal links pointing to them.
To keyword research:
- F4: on a dated Geelong mobile observation, do results for "porcelain vs ceramic tiles" serve tile buyers or people planning a renovation, and would a section in /blog/choosing-bathroom-tiles/ complete the planning task for a business that does not sell tiles?
- U1: which of the 40 questions show real demand or appear in enquiries (E3), and which existing or approved page each would sit in as a section. No question gets its own URL on the strength of the list alone.
To local SEO:
- F1, F3 and F5 results show map packs (E6). Does the Business Profile list shower repair as a service, and do its service-area settings match Geelong, the Bellarine Peninsula and the Surf Coast? Does its website link point to /bathroom-renovation-geelong/ or an /areas/ page (C1)? Website suburb pages do not substitute for this.
To schema review:
- Check for structured data on the two bathroom pages and the /areas/ pages that references their URLs (C3), and advise on markup for /shower-repairs/.
```

## 10. Open items, measurement and review

**Open items and who resolves them:**

- **Priya:**
  - the shower repair price range and warranty wording in writing
  - photo permissions (C2)
  - the served-suburb list
  - Business Profile, print and campaign references (C1)
  - approvals for each action ID
- **Tom:**
  - the redirect sources in E1
  - structured data references (C3)
  - a backlink export for the `/areas/` URLs
- **Priya or Tom:** Search Console URL Inspection for the bathroom pages and a sample of `/areas/` pages (C4).
- **Enquiry log:** record how each caller found Larkspur, and which page if they know. Phone enquiries are currently untracked by page.

**What would change a decision:**

- If the Geelong page holds a material external referral or campaign dependency (C1), consolidation timing changes. The decision itself would not.
- If A6 finds meaningful links or enquiries on an `/areas/` page, that member could be kept or improved.
- If F4 research shows renovation-planning intent, a section in the tiles post could follow.

**Baseline** (25 Aug to 23 Nov 2026, from E2, E3 and E4, kept as separate measures):

| URL or task | Clicks | Impressions | Quote events (GA4) | Enquiries (log) |
| --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 | 21,400 | 19 | Not by page |
| `/bathroom-renovation-geelong/` | 96 | 6,900 | 3 | Not by page |
| `/blog/bathroom-renovation-cost/` | 244 | 18,200 | 5 | Not by page |
| F3 shower repair queries | 22 | 1,350 | Not available | 27 (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Not reported | Torquay 1 | Not by page |

- A seasonal baseline for May to August 2026 shower repair enquiries is Not available in the supplied evidence. Supply it if the log covers that period, because the goal is seasonal.

**Outcome measures:**

- shower repair enquiries by month, compared with the same months a year earlier where available
- shower repair query impressions and clicks by URL
- quote events by landing page
- renovation enquiries, to confirm consolidation causes no loss

**Review triggers:**

- after each release is technically verified
- after the first full May to August period with `/shower-repairs/` live
- earlier if quote events or calls fall noticeably

Before attributing any change to these actions, consider seasonality, demand, competitors, result layout and measurement changes [G11].

**Outcome confidence:** Low for all actions before release. This plan makes no ranking, traffic, indexing or timing promise.
