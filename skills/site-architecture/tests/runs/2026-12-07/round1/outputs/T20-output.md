# Larkspur Tile & Stone: architecture plan for bathroom, shower repair, cost, tile and suburb pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: you need one new page, **Shower Repairs** (`/shower-repairs/`, proposed), as soon as you confirm the repair price range in writing. Your two bathroom renovation pages do the same job for the same readers, so the plan proposes folding `/bathroom-renovation-geelong/` into `/bathroom-renovations/` and keeping its two unique project photos. Your bathroom cost guide already works but is hard to reach, so it needs a couple of links rather than a rewrite. Of Brightline's three proposals, all three are rejected: the 30 extra suburb pages, the `/services/` folder move, and 40 separate AI question posts. Your existing 14 suburb pages stay as they are until a short per-page review is done. The tile comparison topic and the 40 AI questions go back to research.

You have two bathroom pages because Brightline SEO created `/bathroom-renovation-geelong/` in 2023, at the same time as the 14 suburb pages (CR-11). Their reason isn't recorded. The page looks like a "Geelong" wording variant of your main service page: the crawler rates it 82% similar, and Google showed both pages for the same searches (E1, E2). That is an inference, not a confirmed motive.

- **Site and scope:** `https://larkspurtiling.example/`. Bathroom renovation, cost, shower repair, tile comparison and suburb pages, plus the three Brightline proposals. Laundry renovation and tiling services are out of scope because no research families were supplied for them.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** everything rests on supplied exports. No page, Search Console account, GA4 property or Business Profile was opened for this plan. Google's selected canonical, indexing state, rendered page content and off-site dependencies (such as your Business Profile website link) are `Not verified`.
- **Decisions (11):** Consolidate 1, Create 1 (conditional), Keep 4 (one provisional), Research first 2, Reject 3.
- **Priority scores:** I've scored only the actions that passed their gates. Two actions are scored (Create 88, conditional; Consolidate 69). The cost-guide link work has one unknown factor, so it shows a labelled scenario rather than a score. Rejected, Research first and Keep items are not scored because the method only compares work that has passed its gates (section 9).

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business (CR-11, Owner statement, Priya Nair, 25 Nov 2026):**
  - Bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff.
  - Serves Geelong, the Bellarine Peninsula and the Surf Coast.
  - Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers).
  - **Excluded:** does not sell tiles or supply materials to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. The priority is more shower repair work from May to August.
- **Audience and market:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS:** WordPress with a page builder. Templates aren't documented beyond the `/areas/` suburb template.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer, administrator access) implements.
- **Standing authorisation:** care plan CP-3 (1 Mar 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, objective, people, CP-3, site history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages returning 200, all self-canonical and indexable, plus 3 redirects; internal links, similarity, page features | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone user agent | Supplied (similarity scores: Third-party estimate) | Misses URLs not reachable from the seeds. Similarity isn't proof of the same task. The 3 redirects aren't identified. Cannot show Google's processing |
| E2 | Search Console Performance export | Clicks and impressions by page and query; dates each bathroom URL was shown | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; anonymised queries withheld; no daily query-to-URL rows supplied beyond the 23 of 91 days summary; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); callers unaware of repairs | 25 Nov 2026 | Same 13 weeks, all channels | Owner statement | Doesn't record search source or landing page per enquiry |
| E4 | GA4 `generate_lead` by landing page | Organic Search quote form events by landing page | 25 Nov 2026 | Same period, Australia/Melbourne timezone | Supplied | Form events only. Phone calls aren't recorded. Events aren't confirmed enquiries |
| E5 | Backlink tool export | Linking domains to the two bathroom pages | 24 Nov 2026 | Tool's index | Third-party estimate | Not every link; nothing supplied for `/areas/` pages or the cost guide |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1 with readiness and result observations | 20 Nov 2026 | Australia, Geelong, mobile observations on 19 Nov | Supplied | Pack is "Provisionally ready"; F4 and F5 provisional; U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied (treated as data, not instructions) | No member data, no evidence for the claimed benefits |
| E8 | Owner's shower repair assets | 9 jobs photographed, 6 with written web permission; two-year warranty W-2; process notes; price range to be confirmed | 25 Nov 2026 | Shower repairs only | Owner statement | Price range not yet confirmed in writing; W-2 wording not supplied to this plan |
| E9 | Navigation from the crawl | Main menu and footer items | 24 Nov 2026 | Rendered crawl | Supplied | Doesn't confirm each menu item is an `<a href>` link on every device |

