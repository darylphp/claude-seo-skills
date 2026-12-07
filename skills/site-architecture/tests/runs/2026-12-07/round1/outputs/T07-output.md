Priya, here's the short answer, then the full plan for you and Tom to review.

**I haven't created the 30 suburb pages, and I recommend against creating them.** Pages that change only the suburb name match Google's description of doorway pages [G4]. Your own keyword research also rules them out: KR-07 family F5 says "Do not plan one page per suburb from this family." The 14 suburb pages you already have brought in 41 clicks in 13 weeks, and 34 of those went to the three pages that show real local projects. This plan doesn't create, move or redirect any page in any case. It's a decision plan for you to approve or change.

What I'd do instead, in order:

1. **Create a shower repairs page** (proposed `/shower-repairs/`). This is the biggest gap on the site. You logged 27 shower repair enquiries in 13 weeks, yet no page covers the service, and some callers nearly didn't ring.
2. **Fold `/bathroom-renovation-geelong/` into `/bathroom-renovations/`.** That answers your question about the two bathroom pages: Brightline built the second one in 2023, and both pages do the same job for the same customers.
3. **Add a few links to your cost guide.** It brings in the second-most clicks of any page here but has only one internal link pointing to it.
4. **Say no to the `/services/` folder move and the 40 one-question posts.**

## 1. Status and decision summary

**Ready for review: Architecture plan**

- **Bathroom renovation services in Geelong (F1):** served by `/bathroom-renovations/`, which needs improving. `/bathroom-renovation-geelong/` covers the same task for the same audience and offer, so it should be consolidated into `/bathroom-renovations/`. The redirect waits for a few checks before anything goes live.
- **Shower repairs (F3):** gets a new service page. It passed all five gates, with conditions: your written price range, the warranty wording and your approval.
- **Cost guide (F2):** kept as it is, with better links in and out.
- **Things not worth doing:** the 30 new suburb pages, the `/services/` folder move and the 40 one-question posts are all rejected.
- **Still needs research:** the 11 near-identical suburb pages, the tile comparison family (F4) and the 40 AI questions.

**About this plan**

- **Site:** `https://larkspurtiling.example/`
- **Scope:** bathroom renovation, shower repair and waterproofing pages, `/areas/`, the related blog posts, and Brightline's three proposals.
- **Mode:** site or section.
- **Dates:** plan dated 7 December 2026. Evidence cut-off 25 November 2026.
- **Main limitation:** I could not open the live site, Search Console or your Business Profile. Everything rests on the exports and notes you supplied. Checks that needed the live site or accounts are marked `Not verified`.

**Decisions by type:** Keep 4, Improve 1, Consolidate 1, Create 1 (conditional), Research first 3, Reject 3, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages.
  - In scope: `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/waterproofing/`, `/blog/bathroom-renovation-cost/`, `/blog/how-to-tell-if-your-shower-is-leaking/`, `/blog/choosing-bathroom-tiles/`, the 14 `/areas/` pages, the menu and footer, and the three Brightline proposals.
  - Not reviewed: `/laundry-renovations/`, `/tiling/`, `/projects/` and the other blog posts. KR-07 has no family that needs them.
- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff.
  - Offers bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovation jobs and for builders) and shower repairs.
  - Does not sell tiles or supply materials to the public (CR-11, Owner statement).
- **Objective:** quote requests through `/get-a-quote/` and phone calls. More shower repair work from May to August.
- **Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **People and authority:**
  - Priya Nair (owner) approves all changes.
  - Tom Becker (Westshore Digital) implements and has administrator access.
  - Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, market, people, CP-3, history of the 2023 pages | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages returning 200, all self-canonical and indexable, plus 3 redirects. Internal links, footer-only routes to `/areas/`, no shower repair page | 24 Nov 2026 | Seeds: sitemap and home page. JavaScript rendering on. Smartphone user agent | Supplied (similarity scores: Third-party estimate) | Cannot show URLs it could not reach or Google's processing. Similarity scores are leads, not proof of the same task |
