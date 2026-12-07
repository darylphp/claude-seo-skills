# Larkspur Tile & Stone: architecture plan for service, cost and area pages

## 1. Status and decision summary

**Status: Ready for review: Architecture plan**

Priya, the short answer: you need one new page, a shower repairs page, and you should fix the pages you already have rather than add many more. Fold `/bathroom-renovation-geelong/` into `/bathroom-renovations/` (they do the same job for the same customers), give the cost guide better links, and leave the rest of the service pages where they are. I recommend against all three of Brightline's proposals and against one page per keyword: the 200 keywords come down to about seven customer tasks, and nearly every task already has a page.

**Why you have two bathroom renovation pages:** the case record shows Brightline SEO created `/bathroom-renovation-geelong/` in 2023. The evidence does not record why. What it does show is that the page covers the same task as `/bathroom-renovations/` with "Geelong" added. The crawler rates its text 82% similar, and Google showed the Geelong page instead of the main page on 23 of 91 days for the same Geelong queries (E1, E2).

**What changes first:** secure the facts for a shower repairs page and publish it, with a main menu item and three contextual links, so that it is released and checked well before the May to August period you want to fill. This is the only Create in the plan. It passes with conditions: your written price range, a named owner for upkeep, and your written approval.

**What is not worth doing:** 30 more suburb pages, moving services into `/services/`, 40 single-question posts, and one page per keyword. Each fails on reader value, on Google's published spam guidance or both, and each would add pages to maintain without a task they serve that the current pages cannot.

- **Site and scope:** `https://larkspurtiling.example/`: the bathroom, shower repair, laundry, tiling and waterproofing service pages; the related blog posts; the 14 `/areas/` pages; and the four proposals in the request.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** I opened no page, account or report myself. Every page observation comes from the crawl export and data exports you supplied (E1 to E9). Google's selected canonical, indexing state and phone-call sources were not available.

**Decisions (14):** Keep 6 (two of them provisional) · Improve 1 · Consolidate 1 · Create 1 (conditional) · Research first 2 · Reject 4 · Differentiate 0 · Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovations and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). **Does not** sell tiles or supply materials to the public (CR-11, owner statement).
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.
- **Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS:** WordPress with a page builder. About 97 published pages.
- **People:** Priya Nair (owner) approves all changes. Tom Becker, Westshore Digital (freelance developer, administrator access) implements.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, site, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages at 200, all self-canonical and indexable, 3 redirects; links, similarity, assets per page | 24 Nov 2026 | Sitemap and home page seeds, JavaScript rendering, smartphone agent | Supplied; similarity scores are a third-party estimate | Misses URLs not in the sitemap and not linked; cannot show Google's processing or whether pages share a task |
| E2 | Search Console Performance | Clicks, impressions and query-to-URL rows for the pages in scope | 25 Nov 2026 | Web, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; no sessions or enquiries; withheld queries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); repair price note | 25 Nov 2026 | Same 13 weeks | Supplied; price note is an owner statement | No landing page or search source per enquiry |
| E4 | GA4 `generate_lead` by landing page | Organic quote form events per page | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Recorded events, not received enquiries; no phone calls |
| E5 | Backlink export | 2 linking domains to the Geelong page, 6 to the main bathroom page | 24 Nov 2026 | Tool's index; excerpt covers these two URLs | Third-party estimate | Not every link; nothing supplied for other URLs |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | "Provisionally ready" overall; F4 has no result observation; U1 unvalidated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI question posts | 12 Sep 2026 | Proposal only | Supplied | A proposal, not evidence of need |
| E8 | Owner's shower repair assets | Photos from 9 jobs (permission on 6), warranty W-2, process notes; price range to be confirmed in writing | 25 Nov 2026 | Repair service | Owner statement | W-2 text not seen; price not yet confirmed |
| E9 | Navigation from the crawl | Main menu and footer links | 24 Nov 2026 | Rendered template | Supplied | Mobile menu behaviour not separately reported |
| KX | Keyword export, 200 rows | Keyword strings with monthly volumes | 24 Nov 2026 | Third-party tool, Australia | Third-party estimate | Estimates only; see the appendix on reliability |
| G-refs | Google guidance G3 to G15 | Paraphrased from the skill's source register | Register checks 27 Nov 2026 | Google Search Central pages | Supplied (register) | Not re-opened for this plan; recheck before a consequential change |

