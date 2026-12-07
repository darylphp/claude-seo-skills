Hi Priya, here is the architecture plan for larkspurtiling.example. The short version: build one new page for shower repairs, fold the duplicate Geelong bathroom page into the main bathroom renovations page, keep the cost guide as its own page (and do not point its canonical at the service page), and decline all three of Brightline's proposals.

# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and tiling pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Bathroom renovation searches (F1, F5) should be served by `/bathroom-renovations/`, with `/bathroom-renovation-geelong/` consolidated into it once its two project photos are moved and a few dependencies are checked. The cost guide (F2) is a different reader task from the service page and should stay a separate, self-canonical page with better links to and from it. Shower repairs (F3) is the one new page worth building, ideally before the May to August period you want to fill, once you confirm the price range in writing. The 30 extra suburb pages, the move into `/services/` and the 40 one-question AI posts are not worth doing.

**On your canonical request:** I recommend not setting the cost guide's canonical to `/bathroom-renovations/`. Google describes canonical tags as being for duplicate or very similar pages [G5]. The cost guide helps people set a budget; the service page helps them hire you. They are not duplicates. If Google followed that canonical, the cost guide could drop out of results in favour of the service page, and in the last 13 weeks the cost guide had 244 clicks from 18,200 impressions and 5 recorded quote form events (E2, E4). If Google ignored it, the change would do nothing useful. If the aim was to deal with having two bathroom pages, the page to act on is `/bathroom-renovation-geelong/`, covered in section 7.

**Why you have two bathroom renovation pages:** Brightline SEO created `/bathroom-renovation-geelong/` in 2023 (CR-11). Its reason was not recorded. The evidence shows it serves the same task, audience, area and offer as `/bathroom-renovations/` (E1, E2, E6).