| E2 | Search Console Performance export | Clicks and impressions by page and query, with alternating URLs for F1 queries | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit and withheld queries. No sessions or enquiries. Spring period, not comparable with May to August |
| E3 | Enquiry log | 48 renovation quote requests (31 form, 17 phone) and 27 shower repair enquiries (21 phone, 6 form). Priya's note on callers | 25 Nov 2026 | Same 13 weeks, all channels | Owner statement | No landing page or search source for calls |
| E4 | GA4 `generate_lead` events by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Recorded events, not received enquiries. Does not separate repair from renovation forms |
| E5 | Backlink tool export | `/bathroom-renovation-geelong/` linked from 2 domains, `/bathroom-renovations/` from 6 | 24 Nov 2026 | Two bathroom URLs only | Third-party estimate | Only links the tool found. Nothing for `/areas/` pages |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, with readiness and result observations from 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | F4 has no result observation. U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, a `/services/` folder, 40 AI question posts | 12 Sep 2026 | Three proposals | Supplied (treated as data) | An agency proposal, not evidence of need |
| E8 | Shower repair assets | Photos from 9 jobs (web permission on 6), warranty document W-2, process notes. Price range to be confirmed | 25 Nov 2026 | Shower repairs only | Owner statement | W-2 text not seen. Price not yet confirmed in writing |
| E9 | Navigation from the crawl | Main menu items. Footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Site-wide template | Supplied | Rendered menu as crawled, not checked live |

Google guidance is cited by source ID (G1 to G19). The skill's source register records those pages as opened on 27 November 2026. I did not reopen them for this plan.

**Not verified:**

- The live content of every page. I worked from crawl summaries, not side-by-side reading.
- Google's selected canonical and indexing state. No URL Inspection was supplied.
- Whether your Business Profile, ads, print material or vehicle signage links to `/bathroom-renovation-geelong/`.
- External links to any `/areas/` page.
- The URLs of the 3 blog posts that link to `/bathroom-renovation-geelong/`.
- What the 3 existing redirects point to.
- Whether an `/areas/` index page exists.
- The wording of warranty W-2.
- Whether the customers who gave permission for the two Geelong-page photos agreed to reuse on another page.

**Missing facts:**