**Not verified**, because no evidence for them was supplied:

- Google's selected canonical and indexing state for both bathroom pages (needs Search Console URL Inspection).
- The text of `/blog/bathroom-renovation-cost/`, the leaking shower post, `/waterproofing/` and the `/areas/` pages beyond what the crawl summary reports, including whether the cost guide already links to the quote page.
- What is in the 18% of `/bathroom-renovation-geelong/` that the crawler did not rate as similar.
- Whether anything outside the site points at `/bathroom-renovation-geelong/`: the Google Business Profile website field, ads, print material, or listings you control.
- Customer permission for the Belmont and Newtown photos on the Geelong page.
- External links to any `/areas/` page (E5 reports only the two bathroom URLs).
- Which pages phone callers saw before ringing.
- What the 3 redirects in the crawl are and whether internal links point at them.

## 3. URL inventory

Only the URLs in scope. All rows are from E1, E2, E4, E5 and E9 (Supplied); none were opened for this plan. Performance covers 25 Aug to 23 Nov 2026.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a renovator for a full bathroom renovation | Existing | 200, self-canonical, indexable | Main menu; 41 internal links; 6 linking domains | 612 clicks, 21,400 impressions; 19 form events; also landed 14 shower repair clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicates the above) | Same as above, with "Geelong" | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; 2 linking domains | 96 clicks, 6,900 impressions; 3 form events; shown for shared queries on 23 of 91 days | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes | Existing | 200, self-canonical, indexable | 1 internal link (from `/blog/`); crawl depth 4 | 244 clicks, 18,200 impressions; 5 form events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | Landed 8 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles | Existing | 200, self-canonical, indexable | Not reported | 11 clicks, 2,100 impressions on tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not reported in E2 | Supplied |
| `/laundry-renovations/` | Service page | Commercial or service | Hire a renovator for a laundry | Existing | 200, self-canonical, indexable | Main menu | Not reported in E2 | Supplied |
| `/tiling/` | Service page | Commercial or service | Hire a tiler for floor and wall tiling | Existing | 200, self-canonical, indexable | Main menu | Not reported in E2 | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (with 2 or 3 project summaries and photos each) | Bathroom renovation in that town | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | Torquay 19 clicks, 1 form event; Ocean Grove 9; Highton 6 | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location in name; 91% to 96% similar to each other, differing mainly in the suburb name | Same as `/bathroom-renovations/` | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; form events within "all other pages 3" | Supplied; similarity is a third-party estimate |
| `/projects/` and 22 project posts | Project template | Proof | See completed work | Existing | 200 (per crawl totals) | Main menu | Not reported | Supplied |
| `/get-a-quote/`, `/contact/` | Form, contact | Conversion | Request a quote, call | Existing | 200 (per crawl totals) | Main menu | Not reported by page | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating | **Proposed** | Not applicable | None yet | Not available (no page) | Inference |

Shower repair demand with no dedicated page: shower repair queries had 1,350 impressions and 22 clicks, landing on `/bathroom-renovations/` (14) and the leaking shower post (8) (E2). The only coverage is the sentence "We also fix leaking showers." on `/bathroom-renovations/` (E1).

## 4. Task-to-URL map

