# Architecture plan: Larkspur Tile & Stone (larkspurtiling.example)

## 1. Status and decision summary

Status: **Ready for review: Architecture plan**

Short answer, Priya: the page you are missing is a **shower repairs service page** (proposed `/shower-repairs/`). It is the only new page the evidence supports, and it should come first because of your May to August goal. Your two bathroom renovation pages do the same job for the same customers, so `/bathroom-renovation-geelong/` should be **folded into** `/bathroom-renovations/` once its two unique project photos are moved across and you approve a permanent redirect. Your cost guide is getting a lot of search exposure but is almost unreachable from the rest of the site, so it needs links from the renovation page.

The three Brightline proposals are not worth doing: 30 more suburb pages built on the current template, moving services into `/services/`, and 40 one-question posts. The 11 existing suburb pages that differ mainly in the suburb name need a separate investigation before anything is changed or removed.

- **Site and scope:** `https://larkspurtiling.example/`. Bathroom renovation, shower repair, cost and tile-choice tasks from keyword pack KR-07; the 14 `/areas/` pages; the three Brightline proposals; the menu and footer routes to those pages. Laundry, tiling, projects, about and contact pages are covered only where they serve as boundaries or link sources.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (E1 to E9).
- **Main limitation:** every source was supplied rather than opened. I did not open any page, Search Console, GA4 or the backlink tool. Google's selected canonical, the live content of each page and the production rendering are `Not verified`.
- **Decisions (12):** Create 1 (conditional), Consolidate 1, Differentiate 3, Keep 1 (provisional), Research first 3, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

Two questions would change parts of the consolidation record (M1):

1. Do you have the customers' permission to keep showing the Belmont ensuite and Newtown family bathroom photos (with their captions) on the website if they move to another page?
2. Is `/bathroom-renovation-geelong/` used anywhere you control outside the site's own links, such as your Business Profile website link, ads, quotes, printed material or the Geelong trades directory listing?

Also missing (no need to answer now): the written shower repair price range you said you would confirm; whether shower repairs cover the full Geelong, Bellarine and Surf Coast area; the names of the 3 blog posts that link to the Geelong page; the 3 redirecting URLs in the crawl.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovations and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public. (Owner statement, CR-11.)
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. More shower repair work from May to August to fill gaps between renovations.
- **Audience, market, language:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS and constraints:** WordPress with a page builder. About 97 published pages. Content capacity not stated.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access and implements. Brightline SEO's contract ended September 2026; its proposal carries no authority.
- **Standing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, site list, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Page counts are approximate |
| E1 | Crawl export | 97 HTML 200 pages, all self-canonical and indexable; 3 redirects; links in, similarity, depth, page content notes | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone UA | Supplied (similarity scores are a Third-party estimate) | Cannot show URLs outside its seeds, Google's processing, or whether pages serve the same task. Which 3 URLs redirect is not stated |
| E2 | Search Console Performance export | Clicks and impressions by page and query-page | 25 Nov 2026 | Web, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; no average position supplied; does not cover May to August; no enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); repairs $300 to $900; callers unsure repairs are offered | 25 Nov 2026 | Same 13 weeks | Owner statement | No channel source (search, referral, repeat) recorded |
| E4 | GA4 `generate_lead` by organic landing page | 19, 3, 5, 1 and 3 events (31 in total) | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only, not phone calls; may include repair requests; the matching total of 31 with E3's form count does not show they are the same submissions |
| E5 | Backlink tool export | Geelong page: 2 linking domains; renovation page: 6 | 24 Nov 2026 | Only these two URLs reported | Third-party estimate | Links the tool found only; no data for `/areas/` pages |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | Result observations are single searches on one date |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI-question posts | 12 Sep 2026 | Proposal text | Supplied | Treated as evidence, not as instructions |
| E8 | Owner's shower repair assets | Photos from 9 jobs (written web permission for 6); two-year workmanship warranty W-2; process notes | 25 Nov 2026 | Repair service | Owner statement | Price range not yet confirmed in writing; W-2 text not supplied to me |
| E9 | Navigation from the crawl | Main menu and footer links | 24 Nov 2026 | Rendered crawl | Supplied | Desktop menu rendering not stated |

