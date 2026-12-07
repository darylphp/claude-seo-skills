# Architecture plan: Larkspur Tile & Stone new website

## 1. Status and decision summary

**Ready for review: Architecture plan**

Start the new site with four pages: a home page, `/bathroom-renovations/` (F1, which also serves suburb searches from F5), `/shower-repairs/` (F3) and `/get-a-quote/`. Shower repairs gets its own page because it is a separate job with its own enquiries, assets and seasonal goal, and because callers told you they nearly didn't ring. A bathroom renovation cost guide (F2) follows once you supply real cost ranges from your own jobs. Do not build one page per suburb, a page per AI-generated question or a tile comparison page. Laundry renovations, standalone tiling and builder waterproofing need a quick evidence check before they get their own pages. Until then the home page lists them as services you offer.

- **Site:** Larkspur Tile & Stone (domain not supplied). **Scope:** the whole new site, which is the services in CR-11 and families F1 to F5 and U1 in KR-07.
- **Mode:** site mode, new site with an empty inventory (no existing pages, stated by owner).
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (CR-11, E3, E8). I did not open any page, account or search result for this plan.
- **Main limitation:** your statement that there is no site conflicts with three other records: 37 web form enquiries in E3, a care plan for plugins, themes and "existing pages" (CP-3), and KR-07's note "Existing URLs observed: both bathroom pages". Confirm this before anything is built (item Q1). If any live pages exist, they must be inventoried, and some Create decisions below would become Improve decisions.
- **Decisions (12):** Create 5 (all conditional passes, with the missing items named), Research first 5, Defer 1, Reject 1.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** a new site for Larkspur Tile & Stone. No domain, CMS or theme is named. CP-3 mentions plugins and themes, which suggests a CMS such as WordPress, but that is an inference and is not confirmed.
- **Business:** a bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff, trading for six years from referrals and a directory listing. **Offers:** full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own renovation jobs and for builders, and shower repairs (regrouting, resealing and fixing leaking showers). **Exclusions:** does not sell tiles or supply materials to the public.
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. Secondary goal: more shower repair work from May to August.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia, in English. Builders are a second audience for waterproofing only.
- **Constraints:** CMS, templates, form tool and domain are not supplied. Content and design capacity are not stated.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access and implements. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, market, objective, people, authority, history, "no site yet" | 25 Nov 2026 | Whole business | Owner statement | Some statements conflict with E3, CP-3 and E6 (see below) |
| E3 | Owner's enquiry log | 13 weeks: 48 renovation quote requests (31 web form, 17 phone); 27 shower repair enquiries (21 phone, 6 web form). Repairs usually $300 to $900; some callers thought you only do full renovations | 25 Nov 2026 | "Same 13 weeks"; start and end dates not stated | Supplied | No split for laundry, tiling or waterproofing. Source of the web form enquiries not stated. Counts are enquiries, not jobs or revenue |
| E6 | Keyword research pack KR-07, overall status "Provisionally ready", from Priya's consultant | F1 to F5 and U1 as summarised in section 4; result observations dated 19 Nov 2026 (Australia, Geelong, mobile) for F1, F2 (no settings recorded), F3 and F5 | 20 Nov 2026 | Five families plus 40 unvalidated questions | Supplied | No demand figures supplied. Observations are one date, one market and one device. F4 has no observation. "Existing URLs observed: both bathroom pages" is unexplained |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs, written web permission for 6; two-year workmanship warranty (W-2); process notes (assess, remove failed grout and silicone, repair, reseal, 24-hour cure); price range to be confirmed in writing | 25 Nov 2026 | Shower repairs only | Supplied | W-2 not seen. No renovation, laundry or tiling assets supplied |
| CP-3 | Care plan | Scope of standing authorisation (see People above) | 1 Mar 2026 | Maintenance only | Owner statement (via CR-11) | The plan document itself was not supplied |

**Not verified (needed, no evidence available):**