Confidence is given as task / decision. Outcome confidence is in section 10.

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 bathroom renovation services, Geelong; F5 suburb plus bathroom renovation (same task with a place name) | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/` (same job, see A2); boundary against `/shower-repairs/`: full renovations, not repairs | Improve (restrained): take in the two captioned project photos from A2, add a short factual statement of the area served (Geelong, Bellarine, Surf Coast) with links to relevant projects, and link to the cost guide and shower repairs. No rewrite of a page that already performs well [G11] | Priya (service area, project facts); photo permissions from Priya | Main menu (existing); footer and 3 blog posts after A2; cost guide (L6) | 4 | A2 record; Priya's approval | High (E2, E3, E6 F1 ready) / High | Confirm photo permissions; record baseline before changes |
| A2 | F1 overlap | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | None after merge | Substitutable with A1: same task, audience, offer and queries (section 7) | Consolidate | Priya (external dependencies, photo permissions); Tom (redirect, link updates) | Not applicable after merge | 4 | Section 7 record items marked Not verified; Priya's written approval | High / Medium (two pre-release checks open) | GBP and other outside references; URL Inspection on both URLs |
| A3 | F2 bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: the guide sets a budget, the service page helps a buyer choose a renovator and ask for a quote | Keep (add routes in and out, L5 and L6; URL unchanged) | Priya (any cost figures stay owner-approved) | `/blog/` (existing); `/bathroom-renovations/` (L5) | 2 | Priya's approval for link edits | High (E2 244 clicks, 5 form events; E6 F2 ready) / Medium (page text not inspected) | Check the guide's current links to the quote page and service page |
| A4 | F3 shower repair and regrouting | **Proposed** `/shower-repairs/` | Commercial or service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes for new bathrooms and builders); leaking shower post (diagnosis, not hiring) | Create (conditional, section 5) | Priya: written price range, W-2 terms, choice of the 6 permitted photos, process notes, upkeep owner | Main menu (L4); `/bathroom-renovations/` (L1); leaking shower post (L2); `/waterproofing/` (L3) | 1 | Gate 4 and 5 conditions; Priya's written approval for page and menu | High (E2, E3, E6 F3 ready) / High | Priya's written price range and named upkeep owner |
| A5 | F4 porcelain versus ceramic tiles; also the "bathroom tiles" rows in the keyword export | `/blog/choosing-bathroom-tiles/` (unchanged meanwhile) | Guide | `/tiling/` (hire a tiler); the business does not sell tiles | Research first | Keyword research | Not applicable | 6 | KR-07 result observation for F4 | Low (mixed intent between buying tiles and planning a renovation; no result observation) / Low | Bounded question in section 9 |
| A6 | U1: 40 AI-generated questions | Not assigned | Not applicable | Possibly sections in A3, A4 or existing guides | Research first | Keyword research, checked against E3 enquiries and E2 query rows | Not applicable | 6 | Validation | Low ("candidates, not validated") / Low | Bounded question in section 9 |
| A7 | 11 near-identical `/areas/` pages | Existing URLs, unchanged for now | Location (in name only) | `/bathroom-renovations/`: same task with the suburb name swapped (E1 similarity, E6 F5) | Keep (provisional) pending the overlap review in section 7 | Priya; Tom for per-page data | Footer (existing) | 5 | Per-URL evidence listed in section 7 | Medium / Low | Per-URL review before any change |
| A8 | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Existing URLs, unchanged for now | Location with project proof | `/bathroom-renovations/` and `/projects/` | Keep (provisional) | Priya (project facts) | Footer (existing) | 5 | Same review as A7 | Medium / Medium | Compare their project summaries with `/projects/` |
| A9 | Brightline 1: 30 more suburb pages | None | Not applicable | `/bathroom-renovations/` | Reject (set gate fails, section 6) | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A10 | Brightline 3: 40 AI questions as one post each | None | Not applicable | Existing guides and service pages | Reject (pages per fan-out question [G7]; unvalidated; scaled content risk [G4, G8]). Validated questions go to A6 | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A11 | Brightline 2: move all services into `/services/` | Current URLs stay | Not applicable | Not applicable | Reject (section 9 reasons) | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A12 | One page per keyword (200-row export) | The URLs in A1, A3, A4, A13, A14, A15 and A5 | Not applicable | See appendix | Reject: the 200 rows map to about seven tasks, not 200 [G7] | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A13 | Laundry renovation (14 export rows) | `/laundry-renovations/` | Commercial or service | `/bathroom-renovations/` (different room and job) | Keep | Not applicable | Main menu (existing) | Not applicable | None | Medium (keyword tool only; no KR-07 family) / Medium | Add to a later research pass if laundry work becomes a priority |
| A14 | Floor tiling and "tiler" (28 export rows) | `/tiling/` | Commercial or service | `/bathroom-renovations/` (tiling as part of a renovation) | Keep | Not applicable | Main menu (existing) | Not applicable | None | Medium / Medium | As A13 |
| A15 | Waterproofing (14 export rows) | `/waterproofing/` | Commercial or service | `/shower-repairs/`: membranes before tiling, not fixing an existing leaking shower | Keep (one cross-link once A4 exists, L3) | Not applicable | Main menu (existing) | 3 | A4 | Medium / Medium | Watch whether "waterproofing" queries come from people with leaking showers |

Ensuite and small bathroom renovation rows (23 in the export) map to `/bathroom-renovations/` under A1. A separate page for either needs a distinct task shown by research or enquiries, which the evidence does not show.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| A4 `/shower-repairs/` (Proposed) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions with no dedicated page (E2); F3 ready, results show repair businesses' service pages and a map pack (E6). Business fit: an offered service that fills winter gaps (CR-11, E3) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it fixed without renovating, and call or request a quote. Boundaries: not a renovation (A1), not membranes for new work (A15), not diagnosis only (leaking shower post) | **Pass.** Nearest page `/bathroom-renovations/` holds one sentence on leaking showers. A section there would keep a $300 to $900 urgent repair inside a renovation sales page, and callers say they "nearly didn't ring because they thought we only do full renovations" (E3). The renovation page's job is different | **Conditional.** Available: process notes, warranty W-2, photos from 6 jobs with written web permission (E8). Waiting for: Priya's written price range (E8 says she will confirm before publishing); the W-2 wording to be checked against the claims made. Use only the 6 permitted job photos | **Conditional.** WordPress page builder route exists; Tom implements; discovery through the main menu and L1 to L3; intended to be indexable and self-canonical. Waiting for: Priya's written approval for the new page and menu item (CP-3 does not cover these) and a named person to keep prices and warranty terms current. Policy risk: low, one service page for an offered service | **Create, conditional** on the four named items, all supplied by Priya |
| A9 30 more suburb pages | **Fail.** F5 is the same task as F1, and KR-07 says "Do not plan one page per suburb" (E6); results showed main service pages and a map pack | **Fail.** No job distinct from `/bathroom-renovations/` | **Fail.** `/bathroom-renovations/` serves the task (A1) | **Fail.** No verified suburb-specific facts, projects or presence supplied | **Fail.** 30 more pages with footer-only routes and no owner for suburb facts | **Reject** |
| A10 40 single-question posts | **Fail.** U1 is "candidates, not validated" (E6) | **Not shown** | **Fail.** Not tested against existing guides | **Fail.** No evidence per question | **Fail.** 40 posts to fact-check and maintain [G8] | **Reject** |
| A12 One page per keyword | **Fail** as distinct needs: the rows are wording variants of about seven tasks (appendix) | **Fail** | **Fail.** Six of the seven tasks already have a page | **Fail** | **Fail** | **Reject** |

A failed gate here is a decision not to build. It is not a reason to remove, noindex or redirect any existing page.

## 6. Page sets

**Proposed: 30 more `/areas/` suburb pages (A9). Result: fail.**

- **Purpose and boundaries:** fail. The task is hiring a bathroom renovator, served by `/bathroom-renovations/`. No reason was given why 30 separate destinations would help readers more than one page that states the area served.
- **Template utility:** fail. On the evidence of the existing set, the template mostly swaps the suburb name: 11 of 14 current pages are rated 91% to 96% similar (E1, third-party estimate).
- **Member evidence:** fail. No suburb-specific projects, facts or presence were supplied for any of the 30. The business has one Geelong base (CR-11); nothing may be invented to fill the pages.
- **Discovery and search scope:** fail. The existing members are reached only from a footer list, and the 11 template-only pages drew 7 clicks combined in 13 weeks (E2).
- **Delivery and policy review:** fail. Google describes pages aimed at specific cities that funnel users to one page, and substantially similar pages, as doorway examples, and describes pages generated mainly to rank as scaled content abuse [G4]. The proposal matches that pattern. This is an assessment of a proposal against Google's examples, not a finding by Google.

**Existing: the 14 `/areas/` pages (A7, A8). Result: no change now; review.** This is kept apart from the rejection above. Rejecting new members says nothing about removing existing ones, which needs per-URL evidence. Sample and limits: the crawl similarity covers all 14; I reviewed no page text; external links and per-page form events for 13 of them are not available.

## 7. Overlap and consolidation

### Overlap 1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/` (A2): Consolidate