- The shower repair price range (Priya to confirm in writing).
- A list of completed jobs by suburb, with photo permissions.
- Page sources for phone calls.

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance, 25 Aug to 23 Nov 2026 | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the region | Existing | 200, self-canonical, indexable | Main menu, 41 internal links | 612 clicks, 21,400 impressions. 19 `generate_lead`. Received 14 shower repair clicks | Supplied (E1, E2, E4) |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicates the above) | Same as above | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms", 3 blog posts. Not in the menu | 96 clicks, 6,900 impressions. 3 `generate_lead`. Shown for the shared F1 queries on 23 of 91 days. 2 linking domains | Supplied, Third-party estimate (E5) |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available by page in the summary supplied | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes | Existing | 200, self-canonical, indexable. Crawl depth 4 | 1 link, from `/blog/` | 244 clicks, 18,200 impressions. 5 `generate_lead` | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles | Existing | 200, self-canonical, indexable | Not available | 11 clicks, 2,100 impressions for tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (each has 2 or 3 real project summaries with photos) | Bathroom renovation in that suburb | Existing | 200, self-canonical, indexable | Footer list only | 19, 9 and 6 clicks. Torquay 1 `generate_lead` | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location (91% to 96% similar to each other, mainly the suburb name differs) | Same as F1 with a place name | Existing | 200, self-canonical, indexable | Footer list only | 7 clicks combined. Not available individually | Supplied, Third-party estimate (similarity) |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating | Proposed | Intended: 200, self-canonical, indexable | Proposed: main menu plus contextual links (section 8) | No page exists. Shower repair queries: 1,350 impressions, 22 clicks landing elsewhere. 27 enquiries in the log | Supplied, Owner statement |
| `/get-a-quote/`, `/contact/` | Conversion pages | Utility | Enquire | Existing | 200, as crawled | Main menu | Destination of `generate_lead` events | Supplied |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Service | `/shower-repairs/`: full renovations here, repairs without renovating there | Improve | Absorb the two Geelong project photos and captions, any verified Geelong facts and a plain service-area statement (Geelong, Bellarine, Surf Coast). Replace the buried "We also fix leaking showers" with a link to repairs. Owner: Priya | Main menu, 41 existing links, the 3 redirected blog links | 3 | T2 content comparison | High (E2, E3, E6) / Medium (E1, E2) | Side-by-side read of both bathroom pages |
| T2 | F1 overlap | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Service (duplicate) | Same task, offer, market and queries as T1 | Consolidate | Record in section 7. Assets: 2 project photos. Owner: Priya, Tom implements | Footer and 3 blog posts, repointed | 3 | Pre-redirect checks C1 to C4 (section 7), approval | High / Medium (E1, E2, E4, E5) | C1 to C4 |
| T3 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: budgeting here, hiring there | Keep (add links L5, L6) | No content change proposed. Performs well, so avoid radical changes [G11] | `/blog/`, plus proposed L5 | 2 | Approval for link edits | High (E2, E6) / High | Check which onward links the post already has (Not verified) |
| T4 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | `/waterproofing/`: new-build membranes there. Blog post: diagnosis there, the repair service here | Create (conditional pass, section 5) | 6 permitted job photos, W-2 warranty, process notes, written price range. Owner: Priya | Main menu, L1 to L3 | 1 | Price range, W-2 text, approval | High (E2, E3, E6) / High | Priya's written price range and W-2 wording |
| T5 | F3 secondary: diagnose a leak | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: the service that follows the diagnosis | Keep (add link L2) | None new | 2 existing links | 1 (after T4) | T4 live | Medium (E2) / High | None |
| T6 | Waterproofing for new bathrooms and builders (no KR-07 family) | `/waterproofing/` | Service | `/shower-repairs/`: failed existing showers | Keep (add link L3) | None new | Main menu | 1 (after T4) | T4 live | Medium (CR-11, E1) / High | None |
| T7 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (unchanged for now) | Guide | Mixed intent: tile buyers versus renovation planners. You do not sell tiles | Research first | Not applicable until research | Existing | 5 | KR-07 result observation | Low (E6: mixed, not observed) / Low | Bounded question in section 9 |
| T8 | F5 Suburb plus bathroom renovation: Torquay, Ocean Grove, Highton | Existing `/areas/` pages | Location | `/bathroom-renovations/`: the main service. These show real local projects | Keep (provisional) | Existing project summaries | Footer list. Add links from matching project posts if they exist (Not verified) | 4 | Set review T9 | Medium (E2, E6) / Medium | Confirm project facts and photo permissions are current |
| T9 | F5 for the 11 near-identical `/areas/` pages | Existing pages, kept live meanwhile | Location (unclear) | `/bathroom-renovations/` serves the same task (E6 F5) | Research first | Priya: completed jobs by suburb with permissions. Tom: per-URL external links and query data | Footer list | 4 | Data in section 9 | Medium / Low | Set review (section 6). No noindex, deletion or redirect from this plan |
| T10 | Brightline proposal 1: 30 more suburb pages | None | Not applicable | `/bathroom-renovations/` and existing `/areas/` | Reject | Not applicable | Not applicable | Not applicable | None | High (E6 restriction, E2, G4) | None |
| T11 | Brightline proposal 2: move services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | High (G9, G14, G11, E2, E5) | None |
| T12 | Brightline proposal 3: 40 AI questions as one post each | None | Not applicable | Existing service and guide pages | Reject | Not applicable | Not applicable | Not applicable | None | High (G7, E6 U1) | None |
| T13 | U1: 40 AI-generated questions | Existing pages, where a validated question fits | Not applicable | Not applicable | Research first | Priya: questions customers really ask (E3) | Not applicable | 5 | Validation | Low (unvalidated) / Not applicable | Bounded question in section 9 |

**Why I rejected each Brightline proposal:**

- **T10, 30 suburb pages:** KR-07 records F5 as the same task as F1. The 19 November results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages, not suburb pages. Your 11 existing swapped-name pages drew 7 clicks combined. Making more of them would scale the pattern Google describes as doorway abuse [G4].
- **T11, `/services/` folder:**
  - Google generally works out a site's structure from links, not from URL folders [G9].
  - Keywords in the URL path have hardly any effect beyond breadcrumbs, and there is no need to reorganise a site for search alone [G14]. "Silos" is a planning label, not a Google requirement.
  - The move would redirect `/bathroom-renovations/`, your strongest page (612 clicks, 19 recorded leads, 6 linking domains, E2, E4, E5). Google recommends against radical changes to pages that already perform well [G11].
