# Architecture plan: Larkspur Tile & Stone (bathroom, shower repair and area pages)

## 1. Status and decision summary

**Status: Ready for review: Architecture plan**

Priya, the short answer: keep `/bathroom-renovations/` as the one page for hiring a bathroom renovator anywhere in your area, including searches with a suburb name. Fold `/bathroom-renovation-geelong/` into it after its two unique project photos are moved across. Build one new page, `/shower-repairs/`, first, because shower repair is a separate job your customers already ring about, it fills your winter gap, and no page covers it today. Do not add the 30 suburb pages, do not move pages into a `/services/` folder, and do not publish the 40 AI questions as one post each. Tile comparisons, the 40 questions and the 11 near-identical suburb pages need a short, bounded check before any decision.

**Why you have two bathroom pages:** Brightline SEO created `/bathroom-renovation-geelong/` in 2023 as a second page for the same job your main bathroom page already does. Your business is based in Geelong, so "Geelong" does not describe a different service, customer or market. The crawler rates its text 82% similar to `/bathroom-renovations/`, and Search Console shows both pages for the same two queries, with the Geelong page shown on 23 of the 91 days (E1, E2). That split is the main reason to consolidate, subject to the record in section 7.

- **Site:** https://larkspurtiling.example/ (one site).
- **Scope:** the tasks in keyword research pack KR-07 (F1 to F5, U1), the pages that serve or overlap them, the 14 `/areas/` pages and the three Brightline proposals. Laundry, tiling, projects, about and contact pages are covered only as link sources or destinations.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** this plan rests on the exports and notes Priya supplied. No page, account or search result was opened for it. Page content beyond the crawl notes, Google's selected canonical and indexing state, phone call sources and the text of the 40 AI questions were not seen.

**Decisions (14 rows in section 4):** Keep 5 (2 provisional), Improve 1, Consolidate 1, Create 1 (conditional), Research first 3, Reject 3, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** https://larkspurtiling.example/, WordPress with a page builder, about 97 published pages. In scope: `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/waterproofing/`, the cost, leaking-shower and tile blog posts, the 14 `/areas/` pages, the main menu and footer, and the proposed shower repair page.
- **Business (Owner statement, CR-11):** bathroom and laundry renovation and tiling, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). **Does not** sell tiles or supply materials to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.
- **Audience and market:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **People and authority:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer, administrator access, implements. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages only. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.
- **History:** Brightline SEO created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023. Contract ended September 2026.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Crawl export | 97 pages at 200, all self-canonical and indexable; 3 redirects; internal links, similarity, page notes | 24 Nov 2026 | Sitemap and home page seeds, JavaScript rendering, smartphone user agent | Supplied (similarity scores: Third-party estimate) | Misses URLs not linked from its seeds; cannot show Google's selected canonical or whether two pages serve one task. Outbound links from each page not reported |
| E2 | Search Console Performance export | Clicks, impressions and query-to-page rows | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit and withheld queries mean figures can undercount; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); repair price note; caller comment | 25 Nov 2026 | Same 13 weeks, all sources | Owner statement | Does not record landing page or search source |
| E4 | GA4 `generate_lead` by landing page | Organic quote form events per page | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only; phone calls not recorded; not proof an enquiry reached the business |
| E5 | Backlink tool export | Linking domains for the two bathroom pages | 24 Nov 2026 | Tool's own index | Third-party estimate | Only the two bathroom pages reported; not every link |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1 with readiness and result observations | 20 Nov 2026 (results 19 Nov, Australia, Geelong, mobile) | Provisionally ready pack | Supplied | One observation per family; F4 has none; U1 not validated |
| E7 | Brightline SEO proposal | Three proposals: 30 suburb pages, `/services/` folder, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied | Treated as a proposal to assess, not as evidence of need |
| E8 | Owner's shower repair assets | 9 job photos (web permission on 6), warranty W-2, process notes, price range to be confirmed | 25 Nov 2026 | As described by Priya | Owner statement | W-2 text and photo permissions not seen; price range unconfirmed |
| E9 | Navigation (from crawl) | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Template details not seen |

**Not verified (needed, no evidence available):**