| Factor | `/bathroom-renovations/` | `/bathroom-renovation-geelong/` | Reading |
| --- | --- | --- | --- |
| Task and page type | Hire a renovator; service page | Same; service page | Same (E6 F1 lists both for one task) |
| Audience, locale, offer | Geelong region homeowners; full renovations | Same | Same. The whole service area centres on Geelong, so "Geelong" does not mark a separate market (Inference from CR-11) |
| Unique assets | Not reported | Two captioned project photos (Belmont ensuite, Newtown family bathroom) found on no other page | Move to the destination |
| Query history | Shown for "bathroom renovations geelong" and "bathroom renovators geelong" | Shown for the same queries on 23 of 91 days | Google alternated between them for one task |
| Performance | 612 clicks, 21,400 impressions, 19 form events | 96 clicks, 6,900 impressions, 3 form events | Kept per URL, not added together |
| External links | 6 domains | 2 domains: a Geelong trades directory and a 2023 tile supplier feature | Preserve with a permanent redirect; ask the directory to update its link |
| Internal routes | Main menu, 41 links | Footer (every page), 3 blog posts | Repoint or remove |
| Similarity | 82% (third-party estimate) | | A lead, not proof on its own |

Evidence against substitutability: the photos and possibly some text in the unmatched 18% (Not verified). Both can be moved. Nothing suggests a separate reader task.