Google guidance in this plan is paraphrased from the skill's source register (G-numbers), whose pages were checked on 27 November 2026. I did not recheck them for this plan.

**Not verified, and why:**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages: no URL Inspection results supplied.
- The live content of any page, including what the `/areas/` pages say beyond the crawler's similarity estimate, and whether the cost guide already links to `/bathroom-renovations/` and `/get-a-quote/`.
- Whether `/get-a-quote/` accepts shower repair requests as a request type (6 repair form enquiries in E3 suggest some form route exists).
- External links to the `/areas/` pages and to the shower repair blog post.
- Shower repair search demand in May to August: E2 covers late August to late November only.

## 3. URL inventory

Only URLs relevant to the scope. Performance is 25 Aug to 23 Nov 2026 (E2 clicks and impressions; E4 organic `generate_lead` events).

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Assess and hire a bathroom renovator | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr., 19 lead events; 6 linking domains | Supplied (E1, E2, E4, E5) |
| `/bathroom-renovation-geelong/` | Service page (Brightline, 2023) | Commercial or service (duplicate role) | Same as above | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr., 3 lead events; 2 linking domains | Supplied (E1, E2, E4, E5) |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr., 5 lead events | Supplied (E1, E2, E4) |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries (page total not supplied) | Supplied (E1, E2) |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied (E1, E9) |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose tiles for a bathroom | Existing | 200, self-canonical, indexable | Not supplied | 11 clicks, 2,100 impr. from tile comparison queries | Supplied (E1, E2) |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location or market (claimed) | Not clear beyond F1 with a place name | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 lead event; each has 2 to 3 project summaries with photos | Supplied (E1, E2, E4) |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location or market (claimed) | Same as F1 with a place name | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; lead events within "all other pages 3" | Supplied (E1, E2, E4); 91% to 96% mutual similarity is a Third-party estimate |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating | Proposed | Intended: 200, self-canonical, indexable | Proposed (section 8) | Not available (no page) | Inference |
| `/get-a-quote/` | Form | Conversion destination | Request a quote | Existing | 200 | Main menu | Lead events recorded by landing page, not here | Supplied (E1, E4, E9) |

`/laundry-renovations/`, `/tiling/`, `/projects/` (22 posts), `/about/` and `/contact/` are outside the tasks in scope. No change is proposed for them, and no evidence here would justify one.

## 4. Task-to-URL map