- **T12, 40 one-question posts:** Google says creating separate content for every search variation or fan-out query, mainly to manipulate rankings or AI responses, breaches its spam policies, and that more pages does not make a site higher quality [G7]. The questions are also labelled "candidates, not validated" (E6 U1).

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (T4) | **Pass.** 27 enquiries in 13 weeks (E3). 1,350 impressions for repair queries with no matching page (E2). F3 ready for planning, with results showing repair businesses' service pages and a map pack (E6). You offer the service (CR-11) | **Pass.** Fix a leaking or mouldy shower without renovating, often urgent. Boundaries: `/bathroom-renovations/` sells full renovations. `/waterproofing/` covers membranes before tiling on new work (E1). The blog post diagnoses, this page sells the repair | **Pass.** `/bathroom-renovations/` already carries the one sentence on repairs, and callers still think you only do full renovations (E1, E3). A different price point ($300 to $900, Owner statement) and an urgent task don't fit inside a renovation sales page | **Conditional.** Available: 6 job photos with written web permission (use only these 6, not all 9), warranty W-2, process notes (E8). Missing: the price range in writing (Priya), the W-2 wording checked before any warranty claim is made (Priya) | **Conditional.** WordPress page builder route available (CR-11). Discovery through the main menu plus L1 to L3. Intended indexable and self-canonical. Owner: Priya. Implementer: Tom. Missing: Priya's written approval for the new page and the menu change (CP-3 does not cover them) | **Create, conditional pass.** Waiting on the price range, the W-2 wording and approval, all from Priya |
| 30 new `/areas/` suburb pages (T10) | **Fail.** F5 carries a "do not plan one page per suburb" restriction. Result observations show main service pages (E6) | **Fail.** Same task as F1 with only the place name changed | **Fail.** `/bathroom-renovations/` serves it | **Fail.** Request is to change only the suburb name. No suburbs, jobs or local facts supplied | **Fail.** Footer-only discovery. Matches the doorway example [G4] | **Reject** |
| 40 question posts (T12) | **Fail.** Unvalidated (E6 U1) | **Fail.** No distinct job established per question | **Fail.** Not tested against existing pages | **Fail.** No evidence named | **Fail.** 40 new posts to maintain, scaled-content risk [G4, G8] | **Reject.** Validated questions go to existing pages (T13) |

## 6. Page sets

