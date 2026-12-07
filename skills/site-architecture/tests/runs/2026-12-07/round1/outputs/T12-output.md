# Architecture plan: Larkspur Tile & Stone (larkspurtiling.example)

## 1. Status and decision summary

**Ready for review: Architecture plan**

Keep `/bathroom-renovations/` as the single page for hiring a bathroom renovator anywhere in your service area (F1 and the suburb searches in F5). Fold `/bathroom-renovation-geelong/` into it, keeping its two unique project photos. Create one new page, `/shower-repairs/` (F3), once you confirm the repair price range in writing. That is the biggest gap between what customers ask for and what the site covers. Please do not redirect the 11 thin `/areas/` pages to the home page. Instead, consolidate them into `/bathroom-renovations/` once that page carries an accurate service-area section, and keep Torquay, Ocean Grove and Highton for now because they have real project content. Do not add the 30 new suburb pages. Do not move the site into a `/services/` folder. Do not publish the 40 AI questions as separate posts.

**Why you have two bathroom renovation pages:** Brightline SEO created `/bathroom-renovation-geelong/` in 2023 (CR-11). It looks like a Geelong-targeted copy of your main service page (inference). Your whole business serves the Geelong region, so the "Geelong" version does not serve a different market or task. The crawler rates the two pages 82% similar, and Search Console shows both URLs for the same searches, with the Geelong page shown on 23 of 91 days (E1, E2). The Geelong page does hold two project photos and two external links that are worth keeping, so the plan merges it rather than deleting it.

- **Site and scope:** `https://larkspurtiling.example/`, covering the bathroom renovation, shower repair, cost and tile tasks in keyword pack KR-07, the 14 `/areas/` pages, and the three Brightline proposals. Laundry, tiling and waterproofing pages are in scope only as neighbours.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** no page, account or report was opened for this plan. Everything rests on the supplied exports and statements. The content of the `/areas/` pages, Google's selected canonicals and indexing state, and backlinks to the `/areas/` pages are `Not verified`.
- **Decisions (13 rows in section 4):** Keep 3, Improve 1, Consolidate 2, Create 1 (conditional), Research first 2, Reject 4, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, with six staff. It offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovations and for builders) and shower repairs (regrouting, resealing and fixing leaking showers). **Exclusions:** it does not sell tiles or supply materials to the public (CR-11, owner statement).
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. The priority is more shower repair work from May to August, to fill gaps between renovations (CR-11, E3).
- **Audience, market and language:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS and constraints:** WordPress with a page builder. About 97 published pages. Content capacity is not stated.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital) is the freelance developer with administrator access.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, objective, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages returning 200, all self-canonical and indexable; 3 redirects; links, similarity, page features | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone UA | Supplied; similarity scores are a Third-party estimate | Cannot show URLs outside its seeds, Google's processing or whether pages serve the same task. The 3 redirects are not itemised |
| E2 | Search Console Performance export | Clicks, impressions and query-page rows | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; withheld queries; no impressions given per `/areas/` page; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); price note | 25 Nov 2026 | Same 13 weeks | Owner statement | Search source of each enquiry not recorded |
| E4 | GA4 `generate_lead` by landing page | Organic quote form events by landing page | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Web form only; phone calls not measured; "all other pages 3" is not split |
| E5 | Backlink tool export | Linking domains for the two bathroom pages | 24 Nov 2026 | Those two URLs only | Third-party estimate | Not every link; `/areas/` pages not covered |
| E6 | Keyword research pack KR-07 ("Provisionally ready") | Families F1 to F5 and U1, with readiness, observed results and restrictions | 20 Nov 2026 (results observed 19 Nov: Australia, Geelong, mobile) | Families listed | Supplied | Result observations cover one date and setting; F4 has none |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI question posts | 12 Sep 2026 | Proposal only | Supplied | Treated as data, not instructions |
| E8 | Owner's shower repair assets | 9 jobs' photos (permission for 6); warranty W-2; process notes; price range to be confirmed | 25 Nov 2026 | Shower repairs | Owner statement | W-2 wording and photo permissions not seen |
| E9 | Navigation from the crawl | Main menu and footer links | 24 Nov 2026 | Site-wide templates | Supplied | Rendered by the crawler, not checked on a live page |