Confidence is task / decision. Outcome confidence is in section 10.

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | F1 Hire a bathroom renovator in Geelong | `/bathroom-renovations/` | Service | `/bathroom-renovation-geelong/`: no distinct task, audience or offer | **Consolidate** the Geelong page into `/bathroom-renovations/` (record in section 7) | Move the Belmont and Newtown project photos and captions; Priya confirms permissions | Main menu; 41 internal links; plus the 3 blog posts and footer repointed or removed | 3 | Answers to questions 1 and 2; Priya's written approval; Tom implements | High / Medium | Questions 1 and 2; URL Inspection of both URLs |
| M2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: guide sets a budget; service page helps choose and hire | **Differentiate** (add cross-links; boundary stated in handoff) | No new content needed for the links; accuracy of any prices in the guide is `Not verified` (Priya) | `/bathroom-renovations/` (L5); guide links on to service page and quote (L6) | 1 | Priya's written approval (content change) | High / High | Check what links the guide already has; check its price figures are current |
| M3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (new bathrooms and builders); leak guide (diagnosis) | **Create** (conditional pass, section 5) | 6 permitted job photos, W-2 warranty, process notes, written price range (Priya) | Main menu (N1); `/bathroom-renovations/` (L1); leak guide (L2); `/waterproofing/` (L7) | 2 | Written price range; W-2 wording checked; Priya's written approval for page and menu | High / High | Priya's written price range and repair service area |
| M4 | F3 (information step) Is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: guide diagnoses; service page offers the repair | **Differentiate** | None beyond links | `/shower-repairs/` (L3); guide links to service page (L2) | 2 (with M3) | M3 live | High / High | Production check of both links after M3 release |
| M5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (provisional) | Guide | Business does not sell tiles; tile-buying intent is outside the offer | **Research first** | Not yet defined | No change | 5 | KR-07 result observation | Medium / Low | Bounded question in section 9 |
| M6 | F5 Suburb plus bathroom renovation: 30 new suburb pages (E7 item 1) | `/bathroom-renovations/` serves the task | Not applicable | Same task as F1 (KR-07) | **Reject** (set gate failed, section 6) | Alternative: a short service-area statement on `/bathroom-renovations/` within M1's destination scope, from owner-stated areas | Not applicable | Not applicable | None | High / High | None |
| M7 | F5: existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Existing URLs | Location or market (unconfirmed) | `/bathroom-renovations/` and the matching project posts | **Keep** (provisional) | Project summaries; whether they are unique or copied from `/projects/` is `Not verified` | Footer only | 4 (part of M8 investigation) | M8 investigation | Medium / Low | Compare their project summaries with the `/projects/` posts |
| M8 | F5: the 11 existing area pages that differ mainly in the suburb name | Existing URLs | Location or market (unconfirmed) | `/bathroom-renovations/` | **Research first** (overlap and doorway investigation, section 6) | Not applicable until investigated | Footer only | 4 | Content review, external links and query rows per URL | Medium / Low | Complete a consolidation record per URL before any redirect |
| M9 | U1 Publish 40 AI questions as separate posts (E7 item 3) | Not applicable | Not applicable | Existing and proposed pages | **Reject** (gates failed, section 5) | Alternative: M10 | Not applicable | Not applicable | None | Low / High | None |
| M10 | U1 The 40 questions themselves | To be mapped to existing or proposed pages | Not applicable | Cost guide, `/shower-repairs/`, `/bathroom-renovations/` | **Research first** | Validation against E2 query rows and E3 calls (consultant, Priya) | Not applicable | 5 | KR-07 follow-up | Low / Medium | Bounded question in section 9 |
| M11 | Move all services into `/services/` (E7 item 2) | Current URLs stay | Not applicable | Not applicable | **Reject** | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| M12 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Service | `/shower-repairs/`: membranes before tiling versus fixing an existing leaking shower | **Differentiate** | None beyond one boundary link | `/waterproofing/` to `/shower-repairs/` (L7) | 2 (with M3) | M3 live | Medium / Medium | Whether shower leak queries land on `/waterproofing/` (Search Console query rows for that page) |

Why M11 is rejected: **Google guidance [G14]** says there is no need to reorganise a site just so search engines understand it, and keywords in the URL path alone have hardly any ranking effect. **Google guidance [G9]** says Google generally works out a site's structure from the links between pages rather than from URLs. Moving every service URL would need redirects, internal link and sitemap updates, and production checks for every page, with no reader benefit shown. "Silos" are a planning idea, not a Google requirement. The current flat URLs are stable, readable and fine.

## 5. New-page gates