- Whether any domain, holding page, staging site, form or page exists now. E3's web form enquiries, CP-3's reference to "existing pages" and E6's "both bathroom pages" all point to something; CR-11 says there is no site.
- Where the 37 web form enquiries came from (possibly the directory listing's form; not stated).
- Which URLs E6 means by "both bathroom pages" (your pages, a draft, the directory or competitors).
- Google Business Profile: whether one exists and how it is set up. F1, F3 and F5 observations showed a map pack.
- The CMS, theme, form tool and how form submissions reach Priya.
- KR-07's result observations. I could not re-run any search.
- The wording of warranty W-2 and the repair price range.

**Missing facts:** domain; CMS; dates of the 13-week period; enquiry counts for laundry, tiling and builder waterproofing; renovation photos and permissions; renovation price ranges; any trade registration or insurance details you want shown (not supplied, so none is assumed).

## 3. URL inventory

No existing pages (stated by owner, CR-11, 25 Nov 2026).

The URLs below are proposed. They have no status, canonical, routes or performance yet.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/` | Home | Hub | Confirm who Larkspur is, what it does and where, then choose renovation, repair or a quote | Proposed | Not applicable (not built) | Not applicable | Not available (no site) | Inference from CR-11 and E3 |
| `/bathroom-renovations/` | Service | Commercial or service | Hire a bathroom renovator in Geelong, the Bellarine or the Surf Coast | Proposed | Not applicable | Not applicable | Not available | Supplied (E6 F1, F5) |
| `/shower-repairs/` | Service | Commercial or service | Fix a leaking or mouldy shower without renovating | Proposed | Not applicable | Not applicable | Not available | Supplied (E6 F3, E3, E8) |
| `/get-a-quote/` | Form | Proof or utility (conversion) | Request a quote or call | Proposed (URL named by owner) | Not applicable | Not applicable | Not available | Owner statement (CR-11) |
| `/bathroom-renovation-cost/` | Guide | Guide or comparison | Set a budget before asking for quotes | Proposed, conditional, phase 2 | Not applicable | Not applicable | Not available | Supplied (E6 F2) |

If Q1 shows that live pages exist, replace this section with a crawl or CMS export of those pages before any build.

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Site entry: who you are, what you do, where you work | `/` Proposed | Hub | All service pages. Home orients and routes; it does not try to replace the service pages | Create | Offers, service areas, six years trading, a clear "repairs as well as renovations" signal (E3 note). Owner: Priya | Header logo link from every page | 1 | Q1; approval A1 | Medium (inference from CR-11, E3) / High | Confirm Q1 |
| T2 | F1 Bathroom renovation services, Geelong. Secondary: F5 place-name searches | `/bathroom-renovations/` Proposed | Commercial or service | `/shower-repairs/`: full renovation versus a repair without renovating. `/bathroom-renovation-cost/`: hiring versus budgeting | Create | Scope of a renovation, process, service areas, renovation photos with permission (not yet supplied). Owner: Priya | Header menu, home, shower repairs, cost guide, footer | 1 | Q1; renovation assets; approval A2 | High (E3: 48 requests; E6 ready) / High | Renovation photos and permissions |
| T3 | F3 Shower repair and regrouting | `/shower-repairs/` Proposed | Commercial or service | `/bathroom-renovations/`: repair or reseal an existing shower, not a remodel | Create | 6 permitted job photos, W-2 warranty, process notes, price range once confirmed in writing (E8). Owner: Priya | Header menu, home, bathroom renovations, footer | 1 | W-2 wording; written price range or a decision to omit it; approval A3 | High (E3: 27 enquiries; E6 ready; CR-11 seasonal goal) / High | Priya's written price range |
| T4 | Request a quote or call (E3) | `/get-a-quote/` Proposed | Proof or utility | Every service page sends readers here. It has no search family of its own | Create | Working form, phone number, service areas, a job-type choice so repairs and renovations are logged apart (supports measurement). Owner: Tom builds, Priya receives | Header, every page | 1 | CMS and form route; privacy handling of form data; approval A4 | High (E3) / High | Test that submissions reach Priya |
| T5 | F2 Bathroom renovation cost | `/bathroom-renovation-cost/` Proposed | Guide or comparison | `/bathroom-renovations/`: budgeting before quotes versus choosing a renovator. The service page keeps a short link to the guide, not a second guide | Create (conditional) | Real price ranges and cost drivers from your completed jobs. Not yet supplied. Owner: Priya | Bathroom renovations, home | 2 | Cost data; approval A5. If no data, Defer | High (E6 ready) / Medium (contribution not yet available) | Can Priya supply ranges from past jobs? (Q2) |
| T6 | F5 Separate pages per suburb, such as "bathroom renovation torquay" | No separate URL. Served by `/bathroom-renovations/` | Not applicable | `/bathroom-renovations/` serves the same task | Reject | Not applicable. KR-07 restriction: "Do not plan one page per suburb from this family" | Not applicable | Not applicable | None | Medium (provisional family) / High | None; revisit only with distinct per-area facts |
| T7 | F4 Porcelain versus ceramic tiles | None | Not applicable | Possibly a section on a future tiling page | Research first | Not applicable | Not applicable | 3 | Keyword research | Low (mixed intent, no observation; you don't sell tiles) / Medium | Bounded question in section 9 |
| T8 | U1 40 AI-generated questions | None | Not applicable | Answers may become sections of T2, T3 or T5 if validated | Research first | Not applicable | Not applicable | 3 | Keyword research, enquiry log | Low (labelled "candidates, not validated") / High | Bounded question in section 9 |
| T9 | Laundry renovations (offer in CR-11, no family) | None yet. Listed on `/` | Not applicable | `/bathroom-renovations/` (different room, similar process) | Research first | Not applicable | Not applicable | 3 | Q3; keyword research | Medium (real offer) / Medium | Laundry enquiries in E3 period |
| T10 | Floor and wall tiling as a standalone job (offer in CR-11, no family) | None yet. Listed on `/` | Not applicable | `/bathroom-renovations/` | Research first | Not applicable | Not applicable | 3 | Q3; keyword research | Low (no data on standalone tiling demand) / Medium | Tiling enquiries in E3 period |
| T11 | Waterproofing for builders (offer in CR-11, no family) | None yet. Listed on `/` | Not applicable | Different audience (trade) from every planned page | Research first | Not applicable | Not applicable | 3 | Q3; owner's view on wanting more builder work | Low / Medium | Builder enquiries and appetite for the work |
| T12 | Projects or gallery page | None | Proof or utility | Photos fit inside T2 and T3 first | Defer | Only 6 permitted repair photos so far; no renovation photos | Not applicable | 3 | Permitted renovation photos | Low (no evidence of a separate task) / Medium | Review once 10 or more permitted project photos exist (operating trigger) |

Notes on the map:

- F5's place names belong on `/bathroom-renovations/` as a plain statement of the areas you serve (Geelong, the Bellarine Peninsula and the Surf Coast, per CR-11). Name only places you actually serve. The 19 Nov observation for "bathroom renovation torquay" showed Geelong renovators' main service pages, which is consistent with one service page serving the task. That is one observation, not proof.
- `/shower-repairs/` must not suggest supply of tiles or materials.
- URL names follow the task in readers' words. No `/services/` folder is needed for a site this small; a folder would add length without helping readers [G13, G14].

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| T1 `/` | Pass. Every site needs an entry point; E3 shows callers misread your scope (Inference from CR-11, E3) | Pass. Orient and route, not sell one service | Pass, conditional on Q1. No existing pages (CR-11), but conflicting signals | Conditional. Needs confirmed offers, areas and any trust facts you want shown. Priya supplies | Conditional. CMS, domain and owner of upkeep not confirmed. Tom implements, Priya approves | Conditional pass |
| T2 `/bathroom-renovations/` | Pass. E3 (48 requests), E6 F1 ready | Pass. Hire a renovator, boundary against repairs and cost | Pass, conditional on Q1 (E6 mentions "both bathroom pages") | Conditional. No renovation photos, permissions or scope details supplied. Priya supplies | Conditional, as T1 | Conditional pass |
| T3 `/shower-repairs/` | Pass. E3 (27 enquiries), E6 F3 ready, CR-11 seasonal goal | Pass. Repair without renovating; E3 shows readers need this stated | Pass, conditional on Q1. A section on the renovation page would not fix the "only full renovations" impression, and F3 results showed dedicated repair service pages (E6) | Conditional. 6 permitted photos only (not the other 3); W-2 wording to be checked against the document; price range only after Priya confirms it in writing, otherwise omit | Conditional, as T1 | Conditional pass |
| T4 `/get-a-quote/` | Pass. E3 web form and phone enquiries; URL named in CR-11 | Pass. The conversion step | Pass, conditional on Q1 (the web form source is unknown) | Conditional. Form tool and where submissions go not supplied. Tom supplies | Conditional. Personal data handling for the form needs an owner decision. Priya and Tom | Conditional pass |
| T5 `/bathroom-renovation-cost/` | Pass. E6 F2 ready | Pass. Budgeting before quotes; F2 results showed renovators' cost guides and a consumer publisher | Pass. A short pointer on T2 cannot carry a full budget explanation | Conditional. Needs price ranges and cost drivers from your own completed jobs; none supplied. Priya supplies. If none can be supplied, Defer | Conditional, as T1 | Conditional pass, phase 2 |
| T6 Suburb pages (F5) | Fail as separate pages. Same task as F1 (E6) | Fail. No distinct job | Fail. T2 serves it | Fail. No per-suburb facts supplied | Not assessed | Reject (see section 6) |
| T7 Porcelain versus ceramic | Fail for now. Mixed intent, no observation, and buyers of tiles are not your customers | Not assessed | Not assessed | Not assessed | Not assessed | Research first |
| T8 Pages per U1 question | Fail. Unvalidated, not checked against data | Fail. A question is not a page on that basis alone [G7] | Not assessed | Not assessed | Not assessed | Research first |
| T9 to T11 Laundry, tiling, builder waterproofing | Fail for now. Real offers (CR-11) but no enquiry split or research family | Likely pass if need is shown; not assessed | Not assessed | Not assessed; no assets supplied | Not assessed | Research first |

These gate failures only stop new pages. No existing page is affected.

## 6. Page sets

**F5 suburb set (one bathroom renovation page per suburb or town). Result: Reject.**

- **Purpose and boundaries:** KR-07 records F5 as the same task as F1 with a place name, and restricts it: "Do not plan one page per suburb from this family." No members or exclusions were proposed.
- **Template utility:** none shown. No per-area facts, prices, projects or offers were supplied, so each page would differ only by the place name.
- **Member evidence:** none supplied. No presence beyond the service region in CR-11. Nothing may be invented to fill the gap.
- **Discovery and search scope:** not applicable.
- **Delivery and policy review:** Google's doorway examples include pages targeted at specific regions or cities that funnel users to one page [G4]. A set of swapped-name suburb pages fits that pattern.
- **Sample reviewed:** none, because no members exist. **Alternative:** state the areas served on `/bathroom-renovations/`, `/shower-repairs/` and `/get-a-quote/`. **Revisit only if** a real area has distinct, verified facts that readers need, assessed through the five gates and the set gate.

**U1 question pages.** If anyone proposes a page per AI-generated question, treat it as a set and reject it on the same grounds: Google says separate content for every search variation or fan-out query, made mainly to manipulate rankings or AI responses, violates its spam policies [G7]. Validated questions can become sections on T2, T3 or T5.

## 7. Overlap and consolidation

None identified in the inspected evidence. The check covered the supplied records only; the stated inventory is empty, so there is nothing to compare or consolidate.

Planned boundaries to keep the new pages from overlapping:

- `/bathroom-renovations/` versus `/shower-repairs/`: a full remodel versus fixing an existing shower without renovating. Each page links to the other for readers on the wrong page.
- `/bathroom-renovations/` versus `/bathroom-renovation-cost/`: choosing a renovator versus setting a budget. Cost detail lives in the guide; the service page links to it.

If Q1 finds live pages, run the overlap check against them before building.

## 8. Internal links and navigation

All links must be crawlable `<a href>` links to the final canonical URL, with descriptive anchors in a sentence that explains why to follow them [G3, G5]. Anchors below describe the destination; exact wording goes to the content steps.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/` | `/bathroom-renovations/` | Services section | Bathroom renovations, with a one-line summary | Route for renovation buyers | One page | A1, A2 | Tom; Priya approves | Proposed |
| L2 | `/` | `/shower-repairs/` | Services section, given equal prominence to renovations | Shower repairs, stating that you take repair jobs without a renovation | Fixes the "only full renovations" impression (E3) | One page | A1, A3 | Tom; Priya approves | Proposed |
| L3 | `/bathroom-renovations/` | `/shower-repairs/` | Near the top or in the scope section | A sentence for readers who only need a leaking or mouldy shower fixed | Sends repair readers to the right page | One page | A2, A3 | Tom; Priya approves | Proposed |
| L4 | `/shower-repairs/` | `/bathroom-renovations/` | After the process, for showers beyond repair | Bathroom renovations, when a repair is not enough | Next step when repair is not viable | One page | A2, A3 | Tom; Priya approves | Proposed |
| L5 | `/bathroom-renovations/` | `/get-a-quote/` | After scope and areas served | Request a renovation quote | Main conversion route | One page | A2, A4 | Tom; Priya approves | Proposed |
| L6 | `/shower-repairs/` | `/get-a-quote/` | After process and warranty, beside the phone number | Book a shower repair or request a quote | Conversion; many repair enquiries come by phone (E3), so the phone number sits beside the link | One page | A3, A4 | Tom; Priya approves | Proposed |
| L7 | `/bathroom-renovations/` | `/bathroom-renovation-cost/` | In a short note on pricing | What a bathroom renovation costs in your area | Budget question before enquiring | One page | A5 published | Tom; Priya approves | Proposed, phase 2 |
| L8 | `/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | After the cost ranges | Bathroom renovations; request a quote | Next step after budgeting | One page | A5 | Tom; Priya approves | Proposed, phase 2 |

**Navigation (N1, proposed):**

- **Header, every page:** logo to `/`; Bathroom renovations; Shower repairs; Get a quote; your phone number as a tap-to-call link on mobile. Four destinations are enough for this site. Do not add a menu entry for laundry, tiling or waterproofing until T9 to T11 are decided.
- **Footer, every page:** the same four links, the areas served as plain text (not links to suburb pages) and the phone number.
- **Phase 2:** the cost guide is reached through L7 and the home page; a menu entry is optional.
- Menu changes need Priya's written approval (CP-3 does not cover them). If the CMS builds the menu with JavaScript, check the rendered page for real `<a href>` links [G3].

## 9. Build order, approvals and handoffs

No action below is covered by CP-3. New pages, menu changes and content all need Priya's written approval. CP-3 will cover bug fixes to these pages only after they exist.

| Order | Action | Reason | Approval | Dependencies | Recovery | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Q1: confirm whether any domain, page, staging site or form exists; identify the web form source and E6's "both bathroom pages" | Confirmed blockers first. The answer decides whether this is a Create plan or partly an Improve plan | None needed (information) | Priya, Tom, KR-07 consultant | Not applicable | Written answer; a URL list if anything exists | Proposed |
| 2 | Approve A1 to A4, N1 and L1 to L6 | Nothing is built without written approval | Priya, written | Order 1 | Not applicable | Approval names the action IDs | Proposed |
| 3 | Secure contribution: 6 permitted repair photos, W-2 wording, written repair price range or a decision to omit it, renovation scope and permitted photos, service areas | Facts and permissions before drafting | Priya supplies | Order 2 | Not applicable | Every claim traced to a supplied record | Proposed |
| 4 | Build A1 to A4 and N1 together as the launch: `/`, `/bathroom-renovations/`, `/shower-repairs/`, `/get-a-quote/` | Core pages for the two jobs that bring enquiries (E3). Shower repairs is at launch, not later, because of the May to August goal. Being live before May does not guarantee search visibility by then | Priya, written (A1 to A4, N1) | Orders 1 to 3; CMS and form route | Unpublish or roll back to the pre-launch state | Each URL returns 200 at its final URL; indexable; no staging block or noindex carried over; self-referencing canonical; header and footer links render as `<a href>`; form test submission reaches Priya; tap-to-call works on mobile; only the 6 permitted photos used | Proposed |
| 5 | Release checks and measurement set-up | Technical verification comes before any outcome is read | Tom, within the approved build | Order 4 | Not applicable | Search Console property verified, sitemap listing the four URLs submitted, analytics events for form submits and phone taps recorded | Proposed |
| 6 | A5 `/bathroom-renovation-cost/` with L7 and L8 | F2 is ready, but the page needs your own cost data. If none can be supplied, Defer | Priya, written | Q2 data; order 5 | Unpublish | As order 4, plus price figures matched to Priya's written ranges | Proposed |
| 7 | Research first items T7 to T11 | Learn before expanding | None for research | Keyword research; enquiry log | Not applicable | Each returns a ready or not-ready finding | Proposed |

Optional score not used; the queue is short enough to order by reason.

```text
To the content steps (per Create):
A1 URL: / | Role: hub | Tasks: T1 | Audience and market: homeowners, Geelong, Bellarine Peninsula, Surf Coast, English (AU) | Boundary: orients and routes; no full service detail | Owned topics: who you are, all offers listed (incl. laundry, tiling, waterproofing), areas served | Excluded: tile or material sales, suburb lists as links | Contribution owner: Priya | Links: out L1, L2, quote; in: logo on every page | Status: proposed, awaiting approval
A2 URL: /bathroom-renovations/ | Role: service | Tasks: F1, F5 (secondary) | Boundary: full remodel; repairs go to /shower-repairs/, budgets to the cost guide | Owned: scope, process, areas served | Excluded: suburb pages, cost guide content, tile sales | Contribution: renovation photos and permissions, scope facts (Priya, not yet supplied) | Links: in L1, L4, L8, menu; out L3, L5, L7 | Status: proposed
A3 URL: /shower-repairs/ | Role: service | Tasks: F3 | Boundary: repair without renovating | Owned: regrouting, resealing, leaking showers, process (E8), W-2 warranty, price range only once confirmed in writing | Excluded: renovation scope, the 3 photos without permission, invented reviews or testimonials | Contribution: E8 (Priya) | Links: in L2, L3, menu; out L4, L6 | Status: proposed
A4 URL: /get-a-quote/ | Role: conversion | Tasks: T4 | Boundary: enquiry only | Owned: form, phone, areas served, job-type choice | Contribution: Tom (form route), Priya (privacy handling) | Links: in from every page | Status: proposed
A5 URL: /bathroom-renovation-cost/ | Role: guide | Tasks: F2 | Boundary: budgeting before quotes | Contribution: your own cost ranges and drivers (Priya, not yet supplied) | Links: in L7, home; out L8 | Status: proposed, conditional, phase 2

To the technical work (Tom): launch checks in order 4; no staging blocks in production; self-referencing canonicals; XML sitemap with the four launch URLs; tap-to-call; form delivery and spam protection; personal data handling for the form. If Q1 finds an existing domain or pages, any redirect or URL change needs its own evidence and Priya's written approval.

To keyword research (KR-07 consultant):
- F4: For readers in Geelong, the Bellarine and the Surf Coast, is "porcelain versus ceramic tiles" mainly a tile-buying task or a renovation-planning task? Observe results and say whether a non-retailer can serve it.
- U1: Which of the 40 questions match real enquiries (from Priya's log) or observed results, and which existing page task does each belong to?
- T9 to T11: Is there evidence of demand for laundry renovations, standalone floor and wall tiling, and waterproofing for builders in this market, with result observations?
- E6 note: which URLs "both bathroom pages" refers to.

To local SEO: whether a Google Business Profile exists, its service-area setup for Geelong, the Bellarine and the Surf Coast, and how the directory listing relates to it. Map packs appeared for F1, F3 and F5 (E6). No location pages follow from this.

To schema review: the four launch pages, once built, to decide what structured data accurately describes the business and its services.
```

## 10. Open items, measurement and review

**Questions for Priya (each would change a decision):**

1. **Q1:** Is there any domain, holding page, staging site or web form live now? E3 records 37 web form enquiries, CP-3 covers "existing pages", and KR-07 says it observed "both bathroom pages". If anything exists, please have Tom send the URL list; some Create decisions may become Improve.
2. **Q2:** Can you supply price ranges from completed bathroom renovations, and confirm the shower repair range in writing? This decides whether the cost guide goes ahead and whether the repair page shows a price.
3. **Q3:** In the same 13 weeks, how many enquiries were for laundry renovations, standalone tiling and builder waterproofing, and do you want more of each? This decides whether T9 to T11 get their own pages.

**Other unknowns:** the start and end dates of E3's 13-week period (Priya); the CMS and form tool (Tom); the W-2 wording (Priya).

**What would change a decision:** live pages found (Q1) turn Creates into Improve or Keep decisions after an inventory; no cost data (Q2) turns T5 into Defer; research showing a distinct need turns T7 to T11 into Create candidates for the gates.

**Baseline (before launch):** no site, so no Search Console or analytics data exists. Write `Not available`, not zero. The only baseline is E3: 48 renovation quote requests and 27 shower repair enquiries in 13 weeks (dates to be confirmed), split by phone and web form.

**Outcome measures after launch, kept separate:**

- Search Console impressions and clicks by page and query, read for F1, F2, F3 and F5 separately.
- Analytics recorded events for form submits and phone taps. These are not received enquiries.
- Priya's enquiry log, adding source (website, phone after visiting the site, directory, referral) and job type (renovation, shower repair, laundry, tiling, waterproofing).
- Jobs won and revenue from repairs, if Priya chooses to track them.

**Review triggers:**

- Technical verification right after launch (order 5).
- A first review once Search Console shows data for the launch pages over a period long enough to read.
- A seasonal review after August 2027, comparing May to August 2027 shower repair enquiries with May to August 2026 if the log covers that period. Check other explanations before crediting the site: Business Profile changes, directory activity, referrals, weather and competitors.

**Outcome confidence:** Low for every page before release. The site may help readers who currently think you only do renovations, but this plan makes no promise about rankings, traffic, indexing or timing.