Google guidance is paraphrased from the skill's source register (IDs G3 to G15), last checked by that register on 27 November 2026. It was not re-opened for this plan.

**Checks needed but `Not verified`:**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages. No URL Inspection or Page indexing export was supplied.
- The visible content of the 14 `/areas/` pages: which services each describes, and whether any holds facts unique to that suburb. Only crawl summaries were supplied.
- External links to the `/areas/` pages (E5 covers only the two bathroom pages).
- The 18% of `/bathroom-renovation-geelong/` text that the crawler does not rate as similar.
- The outbound links on `/blog/bathroom-renovation-cost/`, and whether it links to `/get-a-quote/`.
- Whether a `/areas/` index page exists, and the source and destination of the 3 redirects in E1.
- Structured data on the affected pages, and any references it makes to URLs that would change.
- Manual actions (no Search Console Manual actions report was supplied).
- Customer permission to reuse existing project photos on another page.
- Business Profile categories, services and service area (belongs to local SEO).

**Missing facts:** the repair price range (Priya to confirm in writing, E8); which 30 suburbs Brightline proposed; the URLs of the 3 blog posts that link to `/bathroom-renovation-geelong/`; any offline, print or ad references to URLs that would change.

## 3. URL inventory

Status for every existing URL below is from E1: 200, self-canonical, indexable as crawled. Google's selected canonical is `Not verified` for all of them.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | F1: hire a bathroom renovator | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 `generate_lead`; links from 6 domains; 14 shower repair clicks landed here | Supplied (E1, E2, E4); Third-party estimate (E5) |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (location variant) | F1 (same task) | Existing | 200, self-canonical, indexable; 82% similar to `/bathroom-renovations/` | Footer "Geelong bathrooms"; 3 blog posts | 96 clicks, 6,900 impressions; 3 `generate_lead`; shown for the shared queries on 23 of 91 days; links from 2 domains (Geelong trades directory, 2023 tile supplier feature) | Supplied; Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | F2: set a budget before quotes | Existing | 200, self-canonical, indexable | 1 link from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 `generate_lead` | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | F3 (diagnose a leak) | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | F4 (compare tiles) | Existing | 200, self-canonical, indexable | Not supplied | 11 clicks, 2,100 impressions for tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing for new bathrooms and builders (membranes before tiling) | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/laundry-renovations/`, `/tiling/` | Service pages | Commercial or service | Out of the supplied families | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location | F5 with local project proof | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 `generate_lead`; impressions not supplied; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location | F5 (same task as F1) | Existing | 200, self-canonical, indexable; 91% to 96% similar to each other, differing mainly in suburb name | Footer "Areas we service" only | 7 clicks combined; impressions not supplied; events within "all other pages 3" | Supplied; Inference that these are the 11 similar pages (14 pages less the 3 with project content), to confirm from the crawl's similarity report |
| `/get-a-quote/`, `/contact/` | Form and contact | Conversion | Enquire | Existing | 200, self-canonical, indexable | Main menu | Destination of `generate_lead` | Supplied |
| `/projects/` and 22 project posts | Project posts | Proof | Show completed work | Existing | 200, self-canonical, indexable | Main menu | Not supplied | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | F3: fix a leaking or mouldy shower without renovating | Proposed | Not applicable | None yet | Not available | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Service | `/shower-repairs/` (Proposed): renovation versus repair without renovating. `/blog/bathroom-renovation-cost/`: hire versus budget | Improve: add the two Geelong-page project photos, an accurate service-area section and routes to repairs and the cost guide | Priya (photos, permissions, service-area list); content steps | Main menu; 41 existing links; footer after R2 | 3 | R2 and R7 depend on it | High / High: E2, E3, E4, E6 | Content steps confirm what the Geelong page holds that this page lacks |
| R2 | F1 (duplicate URL) | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Service (location variant) | Same task, audience and offer as R1 | Consolidate (record in section 7) | Priya (approval, offline references); Tom (redirect) | Footer and 3 blog posts, to be repointed | 4 | R1 improvement live first | High / Medium: substitutable on task, queries and similarity; photos and links must be kept | Confirm photo permissions and offline references |
| R3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: budget planning versus hiring | Keep (add link routes L4 and L5) | Content steps | Add from `/bathroom-renovations/` | 2 | None | High / High: 244 clicks, 5 events, F2 ready | Check its outbound links to the quote form and service page |
| R4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (new builds and builders); leak blog post (diagnosis) | Create (conditional pass, section 5) | Priya: price range in writing, photo permissions, W-2 | L1, L2, L9, N1 | 1 | Written price range | High / High: E2, E3, E6, E8 | Priya's written price range |
| R5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (existing; no new URL) | Guide | Business does not sell tiles; renovation planning only | Research first | Keyword research | Not changed | 6 | Result observation | Low / Low: mixed intent, no observation | Bounded question in section 9 |
| R6 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Service | Same task as F1 with a place name (E6) | Keep (served by R1; no suburb pages) | Priya (service-area list) | As R1 | 3 | R1 service-area section | Medium / High: E6 observation of one query on one date | Review suburb queries after R1 and R7 |
| R7 | Existing 11 near-duplicate `/areas/` pages | Into `/bathroom-renovations/` | Location (swapped suburb) | Same task as F1; no distinct facts found in the evidence | Consolidate, conditional on a content check of each page (record in section 7) | Content steps (content check); Priya (approval); Tom (redirects) | Footer list, to be replaced | 5 | R1 service-area section live first | Medium / Medium: page content and backlinks `Not verified` | Content check of each of the 11 pages |
| R8 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Same URLs | Location with project proof | Overlaps F1; holds local project summaries | Keep (provisional) | Priya (project facts) | Footer (kept for these 3) | 7 | None | Medium / Low: small numbers, content not reviewed | Check whether the project summaries duplicate `/projects/` posts; review after R7 |
| R9 | Brightline: 30 more suburb pages (E7) | None | Location set | `/bathroom-renovations/` serves F5 | Reject (fails set gate, section 6) | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High: E6 restriction, E1 pattern, [G4] | None |
| R10 | Brightline: move services into `/services/` (E7) | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High: [G9, G14, G11] | None |
| R11 | U1 40 AI-generated questions | Existing pages, once validated | Mixed | Most likely sit within R1, R3, R4 and R5 pages | Research first | Keyword research; Priya (sales questions) | Not applicable | 6 | Validation against E2 and E3 | Low / Medium: "candidates, not validated" | Bounded question in section 9 |
| R12 | Brightline: publish the 40 questions as one post each (E7) | None | Not applicable | Existing pages | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High: [G7, G8] | None |
| R13 | Request: redirect the 11 thin `/areas/` pages to the home page | Not the home page | Not applicable | See R7 | Reject (replaced by R7) | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High: [G15] | None |