- Search Console URL Inspection for either bathroom page (Google's selected canonical, indexing state).
- Which three URLs redirect (E1), and whether any internal link passes through them.
- Outbound links on `/blog/bathroom-renovation-cost/` and the leaking-shower post (whether they already link to the service page or quote form).
- Customer permission to reuse the Belmont and Newtown photos on another page.
- The wording of warranty W-2 and the confirmed repair price range.
- Whether `/bathroom-renovation-geelong/` is used outside the site: Business Profile website field, ads, print, email signatures, directory listing.
- External links, per-URL query rows and enquiries for each of the 14 `/areas/` pages (E5 covers only the bathroom pages; E4 groups most pages as "all other pages").
- The text of the 40 AI questions (U1 is described, not supplied).
- Which page or source each phone enquiry came from.

## 3. URL inventory

All existing URLs below: 200, self-canonical, indexable, per E1 (Supplied). Performance is 25 Aug to 23 Nov 2026 (E2 clicks and impressions, E4 organic form events).

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator (F1, F5) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 form events; 6 linking domains (E5); 14 shower repair query clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (same role as above) | Same as F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; 3 form events; 2 linking domains (directory listing, 2023 tile supplier feature) | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 form events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose tiles for a bathroom (receives F4 queries) | Existing | 200, self-canonical, indexable | Not available in supplied notes | 11 clicks, 2,100 impressions from tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location | Bathroom renovation in a named suburb (F5) | Existing | 200, self-canonical, indexable | Footer list only | 19, 9 and 6 clicks; Torquay 1 form event; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location | Same as above | Existing | 200, self-canonical, indexable | Footer list only | 7 clicks combined; 91% to 96% similar to each other, differ mainly in suburb name | Supplied (similarity: Third-party estimate) |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Destination of `generate_lead` | Supplied |
| `/contact/` | Contact page | Conversion | Phone or contact | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |
| `/projects/` and 22 project posts | Projects | Proof | See completed work | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied (not assessed beyond links) |
| `/laundry-renovations/`, `/tiling/` | Service pages | Commercial or service | Laundry renovation; tiling | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied (outside KR-07; no change proposed) |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Intended: 200, self-canonical, indexable | Proposed: menu and 3 contextual links (section 8) | No page today; shower repair queries 1,350 impressions, 22 clicks landing on other pages | Proposed |
| 3 redirecting URLs | Unknown | Unknown | Unknown | Existing | Redirect (targets not supplied) | Unknown | Not available | Not verified |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 Hire a bathroom renovator, Geelong region | `/bathroom-renovations/` | Service | `/bathroom-renovation-geelong/` (same task; see A3). `/blog/bathroom-renovation-cost/` owns budgeting | Improve | Absorb the Belmont and Newtown project photos and captions; state the area served (Geelong, Bellarine, Surf Coast); link the shower repair sentence and the cost guide. Priya owns facts | Main menu, 41 existing links, plus footer and blog links repointed from A3 | 2 | A3 photos and permission; A5 for the shower link | High (F1 ready, E2, E3, E4) / High | Confirm photo permissions; record baseline (section 10) |
| A2 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Service | Existing `/areas/` pages (A10, A11) | Keep | Same page and work as A1. F5 is the F1 task with a place name; KR-07 restricts "one page per suburb"; the 19 Nov Torquay result showed main service pages (one observation) | As A1 | With A1 | A1 | Medium (one observation, provisionally ready) / High | Recheck one or two suburb results when A1 is released |
| A3 | F1 overlap: second bathroom page | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Service | Materially substitutable with A1 (section 7) | Consolidate | Move 2 project photos and any accurate unique text first; Tom implements 301 and link updates | Footer and 3 blog posts to be repointed to A1 | 3 | Off-site use check; photo permission; Priya's written approval | High / Medium (assets, external links and off-site use still to check) | Complete the pre-implementation checks in section 7 |
| A4 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/` owns hiring; this page owns budgeting before a quote | Keep | Page already draws 244 clicks and 5 form events; add routes in (L5) and confirm routes out (L6). Content review not in scope | `/blog/` only today; add L5 | 4 | Check onward links | High / Medium (content not seen) | Check whether the post links to `/bathroom-renovations/` and `/get-a-quote/` |
| A5 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovations); `/waterproofing/` (membranes for new work); leaking-shower post (diagnosis) | Create (conditional) | 6 permitted job photos, warranty W-2, process notes, price range once confirmed in writing (Priya) | Main menu (L3), L1, L2, L4 | 1 | Gate 4 conditions (section 5); Priya's written approval for page and menu | High (27 enquiries, 1,350 impressions, F3 ready) / High | Priya confirms price range and W-2 wording; content brief |
| A6 | F3 support: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/` owns booking the repair; this post owns diagnosis | Keep | Add a contextual link to A5 (L2) | 2 existing links; L2 out | With A5 | A5 live | Medium / High | Check its current onward links |
| A7 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Service | `/shower-repairs/` owns fixing an existing leaking shower | Keep | Add one link for readers who arrive with an existing leak (L4) | Main menu | With A5 | A5 live | Medium / High | None beyond L4 |
| A8 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (no new URL) | Guide | Business does not sell tiles; intent mixed between buying tiles and planning a renovation | Research first | Not assigned until research settles intent | Not planned | 6 | KR-07 result observation | Low (no observation, mixed intent) / Low | Bounded question in section 9 |
| A9 | U1 40 AI-generated questions | Not assigned | Not assigned | Likely A1, A4, A5 or A6 when a question is real | Research first | Questions not validated and not supplied | Not planned | 6 | Question list; validation | Low / Low | Bounded question in section 9 |
| A10 | F5 existing members with project content | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Location | `/bathroom-renovations/`; boundary is the local project work shown | Keep (provisional) | Each has 2 or 3 local project summaries; Torquay had 1 form event | Footer list | 5 | Area review (section 6) | Medium / Low | Review content for value beyond the suburb name |
| A11 | F5 existing near-duplicate members | 11 other `/areas/` pages | Location | `/bathroom-renovations/`; no distinct facts recorded | Research first | No action now. No noindex, deletion or redirect proposed from this plan | Footer list | 5 | Per-URL data (section 6) | Medium / Low | Collect per-URL evidence listed in section 6 |
| A12 | E7 proposal 1: 30 more suburb pages | None | Location | `/bathroom-renovations/` serves the task | Reject | Fails the set gate (section 6) | Not applicable | Not applicable | None | High / High | None |
| A13 | E7 proposal 2: move services into `/services/` | Existing URLs unchanged | Not applicable | Not applicable | Reject | No reader or business reason; would need redirects for stable pages with 41 internal links and 6 linking domains | Not applicable | Not applicable | None | High / High | None |
| A14 | E7 proposal 3: one post per AI question | None | Not applicable | Existing pages above | Reject | Fails gates 1 to 3 (section 5) | Not applicable | Not applicable | None | High / High | None |

**On the `/services/` folder (A13):** Google generally works out a site's structure from the links between pages, not from URL structure [G9]. Its starter guide says there is no need to reorganise a site for search alone, and keywords in the URL path have hardly any ranking effect beyond breadcrumbs [G14]. "Silos" are a planning model, not a Google requirement. Your service URLs are short, readable and stable; the new page follows the same pattern (`/shower-repairs/`).

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (A5) | **Pass.** 27 shower repair enquiries in 13 weeks (E3, Owner statement); 1,350 impressions and 22 clicks for repair queries with no matching page (E2); F3 ready, results showed repair businesses' service pages and a map pack (E6); business priority for May to August (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower book a repair without a renovation. Boundary: not full renovations (A1), not membranes for new work (A7), not diagnosis (A6) | **Pass (Inference, Medium).** Closest page `/bathroom-renovations/` has one sentence. A section there would sit inside a renovation sales page, and Priya reports callers nearly did not ring because they thought you only do full renovations (E3). Different price band ($300 to $900, unconfirmed) and urgency | **Conditional.** Available: process notes, 6 photos with written permission (use only these 6), warranty W-2 (E8). Waiting for: Priya's written price range; the W-2 wording checked against the document before any warranty claim is written; which repairs are offered (regrouting, resealing, leak fixes stated). Supplier: Priya | **Pass.** WordPress page builder route; Tom implements; Priya owns facts and approves; discovery via main menu and 3 contextual links; intended indexable and self-canonical; single page, no templated-set risk. Priya to name a yearly review of price and warranty wording | **Conditional pass.** Create once the gate 4 items are supplied and Priya approves in writing |
| 40 AI question posts (A14) | **Fail.** Labelled "candidates, not validated" and not checked against any data (E6 U1) | **Fail (not assessed per question).** No per-question task or boundary supplied | **Fail.** Most likely served by an answer or section on A1, A4, A5 or A6 | Not assessed | Not assessed | **Reject the one-post-each pattern.** The questions go to research (A9). Google says creating separate content for every search variation or fan-out query primarily to manipulate rankings or AI responses breaches its spam policies, and more pages does not make a site higher quality [G7]; AI-generated content must be fact-checked and reviewed before publishing [G8] |
| 30 new suburb pages (A12) | See section 6 | | | | | **Reject** (set gate) |

## 6. Page sets

**Set 1: proposed 30 new `/areas/` pages (E7 proposal 1). Result: does not pass; decision Reject.**

- **Purpose and boundaries:** fail. KR-07 F5 is the same task as F1 with a place name and says "Do not plan one page per suburb from this family" (E6). The one observed result showed Geelong renovators' main service pages and a map pack. No reason is recorded why a separate page per suburb helps a reader more than the main service page.
- **Template utility:** fail. The current template produced 11 pages 91% to 96% similar that differ mainly in the suburb name (E1, Third-party estimate). No browsing, decision help or local facts are proposed beyond the place name.
- **Member evidence:** fail. No verified local facts, projects or presence per proposed suburb. Nothing should be invented to fill them.
- **Discovery and search scope:** not assessed (no member list supplied).
- **Delivery and policy review:** fail. Google's doorway examples include pages targeted at specific cities or regions that funnel users to one page, and substantially similar pages closer to search results than a browseable hierarchy [G4]. Thirty more swapped-name pages match that pattern. Passing or failing this gate is an operating judgement, not a Google determination.
- **Useful alternative:** state the area served on `/bathroom-renovations/` (A1) and keep local project proof on project posts. Business Profile service areas are a local SEO question (section 9). Suburb pages do not justify Business Profiles.

**Set 2: existing 14 `/areas/` pages. Result: revise; existing members decided separately (A10, A11).**

- **Sample reviewed:** all 14 by crawl metrics and Search Console clicks only (E1, E2). No page content was read for this plan. Not reviewed: per-URL impressions, queries, external links, enquiries or the text of each page.
- **Findings:** each is linked only from the footer list. Three (Torquay, Ocean Grove, Highton) carry local project summaries and drew 34 of the 41 clicks and the only form event. The other 11 drew 7 clicks combined and are near-duplicates of each other.
- **Decision for existing members:** Keep the three provisionally (A10). Research first for the 11 (A11). This plan proposes no noindex, deletion or redirect for any existing member; the failed gate for new members is not evidence for removing existing ones.
- **Evidence needed for A11 before any treatment:** per-URL Search Console query rows and impressions for 13 weeks plus the same period last year; external links per URL; any form events or calls traced to each; whether Priya has genuine, permitted project work in each suburb. Options to evaluate afterwards, each with its own record: improve a member with genuine local projects, or consolidate it into `/bathroom-renovations/` with the full section 7 record and a technical redirect plan. A blind bulk redirect to the home page or a broad page is ruled out [G15].

## 7. Overlap and consolidation

**H1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`. Decision: Consolidate (A3), with pre-implementation checks.**

Evidence for substitutability: same task and family (F1, E6), same offer, audience and market (the business is in Geelong); both attributed for "bathroom renovations geelong" and "bathroom renovators geelong", the Geelong page on 23 of 91 days (E2); 82% text similarity (E1, a lead only). Evidence against: two project photos found on no other page; links from 2 external domains; 3 form events. Each of these can be kept on the destination or carried by a redirect, so none establishes a different task.

Destination choice: `/bathroom-renovations/` already has the menu position, 41 internal links, 6 linking domains, 612 clicks and 19 form events. Moving the other way would change a stable, better-linked URL for no reader benefit.

```text
Source and destination URLs:
  https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history):
  Same task F1 (E6); same offer, audience and market (CR-11); both shown for the same two queries, source on 23 of 91 days (E2); 82% similar (E1, Third-party estimate)