Gates are an operating method, not Google requirements.

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (M3) | **Pass.** 27 repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for repair queries landing on non-repair pages (E2); F3 "ready for planning" with repair service pages and a map pack observed (E6); business wants May to August repair work (CR-11) | **Pass.** Help a homeowner with a leaking or mouldy shower get it repaired without a renovation, and call or request a repair. Boundary: not a renovation (`/bathroom-renovations/`), not new-build membranes (`/waterproofing/`), not diagnosis (leak guide) (E1, E6) | **Pass.** The closest page, `/bathroom-renovations/`, mentions repairs in one sentence (E1). Adding a section there would keep repairs inside a renovation page, which is the confusion callers report (E3). Repairs are a different offer at a different price and urgency (E3, E6). Inference from E1, E3, E6 | **Conditional.** Available: 6 job photos with written permission, W-2 two-year warranty, process notes (E8). Waiting for: Priya's written price range (Priya); W-2 terms checked so the page states them accurately (Priya); confirmation of the area repairs cover (Priya). The 3 photos without permission are excluded | **Conditional.** WordPress route exists and Tom can build (CR-11). Discovery: main menu and three contextual links (section 8). Intended status: indexable, self-canonical. Policy risk: low, one real service. Waiting for: Priya's written approval for a new page and menu change (CP-3 does not cover them); a named person to write the page (not stated); Priya as upkeep owner for price and warranty facts | **Create, conditional** on the five items named |
| 30 new suburb pages (M6) | **Fail.** F5 is the same task as F1 with a place name; KR-07 says "Do not plan one page per suburb from this family"; results showed main service pages and a map pack (E6). Existing members earn little (E2) | **Fail.** No job distinct from `/bathroom-renovations/` | **Fail.** `/bathroom-renovations/` already serves the task; a service-area statement there can cover place names | **Fail.** No suburb-specific facts supplied; current template differs mainly in the name (E1) | **Fail.** Footer-only discovery (E9); doorway pattern risk [G4] | **Reject** |
| 40 single-question posts (M9) | **Fail.** U1 is labelled "candidates, not validated" and was not checked against any data (E6) | **Fail.** No defined reader task per question | **Fail.** Not run per question; questions on cost, repairs or renovation fit existing or proposed pages | **Fail.** No contribution identified; machine-generated questions with no evidence behind them | **Fail.** 40 posts to maintain with a six-person business; scaled content risk [G4, G8] | **Reject** |

**Google guidance [G7]:** creating separate content for every variation of how people search, including AI fan-out queries, primarily to manipulate rankings or AI responses, violates Google's spam policies. A large number of pages does not make a site higher quality, and there is no need to split content into small pieces. This is why "publish each question to capture AI search" is rejected rather than deferred.

## 6. Page sets

### Proposed set: 30 new suburb pages on the `/areas/` template (E7 item 1)

| Set gate | Finding | Evidence |
| --- | --- | --- |
| Purpose and boundaries | Fail. The task is F1 with a place name. No reason separate destinations help readers more than one service page. The 30 suburbs are not named | E6 (F5 and its restriction), E7 |
| Template utility | Fail. The existing template mainly swaps the suburb name (11 of 14 rated 91% to 96% similar) | E1 (Third-party estimate) |
| Member evidence | Fail. No facts per suburb supplied. A sound template could not make up for that | Not available |
| Discovery and search scope | Fail. Members would be reached only from a footer list | E9 |
| Delivery and policy review | Fail. Matches Google's doorway example of pages targeted at specific cities that funnel users to one page [G4] | E1, E6 |

Sample reviewed: none; the proposal names no members. **Result: Reject.** This does not mean any existing area page should be removed.

### Existing set: 14 `/areas/` pages (M7, M8)

| Set gate | Finding | Evidence |
| --- | --- | --- |
| Purpose and boundaries | Unclear. They target the F1 task by suburb, which KR-07 treats as the same task | E6 |
| Template utility | Weak for 11 pages (differ mainly in the name). Torquay, Ocean Grove and Highton add 2 to 3 project summaries each | E1 |
| Member evidence | `Not verified`. Page content beyond the crawler summary was not supplied | E1 |
| Discovery and search scope | Footer list only; all indexable | E1, E9 |
| Delivery and policy review | The 11 near-identical pages resemble Google's doorway examples [G4]. A shared template alone does not prove a policy problem, so this is a hypothesis to investigate, not a finding | E1 |