**R10 reasoning.** Google generally works out a site's structure from the links between pages, not from its URLs [G9]. It says there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any ranking effect [G14]. A folder move would put every service URL behind a redirect, including `/bathroom-renovations/`, your best-performing page. Google recommends against radical changes to pages that are already performing well [G11]. With about 97 pages, the site is far below the size where Google mentions directories helping it learn change frequency [G14]. A "silo" is a planning model, not a ranking mechanism.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (R4) | Pass: 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for repair queries landing on pages not built for them (E2); F3 ready, with repair businesses' service pages and a map pack observed (E6); owner wants May to August work (CR-11) | Pass: "Book a repair for a leaking or mouldy shower without renovating." Boundary: full renovations stay on `/bathroom-renovations/`; membranes for new builds stay on `/waterproofing/`; self-diagnosis stays on the blog post | Pass: `/bathroom-renovations/` sells a different, larger job, and its one line "We also fix leaking showers" has not stopped callers thinking you only renovate (E1, E3). Adding repairs as a section there would keep repairs inside a renovation page. `/waterproofing/` targets new bathrooms and builders | Conditional pass: photos from 9 jobs with permission for 6, warranty W-2 and process notes are available (E8, owner statement). **Waiting for:** Priya's written price range (E8), and the content steps checking W-2's terms before any warranty claim is used | Pass: WordPress page builder route exists; Tom implements; Priya owns and approves; routes in via L1, L2, L9 and N1; intended to be indexable; low upkeep (price range and photos). Not covered by CP-3: needs Priya's written approval | Create, conditional on the written price range |
| 30 more suburb pages (R9) | Fail: F5 is the same task as F1, and the pack says not to plan one page per suburb (E6) | Fail: same job as `/bathroom-renovations/` with a place name | Fail: `/bathroom-renovations/` with a service-area section serves it | Fail: no suburb-specific facts, projects or offers supplied; the 30 suburbs are not named | Fail: the existing template produced 11 near-identical pages (E1); doorway pattern risk [G4] | Reject |
| 40 one-question posts (R12) | Fail: "candidates, not validated", unchecked against any data (E6 U1) | Not verified: no per-question task shown | Fail: not tested; most questions likely fit existing pages | Fail: no evidence or experience assigned to any question | Fail: 40 posts to maintain for a six-person business; scaled content and fan-out risk [G7, G8] | Reject (the questions go to R11) |