Useful differences and how each is kept on the destination:
  Belmont ensuite and Newtown family bathroom photos with captions: add to /bathroom-renovations/ (or to the matching project posts, linked from it) before the redirect.
  The 18% of differing text: content steps review it and keep only accurate, useful facts.
Comparable performance by URL, with periods and limits (25 Aug to 23 Nov 2026; E2 top 1,000 rows; E4 organic form events only):
  Source: 96 clicks, 6,900 impressions, 3 form events. Destination: 612 clicks, 21,400 impressions, 19 form events.
  These are not to be added into one expected total; any combined figure is a scenario.
Links, enquiry paths and conversion dependencies:
  Internal: footer "Geelong bathrooms" (every page), 3 blog posts.
  External: Geelong trades directory listing, 2023 tile supplier project feature (E5). Ask the directory to update its link to the destination; the redirect carries the rest.
  Off-site use (Business Profile website field, ads, print, quotes, email signatures): Not verified. Priya to check before approval.
Content and assets to move, with permissions:
  2 project photos and captions. Customer permission for reuse on another page: Not verified. Priya to confirm.
Redirect and reference map:
  301 (server-side, permanent) source to destination, written and implemented by Tom.
  Footer "Geelong bathrooms": remove (the menu already links the destination) or repoint to the destination. Navigation change, needs approval.
  3 blog post links: repoint directly to the destination.
  XML sitemap: remove the source URL.
  Check that none of the 3 existing redirects points to the source (avoid chains) and that no canonical or structured data references the source.