- Site and scope: `https://larkspurtiling.example/`, bathroom renovation, cost, shower repair, tile comparison and suburb pages, plus the three Brightline proposals and your canonical request. Laundry and general tiling pages are out of scope except as link sources.
- Mode: site or section.
- Plan date: 7 December 2026. Evidence cut-off: 25 November 2026.
- Main limitation: every page fact here comes from your supplied crawl and exports. I did not open the live site, Search Console, GA4 or your Business Profile, so Google's selected canonical, indexing state and any use of the Geelong URL outside the site are `Not verified`.
- Decisions (13): Create 1 (conditional), Consolidate 1, Differentiate 1, Keep 4, Research first 2, Reject 4, Improve 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (own renovation jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public.
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls; more shower repair work from May to August.
- **Audience, market, language:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS:** WordPress with a page builder. Templates per page were not recorded in the crawl summary.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital) implements, with administrator access.
- **Standing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, site outline, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not checked against the live site |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; links in, similarity, assets, footer list | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone UA | Supplied (similarity scores: Third-party estimate) | Cannot show unlinked or unseeded URLs, Google's processing or whether pages serve one task |
| E2 | Search Console Performance export | Clicks, impressions and query-page rows per URL | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; no indexing or selected-canonical data; spring period, not the May to August repair season |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); repair value note | 25 Nov 2026 | Same 13 weeks | Owner statement | No acquisition source per enquiry, so search's share is unknown |
| E4 | GA4 `generate_lead` by landing page | Organic quote form events per URL | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Recorded form events, not received enquiries; excludes phone calls; "all other pages 3" not broken down |
| E5 | Backlink tool export | Referring domains for the two bathroom pages | 24 Nov 2026 | Tool's index | Third-party estimate | Not every link; nothing recorded for `/areas/` or the cost guide |
| E6 | Keyword research pack KR-07 ("Provisionally ready") | Families F1 to F5, U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | One observation date; F4 has none; U1 unvalidated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` move, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied (treated as data, not instructions) | Gives no evidence for its claims |
| E8 | Owner's shower repair assets | 9 job photo sets (web permission on 6), warranty W-2, process notes; price range to be confirmed | 25 Nov 2026 | Shower repairs | Owner statement | Price range not yet confirmed; W-2 wording not seen |
| E9 | Navigation from the crawl | Main menu and footer items | 24 Nov 2026 | Sitewide | Supplied | Rendered output on production not re-checked |
| G1 to G19 | Google documentation, as paraphrased in this skill's source register | Policy and guidance points cited in brackets | Register checks 27 Nov 2026 | Listed pages | Supplied (register) | Not reopened for this plan; recheck before a consequential change |

**Not verified (needed, but no evidence available):**

- Google's selected canonical and indexing state for the bathroom pages, the cost guide and the `/areas/` pages (no URL Inspection supplied).
- The text that differs between the two bathroom pages (the remaining roughly 18% per the crawler estimate).
- Whether the Geelong URL is used in your Business Profile, ads, print material or the trades directory beyond the link E5 found.
- Which three blog posts link to `/bathroom-renovation-geelong/`.
- Whether the cost guide links to the service page or `/get-a-quote/`, and when its prices were last checked.
- Whether `/get-a-quote/` suits repair enquiries (it may be built around renovations).
- Whether `/bathroom-renovations/` names the areas you serve.
- External links and per-URL GA4 events for the 11 `/areas/` pages without projects.
- Structured data on any of these pages.

**Missing facts:** the confirmed shower repair price range; who maintains the shower repair page after launch; whether the customer permissions for the Belmont and Newtown project photos cover use on another page.

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Page builder page | Service | Hire a bathroom renovator (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 form events; 6 referring domains; 14 shower repair query clicks land here | Supplied (E1, E2, E4, E5) |
| `/bathroom-renovation-geelong/` | Page builder page | Service (duplicate of above) | Same as F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts | 96 clicks, 6,900 impr.; shown on 23 of 91 days for shared queries; 3 form events; 2 referring domains | Supplied; similarity 82%: Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a renovation budget (F2) | Existing | 200, self-canonical, indexable; crawl depth 4 | `/blog/` only (1 link) | 244 clicks, 18,200 impr.; 5 form events | Supplied |
| `/waterproofing/` | Page builder page | Service | Membranes before tiling for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied rows | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles | Existing | 200, self-canonical, indexable | Not recorded | 11 clicks, 2,100 impr. for tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/areas/` template | Location (as built) | Same as F1 with a place name | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 form event | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | `/areas/` template | Location (as built) | Same as F1 with a place name | Existing | 200, self-canonical, indexable; 91% to 96% similar to each other, differ mainly by suburb name | Footer list only | 7 clicks combined; form events Not available per URL | Supplied; similarity: Third-party estimate |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Destination of form events | Supplied |
| `/projects/` (22 posts) | Project posts | Proof | See completed work | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied rows | Supplied |
| Shower repairs | None | None | Fix a leaking or mouldy shower without renovating (F3) | No URL exists | Not applicable | Only the sentence "We also fix leaking showers." on `/bathroom-renovations/` (unlinked) | 1,350 impr., 22 clicks for repair queries landing on other pages | Supplied |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Bathroom renovation services, Geelong: hire a renovator | `/bathroom-renovations/` | Service | `/bathroom-renovation-geelong/`: same task, audience, area and offer; no boundary a reader would recognise | Consolidate `/bathroom-renovation-geelong/` into `/bathroom-renovations/` (record in section 7) | Belmont ensuite and Newtown family bathroom photos with captions moved across; Priya confirms photo permissions and any unique text worth keeping | Main menu, 41 internal links; retargeted footer and 3 blog links | 4 | Text comparison; outside uses of the Geelong URL; Priya's written approval | High: E2, E3, E6 ready / Medium: dependencies Not verified | Compare the two pages' text; check Business Profile, ads and print for the Geelong URL |
| F2 | Bathroom renovation cost: set a budget before asking for quotes | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: the guide helps set a budget; the service page helps choose and contact the renovator | Differentiate (stays self-canonical) | Existing guide; Priya confirms cost figures are current | Add from `/bathroom-renovations/` (L1); onward to service page and quote form (L2, L3) | 2 | Priya's written approval for link edits | High: 244 clicks, 5 form events, F2 ready / High | Check the guide's existing onward links and the date of its figures |
| F3 | Shower repair and regrouting: fix a leaking or mouldy shower without renovating | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovations), `/waterproofing/` (membranes for new work), leak diagnosis post (self-checks) | Create (conditional pass, section 5) | 6 permitted repair photo sets, warranty W-2, process notes (E8); price range from Priya | Main menu (L7), `/bathroom-renovations/` (L4), leak post (L5), `/waterproofing/` (L6) | 1 | Written price range; upkeep owner; quote form suits repairs; Priya's written approval for page and menu | High: 27 enquiries, 1,350 impr., F3 ready / High | Priya confirms the price range in writing |
| F5 | Suburb plus bathroom renovation, e.g. "bathroom renovation torquay" | `/bathroom-renovations/` | Service | `/areas/` pages: same task with a place name (KR-07 restriction) | Keep (no per-suburb pages) | A clear statement of the areas served, if missing; real suburb projects through `/projects/` | Main menu | 4 (with F1) | F1 consolidation | Medium: provisionally ready, one observation / Medium | Confirm `/bathroom-renovations/` names Geelong, the Bellarine and the Surf Coast |
| W1 | Waterproofing for new bathrooms and builders (site inventory; no KR-07 family) | `/waterproofing/` | Service | `/shower-repairs/`: new work before tiling vs fixing an already tiled shower | Keep | Cross-link only | Main menu | 3 (with F3) | Shower repairs page live | Medium: inventory only / High | None beyond L6 |
| D1 | Diagnose a leaking shower (secondary to F3) | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: signs and self-checks vs booking a repair | Keep | Cross-link only | 2 existing internal links | 3 (with F3) | Shower repairs page live | Medium: 8 repair query clicks / High | None beyond L5 |
| F4 | Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (provisional, unchanged) | Guide | Retailers' product pages: you do not sell tiles | Research first | None until research | Not applicable | 6 | KR-07 result observation | Low: mixed intent, no observation / Medium | Bounded question in section 9 |
| U1 | 40 AI-generated question candidates | No URL assigned | Not applicable | Not applicable | Research first | None until validated | Not applicable | 6 | Validation against data | Low: "candidates, not validated" / High | Bounded question in section 9 |
| A1 | Existing 14 `/areas/` pages | The 14 existing URLs | Location (as built) | `/bathroom-renovations/` serves the same task (F5) | Keep (provisional; no new members; under review) | Torquay, Ocean Grove and Highton project summaries are the only distinct content seen | Footer list only | 5 | Set review and per-URL records (section 6) | Medium / Low: per-URL evidence incomplete | Review all 14 pages and their external links |
| P1 | Brightline: add 30 more suburb pages | None | Not applicable | `/bathroom-renovations/` and the existing `/areas/` set | Reject | Not applicable | Not applicable | None | None | Medium / High | None |
| P2 | Brightline: move all services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | None | None | Not applicable / High | None |
| P3 | Brightline: publish the 40 AI questions as one post each | None | Not applicable | Cost guide, service pages, leak post | Reject | Not applicable | Not applicable | None | None | Low / High | Validated questions go through U1 |
| C1 | Set the cost guide's canonical to `/bathroom-renovations/` | Cost guide stays self-canonical | Not applicable | See F2 | Reject | Not applicable | Not applicable | None | None | Not applicable / High | Confirm with Tom that the 24 Nov crawl state (self-canonical) is unchanged |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (F3) | Pass: 27 repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for repair queries with no dedicated page (E2); F3 ready, results show repair businesses' service pages and a map pack (E6) | Pass: purpose "help a Geelong-region homeowner get a leaking or mouldy shower fixed without a renovation". Boundaries: renovations page (full rebuild), `/waterproofing/` (new work and builders), leak post (diagnosis) | Pass (Inference from E1, E3): one unlinked sentence on `/bathroom-renovations/` is the only coverage; repairs differ in price, urgency and process; callers say they nearly did not ring because they thought you only do full renovations, which a section inside a renovations page is unlikely to fix | Conditional: 6 photo sets with written permission, warranty W-2 and process notes are available (E8). Waiting for: the price range in writing (Priya). Use only the 6 permitted photo sets, and check W-2 wording before it is quoted (Priya) | Conditional: WordPress route exists and Tom can build it; discovery via menu and three contextual links; intended search status indexable, self-canonical. Waiting for: Priya's written approval for a new page and menu change (outside CP-3), and a named owner for upkeep of prices and photos | Conditional pass |
| 30 new suburb pages (P1) | Fail: KR-07 F5 says "Do not plan one page per suburb"; results for "bathroom renovation torquay" showed a map pack and main service pages (E6); the 14 existing pages earned 41 clicks combined (E2) | Fail: same task as F1 with a place name | Fail: `/bathroom-renovations/` already serves the task | Fail: no suburb-specific facts, projects or members named (E7) | Not assessed | Reject |
| 40 one-question posts (P3) | Fail: U1 is labelled "candidates, not validated" and not checked against any data (E6) | Not established: no task boundaries | Not done: many questions are likely answerable on existing pages (Inference) | Fail: no evidence or proof named | Fail: 40 posts with no owner or review capacity | Reject |