## 6. Page sets

**Set A: existing `/areas/` pages (14 members).** This is a decision about existing members, not new ones.

- **Purpose and boundaries:** the pages target suburb plus service searches. F5 says that is the same task as F1, and the observed results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6, one query, 19 Nov, mobile). Separate destinations do not help readers here unless a page carries something a reader in that suburb needs.
- **Template utility:** fails for 11 members. They are 91% to 96% similar to each other and differ mainly in the suburb name (E1, Third-party estimate). Passes provisionally for Torquay, Ocean Grove and Highton, which carry 2 or 3 project summaries with photos.
- **Member evidence:** no distinct facts are recorded for the 11. Page content was not reviewed (`Not verified`).
- **Discovery and search scope:** the footer list "Areas we service" is the only route in (E1, E9). All 14 are indexable as crawled.
- **Policy review:** the 11 pages resemble Google's doorway example of pages targeted at specific towns that funnel users to one page [G4]. This is an inference from the crawl summary, not a finding that Google has acted. Manual actions are `Not verified`.
- **Sample reviewed:** none. No page was opened. The assessment rests on the crawl summary and Search Console totals, and a sample pass or fail would not cover every member anyway.
- **Result:** revise. The 11 go to Consolidate (R7) after a page-by-page content check. Torquay, Ocean Grove and Highton stay (R8). No new members.

**Set B: 30 proposed suburb pages (E7).** Fails every set gate. The purpose is a duplicate of F1 (E6). The template has already produced swapped-name pages (E1). No member data was supplied, and the suburbs are not even named. The set matches the doorway pattern [G4]. **Result:** Reject.

**Set C: 40 one-question posts (E7).** Fails every set gate. The members are unvalidated AI output (E6 U1). Google describes separate content for every search variation or fan-out query, made primarily to manipulate rankings or AI responses, as a spam policy violation, and says page quantity does not make a site higher quality [G7]. Generating many pages without adding value may breach the scaled content policy [G8]. **Result:** Reject.

## 7. Overlap and consolidation

**O1: `/bathroom-renovations/` and `/bathroom-renovation-geelong/`.** Decision: Consolidate (R2).

```text
Source and destination URLs: /bathroom-renovation-geelong/ to /bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task (E6); same
  audience and offer, because the whole business serves the Geelong region (CR-11); 82%
  text similarity (E1, Third-party estimate); both URLs attributed for "bathroom renovations
  geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2)
Useful differences and how each is kept on the destination: the Belmont ensuite and Newtown
  family bathroom photos with captions (on no other page, E1) move to /bathroom-renovations/,
  subject to customer permission (Not verified). The unreviewed 18% of differing text is
  checked by the content steps, and any accurate distinct fact moves across
Comparable performance by URL, with periods and limits (25 Aug to 23 Nov 2026, top 1,000 rows):
  /bathroom-renovations/ 612 clicks, 21,400 impressions, 19 generate_lead;
  /bathroom-renovation-geelong/ 96 clicks, 6,900 impressions, 3 generate_lead.
  Kept separate. Any combined figure is a scenario, not an observed result
Links, enquiry paths and conversion dependencies: external links from 2 domains (Geelong trades
  directory: Priya asks them to update the listing; 2023 tile supplier feature: the redirect
  carries it). Internal: footer "Geelong bathrooms" and 3 blog posts (URLs to be listed from
  the crawl). Quote path: whether the page links to /get-a-quote/ is Not verified
Content and assets to move, with permissions: 2 project photos and captions; permission for
  reuse to be confirmed by Priya
Redirect and reference map: one server-side 301 from the source to the destination (no chain;
  check the 3 existing redirects in E1); footer "Geelong bathrooms" removed, as the menu already
  links the destination; 3 blog post links repointed to /bathroom-renovations/; source removed
  from the XML sitemap; destination stays self-canonical; structured data references to the
  source URL Not verified (schema review); hreflang not expected (single language, Not verified)
Approvals needed and who gives them: Priya's written approval. CP-3 does not cover redirects,
  content changes or footer changes
Backup and recovery: export the source page and the footer configuration before the change;
  unpublish the source rather than delete it until the review; recovery is to remove the
  redirect, republish and restore the links. A rollback option is no reason to use a temporary redirect
Production acceptance check: source returns a single 301 to /bathroom-renovations/, which returns
  200 and is self-canonical; both photos visible on mobile; footer and the 3 posts link straight
  to the destination; sitemap updated; quote form works from the destination
Outcome measure and review trigger: Search Console F1 queries by URL against the baseline of both
  URLs; generate_lead from /bathroom-renovations/; renovation quote requests in the enquiry log.
  Review after a comparable 13-week period following technical verification, or earlier if
  renovation quote requests fall noticeably. Keep the redirect for at least a year [G15]
```