Approvals needed and who gives them:
  Priya Nair, in writing: redirect, content change on /bathroom-renovations/, footer change, blog link edits. Not covered by CP-3.
Backup and recovery:
  Export or back up the source page and its media before the change. If the destination fails acceptance, remove the redirect and restore the source from backup. The rollback is a safeguard, not a reason for a temporary redirect.
Production acceptance check:
  Source returns a single 301 to the destination; destination returns 200, self-canonical, indexable; photos and captions visible on mobile; footer and the 3 blog posts link directly to the destination; sitemap updated; quote form submits and generate_lead records on the destination.
Outcome measure and review trigger:
  Search Console rows for the two shared queries by URL; destination clicks and impressions against the baseline of both URLs, labelled as a two-period comparison; form events and renovation quote requests (E3). Review after a comparable 13-week period, and against the same weeks of the previous year where available.
```

Keep the redirect in place for as long as possible, generally at least a year [G6, G15]. Google treats redirects and canonicals as strong signals but may still choose its own canonical [G5]; confirm with URL Inspection after release (currently Not verified).

**H2: the 11 near-duplicate `/areas/` pages against each other and `/bathroom-renovations/`.** Undecided: Research first (A11). The comparison lacks per-URL queries, external links and enquiries, so no consolidation record can be completed yet.

**H3: shower repair queries landing on `/bathroom-renovations/` and the leaking-shower post.** Not an overlap problem. It shows a missing page for a separate task (A5).

**H4: `/waterproofing/` and shower repair.** Same subject area, different task (new-build membranes versus repairing an existing shower). Keep both; one cross-link (L4).

**H5: `/blog/bathroom-renovation-cost/` and `/bathroom-renovations/`.** Different tasks (budgeting versus hiring). Keep both and connect them (L5, L6).

Check coverage: the overlaps above, from E1, E2 and E6. Laundry, tiling and project pages were not checked for overlap.

## 8. Internal links and navigation

All links: crawlable `<a href>` to the canonical URL, descriptive anchor in a sentence that says why to follow it [G3, G5]. Anchors below are suggestions for the content steps; final wording follows the page copy. No link quotas or repeated exact-match anchors.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link "fix leaking showers" in that sentence | Repair callers see a repair option, not only renovations (E3) | One page | A5 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the diagnosis steps | e.g. "book a shower leak repair, regrout or reseal" | Next step after confirming a leak | One page | A5 live | Tom; Priya approves | Proposed |
| L3 | Main menu | `/shower-repairs/` | New item "Shower Repairs", next to Bathroom Renovations | Menu label | Shows on every page that repairs are offered | Every page (site template) | A5 live and verified | Tom; Priya approves | Proposed |
| L4 | `/waterproofing/` | `/shower-repairs/` | Near the intro | e.g. "If an existing shower is leaking, see shower repairs" | Routes homeowners away from a builder-focused page | One page | A5 live | Tom; Priya approves | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where price or budget is discussed | e.g. "bathroom renovation cost guide" | Budget before requesting a quote; adds a route to a depth-4 page that already draws enquiries | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the guide | e.g. "our bathroom renovations" and "request a quote" | Next step after budgeting | One page | Check whether these links already exist (Not verified) | Tom; Priya approves | Proposed (conditional on check) |
| L7 | Footer (site-wide) | `/bathroom-renovations/` or removed | "Geelong bathrooms" item | Remove, or repoint with a clear label | Removes a route to a duplicate page | Every page | A3 approved | Tom; Priya approves | Proposed |
| L8 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing links | Keep the existing anchor if accurate | Direct link, no redirect hop | 3 pages | A3 approved | Tom; Priya approves | Proposed |
| L9 | `/shower-repairs/` (new) | `/contact/` or phone, and `/get-a-quote/` | In the page | Click-to-call phone number and enquiry link | 21 of 27 repair enquiries were phone calls (E3) | One page | A5 | Content steps; Tom | Proposed |

**Navigation changes:** add "Shower Repairs" to the main menu (L3); remove or repoint footer "Geelong bathrooms" (L7). Leave the footer "Areas we service" list unchanged until A11 is decided. Menu changes need Priya's written approval (CP-3). After release, check the rendered menu on mobile and desktop uses real `<a href>` links.

**Redirect hops:** if any internal link points to one of the 3 redirecting URLs (Not verified), repoint it to the final URL. Whether CP-3's "fixing bugs in existing pages" covers this is for Priya to confirm; otherwise it needs written approval.

## 9. Build order, approvals and handoffs

Short reasoned queue (no score needed for this backlog):

| Order | Action | Reason | Approval | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- |
| 1 | Collect gate and record inputs: price range in writing, W-2 wording, photo permissions (6 repair photos, 2 Geelong-page photos), off-site use of the Geelong URL, the 3 redirect targets, onward links on the cost and leak posts | Unblocks A5 and A3; no live change | None (no site change) | Inputs recorded with dates | Proposed |
| 2 | Priya approves action IDs A1, A3, A5, L1 to L9 in writing | CP-3 covers none of these (new page, redirect, menu and content changes) | Priya Nair, written | Approval names IDs and date | Awaiting approval |
| 3 | A5 `/shower-repairs/`: brief, draft, build, then L1 to L4, L9 | Strongest unmet task with direct enquiry evidence and a seasonal priority; aim to have it released and technically verified well before May so there is time to check it. No timing promise for how Search treats it | Priya, written | 200, self-canonical, indexable; menu link renders as `<a href>`; photos are the 6 permitted; price and warranty text match Priya's written confirmation and W-2; phone and form work on mobile | Proposed |
| 4 | A1 then A3: move photos and useful text to `/bathroom-renovations/`, then L7, L8, sitemap and 301 | Destination must hold the useful content before the redirect goes live | Priya, written | Section 7 acceptance check | Proposed |
| 5 | L5, L6 cost guide routes | Low effort, supported by 244 clicks and 5 form events on a weakly linked page | Priya, written | Links present, 200 destinations | Proposed |
| 6 | Research A8, A9, A11 | Decisions depend on evidence not yet available | None for research | Research outputs recorded | Proposed |
| 7 | Review outcomes before any expansion | Learn before expanding | Not applicable | Section 10 | Proposed |

Recovery for shared changes: the menu (L3) and footer (L7) change every page; take a backup or note the prior menu configuration so Tom can revert it. For A3, see the section 7 backup and recovery.

```text
To the content steps:
  A5 /shower-repairs/ (Proposed): service page; F3; homeowners in Geelong, Bellarine and Surf Coast with a leaking or mouldy shower, often urgent; boundary: not full renovations (/bathroom-renovations/), not new-build membranes (/waterproofing/), not diagnosis (leak post); owned topics: regrouting, resealing, leak repair, process, warranty, price range, booking; excluded: renovation pricing, tile sales; contribution: 6 permitted photos, W-2 (verify wording), process notes, price range in writing (Priya); links in L1 to L4, out L9; status: Create, conditional, awaiting approval.
  A1 /bathroom-renovations/: Improve scope only: add the two Geelong-page project photos and any accurate unique text, state the area served, link L1 and L5; no change to its role; awaiting approval.