**Consolidation record**

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence: same task in KR-07 F1 (E6); same audience, area and offer (CR-11); both shown for the same Geelong queries, the source on 23 of 91 days (E2); 82% text similarity (E1, third-party estimate)
Useful differences and how each is kept: two captioned project photos (Belmont ensuite, Newtown family bathroom) added to the destination and, if they are not already there, to /projects/; any unique text in the unmatched 18% reviewed and kept only if accurate (Not verified)
Comparable performance by URL: 25 Aug to 23 Nov 2026. Source: 96 clicks, 6,900 impressions, 3 generate_lead events. Destination: 612 clicks, 21,400 impressions, 19 events. Limits: top 1,000 rows, GA4 organic events only, no phone data by page
Links, enquiry paths and conversion dependencies: source has a sitewide footer link "Geelong bathrooms", 3 blog post links, 2 linking domains. GBP website field, ads, print or QR codes pointing at the source: Not verified (question for Priya)
Content and assets to move, with permissions: the two photos and captions. Customer permission for continued web use: Not verified (question for Priya)
Redirect and reference map (draft for developer review, assuming a WordPress redirect plugin or server rule set by Tom):
  301 /bathroom-renovation-geelong/ to /bathroom-renovations/ (single hop)
  Footer "Geelong bathrooms": remove (the main menu already links to Bathroom Renovations) or repoint to /bathroom-renovations/, Priya's choice
  3 blog posts: change links to /bathroom-renovations/
  XML sitemap: drop the source URL
  Structured data or canonical references to the source: Not verified; check during release
  Hreflang: none on this site
  External: ask the Geelong trades directory to update the listing URL if Priya controls it