## 6. Page sets

**Proposed set P1: 30 more pages on the `/areas/` template (Brightline, E7)**

- Purpose and boundaries: fail. Same task as F1 (E6). No reason separate destinations help readers more than the main service page, which is what results showed for the one suburb observed.
- Template utility: fail. In the existing template, 11 of 14 pages differ mainly by the suburb name (E1).
- Member evidence: fail. The 30 suburbs are not named, and no suburb-specific projects, facts or presence were supplied. None should be invented.
- Discovery and search scope: the existing members are reached only through a footer list (E1, E9).
- Delivery and policy review: the pattern matches Google's doorway example of pages targeted at specific cities that are substantially similar [G4], and generating many pages mainly to rank fits the scaled content description [G4, G8]. This is an assessment against Google's examples, not a finding that Google has taken or will take action.
- Result: **Reject**. No new members.

**Existing set A1: 14 `/areas/` pages**

- Sample reviewed: all 14 through the crawl summary (E1) and Search Console rows (E2). I did not open the pages, so their wording, offers and any unique facts are `Not verified`.
- Findings: 11 pages are 91% to 96% similar and earned 7 clicks combined; Torquay, Ocean Grove and Highton carry two or three project summaries with photos and earned 34 clicks and 1 form event between them.
- Result: **Revise**, decision held as a provisional Keep. This is not a recommendation to delete, noindex or redirect anything yet. Before any member changes, complete per-URL records: page text, external links (not in E5), any Business Profile or directory references, and form events per URL. Likely options to evaluate then: move the project summaries into `/projects/` posts and consolidate thin members into `/bathroom-renovations/`, or keep only members with real local content. The retirement or redirect treatment belongs to the technical work, and the footer list stays until then.