To the technical work (Tom Becker):
  A3 redirect and reference map (section 7); identify the 3 existing redirects and any internal links through them; post-release URL Inspection for /bathroom-renovations/ and /shower-repairs/; rendered menu check.
To keyword research (KR-07 consultant):
  A8 F4: observe results for "porcelain vs ceramic tiles" and close variants (Australia, Geelong, mobile and desktop, dated). Are results retailer product guides or renovation planning guides? Does a tiling and renovation business without tile sales have a useful role? If yes, which existing URL (likely /blog/choosing-bathroom-tiles/) serves it.
  A9 U1: supply the 40 questions; check each against E2 query rows, the E3 enquiry log and customer calls; group survivors by task and map each to A1, A4, A5 or A6, or mark it unsupported.
  A11: per-URL evidence for the 11 /areas/ pages listed in section 6.
To schema review:
  /shower-repairs/ once live: whether Service markup accurately describes it; no self-serving review stars.
To local SEO:
  Map packs appeared for F1, F3 and F5 (E6). Check Business Profile services include shower repair and that service areas match Geelong, Bellarine and Surf Coast. Town pages do not justify extra profiles.
To measurement:
  Phone calls (21 of 27 repair enquiries) are not attributed to pages. Decide how the enquiry log records service type and how the caller found the business.