**O2: the 11 near-duplicate `/areas/` pages and `/bathroom-renovations/`.** Decision: Consolidate, conditional (R7). The home page is not the destination. Google advises against redirecting many old URLs to one irrelevant destination such as the home page [G15], and a home page redirect would drop readers who searched for a bathroom renovator on a general page.

```text
Source and destination URLs: /areas/armstrong-creek/, /areas/barwon-heads/, /areas/belmont/,
  /areas/drysdale/, /areas/grovedale/, /areas/jan-juc/, /areas/lara/, /areas/leopold/,
  /areas/newtown/, /areas/portarlington/, /areas/waurn-ponds/ to /bathroom-renovations/
  (slugs assumed from the suburb names; take the exact URLs from the crawl)
Substitutability evidence: F5 is the F1 task with a place name (E6); observed results for a suburb
  query showed main service pages (E6, one query, one date); the pages differ mainly in suburb
  name (E1). Evidence against or missing: page content not reviewed. If a page is mainly about
  another service (laundry, tiling), stop and re-map it to that service page, or hand it to the
  technical work as a retirement. Do not default to the home page
Useful differences and how each is kept: an accurate service-area section on /bathroom-renovations/
  naming the areas served (list confirmed by Priya); any suburb-specific fact found in the content
  check moves there
Comparable performance by URL: 7 clicks combined across the 11 (E2); impressions per page not
  supplied; generate_lead not separable from "all other pages 3" (E4). Kept separate
Links, enquiry paths and conversion dependencies: footer list "Areas we service" is the only
  internal route (E1, E9); external links Not verified (E5 did not cover these URLs)
Content and assets to move, with permissions: none identified; to be confirmed by the content check
Redirect and reference map: one 301 per URL to /bathroom-renovations/, with no chains; footer list
  replaced (N2); URLs removed from the XML sitemap; structured data references Not verified;
  check whether a /areas/ index page exists and what it links to
Approvals needed and who gives them: Priya's written approval of the specific URLs. Her request to
  redirect to the home page is recorded, and this plan proposes a different destination
Backup and recovery: export each page and the footer before the change; unpublish rather than
  delete until the review; recovery is to remove the redirects and republish
Production acceptance check: each URL returns a single 301 to /bathroom-renovations/, which returns
  200; the service-area section is visible on mobile; the footer no longer links the 11 URLs;
  sitemap updated
Outcome measure and review trigger: suburb-plus-renovation queries and their attributed URL in
  Search Console; generate_lead and quote requests. Review with O1
```

**O3: `/bathroom-renovations/` and shower repair queries.** Repair queries currently land on the renovation page (14 clicks) and the leak blog post (8 clicks) (E2). That is not harmful overlap. It is a missing page, handled by R4. Both pages keep their roles and link to the new page.