Approvals needed: Priya's written approval for the content move, link edits, footer change and redirect. CP-3 does not cover redirects or content changes
Backup and recovery: export the source page and its page-builder layout before change; if release checks fail, restore the page and remove the redirect while the defect is fixed. Recovery is not a reason to use a temporary redirect
Production acceptance check: source returns one 301 to the destination; destination returns 200, self-canonical and indexable; photos and captions render on mobile; a fresh crawl finds no internal links to the source; sitemap excludes the source; quote form submits from the destination
Outcome measure and review trigger: destination's query set and form events against the baseline of both URLs for a comparable 13-week period, labelled as a two-period comparison, not proof of cause. Keep the redirect for at least a year, preferably indefinitely [G15]
```

The two open items (outside references and photo permission) must be closed before release. If an outside campaign depends on the source URL, the redirect still serves it, but the campaign owner should know.

### Overlap 2: the 11 template-only `/areas/` pages and `/bathroom-renovations/` (A7): Keep provisionally

Hypothesis: these pages serve the same task as `/bathroom-renovations/` with a suburb name swapped, which matches a pattern Google gives as a doorway example [G4]. Evidence for: 91% to 96% similarity, differences mainly in the suburb name (E1); 7 clicks combined in 13 weeks (E2); F5 restriction and result observation (E6). Evidence missing: page text reviewed by a person, external links per page, per-page form events, any GBP or listing references. The similarity score is a third-party estimate, so the evidence is too thin for a merge decision today.

Next check (Tom and Priya, after A4 and A2 are released): for each of the 11, collect external links, 12 months of Search Console clicks by page, form events, and any outside references; and decide whether verified local project proof exists for that suburb. Then evaluate per URL: improve with genuine local projects, or consolidate into `/bathroom-renovations/` (which by then states the area served) with a full record per URL. No noindex, deletion or bulk redirect is proposed.

The three pages with project summaries (A8) have some distinct content and most of the area clicks. Keep them; in the same review, check whether their projects are also on `/projects/`.

### No overlap found

`/blog/bathroom-renovation-cost/` and `/bathroom-renovations/` share cost queries but serve different tasks (budgeting versus hiring). Differentiation is handled by links, not a merge. The check covered E1, E2 and E6 only.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Replace the sentence "We also fix leaking showers." with a short linked sentence | e.g. "shower repairs" in a sentence saying you fix leaking showers without a full renovation | Repair seekers landing here (14 clicks, E2) reach the right service | One page | A4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | In the body where the post concludes the shower is leaking | e.g. "book a leaking shower repair" | Next step after diagnosis | One page | A4 live | Tom; Priya approves | Proposed |
| L3 | `/waterproofing/` | `/shower-repairs/` | Near the page introduction | e.g. "fixing a leaking existing shower" | Sends repair seekers away from a new-build service | One page | A4 live | Tom; Priya approves | Proposed |
| L4 | Main menu | `/shower-repairs/` | New item "Shower Repairs", after Bathroom Renovations | Menu label | Answers callers who thought you only renovate (E3) | Every page | A4 live | Tom; Priya approves | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | In or near any pricing or budget mention | e.g. "what a bathroom renovation costs in Geelong" | Budget question answered before quoting; guide currently has one link in at depth 4 | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the cost explanation | e.g. "get a quote for your bathroom" | Budget set, next step is a quote (5 form events from this page) | One page | Check current links first (Not verified) | Tom; Priya approves | Proposed |
| L7 | Footer and 3 blog posts | `/bathroom-renovations/` (or footer link removed) | Existing positions | Existing anchors | Avoid links through a redirect | Every page (footer); 3 posts | A2 approval | Tom; Priya approves | Proposed |
| L8 | `/shower-repairs/` | `/get-a-quote/`, phone number, leaking shower post, `/bathroom-renovations/` | Within the new page | Call or quote; "when a repair is not enough" | Onward routes from the new page | One page | A4 | Content steps; Tom | Proposed |

All links must be crawlable `<a href>` links to the final canonical URL, with descriptive anchors in context, checked on the rendered mobile page [G3, G5]. No quotas or all-to-all blocks. The footer "Areas we service" list stays as it is until the section 7 review.

**Navigation change:** add "Shower Repairs" to the main menu after "Bathroom Renovations" (L4); remove or repoint the footer "Geelong bathrooms" link (L7). Both need Priya's written approval.

## 9. Build order, approvals and handoffs

**Existing authorisation:** no action in this plan falls within CP-3 (updates, security patches, bug fixes). Every action below needs Priya's written approval, naming the action IDs.

| Order | Action | Reason | Approval | Recovery | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | Priya confirms in writing: shower repair price range, W-2 wording, the 6 permitted photos, upkeep owner; answers the questions in section 10 | Clears A4's conditions and A2's open items; nothing else can be released accurately without them | Not applicable (owner input) | Not applicable | Written confirmations on file | Proposed |
| 2 | A4 brief, draft, review, release `/shower-repairs/` with L1 to L4 and L8 | Highest business value and only missing page; must be live and checked well before May 2027 | Priya: new page, menu item, link edits | Unpublish the page and remove the menu item if a defect is found | 200, self-canonical, indexable, in the sitemap, menu link works on mobile, phone and quote links work, only permitted photos used | Proposed |
| 3 | L5 and L6 cost guide links | Small, independent, can run alongside 2 | Priya: link edits | Revert the edits | Links visible, correct `href`, destinations return 200 | Proposed |
| 4 | A2 consolidation with A1 improvements and L7 | Removes the split between two pages for one task; depends on step 1 answers | Priya: content move, footer change, redirect | As in the section 7 record | As in the section 7 record | Proposed |
| 5 | A7 and A8 per-URL review of `/areas/` | Needs the improved `/bathroom-renovations/` to exist as a possible destination | Priya, per URL, after the review | Per URL record | Per URL record | Proposed |
| 6 | A5 and A6 research | Needed before any tile or question content is planned | Not applicable | Not applicable | Not applicable | Proposed |

**Why not the `/services/` folder (A11):** Google says it generally works out a site's structure from the links between pages rather than from URL structure [G9], that there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any ranking effect [G14]. The move would change stable URLs carrying the main menu, 41 internal links and 6 linking domains for `/bathroom-renovations/` alone, and adds redirect upkeep with no reader benefit. A "silo" is a planning model, not a ranking mechanism.

```text
To the content steps:
  A4: URL /shower-repairs/ (Proposed); role commercial or service; task F3; homeowners in Geelong, Bellarine and Surf Coast; boundary: repairs without renovating, not full renovations (/bathroom-renovations/), not new-build membranes (/waterproofing/), not diagnosis (leaking shower post); owned topics: regrouting, resealing, leaking shower repair, process, warranty, price range, booking; excluded: renovation pricing, tile sales; contribution: process notes, W-2, 6 permitted job photos, Priya's written price range; evidence owner Priya; links in L1 to L4, out L8; decision status: Create, conditional, awaiting approval
  A1: URL /bathroom-renovations/; role commercial or service; tasks F1 and F5; boundary as A4 and cost guide; scope: add the two captioned photos, a short factual area-served statement with project links, L1 and L5; no rewrite; evidence owner Priya; decision status: Improve, awaiting approval