```

## 10. Open items, measurement and review

**Open items and who resolves them**

- Repair price range in writing, W-2 wording, photo permissions: Priya.
- Off-site use of `/bathroom-renovation-geelong/` (Business Profile, ads, print, directory): Priya.
- The 3 redirecting URLs and onward links on the cost and leak posts: Tom.
- F4 intent, U1 validation, per-URL `/areas/` evidence: keyword research.
- Whether `/get-a-quote/` suits small repair enquiries (for example, a job-type choice): Priya and the content steps.

**What would change a decision**

- A3: evidence that the Geelong URL is printed, in ads or in the Business Profile would not stop the merge, but it adds references to update and may change timing. Evidence that it serves a distinct audience or offer would move it to Differentiate.
- A5: if Priya cannot confirm a price range or warranty terms, the page can still go ahead without those claims; it does not proceed with unconfirmed figures.
- A10 and A11: genuine local project work could support improving a member; no distinct value would support consolidating it, with its own record.
- A8: results dominated by tile retailers would point to Reject or Keep the existing post unchanged.

**Baseline (25 Aug to 23 Nov 2026; E2 web search, Australia, all devices, top 1,000 rows; E4 organic, Australia/Melbourne; E3 all sources)**

| Task or URL | Search Console | Form events (GA4 organic) | Enquiry log |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | 48 renovation quote requests across all pages and sources (31 form, 17 phone) |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions; shown for the two shared queries on 23 of 91 days | 3 | Included above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | Not attributed |
| Shower repair queries (F3) | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak post) | Not available by task | 27 enquiries (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1 | Not attributed |

**Outcome measures:** shower repair query rows by URL; clicks to `/shower-repairs/`; form events on it; shower repair enquiries in the log, split phone and form, with how the caller found you. For A3, the shared queries by URL and renovation quote requests.

**Seasonality:** the baseline is late winter to spring; Priya's target is May to August. Compare May to August 2027 with May to August 2026 from the enquiry log (and Search Console if retained), not with this baseline alone. Other explanations to check before crediting the page: demand and weather, competitors, Business Profile changes, result layout, and measurement changes.

**Review trigger:** after release is technically verified, review once a comparable period of data exists (at least one 13-week period, and the May to August season). No universal waiting period applies.

**Outcome confidence:** Low for all actions before release. This plan makes no ranking, traffic, indexing or timing promise.