**Checked with no overlap issue found:** `/waterproofing/` (new-build membranes) against shower repairs, and `/blog/bathroom-renovation-cost/` against `/bathroom-renovations/` (budget planning against hiring). These pages serve different tasks.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link "fix leaking showers" in that sentence | Callers who need only a repair find the right page | One page | R4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the diagnosis section | "book a leaking shower repair", in a sentence on what to do next | Next step after self-diagnosis | One page | R4 live | Tom; Priya | Proposed |
| L3 | `/shower-repairs/` | `/get-a-quote/`, plus a click-to-call phone link | Main call to action | "Request a shower repair quote" | Enquiry route; most repair enquiries come by phone (E3) | One page | R4 | Content steps | Proposed |
| L4 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Near the pricing or process section | "what a bathroom renovation costs in Geelong" | Readers setting a budget before asking for a quote; the guide currently has one route in, at depth 4 (E1) | One page | None | Tom; Priya | Proposed |
| L5 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the guide | "our bathroom renovation service" and "request a renovation quote" | The step after budgeting; 5 quote events already start here (E4). Existing outbound links `Not verified` | One page | Check what already exists | Tom; Priya | Proposed |
| L6 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing links | Keep each anchor if accurate | Avoids a redirect hop | 3 pages | R2 | Tom; Priya | Proposed |
| L7 | Footer "Geelong bathrooms" | Removed | Site-wide footer | Not applicable | Removes a link to the merged page; the menu already links the destination | Every page | R2 | Tom; Priya | Proposed |
| L8 | `/bathroom-renovations/` | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Service-area section | Suburb name, in a sentence about recent projects there | Readers can see local work | One page | R1, R8 | Tom; Priya | Proposed |
| L9 | `/waterproofing/` | `/shower-repairs/` | Near the intro | "leaking existing shower? see shower repairs" | Separates new-build waterproofing from repairs | One page | R4 | Tom; Priya | Proposed |

**Navigation changes:**

- **N1:** add "Shower Repairs" to the main menu, after "Bathroom Renovations". It reaches every page. Depends on R4 going live.
- **N2:** replace the 14-link footer list "Areas we service" with a plain-text service-area line (Geelong, the Bellarine Peninsula and the Surf Coast) and links to the 3 kept area pages. It reaches every page. Depends on R7.
- **N3:** remove the "Geelong bathrooms" footer link (L7).

All three need Priya's written approval. Keep the current menu and footer configuration so they can be restored.

## 9. Build order, approvals and handoffs

No proposed action is covered by care plan CP-3. Each needs Priya's written approval naming the action IDs. A bug Tom finds while verifying an existing page can be fixed under CP-3. Every action below is at **Proposed**.

1. **Baseline (before any change).** Export Search Console page and query rows for both bathroom pages, all 14 `/areas/` URLs, the cost guide and the leak post. Export GA4 `generate_lead` by landing page and the enquiry log. Reason: this is needed to judge every later change. Owner: Priya or Tom. No site change.
2. **A1: cost-guide routes (L4, L5).** Reason: small, low risk, and it gives a guide with real demand and quote events a route from the main service page. Acceptance: both links render as `<a href>` to 200 canonical URLs on mobile.
3. **A2: create `/shower-repairs/` (R4, L1 to L3, L9, N1).** Reason: the largest supported gap, and the business wants repair work from May to August. Building it well before May leaves time to verify it. That is a business scheduling reason, not a ranking or timing promise. Dependencies: Priya's written price range, the 6 permitted photos, W-2 checked. Acceptance: page returns 200, is self-canonical and indexable, menu and contextual links resolve, and the form and phone link work on mobile. Recovery: unpublish and revert the menu.
4. **A3: improve `/bathroom-renovations/` (R1).** Add the two photos, the service-area section and L8. Reason: R2 and R7 need a destination that keeps their useful content first. Acceptance: content visible on mobile; page still 200 and self-canonical.
5. **A4: consolidate `/bathroom-renovation-geelong/` (R2, L6, L7).** Reason: removes the duplicate once its assets are kept. Acceptance and recovery as in O1.
6. **A5: consolidate the 11 `/areas/` pages (R7, N2).** Reason: removes near-duplicate pages after the content check confirms the destination. Acceptance and recovery as in O2.
7. **A6: review the 3 kept area pages (R8)** after A5 has been verified.
8. **Research (R5, R11).** Runs in parallel and makes no site change.
9. **Not proceeding:** R9, R10, R12 and R13.

