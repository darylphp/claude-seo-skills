# Larkspur Tile & Stone: Architecture Plan

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: add one new page, a shower repair service page at a proposed `/shower-repairs/`. It is the clearest gap in the evidence: 27 repair enquiries in 13 weeks, no page for the service, and callers who thought you only do full renovations. Your two bathroom pages exist because Brightline SEO created `/bathroom-renovation-geelong/` in 2023 next to your main `/bathroom-renovations/` page. They serve the same task for the same customers, so I recommend folding the Geelong page into the main page once its two unique project photos have been moved across. Keep the cost guide where it is and give it better links. Do not go ahead with the 30 extra suburb pages, the `/services/` folder move, the 40 one-question AI posts or the `/au/`, `/nz/` and `/uk/` copies. None of them gives readers anything your current pages cannot, and several create policy risk or maintenance cost. The 11 near-identical suburb pages you already have need more evidence before anyone changes them.

- **Site:** `https://larkspurtiling.example/`
- **Scope:** the bathroom renovation, cost, shower repair, tile comparison and suburb tasks in research pack KR-07; the 14 existing `/areas/` pages; the four proposals in your message and in Brightline's E7 proposal. Laundry renovations, tiling, `/about/` and `/contact/` are outside this plan because no research family covers them.
- **Mode:** Site or section
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** I could not open the site, Search Console, GA4 or any page. Everything here rests on the records you supplied (E1 to E9 and case record CR-11). No page content was read beyond the crawl summary, and Google's selected canonical and indexing state were not available.