To the technical work (Tom): A2 redirect and reference map (section 7); sitemap update; release checks for A4 and A2; identify the 3 redirects found in the crawl and any internal links to them; URL Inspection for both bathroom URLs before and after A2
To keyword research:
  A5: For "porcelain vs ceramic tiles" and the "bathroom tiles [suburb]" rows in Australia, do results show tile retailers (a task this business does not serve) or renovation planning guides; and do any enquiries (E3) show customers asking for tile advice? If retail, leave the existing post unchanged and plan nothing further
  A6: Which of the 40 U1 questions appear in E3 enquiries or E2 query rows? For each validated one, which existing or proposed page should answer it as a section?
To schema review: /shower-repairs/ once live: Service markup describing the actual offer, and a check of existing schema producers on the WordPress theme and plugins
To local SEO: add shower repairs to the Business Profile services if eligible; check which URL the profile's website field uses before A2; the service-area settings for Geelong, Bellarine and Surf Coast
```

## 10. Open items, measurement and review

**Questions for Priya** (each changes a decision or its timing):

1. Does anything outside the website point at `/bathroom-renovation-geelong/`: your Business Profile website link, ads, printed material or a directory listing you manage?
2. What shower repair price range will you confirm in writing, and who will keep prices and warranty terms on that page current?
3. Do you have customer permission to keep using the Belmont ensuite and Newtown family bathroom photos on the website?

**What would change a decision:**

- Evidence that the Geelong page serves a different customer or offer would move A2 from Consolidate to Differentiate.
- Verified local projects or facts for a suburb would support improving that `/areas/` page rather than consolidating it.
- Result observations showing renovation planners (not tile buyers) for F4 would allow planning tile content.

**Baseline (25 Aug to 23 Nov 2026, from E2 to E4):**

| Task or URL | Search exposure | Recorded events | Enquiries |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 form events | Part of 48 renovation quote requests (not split by page) |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | As above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | As above |
| Shower repair queries (F3) | 1,350 impressions, 22 clicks, no dedicated page | Not available by task | 27 enquiries (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks combined | Torquay 1; others within "all other pages 3" | Not available |

Keep these measures separate. GA4 events are recorded form submissions, not received enquiries, and they do not capture phone calls, which are most shower repair enquiries.

**Outcome measures and review:**

- **Shower repairs (A4):** shower repair impressions and clicks landing on `/shower-repairs/`, form events, and shower repair enquiries in your log. Because the goal is May to August, compare May to August 2027 with May to August 2026 from your enquiry log (that baseline was not supplied), not with the spring baseline above. To see which enquiries came from the website, ask callers how they found you and note it in the log. Outcome confidence: Low before release.
- **Consolidation (A2):** the destination's query set and form events against the combined baseline of both URLs, labelled as a comparison of two periods. Review once 13 weeks of data follow the verified release, sooner if release checks fail. Outcome confidence: Low to Medium. The aim is one clear page, not a predicted gain.
- **Cost guide links (A3):** clicks and form events from the guide, and crawl depth after release. Outcome confidence: Low.

Before reading any result, check seasonality, measurement changes, competitors, search layout and technical changes [G11]. This plan makes no ranking, traffic, indexing or timing promise.

**Work states:** every action in this plan is **Proposed**. None is approved, implemented or verified.

### Appendix: the 200-row keyword export grouped by task

Grouping by keyword wording (Inference). Row counts only; volumes are a third-party tool's estimates and are not summed.

| Task | Rows | Suburb-named rows | Preferred URL | Decision |
| --- | --- | --- | --- | --- |
| Bathroom renovation services, incl. ensuite and small bathroom (F1, F5) | 57 | 39 | `/bathroom-renovations/` | A1 Improve |
| Bathroom renovation cost and price (F2) | 23 | 13 | `/blog/bathroom-renovation-cost/` | A3 Keep |
| Shower repair, regrouting, leaking shower (F3) | 45 | 28 | `/shower-repairs/` (Proposed) | A4 Create (conditional) |
| Floor tiling and tiler | 28 | 17 | `/tiling/` | A14 Keep |
| Bathroom tiles (buying tiles or hiring a tiler, unclear) | 19 | 12 | `/blog/choosing-bathroom-tiles/` meanwhile | A5 Research first |
| Laundry renovation | 14 | 11 | `/laundry-renovations/` | A13 Keep |
| Waterproofing | 14 | 11 | `/waterproofing/` | A15 Keep |

169 of the 200 rows are a core phrase plus a modifier such as best, cheap, ideas, near me, quote, price or cost, and 131 name one of six suburbs that already have an `/areas/` page. These are wording variants of the same seven tasks, which is why one page per keyword is rejected [G7].

**Reliability of the volumes:** the estimates are not consistent enough to rank work. "bathroom renovation" is shown at 10 a month while "bathroom renovation cost best drysdale" is 590, and "shower repair cost drysdale" (590) outranks "shower repair cost geelong" (110). 26 rows sit at exactly 590. Use the Search Console rows (E2) and your enquiry log (E3) for priorities, not these figures.