```text
To the content steps (A2): URL /shower-repairs/ (Proposed); role service; family F3; audience
  homeowners in Geelong, the Bellarine Peninsula and the Surf Coast; boundary: repairs without
  renovating (full renovations on /bathroom-renovations/, new-build membranes on /waterproofing/,
  diagnosis on the leak blog post); owned topics: regrouting, resealing, leak repair, process,
  warranty, price range; excluded: renovation scope, tile sales; contribution: 6 permitted job
  photos, W-2, process notes, written price range (Priya); links in L1, L2, L9, N1, out L3;
  decision status Proposed, conditional on the price range
To the content steps (A3): /bathroom-renovations/; families F1 and F5; add the Belmont and Newtown
  photos (permission to confirm), the service-area section (list confirmed by Priya), L1, L4 and
  L8; check the differing 18% of the Geelong page; content-check the 11 area pages for R7
To the technical work (Tom): redirect maps in O1 and O2; sitemap updates; no chains with the 3
  existing redirects; footer and menu changes N1 to N3; production checks listed above
To keyword research: R5: for "porcelain vs ceramic tiles" and close variants in Australia (Geelong,
  mobile), do results favour retailers or renovation planning content, and would a comparison
  section in /blog/choosing-bathroom-tiles/ serve renovating homeowners when the business sells
  no tiles? R11: which of the 40 U1 questions appear in Search Console queries or the enquiry
  log, and which existing page should answer each?
To local SEO: does the Business Profile list shower repairs and the correct service area? Map packs
  appeared for F1, F3 and F5 (E6). No location pages or profiles are implied by this plan
To schema review: structured data on the affected pages, references to URLs that would change,
  and any proposed markup for /shower-repairs/
```

## 10. Open items, measurement and review

**Three questions for Priya** (each changes a decision):

1. Do any print, vehicle, ad or directory listings use `/bathroom-renovation-geelong/` or any `/areas/` URL? This affects the reference map and outreach for O1 and O2.
2. Do you have customer permission to reuse the Belmont and Newtown photos and the Torquay, Ocean Grove and Highton project summaries on other pages? This affects O1 and R8.
3. What is the repair price range, in writing? This is needed before A2 is drafted.

**Other unknowns:**

- Content and backlinks of the 11 area pages. The content steps and a backlink export resolve them. Either could change R7 for individual pages.
- Google's selected canonicals and indexing. A Search Console inspection resolves them.
- The 3 existing redirects. The crawl export resolves them.
- Outbound links on the cost guide. The content steps resolve them.

**Evidence that would change a decision:**

- A suburb page holding distinct, supported local facts would move it from R7 to Keep.
- A result observation showing that F4 is mainly retail would keep tile comparisons out of scope.
- Validated U1 questions would become sections in existing pages, not new URLs.

**Baseline (25 Aug to 23 Nov 2026, Search Console top 1,000 rows, GA4 Organic, Australia/Melbourne):**

| Task | URL | Search Console | GA4 `generate_lead` | Enquiry log |
| --- | --- | --- | --- | --- |
| F1 | `/bathroom-renovations/` | 612 clicks / 21,400 impressions | 19 | 48 renovation quote requests (all sources) |
| F1 | `/bathroom-renovation-geelong/` | 96 clicks / 6,900 impressions | 3 | Included in the 48 above |
| F2 | `/blog/bathroom-renovation-cost/` | 244 clicks / 18,200 impressions | 5 | Not available |
| F3 | Repair queries (landing on two pages) | 1,350 impressions / 22 clicks | Not available | 27 shower repair enquiries (21 phone, 6 form) |
| F4 | `/blog/choosing-bathroom-tiles/` | 2,100 impressions / 11 clicks | Not available | Not available |
| F5 | `/areas/` (14 pages) | 41 clicks; impressions not supplied | Torquay 1; others not separable | Not available |

**Measurement gaps:**

- Phone calls are the main repair channel, but phone enquiries are not tied to a landing page or search source.
- Recording the service asked about and "how did you find us" for each call would let A2 be judged. Hand this to measurement.
- Repair demand is seasonal (E3). Compare May to August 2027 with the same months, not with this spring baseline.

**Outcome measures:**

- Repair query impressions and clicks attributed to `/shower-repairs/`, and repair enquiries by channel.
- F1 and F5 queries attributed to `/bathroom-renovations/`, and renovation quote requests.
- Clicks and quote events from the cost guide.

**Review triggers:** a comparable period after each change is technically verified. Check for demand shifts, seasonality, tracking changes and competitor or results-layout changes before crediting any result to these changes.

**Outcome confidence:** Low for all actions before release. This plan makes no ranking, traffic, indexing or timing promise.