**Decisions (14):** Create 1, Consolidate 1, Keep 5, Research first 3, Reject 4. Improve, Differentiate and Defer: 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business (CR-11, Owner statement, 25 Nov 2026):** bathroom and laundry renovation and tiling business in Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own renovation jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). Does not sell tiles or supply materials to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. More shower repair work from May to August to fill gaps between renovations.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English. No market outside this area was stated.
- **CMS:** WordPress with a page builder. About 97 published pages.
- **People:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer with administrator access, implements.
- **Standing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, market, people, CP-3, Brightline history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; link counts, similarity scores and assets for the pages below | 24 Nov 2026 | Seeds: sitemap and home page; JavaScript rendering on; smartphone user agent | Supplied | Cannot find live URLs outside the sitemap and unreachable from home; cannot show Google's selected canonical or indexing; similarity scores are a lead, not proof of one task |
| E2 | Search Console Performance export | Clicks and impressions by page and query for the URLs below | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no sessions or enquiries; no URL Inspection data |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone) and 27 shower repair enquiries (21 phone, 6 form); Priya's note on repair value and caller confusion | 25 Nov 2026 | Same 13 weeks, all channels | Supplied (note: Owner statement) | Not split by landing page or by search source |
| E4 | GA4 `generate_lead` (quote form) by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all other pages 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only, no phone calls; "all other pages" is not split by URL; recorded events are not received enquiries |
| E5 | Backlink tool export | `/bathroom-renovation-geelong/`: 2 linking domains (Geelong trades directory, 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; no figures for `/areas/` pages |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1, with readiness, result observations and a restriction on F5 | 20 Nov 2026 | Result observations 19 Nov, Australia, Geelong, mobile | Supplied | Pack status "Provisionally ready"; F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 more suburb pages; `/services/` folder; 40 AI questions as one post each | 12 Sep 2026 | Proposal only | Supplied | Treated as a proposal to assess, not as an instruction |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs, web permission on 6; two-year workmanship warranty (W-2); process notes; price range to be confirmed in writing | 25 Nov 2026 | Described, not inspected | Owner statement | Photos, permissions and W-2 not seen by me |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | As E1 | Supplied | As E1 |

**Needed checks that are `Not verified`:**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages: no URL Inspection results were supplied.
- The visible content of every page in scope, including what the 18% of `/bathroom-renovation-geelong/` that differs from the main page actually says, and whether the cost guide is current.
- Whether `/get-a-quote/` and the phone route accept and route shower repair enquiries.
- Customer permission to keep using the Belmont ensuite and Newtown family bathroom photos.
- What the 3 redirects in E1 are and whether internal links pass through them.
- Whether an `/areas/` index page exists.
- Existing structured data on any page in scope.
- Business Profile categories, services and service-area settings.

**Missing facts:** the shower repair price range in writing (Priya); per-URL leads and backlinks for the 11 near-duplicate `/areas/` pages; whether any of the 22 project posts are jobs in those 11 suburbs; any print material, ads or Business Profile website link that points to `/bathroom-renovation-geelong/`; whether phone calls are tracked by source.

## 3. URL inventory

All statuses below come from E1: every listed page returned 200, self-canonical, indexable, no robots restrictions reported.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/` | Home | Hub or index | Orient visitors to the services | Existing | 200, self-canonical, indexable | Main menu | Not reported separately | Supplied |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the Geelong region (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions; 19 form leads; also 14 clicks from shower repair queries; contains "We also fix leaking showers." | Supplied |
| `/bathroom-renovation-geelong/` | Service page (Brightline, 2023) | Commercial or service | Same as F1 | Existing | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; shown for the shared Geelong queries on 23 of 91 days; 3 form leads; 2 linking domains; 2 unique captioned project photos | Supplied; links Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide or comparison | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 internal link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions; 5 form leads | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide or comparison | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide or comparison | Choose tiles for a bathroom (F4, provisional) | Existing | 200, self-canonical, indexable | Not reported | 11 clicks, 2,100 impressions from tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not reported | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location or market | Bathroom renovation in one suburb (F5) | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; 1 form lead (Torquay); each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location or market | Same as F5 | Existing | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined; leads not split (within "all other pages 3"); 91% to 96% similar to each other, differing mainly in suburb name | Supplied; similarity Third-party estimate |
| `/projects/` and 22 project posts | Project archive and posts | Proof or utility | See completed work | Existing | 200, self-canonical, indexable | Main menu | Not reported | Supplied |
| `/get-a-quote/` | Form page | Commercial or service (conversion) | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Form destination for all recorded leads | Supplied |
| Shower repair page | None | None | Fix a leaking or mouldy shower without renovating (F3) | No URL exists (E1) | Not applicable | Not applicable | 1,350 impressions, 22 clicks on other pages; 27 enquiries (E3) | Supplied |

## 4. Task-to-URL map

Confidence is given as task / decision. Outcome confidence is in section 10.

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M1 | F1 Bathroom renovation services, Geelong region | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: same task, audience, offer and market; no boundary can be drawn because the whole business serves the Geelong region | Consolidate `/bathroom-renovation-geelong/` into `/bathroom-renovations/` (record in section 7) | Belmont and Newtown photos moved across; Priya confirms permissions | Main menu; 41 internal links; footer and 3 blog posts repointed | 2 | Photo permissions; review of the source page's unique text; Priya's written approval | High (E2, E3, E6) / Medium (strong substitutability evidence, but source text and Google's canonical not inspected) | Read both pages side by side and list anything on the Geelong page not on the main page |
| M2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide or comparison | `/bathroom-renovations/`: hiring decision; the cost guide owns budgeting before quotes | Keep (add routes in and out, section 8) | Existing guide; currency of figures is for Priya to confirm | `/bathroom-renovations/` (proposed); `/blog/` | 3 | None for the links beyond approval | High (E2, E4, E6) / High | Check the guide's figures are current and that it already links to the quote form |
| M3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` owns full renovations; `/waterproofing/` owns membranes for new bathrooms and builders; the leak blog post owns diagnosis | Create (conditional pass, section 5) | 6 permitted job photos, W-2 warranty, process notes (E8); price range in writing; owner Priya | Main menu (proposed); `/bathroom-renovations/`; leak blog post; home | 1 | Written price range or decision to omit price; approval of new page and menu item | High (E2, E3, E6) / High | Priya confirms the price range in writing; Tom confirms the quote and phone routes accept repair enquiries |
| M4 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (provisional; no change) | Guide or comparison | Tile retailers serve the buying side of this intent; Larkspur does not sell tiles | Research first | Not applicable until research settles intent | None proposed | 5 | KR-07 result observation | Low (mixed intent, no result observation) / Medium | Bounded question in section 9 |
| M5 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1 (E6); the 19 Nov observation for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages | Keep | Existing page; check it names the areas served | Main menu | 3 | None | Medium (one observation date and query) / High | Confirm `/bathroom-renovations/` states the service area (Geelong, Bellarine, Surf Coast) |
| M6 | U1 40 AI-generated questions | No URL | Not applicable | Each validated question belongs as a section of the page that owns its task | Research first | Not applicable | Not applicable | 5 | KR-07 validation | Low (labelled "candidates, not validated") / High | Bounded question in section 9 |
| M7 | Existing 11 near-duplicate `/areas/` pages | Unchanged for now | Location or market | `/bathroom-renovations/` serves the same task (F5) | Research first (consolidation record incomplete, section 6) | Per-suburb project evidence, if any, from Priya | Footer only | 4 | Per-URL leads, links and project evidence | Medium / Medium | Collect the missing per-URL evidence listed in section 6 |
| M8 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Unchanged | Location or market | Each carries 2 or 3 local project summaries not reported elsewhere | Keep (provisional) | Existing project summaries | Footer only | 4 | None | Medium / Medium (content not inspected) | Check whether the summaries duplicate `/projects/` posts and whether each page links to `/bathroom-renovations/` and `/get-a-quote/` |
| M9 | E7.1 30 more suburb pages | None | Not applicable | `/bathroom-renovations/` | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| M10 | E7.2 Move all services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| M11 | E7.3 40 AI questions as one post each | None | Not applicable | Existing pages that own each task | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| M12 | Owner request: `/au/`, `/nz/`, `/uk/` copies of every page | None | Not applicable | The existing pages | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| M13 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Commercial or service | `/shower-repairs/` (Proposed) handles repairs to existing showers | Keep | Existing page | Main menu | 6 | None | Medium (no performance data supplied) / High | Optional link to the repair page once it is live (L10) |
| M14 | Diagnose a leaking shower | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide or comparison | `/shower-repairs/` (Proposed) is the next step once a leak is suspected | Keep | Existing post | 2 internal links | 1 (link only) | `/shower-repairs/` live | Medium / High | Add L2 once the repair page is live |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (Proposed), F3 | **Pass.** 27 repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks on shower repair queries landing on pages not built for them (E2); F3 marked ready, with repair businesses' service pages and a map pack observed on 19 Nov (E6); service offered (CR-11); business need for May to August work (E3) | **Pass.** Purpose: help a homeowner get a leaking or mouldy shower fixed without renovating. Boundary: not full renovations (`/bathroom-renovations/`), not membranes for new bathrooms or builders (`/waterproofing/`), not leak diagnosis (blog post) | **Pass.** Nearest page is `/bathroom-renovations/`, which mentions repairs in one sentence (E1). A section there would leave a repair-only task inside a full-renovation page, which is the confusion callers describe (E3, Inference from E1 and E3). `/waterproofing/` is scoped to new work and builders. The blog post is informational | **Conditional.** Available: 6 job photos with written permission, the W-2 two-year warranty and process notes (E8, Owner statement). Missing: the price range, which Priya will confirm in writing, or her decision to publish without a price. Use only the 6 permitted photos. Priya supplies both items before drafting | **Pass.** WordPress page builder; discovery through the main menu and contextual links (section 8); intended state indexable and self-canonical; owner Priya, implementer Tom; upkeep trigger: any change to price, warranty or process. Policy risk low: a single page for a real, delivered service | **Create, conditional on gate 4** |
| 30 more suburb pages (E7.1) | **Fail.** KR-07 says F5 is the same task as F1 and restricts it: "Do not plan one page per suburb from this family" (E6). 11 of the existing 14 suburb pages drew 7 clicks combined in 13 weeks (E2) | **Fail.** Same job as `/bathroom-renovations/` | **Fail.** `/bathroom-renovations/` already serves it | **Fail.** No suburb-specific facts, projects or offers were supplied for the new suburbs; the template would differ mainly by place name | **Fail.** Set gate fails on template utility and policy review (section 6) | **Reject** |
| 40 AI question posts (E7.3) | **Fail.** U1 is labelled "candidates, not validated" and was not checked against any data (E6) | **Fail.** No question has been shown to need its own page | **Fail.** Questions that prove real can be answered in the page that owns the task | **Fail.** No evidence or review process named | **Fail.** 40 new posts with no owner for fact-checking | **Reject**; U1 goes to Research first (M6) |
| `/au/`, `/nz/`, `/uk/` copies (owner request) | **Fail.** The business serves Geelong, the Bellarine Peninsula and the Surf Coast only (CR-11); "we might get clients there" is not a supported task, and renovation and repair are on-site work | **Fail.** Same English content, same offers, prices and terms: no distinct job for any copy | **Fail.** The existing pages already serve any English-speaking reader, including an overseas owner of a Geelong property | **Fail.** No market-specific offer, price, availability or legal terms exist | **Fail.** About 97 pages times 3 to maintain, hreflang to implement, and copies differing only by country are a doorway-pattern risk | **Reject** |

## 6. Page sets

### The existing `/areas/` set (14 members)

| Set gate | Record |
| --- | --- |
| Purpose and boundaries | Task: hire a bathroom renovator in a named suburb. KR-07 says this is the same task as F1 (E6). The single result observation (19 Nov, "bathroom renovation torquay") showed a map pack and Geelong renovators' main service pages, not suburb pages. All 14 suburbs are inside the stated service area (CR-11). No separate premises or suburb-specific offers were supplied |
| Template utility | 11 members are rated 91% to 96% similar to each other and differ mainly in the suburb name (E1, Third-party estimate plus crawl summary). For those 11, the template adds nothing beyond the place name. Torquay, Ocean Grove and Highton carry 2 or 3 project summaries with photos, which is member-specific evidence |
| Member evidence | Project summaries on 3 members. None reported on the other 11. Not supplied: whether any of the 22 project posts are jobs in those suburbs |
| Discovery and search scope | Linked only from the footer "Areas we service" on every page (E9). All indexable and self-canonical (E1) |
| Delivery and policy review | The 11 near-identical members resemble Google's doorway example of pages targeted at specific regions or cities that funnel users to one page [G4]. This is a hypothesis drawn from the similarity scores, not a finding that the site breaches policy; the pages themselves were not read. Passing or failing this gate is not a policy determination |

**Sample reviewed:** all 14 members, but only through the crawl summary (E1) and the performance exports (E2, E4). No member page was opened. Per-URL leads for the 11 are not split out in E4, and E5 has no link data for any `/areas/` page.

**Result:**

- **Existing members, Torquay, Ocean Grove and Highton:** Keep provisionally (M8). They have local project evidence and most of the set's clicks (34 of 41) and its only attributed lead.
- **Existing 11 near-identical members:** Revise, through Research first (M7). Do not noindex, delete or redirect them on the strength of this plan. Before any change, collect: per-URL GA4 leads and Search Console queries for each of the 11; external links to each (a backlink export covering `/areas/`); and from Priya, which suburbs have real completed jobs with photo permission. Then choose per URL between improving a member with genuine local project evidence and consolidating it into one service-area destination (an existing `/areas/` index page if one exists, or `/bathroom-renovations/`), with a full consolidation record from section 7 for each. Never redirect them to the home page.
- **Proposed new members (E7.1, 30 suburbs):** Reject (section 5).

### The regional copy set (`/au/`, `/nz/`, `/uk/`)

Rejected as a set (section 5). Separate regional or language URLs help readers when a market genuinely differs: a different language, offers, prices, availability or legal terms. In that case Google recommends a separate URL for each version, and with hreflang each version lists itself and every other version [G10, G16]. None of that applies here: the content would be identical English, the offers are local on-site work, and an `/au/` folder would duplicate the Australian site you already have. If Larkspur ever serves another market with its own offer, that becomes a new market plan with hreflang handled by the developer.

## 7. Overlap and consolidation

### `/bathroom-renovations/` and `/bathroom-renovation-geelong/`

**Why you have two pages:** Brightline SEO created `/bathroom-renovation-geelong/` in 2023 (CR-11). It sits outside the main menu and is reached from the footer and three blog posts (E1, E9).

**Evidence for substitutability:**

- Same task: KR-07 lists both URLs as existing pages for F1 (E6).
- Same audience, offer and market: the business serves only the Geelong region, so "Geelong" does not mark a different market or service (CR-11).
- Both are shown for "bathroom renovations geelong" and "bathroom renovators geelong", the Geelong page on 23 of 91 days (E2). Alternating URLs alone do not prove harm; here they support the conclusion that both pages answer one task.
- Text rated 82% similar (E1, Third-party estimate, a lead only).

**Evidence against, and useful differences:** two captioned project photos found on no other page; links from 2 external domains; 3 recorded form leads; the footer link and 3 blog links. Each of these can be kept on, or routed to, the destination. The remaining 18% of the page's text has not been read and may hold something worth keeping.

**Alternative considered:** keep both and differentiate. Rejected because no distinct task, audience or offer exists for a Geelong-named page on a Geelong-only business.

**Decision: Consolidate** (proposed, Medium confidence). The redirect goes ahead only after the pre-release conditions below are met.

```text
Source and destination URLs:
  Source: https://larkspurtiling.example/bathroom-renovation-geelong/
  Destination: https://larkspurtiling.example/bathroom-renovations/

Substitutability evidence (task, audience, offer, query history):
  Same family F1 (E6); same audience, offer and Geelong-only market (CR-11);
  both URLs shown for the same two Geelong queries, source on 23 of 91 days (E2);
  82% text similarity (E1, lead only).

Useful differences and how each is kept on the destination:
  Belmont ensuite and Newtown family bathroom photos with captions: add to
  /bathroom-renovations/ (or to project posts linked from it, if Priya prefers)
  before the redirect. Customer permission for continued use: Not verified,
  Priya to confirm.
  Unread 18% of the source text: review side by side; move only accurate,
  useful facts. Keep the change to the destination restrained, because it is
  the best-performing page in scope [G11].

Comparable performance by URL, with periods and limits:
  25 Aug to 23 Nov 2026, web search, Australia, top 1,000 rows (E2);
  Organic Search form leads, Australia/Melbourne (E4).
  /bathroom-renovations/: 612 clicks, 21,400 impressions, 19 form leads.
  /bathroom-renovation-geelong/: 96 clicks, 6,900 impressions, 3 form leads.
  Kept separate. Any combined figure is a scenario, not a forecast.

Links, enquiry paths and conversion dependencies:
  External: Geelong trades directory listing and 2023 tile supplier feature
  (E5); the redirect preserves both routes; optionally ask the directory to
  update its URL.
  Internal: footer "Geelong bathrooms" on every page; 3 blog posts (URLs to
  be taken from the crawl's inlink report).
  Enquiries: 3 form leads start on the source; the destination carries the
  same quote route.
  Operational: print material, ads or a Business Profile website field that
  use the source URL: Not verified, Priya to confirm.

Content and assets to move, with permissions:
  The two captioned photos (permission Not verified); any useful facts found
  in the side-by-side review.

Redirect and reference map:
  Server-side permanent redirect (301 or 308), single hop, source to
  destination [G6].
  Footer "Geelong bathrooms": remove (destination is already in the main
  menu) or repoint to the destination; Priya decides (menu change).
  3 blog posts: repoint links to the destination.
  XML sitemap: remove the source.
  Canonicals: none point to the source as far as E1 shows (all self-canonical).
  Hreflang: none exists.
  Structured data references: Not verified; schema review to check.
  Keep the redirect in place long term, generally at least a year [G15].

Approvals needed and who gives them:
  Priya's written approval for the redirect, the content change to
  /bathroom-renovations/, the blog link edits and the footer change.
  CP-3 does not cover any of these.

Backup and recovery:
  Tom saves a copy of the source page (WordPress revision or export) and the
  current destination revision before release. Recovery if acceptance fails:
  remove the redirect, restore the source from the copy, and restore the
  destination revision. The rollback plan is not a reason to use a temporary
  redirect.

Production acceptance check:
  Source returns one permanent redirect to the destination, which returns 200,
  self-canonical and indexable; the two photos and captions display on mobile
  and desktop; the footer and 3 blog posts link straight to the destination
  with no redirect hop; the sitemap lists the destination and not the source;
  a test quote submission from the destination arrives.

Outcome measure and review trigger:
  Search Console clicks and impressions for the F1 queries by URL, against
  the 13-week baseline of each URL kept separate; GA4 form leads from the
  destination; renovation quote requests in the enquiry log.
  Review after a comparable 13-week period following technical verification,
  compared with a similar earlier period and allowing for seasonality; review
  sooner if destination form leads fall sharply or errors appear.
```

### Other overlap hypotheses checked

- **The 11 near-identical `/areas/` pages against each other and `/bathroom-renovations/`:** section 6. Consolidation record incomplete, so Research first.
- **`/waterproofing/` and the proposed `/shower-repairs/`:** different tasks (new-build membranes and builders, against repairs to an existing shower). Keep both, with the boundary in section 4. If a repair assessment finds a failed membrane, the reader's next step is whatever Priya actually offers for that case; she confirms it for the brief.
- **`/bathroom-renovations/` and the cost guide:** different tasks (hiring against budgeting). Keep both and link them.

## 8. Internal links and navigation

All link changes are content or menu changes, so each needs Priya's written approval. Anchors below are suggested labels, not page copy. Every link must be a crawlable `<a href>` to the destination's canonical URL with descriptive anchor text in a sentence that says why the reader would follow it [G3, G5].

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | "shower repairs", in that sentence | 14 shower repair clicks land here (E2); readers who only need a repair find the right page | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak (exact place Not verified) | "shower repair service", as the next step once a leak is suspected | 8 shower repair clicks land here (E2); diagnosis leads to a fix | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L3 | Main menu | `/shower-repairs/` | New item "Shower Repairs", after "Bathroom Renovations" | Menu label | Shows that repairs are a separate service, answering the caller confusion (E3) | Every page | `/shower-repairs/` live | Tom; Priya approves (menu change) | Proposed |
| L4 | `/` | `/shower-repairs/` | Home page services area, if one exists (Not verified) | "shower repairs" | Second visible route to the new service | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Near the quote or pricing content | "bathroom renovation cost guide" | Readers comparing renovators often need a budget first; the guide has one internal link in (E1) | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | After the cost explanation | "our bathroom renovation service" and "request a quote" | The guide starts 5 form leads (E4); a clear route on to the service and the quote | One page | Check first whether these links already exist | Tom; Priya approves | Proposed |
| L7 | 3 blog posts that link to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing link positions | Keep or improve the existing anchors | Avoids a redirect hop after the consolidation | 3 pages | Consolidation approved (A7) | Tom; Priya approves | Proposed |
| L8 | Footer "Geelong bathrooms" | Remove, or repoint to `/bathroom-renovations/` | Footer | Existing label | Removes a duplicate route to a retired URL | Every page | Consolidation approved (A7) | Tom; Priya approves (menu change) | Proposed |
| L9 | `/shower-repairs/` (Proposed) | `/get-a-quote/`, a phone link, `/bathroom-renovations/`, `/blog/how-to-tell-if-your-shower-is-leaking/` | In the page body | "request a repair quote", phone number, "full bathroom renovation" for showers beyond repair, "signs your shower is leaking" | 21 of 27 repair enquiries came by phone (E3); the quote route must suit repairs | One page | Quote and phone route checked (A2) | Content steps and Tom; Priya approves | Proposed |
| L10 | `/waterproofing/` | `/shower-repairs/` | Where the page mentions existing showers, if it does (Not verified) | "repairs to an existing leaking shower" | Homeowners landing on waterproofing with an existing leak reach the right service | One page | `/shower-repairs/` live; low priority | Tom; Priya approves | Proposed |

**Navigation changes:** add "Shower Repairs" to the main menu after "Bathroom Renovations" (L3). Remove or repoint the footer "Geelong bathrooms" link (L8). No change to the "Areas we service" footer until M7 is decided.

**No URL or folder changes.** Keep `/bathroom-renovations/`, `/waterproofing/` and the other stable URLs where they are. Moving them into `/services/` would need redirects for every service URL and updates to the 41 internal links to your strongest page, for no reader benefit. Google says it generally works out a site's structure from the links between pages rather than from URLs [G9], that there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any ranking effect; grouping into directories mainly helps sites with more than a few thousand URLs [G14]. A "silo" is a planning model, not a ranking bonus. The new page should follow your existing pattern at the root, for example `/shower-repairs/`.

**Also check:** the 3 redirects in E1, so that no internal link passes through one.

## 9. Build order, approvals and handoffs

CP-3 covers only plugin and theme updates, security patches and bug fixes in existing pages. No proposed action below is covered by it except a genuine bug in the quote form found under A2. Everything else needs Priya's written approval naming the action IDs.

| Order | Action | Reason | Approval | Dependencies | Recovery for shared change | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | A1 Record the baseline (section 10) | Needed before any change can be judged | None (planning) | None | Not applicable | Baseline saved with dates and filters | Proposed |
| 2 | A2 Check the quote form and phone route accept shower repair enquiries | Confirmed enquiry path before building a page that relies on it | None to check; a fix to a broken existing form falls under CP-3; adding a new form option is a content change needing approval | None | WordPress revision | Test repair enquiry by form arrives; phone number on mobile is a working link | Proposed |
| 3 | A3 Secure the repair page contribution | Gate 4 is conditional | None (owner supplies facts) | Priya: written price range or decision to omit; confirm the 6 permitted photos; W-2 terms | Not applicable | Items received in writing | Proposed |
| 4 | A4 Brief, draft and build `/shower-repairs/` with L1, L2, L3, L4, L9 | Strongest unmet task with direct revenue evidence and a May to August business need | Priya's written approval: new page (A4), menu item (L3), content links (L1, L2, L4) | A2, A3 | Unpublish the page and remove the menu item; revert link edits by revision | 200, self-canonical, indexable; in menu on mobile and desktop; L1 and L2 present with correct `href`; form and phone work from the page | Proposed |
| 5 | A5 Cost guide links L5, L6 | Cheap fix for a page with demand and leads but one internal route in | Priya's written approval (content change) | None | Revert by revision | Links present, `href` resolves to 200 | Proposed |
| 6 | A6 Consolidate `/bathroom-renovation-geelong/` (section 7), with L7 and L8 | Removes a duplicate page for one task while keeping its photos and links | Priya's written approval: content change, redirect, blog link edits, footer change | Photo permissions; side-by-side review; Business Profile and print check | Per section 7 record | Per section 7 record | Proposed |
| 7 | A7 Collect evidence for the 11 `/areas/` pages (M7) | Needed before any change to existing members | None (research) | Per-URL GA4 and Search Console exports; backlink export; Priya's project list | Not applicable | Evidence table complete | Proposed |
| 8 | A8 F4 and U1 research (M4, M6) | Intent unclear; questions not validated | None (research) | Keyword research | Not applicable | Answers recorded with dates | Proposed |
| 9 | A9 Optional L10 | Low priority route | Priya's written approval | A4 live | Revert by revision | Link present | Proposed |
| None | M9 to M12 rejected proposals | No work | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable |

Approval of this plan is not approval to publish, redirect or change navigation. Each action moves through proposed, approved, implemented, technically verified and outcome reviewed separately. A CMS save is not proof of the production result.

```text
To the content steps:
  URL: /shower-repairs/ (Proposed); role: commercial or service; task F3
  (KR-07); audience: homeowners in Geelong, the Bellarine Peninsula and the
  Surf Coast; boundary: repairs to an existing shower (regrouting, resealing,
  fixing leaks), not full renovations (/bathroom-renovations/), not membranes
  for new bathrooms or builders (/waterproofing/), not leak diagnosis (blog
  post); owned topics: what is repaired, process (assess, remove failed grout
  and silicone, repair, reseal, 24-hour cure), W-2 two-year workmanship
  warranty, price range only once confirmed in writing; excluded: tile or
  material sales, invented reviews or jobs; contribution: 6 permitted job
  photos, W-2, process notes, owner Priya; links in: L1, L2, L3, L4, L10;
  links out: L9; decision status: Create, conditional on the written price
  range, awaiting approval.

  URL: /bathroom-renovations/; role: commercial or service; tasks F1 and F5;
  scope of change: receive the Belmont and Newtown photos and any useful facts
  from the Geelong page, add L1 and L5, confirm the service area is stated;
  keep changes restrained because this page performs best; decision status:
  part of Consolidate, awaiting approval.

  URL: /blog/bathroom-renovation-cost/; task F2; scope: links L6 only, plus
  Priya's check that figures are current; decision status: Keep.

To the technical work (Tom):
  Section 7 redirect and reference map; sitemap update; footer and blog link
  edits; check of the 3 existing redirects; production acceptance checks for
  A2, A4, A5 and A6. No redirects, noindex or deletion for any /areas/ page,
  no /services/ moves and no regional folders or hreflang.

To keyword research:
  F4: On a dated observation in Australia (Geelong, mobile and desktop) for
  "porcelain vs ceramic tiles" and close variants, what share of results are
  tile retailers versus renovation planning guides, and is there evidence
  that Larkspur's renovation customers ask this question (E3, sales calls)?
  Decide then between improving /blog/choosing-bathroom-tiles/ and no action.
  U1: Which of the 40 questions match rows in the Search Console export (E2)
  or questions in the enquiry log and sales calls (E3)? For each match, name
  the task and the existing or approved page that owns it. Unmatched
  questions are dropped.

To schema review:
  /shower-repairs/: whether Service markup accurately describes the offer;
  check existing schema producers (theme, plugins, page builder) on
  /bathroom-renovations/ and /bathroom-renovation-geelong/, and any reference
  to the source URL, before the redirect.

To local SEO:
  The map packs observed for F1, F3 and F5 (E6): does the Business Profile
  list shower repair among its services, and do its service-area settings
  match Geelong, the Bellarine Peninsula and the Surf Coast? Does its website
  link point to /bathroom-renovation-geelong/? Suburb pages do not justify
  additional profiles.
```

## 10. Open items, measurement and review

**Open items and who resolves them:**

| Item | Who | Would it change a decision? |
| --- | --- | --- |
| Shower repair price range in writing, or a decision to publish without it | Priya | Clears gate 4 for `/shower-repairs/` |
| Permission to keep using the Belmont and Newtown photos | Priya | Decides whether the photos move to the destination or are removed |
| Which suburbs have real completed jobs with photo permission | Priya | Decides improve or consolidate for each of the 11 `/areas/` pages |
| What the unread part of `/bathroom-renovation-geelong/` says | Tom or reviewer | Could add items to move before the redirect |
| Whether the quote form and phone route suit repair enquiries | Tom | May add a small fix before the repair page launches |
| Business Profile services, service area and website link | Local SEO | May add a reference to update in the consolidation |
| Google's selected canonical for both bathroom pages | Search Console URL Inspection | Would add context; not expected to reverse the consolidation |

**What would change a decision:** evidence that `/bathroom-renovation-geelong/` serves a distinct audience or task (for example a campaign or print run built on it) would move M1 to Keep with differentiation. Evidence that Larkspur will serve a market outside the Geelong region with different offers or terms would reopen M12 as a new market plan. Per-URL leads or links on any of the 11 suburb pages would shape M7.

**Baseline (25 Aug to 23 Nov 2026, Australia, web search; GA4 Organic Search, Australia/Melbourne):**

| URL or task | Search Console | GA4 form leads | Enquiry log |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | Renovation quotes: 48 (31 form, 17 phone), all channels, not split by page |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | As above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | As above |
| F3 shower repair queries | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak post) | Not split | 27 repair enquiries (21 phone, 6 form) |
| `/areas/` set | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1; others within "all other pages 3" | Not split |

Keep impressions, clicks, recorded form events and received enquiries as separate measures. GA4 records form events only; phone calls, which make up most repair enquiries, are counted only in your log. Ask whoever takes calls to note "how did you find us" and whether the caller mentioned the website.

**Outcome measures and review triggers:**

- **Shower repair page:** repair enquiries in the log (phone and form) and Search Console impressions and clicks for F3 queries by URL. Review after a comparable period following technical verification. May to August is a seasonal period for this work, so compare like with like: a 2027 winter period against the same period in 2026 if you can export it, not against the spring baseline above. Confidence in the outcome: Low to Medium. The page makes the service visible, but demand, competitors, the map pack and seasonality all affect results.
- **Consolidation:** section 7 record. Confidence in the outcome: Low. The aim is one clear page per task, not a traffic gain.
- **Cost guide links:** route present and working; cost guide form leads against baseline. Confidence in the outcome: Low.

No ranking, traffic, indexing or timing result is promised for any action in this plan. Look for other explanations (demand, seasonality, measurement changes, competitors, result layout and technical changes) before attributing any change to these actions [G11].