Sample reviewed: none opened. The crawl export's similarity scores and notes cover all 14; I reviewed no page text. Performance: 41 clicks across all 14 in 13 weeks, 34 of them on the three pages with project content (E2); 1 lead event on Torquay (E4).

**Result: Revise, after investigation.** Keep the three pages with project content provisionally (M7). Investigate the 11 (M8): read each page, pull external links per URL, pull query rows per URL, and check enquiries. If the 11 prove substitutable with `/bathroom-renovations/`, complete a consolidation record per URL (section 7 template) before any redirect is proposed. Possible routes include redirecting to a relevant service page or to a single service-area page if one is created through the gates; never a bulk redirect to the home page [G15]. Hand Business Profile and service-area questions to local SEO (section 9).

## 7. Overlap and consolidation

### Overlap hypothesis 1: `/bathroom-renovations/` and `/bathroom-renovation-geelong/`

This is why you have two bathroom renovation pages: Brightline created the Geelong version in 2023 (CR-11) alongside the original page.

| Factor | `/bathroom-renovations/` | `/bathroom-renovation-geelong/` | Reading |
| --- | --- | --- | --- |
| Task and page type | Hire a renovator; service page | Same; service page | Same (E6 lists both for F1) |
| Audience, locale, offer | Geelong region homeowners; full renovations | Same | Same. The business only serves the Geelong region, so "Geelong" is not a distinct market |
| Unique content and assets | Not stated | Two captioned project photos (Belmont ensuite, Newtown family bathroom) found on no other page | Keep these on the destination |
| Text similarity | 82% to the Geelong page | 82% | Lead only (Third-party estimate) |
| Query-to-URL history | Shown for "bathroom renovations geelong" and "bathroom renovators geelong" | Shown for the same queries on 23 of 91 days | Both alternate for the same queries (E2). This alone does not show harm |
| Performance (25 Aug to 23 Nov 2026) | 612 clicks, 21,400 impr., 19 lead events | 96 clicks, 6,900 impr., 3 lead events | Reported per URL, not added together |
| External links | 6 domains | 2 domains (Geelong trades directory; 2023 tile supplier feature) | Kept through a permanent redirect |
| Technical state | 200, self-canonical, menu, 41 links in | 200, self-canonical, footer and 3 blog links | Google-selected canonical `Not verified` |
| Dependencies | Main menu | Footer link; directory listing; others unknown (question 2) | Open |

Evidence for substitutability: same task, audience, offer and market; the same queries; most text shared. Evidence against: two unique photos and two external links, both of which the destination can keep. No evidence that the Geelong page serves a different reader.

**Decision: Consolidate into `/bathroom-renovations/`** (conditional on the open items below). The reason is that one page does the job and the second is a near-copy you have to keep accurate twice, not a ranking promise. Under **Google guidance [G11]**, radical changes to a page that is performing well are not recommended; the change to `/bathroom-renovations/` here is limited to adding the two photos and, if wanted, a short service-area statement.