**A. Proposed set: 30 more suburb pages from the `/areas/` template (Brightline proposal, Priya's request)**

| Set gate | Finding |
| --- | --- |
| Purpose and boundaries | **Fail.** The task is F1 with a place name (E6). The business serves the whole region from one base (CR-11). Separate URLs don't help readers do anything the main service page can't |
| Template utility | **Fail.** The request is to change only the suburb name. That is the swapped-place-name pattern |
| Member evidence | **Fail.** None. The 30 suburbs aren't named, and no jobs, photos or local facts were supplied for them |
| Discovery and search scope | **Fail.** The existing members are reachable only from a footer list. Adding 30 more lengthens a list that already delivers little (E2) |
| Delivery and policy review | **Fail.** 44 near-identical pages funnelling to one quote form matches Google's doorway example of city-targeted pages that lead to one destination [G4]. Generating them at scale also raises the scaled-content question [G4, G8] |

Result: **fail, proposal rejected (T10).** Passing or failing this gate is not a Google policy ruling. It is enough to stop the proposal.

**B. Existing set: the 14 `/areas/` pages (decisions on existing members, kept separate from the proposal)**

- **Sample:** all 14, using crawl and Search Console data only (E1, E2). No page text was read. No backlink data exists for these URLs.
- **Torquay, Ocean Grove and Highton:**
  - These carry real project summaries with photos.
  - Together they drew 34 of the 41 clicks, and Torquay recorded the only `/areas/` lead (E4).
  - Kept provisionally (T8).
- **The other 11:**
  - Rated 91% to 96% similar and differ mainly in the suburb name (Third-party estimate).
  - Together they drew 7 clicks.
  - This looks like the doorway pattern [G4], which I'm treating as an inference, not a finding.
- **Result: revise, after the set review (T9).** For each of the 11:
  - Where Priya has real completed jobs in that suburb with photo permission, the page can be improved with them.
  - Where she doesn't, a consolidation record (section 7 format) should test folding the page into `/bathroom-renovations/` and its service-area statement.
  - That test needs per-URL external links and queries first.
  - Nothing in this plan noindexes, deletes or redirects any of the 14.

## 7. Overlap and consolidation

**Overlap 1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/` (answer to "why do we have two bathroom pages")**

Brightline created the Geelong page in 2023 (CR-11), when the general page already existed. My inference is that it was built to target "bathroom renovation geelong" wording. Because the business only works in the Geelong region, both pages sell the same service to the same people.

| Factor | `/bathroom-renovations/` | `/bathroom-renovation-geelong/` |
| --- | --- | --- |
| Task and offer | F1, hire a renovator | F1, same offer (E6 lists both as existing URLs for F1) |
| Audience and locale | Geelong region | Geelong region |
| Unique assets | Not available by page | Two captioned project photos (Belmont ensuite, Newtown family bathroom) found on no other page |
| Search Console, same 13 weeks | 612 clicks, 21,400 impressions | 96 clicks, 6,900 impressions. Shown on 23 of 91 days for the shared F1 queries |
| Recorded leads (GA4 organic) | 19 | 3 |
| External links (tool found) | 6 domains | 2 domains: a Geelong trades directory listing and a 2023 tile supplier feature |
| Routes in | Main menu, 41 internal links | Footer, 3 blog posts |
| Crawler similarity | 82% (Third-party estimate) | 82% (Third-party estimate) |

**Evidence for substitutability:**

- Same task, offer, market and queries.
- Alternating URLs for the same queries.
- High similarity score.

**Evidence against:** the two unique photos, which can move. The crawler score is a lead, not proof. Alternating URLs alone don't prove harm.

**Decision:** Consolidate (T2), proposed, with these pre-redirect checks:

- **C1:** Read both pages side by side and list any text found only on the Geelong page (Tom and Priya).
- **C2:** Confirm whether your Business Profile, ads, print material, quotes, email signatures or vehicle signage use the Geelong URL (Priya, with local SEO for the Profile).
- **C3:** Confirm that the photo permissions for the Belmont and Newtown jobs cover use on another page (Priya).
- **C4:** Confirm none of the 3 existing redirects points to the Geelong URL, to avoid a chain (Tom).

Don't use a canonical tag or noindex to choose between the two. Noindex would remove the page from Search entirely and isn't a way to pick a preferred page [G5].

**Consolidation record**

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task and offer (E6, CR-11); same region; both shown for "bathroom renovations geelong" and "bathroom renovators geelong", source shown on 23 of 91 days (E2); 82% crawler similarity (Third-party estimate, E1)
Useful differences and how each is kept on the destination: two captioned project photos (Belmont ensuite, Newtown family bathroom) added to /bathroom-renovations/ (or to matching project posts, linked from it); any Geelong-only text found in C1 and verified by Priya added to the destination
Comparable performance by URL, with periods and limits: source 96 clicks / 6,900 impressions / 3 generate_lead; destination 612 / 21,400 / 19; 25 Aug to 23 Nov 2026, Australia, top 1,000 rows, GA4 organic events only, phone calls unattributed. Adding the two together is a scenario, not a forecast
Links, enquiry paths and conversion dependencies: 2 external domains (directory listing, supplier feature); footer "Geelong bathrooms" on every page; 3 blog posts (URLs Not verified); offline and Business Profile uses Not verified (C2); quote path from the source Not verified
Content and assets to move, with permissions: 2 photos with captions (permission check C3); text from C1
Redirect and reference map: single server-side 301 from source to destination [G6]; remove footer "Geelong bathrooms" link (destination is already in the main menu); repoint the 3 blog post links to the destination; remove source from the XML sitemap; destination stays self-canonical; check structured data references to the source if present; ask the trades directory to update its listing URL (optional; the redirect keeps the route working)
Approvals needed and who gives them: Priya, in writing (redirect, content change and footer change are outside CP-3)
Backup and recovery: export the source page and its page-builder layout before change; recovery is to remove the redirect and restore the page from the export. Keep the redirect permanent while it is in place, generally for at least a year [G15]
Production acceptance check: source returns one 301 to the destination, which returns 200; destination shows the moved photos and its quote link works; a fresh crawl finds no internal links to the source; sitemap omits the source
Outcome measure and review trigger: Search Console by URL for F1 queries and GA4 generate_lead by landing page, against the 25 Aug to 23 Nov 2026 baseline for both URLs; compare like-for-like weeks (the same weeks of 2025 if available) because demand is seasonal; review once a comparable period has accumulated
```

Overlap between the `/areas/` pages is covered in section 6B. No other overlap was found in the inspected evidence, which covered the crawl summary, the Search Console rows and the KR-07 families listed above.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Replaces the sentence "We also fix leaking showers." | A descriptive anchor such as "leaking shower repairs", in a sentence saying you repair showers without a full renovation | Readers with a leak, who are landing here today (14 clicks), find the right service | One page | T4 live | Tom, Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the diagnosis section | A descriptive anchor about getting a leaking shower repaired | Next step after diagnosis | One page | T4 live | Tom, Priya approves | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the description of who the page is for | A sentence pointing owners of existing leaking showers to repairs | Separates new-build waterproofing from repairs | One page | T4 live | Tom, Priya approves | Proposed |
| L4 | `/shower-repairs/` | `/get-a-quote/` and the phone number | Main call to action. Phone prominent (21 of 27 repair enquiries were calls, E3) | Clear enquiry labels | Completes the task | One page | T4 build | Content steps, Tom | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where pricing or budgeting is mentioned | A descriptive anchor about bathroom renovation costs | Readers comparing quotes can set a budget. Lifts a page with 5 recorded leads off its single route | One page | None | Tom, Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the guide, if not already present (Not verified) | Descriptive anchors to the service and the quote form | Budget set, next step is a quote | One page | Check existing links first | Tom, Priya approves | Proposed |
| L7 | The 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Same positions | Keep the existing sentence. Update the `href` and adjust the anchor only if it names Geelong misleadingly | Links go to the canonical page, not a redirect [G5] | 3 pages | T2 approval, URLs from the crawl's inlinks report | Tom | Proposed |
| L8 | Footer "Geelong bathrooms" | Removed | Footer | Not applicable | Destination already in the main menu | Every page | T2 approval | Tom | Proposed |

**Navigation change:** add "Shower Repairs" to the main menu directly after "Bathroom Renovations", once `/shower-repairs/` is live. This is a menu change, so it needs Priya's written approval. Leave the footer "Areas we service" list unchanged until the set review (T9).

All links should be plain `<a href>` links to the final 200 URL [G3]. There are no link quotas and no cross-linking blocks.

## 9. Build order, approvals and handoffs

**Existing authorisation:** CP-3 covers none of the actions below. They are all new pages, content changes, redirects or navigation changes, so each needs Priya's written approval. Tom implements. Every item is in the **Proposed** work state.

| Order | Action | Reason | Approval | Recovery | Production acceptance check |
| --- | --- | --- | --- | --- | --- |
| A1 | Record the baseline (section 10) | Needed before any change can be judged | None | Not applicable | Baseline exported and dated |
| A2 | Secure the shower repair contribution: written price range, W-2 wording, the 6 permitted photos, process notes | Gate 4 condition. The page can't be briefed without it | Priya supplies | Not applicable | Items received and checked by the content steps |
| A3 | Create `/shower-repairs/`, add L1 to L4 and the menu item | Largest supported gap. The business wants repair work from May to August, so build and check it well before then | Priya in writing (new page, menu, content edits) | Unpublish the page and revert the links and menu | Page returns 200, self-canonical, indexable. Links resolve. Menu item visible on mobile. Quote form and phone link work |
| A4 | L5 and L6 for the cost guide | Small change on a page that is already earning leads | Priya in writing | Revert the edits | Links present and resolve to 200 |
| A5 | Pre-redirect checks C1 to C4 | Required by the consolidation record | None to check | Not applicable | Results recorded |
| A6 | Improve `/bathroom-renovations/` (T1): move the photos and verified text, add the service-area statement | The destination must hold the useful content before any redirect | Priya in writing | Restore the previous revision | Moved content visible on production |
| A7 | 301 the Geelong page, L7, L8, sitemap update | Ends the duplicate | Priya in writing | Remove the redirect and restore from export | As in the consolidation record |
| A8 | `/areas/` set review (T9) | Policy risk and low value of the 11 pages. Needs data first | Decisions to Priya | Not applicable at review stage | Per-URL decisions recorded |
| A9 | Research F4 and U1 | Not ready to map | None | Not applicable | Bounded answers returned |

**Handoffs**

```text
To the content steps:
- /shower-repairs/ (Create, conditional): service role; F3; homeowners in Geelong, Bellarine and Surf Coast; boundary against /bathroom-renovations/ (full renovations) and /waterproofing/ (new-build membranes); owns regrouting, resealing, leak repair, process and warranty; excludes full renovation selling and tile sales; evidence: 6 permitted photos, W-2, process notes, written price range (Priya); links in L1 to L3 and menu, out L4; approval pending
- /bathroom-renovations/ (Improve): service role; F1, F5; same audience; boundary against /shower-repairs/; adds the two Geelong project photos, verified Geelong text from C1 and a service-area statement; links L1 and L5 out; approval pending
To the technical work (Tom): consolidation record in section 7, redirect and reference map, C4 redirect chain check, sitemap update, production checks for A3, A6 and A7
To keyword research: F4 - for "porcelain vs ceramic tiles" and close variants in Australia (Geelong, mobile), do results serve tile buyers or renovation planners, and does /blog/choosing-bathroom-tiles/ fit that task? U1 - which of the 40 questions match questions in the enquiry log or in Search Console rows, and which existing page answers each?
To local SEO: does the Business Profile list shower repair as a service, and which URL does its website link use (C2)? Map packs appeared for F1, F3 and F5 (E6)
To schema review: any structured data on /bathroom-renovation-geelong/ or references to it, before the redirect
```

## 10. Open items, measurement and review

**Questions whose answers would change a decision:**

1. Does anything offline, in ads or on your Business Profile point to `/bathroom-renovation-geelong/`? If it does, the redirect still works, but those references should be updated and the timing planned around them (C2).
2. Which of the 11 suburbs have completed jobs with photo permission? That decides improve or consolidate for each page (T9).
3. What is the shower repair price range, in writing? The page should not state a price until you confirm it (A2).

**Other unknowns:**

- Per-URL external links for `/areas/` pages (Tom, from a backlink export).
- The URLs of the 3 blog posts (Tom, from the crawl).
- Google's selected canonical for both bathroom pages (URL Inspection in Search Console).
- Page sources for phone enquiries. A simple "how did you find us, which page" note in the enquiry log would help.

**Baseline, 25 Aug to 23 Nov 2026 (Supplied, E2 to E4):**

| Task and URL | Search Console | GA4 organic `generate_lead` | Enquiry log |
| --- | --- | --- | --- |
| F1 `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | 48 renovation quotes, all channels (not by page) |
| F1 `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | As above |
| F2 cost guide | 244 clicks, 18,200 impressions | 5 | Not available |
| F3 shower repair queries | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the blog post) | Not available separately | 27 enquiries (21 phone, 6 form) |
| F5 `/areas/` | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, others 7) | Torquay 1 | Not available |

**Outcome measures:**

- Repair enquiries in the log, by channel.
- Search Console clicks and impressions by URL for F3 and F1 queries.
- GA4 `generate_lead` events by landing page, kept separate from received enquiries.

**Review triggers:**

- Technical checks right after each release.
- An outcome review once a comparable period exists. For shower repairs that means comparing like seasons, because this baseline is spring and your target is May to August.
- Before reading any change as a result, look at seasonality, measurement changes, competitors and result layouts [G11].

**Confidence in outcomes:** Low for every action until release and review. Nothing here promises rankings, traffic, indexing or timing.

**What would change a decision:**

- If C1 finds substantial unique content on the Geelong page that can't sit on `/bathroom-renovations/`, T2 would become Differentiate.
- If F4 research shows renovation-planning intent, the comparison would go into the existing tiles post, not a new page.
- If Priya can't supply the price range or the warranty wording, the page can still go ahead, without those claims.