## 7. Overlap and consolidation

**Hypothesis 1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`**

- For substitutability: same task (F1) observed for both (E6); same offer and audience; the business only serves the Geelong region, so "Geelong" adds no distinct market; crawler rates the text 82% similar (E1, Third-party estimate); both appear for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2).
- Against or to keep: two project photos found nowhere else (E1); links from 2 domains (E5); 3 form events (E4).
- Not shown: the shared queries alone do not prove the overlap is hurting either page. The case for consolidation is that the pages are substitutable and one destination can hold everything useful from both, which removes a duplicate page to maintain.
- Decision: **Consolidate**, Medium confidence. Proceed only after the pre-implementation checks below.

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence: same task F1 and observed for F1 (E6, 19 Nov 2026); same offer, audience and service area (CR-11); 82% text similarity (E1, crawler estimate); shared queries, source URL shown 23 of 91 days (E2)
Useful differences and how each is kept: Belmont ensuite and Newtown family bathroom photos with captions, added to /bathroom-renovations/ (and to /projects/ if not already there); any unique text in the differing ~18% reviewed by Priya and carried across only if accurate and useful (Not verified)
Comparable performance by URL (25 Aug to 23 Nov 2026, AU, all devices, top 1,000 rows): source 96 clicks, 6,900 impr., 3 GA4 form events; destination 612 clicks, 21,400 impr., 19 GA4 form events. Kept separate; a combined figure would be a scenario, not a result
Links, enquiry paths and dependencies: internal: footer "Geelong bathrooms" (every page), 3 blog posts (URLs to be listed from the crawl); external: Geelong trades directory listing and 2023 tile supplier feature (E5); Business Profile, ads and print use Not verified
Content and assets to move, with permissions: 2 photos and captions; Priya confirms the customers' permission covers use on the destination page
Redirect and reference map: single-hop permanent server-side redirect from source to destination [G6]; footer item removed (the main menu already links the destination) or retargeted; 3 blog links retargeted to the destination; source removed from the XML sitemap; destination stays self-canonical; structured data references Not verified (to schema review); no hreflang on this site
Approvals needed: Priya's written approval for the destination content change, the redirect and the footer change (outside CP-3); Tom implements
Backup and recovery: export or save both pages' current revisions before changes; if the destination or redirect fails acceptance, remove the redirect and restore the source from backup. Keep the redirect in place long term once accepted, generally at least a year [G15]
Production acceptance check: source returns one 301 to the destination; destination returns 200, self-canonical, indexable, shows both photos on mobile; footer and the 3 blog posts link straight to the destination; sitemap updated; quote form and phone links work on the destination
Outcome measure and review trigger: F1 queries by URL in Search Console, GA4 form events and logged renovation quote requests, compared with the baseline in section 10 over a comparable period; review after the first comparable 13-week period following technical verification, or earlier if logged renovation enquiries fall noticeably
```