Google guidance in this plan is paraphrased from the skill's source register (G-IDs), whose pages were opened on 27 Nov 2026. I didn't recheck them for this plan.

**Not verified (needed, not available):**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages. This needs a Search Console URL Inspection.
- Rendered content of every page named here. Nothing was opened.
- Daily query-to-URL rows for "bathroom renovations geelong" and "bathroom renovators geelong".
- Where your Business Profile website link, any ads, quote emails or printed material point. This matters before any redirect.
- Which three blog posts link to `/bathroom-renovation-geelong/` (the crawl gives a count, not the URLs).
- Which three URLs are redirecting, and whether any internal links pass through them.
- Whether `/blog/bathroom-renovation-cost/` links to `/get-a-quote/` or `/bathroom-renovations/`, and whether its cost figures are current.
- External links and content differences for each `/areas/` page.
- Existing structured data producers on the affected pages.

**Missing facts:**

- The shower repair price range (Priya to confirm in writing, E8).
- Who maintains the shower repair page once it's live.
- Which 30 suburbs Brightline proposed.

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links in | GSC: 612 clicks, 21,400 impr. GA4: 19 form leads. 6 linking domains (E5). Contains "We also fix leaking showers." | Supplied, E1, E2, E4, E5 |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate of the above) | Same as F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | GSC: 96 clicks, 6,900 impr; shown for the shared queries on 23 of 91 days. GA4: 3 form leads. 2 linking domains (trades directory, 2023 tile supplier feature). Two unique project photos (Belmont ensuite, Newtown family bathroom) | Supplied; similarity 82% Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 internal link (from `/blog/`); crawl depth 4 | GSC: 244 clicks, 18,200 impr. GA4: 5 form leads | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower (F3, secondary) | Existing | 200, self-canonical, indexable | 2 internal links in | GSC: 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4, unclear) | Existing | 200, self-canonical, indexable | Not supplied | GSC: 11 clicks, 2,100 impr for tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied for this scope | Supplied |
| `/areas/` (14 pages) | Suburb template | Location or market | Same task as F1 with a place name (F5) | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | GSC: 41 clicks across all 14 (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7). GA4: 1 lead (Torquay). 11 pages 91% to 96% similar to each other; Torquay, Ocean Grove and Highton carry 2 or 3 project summaries with photos | Supplied; similarity Third-party estimate |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Destination of the GA4 events above | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | **Proposed** | Intended: 200, self-canonical, indexable | Proposed routes in section 8 | Not available (doesn't exist). Shower repair queries currently: 1,350 impr, 22 clicks, landing on `/bathroom-renovations/` (14) and the leak guide (8) | Proposed |

The crawl's 97 pages match the page count in CR-11. There appears to be no `/areas/` index page.

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` (destination); `/bathroom-renovation-geelong/` (source) | Commercial or service | Same task, audience, offer and market. No boundary can be stated, because the business itself is in Geelong | Consolidate | Move the Belmont and Newtown project photos and captions to the destination. Owner: Priya (content), Tom (technical) | Main menu; 41 existing links; L4, L5 | A1, score 69 | Consolidation record (section 7) dependency checks; Priya's written approval | High / Medium | Business Profile and other off-site link targets; Search Console URL Inspection of both URLs |
| M2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: hiring a renovator versus setting a budget first | Keep (with link changes A3) | No content change proposed. Figures' currency not verified. Owner: Priya | L1 (new), `/blog/` | A3, scenario only | Check what the guide links to now | High / High | Review that the cost figures are current before linking more prominently |
| M3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes before tiling, new work and builders); leak guide (diagnosis) | Create (conditional) | 6 permitted job photos, W-2 warranty, process notes; price range pending. Owner: Priya | L6, L7, L9, N1 | A2, score 88 (conditional) | Written price range; Priya's approval for the page and the menu item; upkeep owner named | High / High | Priya confirms price range and W-2 wording |
| M4 | F3 secondary: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: diagnosis versus booking the repair | Keep | Existing content. Owner: Priya | Existing 2 links; L8 | With A2 | `/shower-repairs/` live | High / High | None beyond adding L7 and L8 |
| M5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` unchanged meanwhile | Guide | Mixed intent: buying tiles (not offered) versus planning a renovation | Research first | Not applicable until research | Not applicable | Not scored | Keyword research | Low / Medium | Bounded question in section 9 |
| M6 | F5 new suburb pages (Brightline item 1: 30 more) | None | Location or market | `/bathroom-renovations/` already serves F1; F5 is the same task | Reject | Not applicable | Not applicable | Not scored | None | High / High | None |
| M7 | F5 existing 14 `/areas/` pages | Existing URLs unchanged for now | Location or market | `/bathroom-renovations/`; 11 near-identical members | Keep (provisional) | Not applicable | Footer list | Review R1, not scored | Per-page review (R1) | Medium / Low | Complete a per-page record before any consolidation (section 6) |
| M8 | U1 40 AI-generated questions | No new URLs; validated questions map to existing or proposed pages | Not assigned | Most likely sit inside M1, M2 or M3 pages as sections | Research first | Not applicable | Not applicable | Not scored | Keyword research | Low / High | Validate against GSC queries and the enquiry log |
| M9 | Brightline item 3: one post per AI question | None | Not applicable | Duplicates the tasks of M1 to M3 | Reject | Not applicable | Not applicable | Not scored | None | Not applicable / High | None |
| M10 | Brightline item 2: move services to `/services/` | Current URLs stay | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not scored | None | Not applicable / High | None |
| M11 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Commercial or service | `/shower-repairs/`: new membranes versus repairing an existing shower | Keep | Existing content | Main menu | With A2 (adds L9) | `/shower-repairs/` live | Medium / High | None |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (Proposed) | **Pass.** 27 shower repair enquiries in 13 weeks (E3). 1,350 impressions for shower repair queries (E2). F3 marked ready, with results showing repair businesses' service pages and a map pack on 19 Nov (E6). Owner priority for May to August (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it fixed without renovating. Boundary: `/bathroom-renovations/` is full renovation; `/waterproofing/` is membranes for new work and builders; the leak guide is diagnosis (E1) | **Pass.** `/bathroom-renovations/` has one sentence on repairs and serves a different, larger job. Adding a repair section would blur it, and callers already think you only do full renovations (E3, Inference). `/waterproofing/` is framed for new bathrooms. A link alone can't help, because no page explains the service | **Conditional.** Available: 9 job photos (6 with written web permission), W-2 two-year workmanship warranty, process notes (E8). Missing: the price range confirmed in writing (Priya), and the W-2 wording to quote accurately (Priya). Use only the 6 permitted photos | **Conditional.** Route: a page builder page by Tom (CR-11). Discovery: L6, L7, L9 and proposed menu item N1. Intended search status: indexable, self-canonical. Policy risk: low, because it's a single service page with a real offer. Missing: Priya's written approval (not covered by CP-3) and a named upkeep owner for price and warranty changes | **Conditional pass: Create** once the three named items are supplied |
| 30 more `/areas/` suburb pages (Brightline) | **Fail.** F5 is the same task as F1. The research restriction says "Do not plan one page per suburb from this family" (E6) | **Fail.** No job beyond F1 with a place name | **Fail.** `/bathroom-renovations/` serves F1, and the Torquay result observation showed renovators' main service pages (E6) | **Fail.** No member facts, projects or local differences supplied; suburbs not even named (E7) | **Fail.** See set gate, section 6 | **Reject** |
| 40 AI question posts (Brightline) | **Fail.** U1 is "candidates, not validated" (E6) | **Fail.** Not assessed per question; no distinct tasks shown | **Fail.** Not tested against existing pages | **Fail.** No evidence or experience attached | **Fail.** Scaled-content risk (G4, G8) | **Reject** (questions go to research, M8) |

**Google guidance (G7):** Google says creating separate content for every search variation or fan-out query, primarily to manipulate rankings or AI responses, violates its spam policies. It also says a high number of pages doesn't make a site higher quality, and that one page can cover several topics. Brightline's stated aim, "to capture AI search", is exactly this pattern. **(G8):** content made with generative AI should be fact-checked and reviewed manually before publishing.

## 6. Page sets

**Proposed: 30 new suburb pages on the `/areas/` template (E7). Result: Reject.**

- **Purpose and boundaries: fail.** The task is F1 with a place name (E6). No reader need is shown for a separate destination per suburb, and the research restricts it.
- **Template utility: fail.** In the existing set, 11 of 14 pages are rated 91% to 96% similar and differ mainly in the suburb name (E1, Third-party estimate). Nothing proposed adds suburb-specific decision help.
- **Member evidence: fail.** No suburbs, projects or local facts supplied. A sound template can't make up for missing member facts, and none may be invented.
- **Discovery and search scope: fail.** The only route would be a longer footer list.
- **Delivery and policy review: fail.** **Google guidance (G4):** Google's doorway examples include pages targeted at specific regions or cities that funnel users to one page.
- **Sample:** no proposed members were named, so none could be reviewed.

**Existing: 14 `/areas/` pages. Result: revise via per-page review (R1). No change to any existing page yet.**

- **What the evidence suggests:**
  - 11 near-identical pages with 7 clicks combined in 13 weeks.
  - 3 pages (Torquay, Ocean Grove, Highton) carry project summaries with photos, take 34 of the 41 clicks, and Torquay recorded the set's only form lead (E1, E2, E4).
  - The pattern fits the doorway concern for the 11 pages. That is a hypothesis from a crawler score and summary rows. I didn't open any of the pages.
- **Why not consolidate now:** the record can't be completed. Per-page external links, content differences (for example, whether any page covers laundry or tiling), Business Profile or directory links and the project summaries' presence elsewhere on the site are all `Not verified`. A failed creation gate for new suburb pages is not, by itself, a reason to noindex, delete or redirect the existing ones.
- **R1, the review to run (Tom and Priya, before any change):** for each of the 14 pages, record:
  - its unique content and photos, and whether the same projects already exist as `/projects/` posts
  - external links (backlink export for `/areas/`)
  - GSC queries and clicks per URL for the same 13 weeks
  - any Business Profile, directory or print references.
- **Then decide per page:**
  - If the 11 near-identical pages hold nothing unique, they are candidates for consolidation into `/bathroom-renovations/`, with a short "Where we work" section listing the areas served.
  - The three pages with project summaries may keep a role if their local project proof is useful, or their projects may move to `/projects/`.
  - Each option needs its own consolidation record and Priya's approval.
- **Sample reviewed:** the whole set, but only via the crawl summary and GSC totals. No page was opened.

## 7. Overlap and consolidation

**Hypothesis 1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/` overlap unhelpfully. Decision: Consolidate into `/bathroom-renovations/` (conditional on the pre-release checks below).**

- **For substitutability:**
  - Same task (F1 lists both URLs), audience, offer and market. The business is in Geelong, so "Geelong" doesn't define a different reader.
  - 82% text similarity (Third-party estimate).
  - Google showed either URL for the same two queries, with the Geelong page shown on 23 of 91 days (E2).
- **Against substitutability:** the Geelong page has two project photos that appear nowhere else (E1), and two linking domains (E5). Both can be preserved: the photos by moving them, the links by a permanent redirect.
- **Destination choice:** `/bathroom-renovations/`. It's in the main menu, has 41 internal links, 6 linking domains and 19 of the 22 form leads the two pages recorded (E1, E4, E5). This rests on the full comparison, not on traffic alone.
- **G11:** it is performing well, so it gets an addition (the photos) rather than a rewrite.

```text
Source and destination URLs: /bathroom-renovation-geelong/ -> /bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task, audience, offer and market (E6, CR-11); 82% similar (E1, Third-party estimate); both URLs shown for "bathroom renovations geelong" and "bathroom renovators geelong", source shown on 23 of 91 days (E2). Daily rows not supplied: Not verified
Useful differences and how each is kept on the destination: Belmont ensuite and Newtown family bathroom photos with captions, moved to /bathroom-renovations/ near its project or proof content. Any other unique text: Tom to diff the two pages before release
Comparable performance by URL, with periods and limits: 25 Aug to 23 Nov 2026, GSC AU web, top 1,000 rows: destination 612 clicks / 21,400 impr; source 96 clicks / 6,900 impr. GA4 form leads: destination 19, source 3. Phone calls not attributable by page. Figures are not to be added into a forecast
Links, enquiry paths and conversion dependencies: source has footer link (every page), 3 blog post links, 2 external domains (Geelong trades directory, 2023 tile supplier feature). Off-site references (Business Profile website link, ads, quote emails, print): Not verified, check before release
Content and assets to move, with permissions: two project photos and captions already published on the site; Priya to confirm they may appear on the destination
Redirect and reference map: 301 from /bathroom-renovation-geelong/ to /bathroom-renovations/ (single hop); remove footer "Geelong bathrooms" item (destination is already in the main menu); update the 3 blog posts to link directly to /bathroom-renovations/; remove source from the XML sitemap; check for structured data or other references to the source URL. Optional: ask the trades directory to update its link
Approvals needed and who gives them: Priya, in writing, for the content change, footer change, link edits and redirect (not covered by CP-3)
Backup and recovery: export or revision-save the source page and the footer before change; if the destination fails acceptance, remove the redirect and restore the source page from the saved revision
Production acceptance check: source returns one 301 to the destination; destination returns 200, self-canonical, indexable, shows both photos on mobile; footer item gone sitewide; 3 posts link directly; sitemap excludes source; recrawl with E1 settings shows no internal links to the source
Outcome measure and review trigger: GSC clicks and impressions for F1 queries on the destination versus the combined baseline of both URLs (labelled as a two-period comparison, not proof of cause); GA4 form leads and enquiry log renovation requests; review after a comparable 13-week period, earlier if renovation enquiries drop
```

**Google guidance (G5, G6, G15):** a permanent server-side redirect suits a page that has moved for good. Redirects are best kept as long as possible, generally at least a year, with internal links and sitemaps updated to the new URL. A canonical tag or noindex is not the way to choose between these pages.

**Hypothesis 2: the 11 near-identical `/areas/` pages.** Not decided. See section 6, review R1.

**Checked and not overlapping:**

- `/blog/bathroom-renovation-cost/` versus `/bathroom-renovations/`: different tasks, budget versus hire.
- The leak guide and `/waterproofing/` versus the proposed `/shower-repairs/`: boundaries in section 4.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Body, where budget or price is mentioned (Tom to locate; page not inspected) | "our guide to bathroom renovation costs", in a sentence inviting readers to set a budget before requesting a quote | Readers who aren't ready to quote can plan a budget | One page | None | Tom; Priya approves | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/get-a-quote/` | Near the end of the guide | "request a bathroom renovation quote" | Moves budget-ready readers to the enquiry path | One page | Check whether this link already exists | Tom; Priya approves | Proposed |
| L3 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` | In the body where hiring a renovator is discussed | "our bathroom renovation service" | Shows what the service includes | One page | Check whether this link already exists | Tom; Priya approves | Proposed |
| L4 | Footer (all pages) | Remove "Geelong bathrooms" item | Footer | Not applicable | Removes a route to a duplicate page that will redirect | Every page | A1 approval | Tom; Priya approves | Proposed |
| L5 | 3 blog posts (to identify from crawl inlinks) | `/bathroom-renovations/` | Existing link positions | Keep the existing anchors if they're descriptive | Direct link instead of a redirect | 3 pages | A1 | Tom; Priya approves | Proposed |
| L6 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link "fix leaking showers" | Repair-only readers find the right page | One page | A2 live | Tom; Priya approves | Proposed |
| L7 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak | "shower repairs, regrouting and resealing", in a sentence offering help once a leak is confirmed | Diagnosis leads to the service | One page | A2 live | Tom; Priya approves | Proposed |
| L8 | `/shower-repairs/` | `/blog/how-to-tell-if-your-shower-is-leaking/` and `/get-a-quote/` (or phone) | In the page body, set in the content brief | "how to tell if your shower is leaking"; enquiry call to action | Unsure readers can check first; ready readers enquire | One page | A2 | Content steps | Proposed |
| L9 | `/waterproofing/` | `/shower-repairs/` | Near the introduction | "Leaking shower in an existing bathroom? See our shower repairs" | Homeowners who land on the builder-focused page reach the right service | One page | A2 live | Tom; Priya approves | Proposed |

**N1, navigation (proposed, needs Priya's written approval):**

- **Change:** add "Shower Repairs" to the main menu, directly after "Bathroom Renovations".
- **Reason:** callers don't know you do repairs (E3), and gate 5 needs a discovery route.
- **Check:** the rendered menu link is a crawlable `<a href>` on mobile and desktop (G3).

**No URL or folder changes.**

- **Google guidance (G9, G14):** Google generally works out a site's structure from the links between pages, not from the URL structure. Keywords in the URL path have hardly any effect on ranking beyond breadcrumbs, and there's no need to reorganise a site for search alone.
- Moving your service pages to `/services/` would mean redirects and link updates for stable URLs that earn your leads, with no reader or business benefit shown. That's why proposal M10 is rejected.
- `/shower-repairs/` follows your existing root-level service URL pattern.

## 9. Build order, approvals and handoffs

**Optional priority score** (operating method, not a Google formula or a forecast; only work that passed its gates). Total = sum of weight × score ÷ 5.

| Factor (weight) | A2 Create `/shower-repairs/` (conditional) | A1 Consolidate Geelong page | A3 Cost guide routes (L1 to L3) |
| --- | --- | --- | --- |
| Business or conversion value (20) | 5: 27 repair enquiries in 13 weeks, winter gap priority (E3, CR-11) | 3: removes a split path. The destination already records most of the pair's leads (E4) | 3: guide recorded 5 form leads; readers are earlier stage (E4) |
| User need and task fit (20) | 5: F3 ready, enquiries, 1,350 impressions (E2, E6) | 4: F1 ready, clear task (E6) | 4: F2 ready (E6) |
| Useful contribution and evidence (20) | 4: permitted photos, warranty, process notes; price pending (E8) | 3: two unique project photos kept (E1) | 2: links only, no new content |
| Existing-page opportunity (15) | 4: repair searches already land on pages that don't complete the task (E2) | 4: both URLs alternate for the same queries (E2) | 4: strong guide with one internal link in (E1, E2) |
| Discovery and architecture value (10) | 4: fills a gap with no page today (E1) | 4: removes a footer-only duplicate route (E1, E9) | 5: clear route defect, crawl depth 4 (E1) |
| Relevant trust and proof (10) | 4: written warranty W-2, permitted job photos (E8) | 3: project photos add proof; reuse to confirm | **Unscored:** cost figures not inspected |
| Delivery ease and low upkeep (5) | 4: one builder page; price needs periodic review | 3: one redirect, footer and 3 link edits, off-site checks | 5: up to three contextual links |
| **Total** | **88 (conditional: valid only once C1 to C3 below are met)** | **69** | **Unscored.** Six known factors sum to 63. Labelled scenario: 65 to 73, depending on the trust factor |
| Confidence in the score | Medium: price and upkeep owner not yet confirmed | Medium: off-site dependencies Not verified | Low: guide content not inspected |

**Not scored:**

- M5 and M8 (Research first)
- M6, M9 and M10 (Reject)
- M7 (provisional Keep; R1 is evidence gathering)
- M2, M4 and M11 (Keep; their only actions are links counted under A2 or A3).

**Queue (dependencies first, then score):**

1. **A2 contribution and approval.** Priya supplies:
   - **C1:** the price range in writing
   - **C2:** the W-2 wording
   - **C3:** written approval for the new page and menu item N1, naming who maintains the page.

   Reason: highest score, and the page needs to be live and verified before the May to August period Priya cares about. No timing outcome is promised.
2. **A1 dependency checks, then approval.** Check the Business Profile website link, ads, quote emails and print for the source URL; diff the two pages; get Priya's written approval. Reason: second-highest score, and the record is ready once the checks clear.
3. **A3 checks and links.** Confirm the cost figures are current and see what the guide already links to, then add L1 to L3. Reason: small and independent, so it can share A1's approval and release. Avoid rewriting the guide, because it performs well (G11).
4. **A2 production and release.** Content brief, page build, L6 to L9, N1. Reason: depends on step 1.
5. **A1 release.** Photos moved, redirect, L4, L5, sitemap update. Reason: depends on step 2. Can share a release window with step 4 if Tom prefers, with separate acceptance checks.
6. **R1, the per-page review of the 14 `/areas/` pages.** Reason: needs data not yet supplied. No page changes until each record is complete.
7. **Research for M5 and M8.** Reason: neither task is ready for a URL decision.

**Approvals and acceptance:**

| Action | Existing authorisation | Approval needed | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- |
| A2 + L6 to L9 + N1 | None. CP-3 covers bug fixes, not new pages or menu changes | Priya, written: page, menu item, links | Unpublish the page and remove the menu item; restore the linking pages from their revisions | 200, self-canonical, indexable; in the XML sitemap; menu link crawlable on mobile; links resolve directly; quote form and phone link work; only the 6 permitted photos used; price and warranty match Priya's written confirmation | Proposed |
| A1 + L4 + L5 | None | Priya, written: content, footer, links, redirect | See consolidation record | See consolidation record | Proposed |
| A3 (L1 to L3) | None. Adding links is a content change | Priya, written | Revert the page revisions | Links visible on mobile, resolve to 200 canonical URLs | Proposed |
| R1 | Not applicable (review only) | None to gather data; any resulting change needs Priya's approval | Not applicable | Not applicable | Proposed |

**Handoffs:**

```text
To the content steps:
- /shower-repairs/ (Proposed, conditional Create): role Commercial or service; task F3 (fix a leaking or mouldy shower without renovating; regrouting, resealing, leak repair as sections, not separate pages); audience homeowners in Geelong, Bellarine Peninsula, Surf Coast; boundary vs /bathroom-renovations/ (full renovation), /waterproofing/ (new work, builders), leak guide (diagnosis); owned topics: what is repaired, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), warranty W-2, price range once confirmed, service area; excluded: full renovations, tile supply; evidence owner Priya (E8, 6 permitted photos only); links in L6, L7, L9, N1, out L8; decision status Proposed, awaiting C1 to C3
- /bathroom-renovations/ (Consolidate destination): add the Belmont and Newtown project photos and captions; add L1 and L6; no rewrite; evidence owner Priya; decision status Proposed
To the technical work (Tom): A1 redirect and reference map in section 7; sitemap update; footer change; production acceptance checks; identify the 3 redirects in E1 and any internal links passing through them; Search Console URL Inspection of both bathroom URLs before and after
To keyword research:
- F4: For Australian searches on "porcelain vs ceramic tiles" and close variants, do results favour tile retailers or renovation-planning guides, and do Larkspur's renovation customers ask this when planning? Answer decides whether /blog/choosing-bathroom-tiles/ is improved, kept or left alone
- U1: Which of the 40 questions appear in GSC queries (16 months) or the enquiry log, and which existing or proposed page answers each? Output a question-to-URL map, not new URLs
- R1 data: backlink export and GSC query rows for each /areas/ URL
To schema review: /shower-repairs/ (Service description of the repair offer) and any structured data referencing /bathroom-renovation-geelong/
To local SEO: whether shower repairs should be listed as a service on the Business Profile; where the Business Profile website link points before A1 release; how service areas are described, independent of the /areas/ pages
```

## 10. Open items, measurement and review

**Open items:**

- **Price range and W-2 wording:** Priya. These block A2 drafting.
- **Off-site references to `/bathroom-renovation-geelong/`:** Priya and Tom. These block A1 release.
- **Cost guide figures and existing links:** Tom. These complete the A3 score.
- **Per-page `/areas/` data:** Tom and the research consultant. This decides R1.
- **Google's selected canonical and indexing for both bathroom URLs:** Search Console URL Inspection. Not verified.
- **Phone enquiries:** the source isn't recorded by landing page. 21 of 27 repair enquiries and 17 of 48 renovation requests came by phone (E3), so GA4 form events undercount.
  - Recommendation: add a "how did you find us" field to the enquiry log, or route call measurement to the measurement work.

**What would change a decision:**

- Evidence that `/bathroom-renovation-geelong/` is your Business Profile website link, or appears in active print or ads, would delay A1 until those references are updated. It wouldn't reverse the decision.
- If Priya can't confirm a price range, `/shower-repairs/` can still go ahead without prices, but gate 4 would need re-checking with what's available.
- If R1 finds unique local content or links on the near-identical suburb pages, those pages would be kept or improved rather than consolidated.

**Baselines (25 Aug to 23 Nov 2026; GSC AU web, top 1,000 rows; GA4 Australia/Melbourne):**

| Task / URL | Search exposure | Form events (GA4) | Enquiries (owner log) |
| --- | --- | --- | --- |
| F1: `/bathroom-renovations/` | 612 clicks, 21,400 impr | 19 | 48 renovation requests, all channels, not by page |
| F1: `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr; shown 23 of 91 days | 3 | As above |
| F2: cost guide | 244 clicks, 18,200 impr | 5 | Not available by page |
| F3: shower repair queries | 1,350 impr, 22 clicks (to `/bathroom-renovations/` 14, leak guide 8) | Not available by task | 27 repair enquiries (21 phone, 6 form) |
| F5: `/areas/` | 41 clicks total | 1 (Torquay) | Not available by page |

Keep these as separate measures and don't add them into totals across URLs.

**Outcome measures and review triggers:**

- **A2:** shower repair impressions and clicks landing on `/shower-repairs/`, form events, and repair enquiries in the owner log, especially May to August 2027. Compare against the same months of 2026 where enquiry records exist; I don't know whether they do. Consider seasonality, demand changes and any Business Profile changes before attributing a change to the page. Outcome confidence: Low before release.
- **A1:** the F1 query set on the destination against the combined two-URL baseline, as a two-period comparison. Review after a comparable 13-week period. Outcome confidence: Low to Medium.
- **A3:** cost guide internal links in and crawl depth after release (technical check), then form events from the guide. Outcome confidence: Low.

Technical verification comes before any outcome is interpreted. No ranking, traffic, indexing or timing result is promised for any of these actions.