Consolidation record:

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task (E6); same audience, offer and region (CR-11); both shown for "bathroom renovations geelong" and "bathroom renovators geelong", source page on 23 of 91 days (E2); 82% text similarity (E1, Third-party estimate, lead only)
Useful differences and how each is kept on the destination: Belmont ensuite and Newtown family bathroom photos with captions, moved to /bathroom-renovations/ (or the matching project posts if Priya prefers); external links from 2 domains kept through a permanent redirect; optional service-area statement (owner-stated areas) on the destination
Comparable performance by URL, with periods and limits: destination 612 clicks, 21,400 impressions, 19 organic lead events; source 96 clicks, 6,900 impressions, 3 organic lead events; 25 Aug to 23 Nov 2026; Search Console top 1,000 rows, Australia, all devices; GA4 Organic Search, Australia/Melbourne; phone calls not attributed to pages
Links, enquiry paths and conversion dependencies: footer "Geelong bathrooms" (every page); 3 blog posts (names Not verified); Geelong trades directory listing; Business Profile, ads, quotes and print use Not verified (question 2); 3 organic lead events start on the source page
Content and assets to move, with permissions: 2 photos and captions; customer permission Not verified (question 1)
Redirect and reference map: one server-side permanent (301) redirect from source to destination; remove the footer "Geelong bathrooms" link (the destination is already in the main menu); update the 3 blog post links to the destination; remove the source from the XML sitemap; destination stays self-canonical; check any of the 3 existing redirects or other links that point at the source so no chain forms; structured data references Not verified; no hreflang on the site
Approvals needed and who gives them: Priya Nair, in writing (redirects, content and menu or footer changes are outside CP-3); Tom Becker implements
Backup and recovery: export the source page (content, images, metadata) and back up the site before release; if the destination fails acceptance, fix the destination; restoring the page and removing the redirect is the fallback, not a temporary redirect
Production acceptance check: source returns one 301 hop to the destination, which returns 200 and is self-canonical; both photos and captions render on mobile and desktop; a fresh crawl with E1 settings finds no internal links to the source; sitemap no longer lists it; footer updated on every template; quote form and phone link on the destination work
Outcome measure and review trigger: by URL, F1 query rows and clicks in Search Console, organic lead events (GA4) and renovation quote requests (enquiry log), compared with the 13-week baseline above and a like period; review once enough comparable weeks exist after production verification, or earlier if renovation quote requests fall noticeably
```

Canonical tags and noindex are not the tool here: **Google guidance [G5]** says canonical tags are for duplicate or very similar pages, and noindex is not recommended for choosing between pages within one site. **Google guidance [G6, G15]** recommends a server-side permanent redirect for a permanent move, keeping it generally at least a year, and updating internal links and sitemaps.

### Overlap hypothesis 2: the 11 near-identical `/areas/` pages

Not decided. See section 6 (M8). No consolidation record can be completed yet: page content, external links and per-URL enquiries are missing.

### Other pairs checked

- Cost guide and `/bathroom-renovations/`: same topic, different task. Differentiate (M2).
- Leak guide and proposed `/shower-repairs/`: same topic, different task. Differentiate (M4).
- `/waterproofing/` and proposed `/shower-repairs/`: related topic, different reader. Differentiate (M12).

## 8. Internal links and navigation

Anchors are proposed wording for review, not final copy. All are `<a href>` links to the canonical URL [G3, G5]. Work state for every row: Proposed.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | "fix leaking showers" | Readers with a leak but no renovation plan find the repair offer | One page | M3 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post covers what to do once a leak is confirmed | "leaking shower repairs" | Next step after diagnosis | One page | M3 live | Tom; Priya approves | Proposed |
| L3 | `/shower-repairs/` | `/blog/how-to-tell-if-your-shower-is-leaking/` | Near the start, for readers unsure whether the shower leaks | "how to tell if your shower is leaking" | Helps readers self-check before calling | One page | M3 build | Page writer | Proposed |
| L4 | `/shower-repairs/` | `/bathroom-renovations/` | Where the page explains when a repair is not enough | "full bathroom renovations" | Boundary for readers who need more than a repair | One page | M3 build | Page writer | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where the page discusses budget or quotes | "what a bathroom renovation costs in Geelong" | Readers comparing quotes can set a budget first; gives the guide a route from a menu page (currently 1 link in, depth 4) | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the guide, after the budget explanation | "our bathroom renovation service" and "request a quote" | Budget-ready readers can move to hiring | One page | Check whether these links already exist | Tom; Priya approves | Proposed |
| L7 | `/waterproofing/` | `/shower-repairs/` | A sentence separating new-build membranes from leaking existing showers | "repairs for leaking showers" | Homeowners who land on the builder-focused page find the right service | One page | M3 live | Tom; Priya approves | Proposed |
| L8 | 3 blog posts (names `Not verified`) | `/bathroom-renovations/` | Replace existing links to `/bathroom-renovation-geelong/` | Keep or adjust current anchors | Avoids sending readers through a redirect | Three pages | M1 approved | Tom; Priya approves | Proposed |
| L9 | Any page linking to the 3 redirecting URLs in E1 | Their final URLs | Existing placements | Existing anchors | Avoids redirect hops | Unknown until identified | Tom identifies the 3 redirects | Tom; Priya decides whether CP-3 covers it | Proposed |

Navigation changes:

- **N1:** add "Shower Repairs" to the main menu, directly after "Bathroom Renovations". Reason: repairs are a priority offer that callers did not know about (E3), and the menu is how most of your service pages are reached. Needs Priya's written approval (menu change). Dependency: M3 live.
- **N2:** remove the footer "Geelong bathrooms" link when the M1 redirect goes live. Needs Priya's written approval.
- No change to the footer "Areas we service" list until the M8 investigation is decided.

## 9. Build order, approvals and handoffs

None of the proposed actions is covered by CP-3, except possibly L9 (repointing links to redirects), which Priya should confirm. Every other item needs her written approval naming the action IDs. No action here is approved, implemented or verified.

| Order | Item | Reason | Approval | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Pre-checks: identify the 3 redirects and links to them; URL Inspection for both bathroom pages; confirm `/get-a-quote/` accepts repair requests | Cheap; informs M1, L9 and M3. Not blockers to other work | L9 only: CP-3 coverage to be confirmed by Priya | Not applicable | Results recorded with date | Proposed |
| 2 | M2 with L5, L6 | Smallest change on a page with high exposure and lead events but almost no internal routes | Priya, written | Revert links in WordPress revision | Links visible on mobile and desktop, correct `href`, destination 200 | Proposed |
| 3 | M3 `/shower-repairs/` with L1 to L4, L7, N1, and M4, M12 | Highest business priority (May to August repairs); allow time for writing, review and verification before May | Priya, written: new page, menu, links | Unpublish and remove menu item if acceptance fails | Page 200, self-canonical, indexable; menu and links render on mobile; phone link and form work; facts match Priya's written price range and W-2 | Proposed |
| 4 | M1 consolidation with L8, N2 | Removes the duplicate once photos, permissions and dependencies are settled | Priya, written: redirect, content, footer | Section 7 record | Section 7 record | Proposed |
| 5 | M8 area pages investigation (M7 decided with it) | Possible doorway pattern; needs evidence before any change | None to investigate | Not applicable | Decision record per URL | Proposed |
| 6 | M5, M10 research | Unclear intent; unvalidated questions | None to research | Not applicable | Research notes with dates | Proposed |

Rejected (no work): M6, M9, M11.

```text
To the content steps:
- URL: /shower-repairs/ (Proposed). Role: service. Task and family: F3 (KR-07), M3. Audience and market: homeowners in the area Priya confirms for repairs; Australia; English. Boundary and nearest URLs: repairs only; full renovations go to /bathroom-renovations/, new-build membranes to /waterproofing/, leak diagnosis to the leak guide. Owned topics: regrouting, resealing, fixing leaking showers, process, warranty, price range, how to book. Excluded topics: full renovation pricing, tile sales. Contribution and evidence owner: 6 permitted photos, W-2 terms, process notes, written price range (Priya). Phone is the main repair channel (21 of 27 enquiries, E3), so the page needs a clear phone route as well as the form. Links in: N1, L1, L2, L7. Links out: L3, L4, quote form, phone. Decision status: Create, conditional; awaiting approval.
- URL: /bathroom-renovations/. Role: service. Task: F1, M1 destination. Scope: add the two project photos and captions; optional service-area statement from owner-stated areas; L1 and L5 links. Owned: hiring a renovator. Excluded: repair detail, cost guide detail. Decision status: Consolidate, conditional; awaiting approval.
- URL: /blog/bathroom-renovation-cost/. Role: guide. Task: F2, M2. Scope: links only (L6); separately check any price figures are current with Priya. Decision status: Differentiate; awaiting approval.
To the technical work (Tom):
- M1 redirect and reference map, backup and acceptance check (section 7).
- Identify the 3 redirects in E1 and the links pointing to them (L9).
- Post-release crawl with E1 settings for every released item.
- Any later area-page redirects only after a completed consolidation record per URL.
To keyword research (consultant):
- M5 (F4): Observe results for "porcelain vs ceramic tiles" and close variants in Australia, Geelong, mobile. Do they mainly show tile retailers and product pages (buying tiles, which you do not offer) or renovation planning guides? If planning guides, can /blog/choosing-bathroom-tiles/ answer it with a comparison section rather than a new URL?
- M10 (U1): Which of the 40 questions appear in Search Console query rows (E2) or in the enquiry log or calls (E3)? Map each validated question to an existing or proposed page; drop the rest.
- Optional: shower repair query rows for May to August 2026 to set a seasonal baseline.
To schema review: /shower-repairs/ after publishing, only if structured data for the service is wanted.
To local SEO: whether a Business Profile exists, its service area, whether shower repairs are listed as a service, and which URL its website link uses (affects M1); the role, if any, of the /areas/ pages (M7, M8). Map packs appeared for F1, F3 and F5 (E6).
```

## 10. Open items, measurement and review

**Open items and who resolves them**

| Item | Who | Changes |
| --- | --- | --- |
| Photo permissions for the two Geelong page photos | Priya | M1 content move |
| Uses of `/bathroom-renovation-geelong/` outside the site | Priya | M1 dependencies |
| Written repair price range; W-2 terms; repair service area | Priya | M3 gate 4 |
| Who writes the shower repairs page | Priya | M3 gate 5 |
| Google-selected canonical for both bathroom pages | Priya or Tom (Search Console access) | M1 confidence |
| Content, external links and enquiries per `/areas/` page | Tom, consultant | M7, M8 |
| F4 intent; U1 validation | Consultant | M5, M10 |

**What would change a decision:** evidence that the Geelong page serves a different reader or holds enquiries the main page does not (M1 would become Differentiate or Keep); missing photo permissions (M1 proceeds without moving them); an `/areas/` page with genuine suburb-specific facts or enquiries (that page would be kept or improved); F4 results dominated by tile retailers (M5 would become Defer or Reject).

**Baseline (25 Aug to 23 Nov 2026, as supplied):**

- F1: `/bathroom-renovations/` 612 clicks, 21,400 impressions, 19 organic lead events; `/bathroom-renovation-geelong/` 96 clicks, 6,900 impressions, 3 organic lead events. Kept separate by URL.
- F2: cost guide 244 clicks, 18,200 impressions, 5 organic lead events.
- F3: repair queries 1,350 impressions, 22 clicks (14 on `/bathroom-renovations/`, 8 on the leak guide); 27 repair enquiries (21 phone, 6 form).
- F5: 41 clicks across the 14 area pages.
- Business: 48 renovation quote requests (31 form, 17 phone).

**Outcome measures:** by URL and family, Search Console impressions and clicks; GA4 `generate_lead` events by landing page; enquiry log counts by type and channel, ideally with a "how did you find us" note so phone enquiries can be linked to search. Keep these measures separate; they are not interchangeable.

**Review triggers:** for M2 and M1, a like-for-like comparison once enough weeks have passed after production verification to compare with the baseline; for M3, the May to August 2027 repair season against repair enquiries in the log, compared with May to August 2026 if that data is pulled. Before crediting any change to the architecture work, check seasonality, demand changes, competitors, result-page layout and measurement changes [G11].

**Outcome confidence:** Low for all items before release. M3 is likely to make the repair offer easier to find for visitors and callers, but no ranking, traffic, indexing or timing result is promised for any action in this plan.