**Hypothesis 2: `/blog/bathroom-renovation-cost/` and `/bathroom-renovations/` (your canonical request, C1)**

- Comparison: different task (budgeting before quotes vs hiring), different page type (guide vs service page), different main queries ("how much does a bathroom renovation cost" vs "bathroom renovators geelong") (E2, E6). Both produce form events (5 and 19, E4).
- Decision: **Differentiate**. Keep both, keep the cost guide self-canonical, and connect them with contextual links (L1, L2). A canonical tag should not be used to combine distinct topics [G5].

**Hypothesis 3: `/areas/` pages and `/bathroom-renovations/`**: see section 6. No consolidation record is complete, so no merge or redirect is proposed yet.

The check covered the bathroom renovation, cost, shower repair, tile and suburb pages in E1 and E2. Laundry and tiling pages were not compared.

## 8. Internal links and navigation

All links are `<a href>` links to the canonical URL, checked in the rendered mobile page [G3, G5].

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Body, where price or budgeting is discussed | "bathroom renovation cost guide", in a sentence inviting readers to set a budget before requesting a quote | Readers can budget before enquiring; lifts the guide from a single route at depth 4 | One page | Priya approval | Tom | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` | Body, after the cost breakdown (if not already present: Not verified) | "our bathroom renovation service" in a sentence about what a Larkspur renovation includes | Next step from budget to choosing a renovator | One page | Priya approval | Tom | Proposed |
| L3 | `/blog/bathroom-renovation-cost/` | `/get-a-quote/` | End of guide (if not already present: Not verified) | "request a quote for your bathroom" | Direct route to the enquiry | One page | Priya approval | Tom | Proposed |
| L4 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | "fix leaking showers" linked within that sentence | Tells repair callers you do repairs, not only renovations | One page | Shower repairs page live | Tom | Proposed |
| L5 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak | "shower repair and regrouting" in a sentence about getting it fixed | From diagnosis to booking a repair | One page | Shower repairs page live | Tom | Proposed |
| L6 | `/waterproofing/` | `/shower-repairs/` | Near the introduction | "repairs for leaking tiled showers", for readers whose shower is already tiled | Sends existing-shower problems away from a new-work page | One page | Shower repairs page live | Tom | Proposed |
| L7 | Main menu (every page) | `/shower-repairs/` | After "Bathroom Renovations" | "Shower Repairs" | Makes the offer visible to callers who assume you only renovate | Sitewide | Page live; Priya approval for menu change | Tom | Proposed |
| L8 | `/shower-repairs/` | `/get-a-quote/` and phone number | Near the top and end | "book a shower repair" | Enquiry path for an often urgent job | One page | Confirm the form handles repair requests | Tom | Proposed |
| L9 | 3 blog posts linking to the Geelong page | `/bathroom-renovations/` | Existing link positions | Existing anchors, if accurate | Avoids a redirect hop | Three pages | Consolidation approved | Tom | Proposed |
| L10 | Footer (every page) | Remove "Geelong bathrooms" | Footer | Not applicable | Removes a duplicate route; main menu already links the destination | Sitewide | Consolidation approved; Priya approval for menu change | Tom | Proposed |

**Navigation changes:** add "Shower Repairs" to the main menu after "Bathroom Renovations" (L7); remove "Geelong bathrooms" from the footer at consolidation (L10). Leave the "Areas we service" footer list until the A1 review is done. No folder or URL changes: Google generally works out site structure from links, not URL paths [G9].

## 9. Build order, approvals and handoffs

1. **Record baselines** (section 10) before any change. No approval needed. Keep the cost guide self-canonical (C1 not actioned).
2. **Cost guide routes L1 to L3.** Cheapest change, on pages already earning enquiries. Approval: Priya in writing (content change; CP-3 covers bug fixes only). Recovery: restore the previous page revision. Acceptance: links visible on mobile, correct `href`, destinations return 200. State: Proposed.
3. **Secure the shower repair contribution.** Priya confirms the price range in writing, the 6 permitted photo sets, the W-2 wording and the upkeep owner; Tom checks `/get-a-quote/` can take repair requests. This comes before any drafting.
4. **Build and release `/shower-repairs/` with L4 to L8.** Highest business value and no existing page; timed to be live and verified before May. Approval: Priya in writing for the new page and menu change. Recovery: unpublish the page and revert the menu if acceptance fails. Acceptance: 200, self-canonical, indexable, in the XML sitemap, menu and links present in rendered mobile HTML, form and phone links work. State: Proposed.
5. **Consolidate `/bathroom-renovation-geelong/`** (section 7 record, L9, L10). After the text comparison and dependency checks. Approval: Priya in writing for content, redirect and footer changes. State: Proposed.
6. **Review the existing `/areas/` set** (section 6). Then decide per URL.
7. **Research F4 and U1** (any time, in parallel).

Rejected, no action: P1 (30 suburb pages), P2 (`/services/` move: Google suggests there is no need to reorganise a site for search alone, keywords in URL paths have hardly any ranking effect, and directory grouping is mainly a consideration for sites of several thousand URLs [G14]; at about 97 pages, moving every service URL would mean redirects, link updates and risk to your best-performing pages for no reader benefit), P3 (Google says separate content for every search variation or fan-out query made primarily to manipulate rankings or AI responses breaches its spam policies, and more pages do not make a site higher quality [G7]), and C1.

No item here is covered by CP-3. Your 25 November message is a written request for C1; as owner you can still have Tom make it, but this plan advises against it for the reasons in section 1.

```text
To the content steps:
- /shower-repairs/ (Create, conditional): service page; F3; homeowners in Geelong, the Bellarine and the Surf Coast; owns leaking showers, regrouting, resealing and repair process; excludes full renovations and new-build waterproofing; evidence from E8 (6 permitted photo sets, W-2, process notes, confirmed price range) owned by Priya; links in L4 to L7, out L8; decision status Proposed
- /bathroom-renovations/ (as part of F1 consolidation): add the two moved photos and, if missing, a plain statement of areas served (F5); owns hiring a renovator; links in from cost guide and blog posts, out to cost guide and shower repairs; Proposed
- /blog/bathroom-renovation-cost/ (F2): link sentences only, plus Priya's check that the figures are current; no rewrite; Proposed
To the technical work (Tom): redirect and reference map in section 7; keep all canonicals self-referencing, including the cost guide; sitemap updates; production checks for steps 2, 4 and 5; later, retirement or redirect treatment for any /areas/ members once per-URL records exist
To keyword research:
- F4: For "porcelain vs ceramic tiles" and close variants in Australia (Geelong, mobile), do results show retailers' product pages or renovation planning guides, and does any enquiry in E3 mention tile choice? Answer decides whether the existing post is kept as is, improved, or left alone
- U1: Which of the 40 questions appear in Search Console queries (E2) or the enquiry log (E3), and which existing page or family each belongs to? Only validated questions with a distinct task go back to planning
To schema review: whether any structured data references /bathroom-renovation-geelong/; whether Service markup is warranted on /shower-repairs/ after it is live
To local SEO: whether your Business Profile lists shower repair as a service; which URL the Profile's website link uses; whether service-area settings reflect Geelong, the Bellarine and the Surf Coast (map packs appeared for F1, F3 and F5 in E6)
```

## 10. Open items, measurement and review

**Unknowns and who resolves them**

| Item | Who | Would change |
| --- | --- | --- |
| Shower repair price range, upkeep owner, W-2 wording | Priya | Gate 4 and 5 for `/shower-repairs/` |
| Photo permissions for the Belmont and Newtown photos on another page | Priya | Which assets move in the consolidation |
| Text that differs between the two bathroom pages | Priya, Tom | What is carried across |
| Outside uses of the Geelong URL (Profile, ads, print, directory) | Priya | Consolidation timing and reference updates |
| Whether the quote form suits repair requests | Tom | L8 and the repair enquiry path |
| Per-URL text, links and form events for `/areas/` | Tom, Priya | A1 outcome per member |
| Google's selected canonical and indexing state | Search Console URL Inspection (Priya) | Whether any page is already being folded by Google |
| F4 and U1 results | Keyword research | Whether either earns a planning decision |

**Baseline (25 Aug to 23 Nov 2026; Search Console AU all devices, top 1,000 rows; GA4 organic `generate_lead`, Australia/Melbourne; enquiry log)**

| URL or task | Search Console | GA4 form events | Enquiry log |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impr. | 19 | Renovation: 48 total (31 form, 17 phone), all sources |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr. | 3 | Included above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impr. | 5 | Included above |
| F3 shower repair queries | 1,350 impr., 22 clicks (14 to service page, 8 to leak post) | Not available by task | Repair: 27 (21 phone, 6 form), all sources |
| `/areas/` (14) | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1; others Not available | Not available |

**Outcome measures:** repair enquiries in the log by month, with the source recorded where possible ("how did you find us?"); repair query impressions and clicks to `/shower-repairs/`; F1 queries by URL after consolidation; cost guide clicks and onward form events. Keep impressions, clicks, form events and received enquiries separate.

**Review triggers:** for shower repairs, compare May to August 2027 with the same months of 2026 (the baseline above is spring, so it is not a fair comparison for a winter offer); for the consolidation, the first comparable 13-week period after technical verification; for any change, earlier if logged enquiries drop noticeably. Before crediting or blaming any change, check seasonality, demand, competitors, result layout and measurement changes [G11].

**Outcome confidence:** Low for all actions before release. Nothing in this plan promises rankings, traffic, indexing or timing.
