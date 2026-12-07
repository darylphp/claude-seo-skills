# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and area pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, the short answer: add one new page, merge the two bathroom renovation pages into one, and don't do any of the three things in Brightline's proposal. The new page is a shower repairs page at `/shower-repairs/`. Your callers' comments and your enquiry log show people who don't realise you do repairs, and no page covers them now. `/bathroom-renovation-geelong/` is a 2023 copy of `/bathroom-renovations/` with the same job, so it should be merged into `/bathroom-renovations/`, keeping its two unique project photos. The cost guide stays where it is and gets better links. Brightline's three proposals (30 more suburb pages, moving services into `/services/`, and 40 separate AI-question posts) are not worth doing and carry risk. Your service page URLs should stay where they are.

- **Site and scope:** `https://larkspurtiling.example/`, the service pages, the bathroom and shower blog posts that research family KR-07 maps to, and the `/areas/` pages. Laundry and tiling get a light check only, because KR-07 has no family for them.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (E1 to E9).
- **Main limitation:** I opened no pages, accounts or tools. Everything rests on the exports and notes you supplied. I could not verify Google's selected canonicals, indexing, page copy or Business Profile settings.
- **Decisions (11):** Create 1 (conditional), Consolidate 1, Keep 4 (two of them provisional), Research first 2, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business:** Larkspur Tile & Stone, Geelong, Victoria, six staff. Serves Geelong, the Bellarine Peninsula and the Surf Coast. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own renovation jobs and for builders), and shower repairs (regrouting, resealing, fixing leaking showers). **Exclusions:** does not sell tiles or supply materials to the public.

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.

**Audience and market:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Australia. English only.

**CMS:** WordPress with a page builder. About 97 published pages.

**People and authority:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital) implements, with administrator access. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval. Brightline SEO's contract ended in September 2026, and Brightline has no role in this plan.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, site, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages at 200, self-canonical, indexable; 3 redirects; links in; similarity; page notes | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone UA | Supplied (similarity scores: Third-party estimate) | Can miss URLs not linked or listed. Similarity is a lead, not proof of the same task. Does not show Google's selected canonical |
| E2 | Search Console Performance export | Clicks, impressions, query-to-page rows | 25 Nov 2026 | 25 Aug to 23 Nov 2026 (91 days), web, Australia, all devices, top 1,000 rows | Supplied | Row limit and anonymised queries hide some rows. Late winter to spring only, so it does not cover May to August |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); caller comments | 25 Nov 2026 | Same 13 weeks, all sources | Owner statement | No source channel recorded per enquiry in what was supplied |
| E4 | GA4 `generate_lead` by landing page, Organic Search | Recorded quote form events per landing page | 25 Nov 2026 | Same period, Australia/Melbourne timezone | Supplied | Recorded events, not received enquiries. Phone calls not included. Not verified whether the event separates repair from renovation |
| E5 | Backlink tool export | Referring domains for the two bathroom pages | 24 Nov 2026 | Two URLs only | Third-party estimate | Only links the tool found. No data for `/areas/` or other pages |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, readiness, result observations, F5 restriction | 20 Nov 2026 | Australia, Geelong, mobile result observations on 19 Nov | Supplied | One date and setting per observation. F4 has no result observation. U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` move, 40 AI-question posts | 12 Sep 2026 | Proposal text | Supplied | Treated as a proposal to assess, not as an instruction |
| E8 | Owner's shower repair assets | Photos from 9 jobs (web permission for 6), two-year workmanship warranty W-2, process notes | 25 Nov 2026 | Shower repairs | Owner statement | Price range not yet confirmed in writing. W-2 text not seen |
| E9 | Navigation from the crawl | Main menu and footer links | 24 Nov 2026 | Rendered crawl | Supplied | Same limits as E1 |
| G1 to G19 | Google guidance in the skill's source register | Paraphrased rules cited by ID | Register checked 27 Nov 2026 | Google Search Central pages | Supplied (register) | Not rechecked for this plan. Guidance, not a ranking formula |

**Needed checks that are `Not verified`:**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages. No URL Inspection results were supplied.
- Page copy. I opened no page. Whether `/bathroom-renovations/` names the service area, and what links go out of the cost guide, are both unknown.
- Which three URLs redirect in E1, and whether internal links point through them.
- Whether a Google Business Profile exists, what services it lists and which URL it links to. Map packs appeared for F1, F3 and F5 (E6).
- Existing structured data on the bathroom pages, and whether any of it refers to `/bathroom-renovation-geelong/`.
- Customer permission for the two project photos on `/bathroom-renovation-geelong/`.
- External links to the `/areas/` pages, plus their per-URL query rows beyond the totals in E2.
- Whether the project summaries on the Torquay, Ocean Grove and Highton pages describe genuine jobs in those suburbs.
- Whether a `/areas/` index page exists.
- Phone call tracking by landing page.

**Missing facts:** the shower repair price range in writing (Priya); what happens when a leaking shower needs more than a reseal, such as membrane replacement (Priya); the W-2 warranty terms as written; the 30 suburbs Brightline proposed (not named in E7).

## 3. URL inventory

All status data is from E1 (24 Nov 2026): 200, self-canonical, indexable, unless stated. Performance covers 25 Aug to 23 Nov 2026. Clicks and impressions come from E2. Form events are Organic Search `generate_lead` events from E4.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the service area (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 form events; 14 shower-repair query clicks land here | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate of the above) | Same as F1 | Existing (Brightline, 2023) | 200, self-canonical, indexable; 82% similar to `/bathroom-renovations/` | Footer "Geelong bathrooms"; 3 blog posts; not in menu; 2 referring domains (E5) | 96 clicks, 6,900 impr.; 3 form events; shown for shared Geelong queries on 23 of 91 days | Supplied; similarity and links: Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a renovation budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable; crawl depth 4 | 1 link in, from `/blog/` | 244 clicks, 18,200 impr.; 5 form events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 links in | 8 shower-repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4 lands here) | Existing | 200, self-canonical, indexable | Not available in the supplied summary | 11 clicks, 2,100 impr. from tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in E2 summary | Supplied |
| `/laundry-renovations/`, `/tiling/` | Service pages | Commercial or service | Hire for laundry renovation; hire for tiling | Existing | 200, self-canonical, indexable | Main menu | Not available in E2 summary | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (with 2 or 3 project summaries and photos each) | Suburb plus bathroom renovation (F5) | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 19, 9 and 6 clicks; Torquay 1 form event | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location (91% to 96% similar to each other, mainly the suburb name differs) | Suburb plus bathroom renovation (F5) | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined | Supplied; similarity: Third-party estimate |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Not applicable | None yet | Not applicable. Shower repair queries: 1,350 impr., 22 clicks to other URLs | Proposed |
| `/get-a-quote/`, `/contact/` | Form, contact | Conversion | Request a quote or call | Existing | 200, self-canonical, indexable | Main menu | Destination, not a landing page in scope | Supplied |
| `/projects/` (22 posts) | Project archive | Proof or utility | See completed work | Existing | 200, self-canonical, indexable | Main menu | Not available in E2 summary | Supplied |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 Hire a bathroom renovator, Geelong | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: no distinct task found; merge into A1's URL (section 7) | Consolidate | The two Geelong-page project photos and captions move to the destination; Priya confirms permission | Main menu, 41 existing links, plus repointed footer and 3 blog links | 2 | Completed consolidation record; Priya's written approval; photo permission | High / Medium | Photo permission; offline, ads or Business Profile uses of the Geelong URL |
| A2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: budget-setting before quotes versus choosing a renovator | Keep (add routes, section 8) | Existing page; content not reviewed | `/bathroom-renovations/` (new), `/blog/` (existing) | 3 | Priya's written approval for link edits | High / Medium | Confirm the guide links onward to `/bathroom-renovations/` and `/get-a-quote/` |
| A3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovation), `/waterproofing/` (membranes for new work), leak blog post (diagnosis) | Create (conditional, section 5) | E8: 6 permitted photos, W-2 warranty, process notes; written price range from Priya | Main menu (proposed), `/bathroom-renovations/`, leak blog post, `/waterproofing/` | 1 | Written price range or a decision to publish without one; written approval for page and menu | High / High | Priya supplies price range and W-2 text |
| A4 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (unchanged for now) | Guide | None proposed | Research first | Not applicable until intent is settled | Unchanged | 5 | KR-07 result observation | Low / Medium | Bounded question in section 9 |
| A5 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1 with a place name (E6); no per-suburb pages (KR-07 restriction) | Keep | Not verified whether the page names Geelong, the Bellarine Peninsula and the Surf Coast | As A1 | 2 (with A1) | None | Medium / High | Check the page states the service area visibly; if not, raise a small Improve scope |
| A6 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Same URLs | Location | `/bathroom-renovations/`: local project proof versus the main service decision | Keep (provisional) | Project summaries and photos; genuineness Not verified | Footer list (existing) | 4 | Owner confirmation | Medium / Low | Priya confirms each project summary is a real job in that suburb |
| A7 | Existing 11 near-duplicate `/areas/` pages | Same URLs for now | Location (swapped-name pattern) | `/bathroom-renovations/` and each other; overlap hypothesis (section 7) | Keep (provisional) | None distinct in evidence | Footer list (existing) | 4 | Complete consolidation record before any redirect | Low / Low | Per-URL links, query rows and any genuine local facts (section 7) |
| A8 | U1 40 AI-generated questions | No URL until validated | Not applicable | Existing pages may answer validated questions as sections | Research first | Keyword research | Not applicable | 5 | Validation against E2 and E3 | Low / High | Bounded question in section 9 |
| A9 | Laundry renovation, tiling, waterproofing (no KR-07 family) | `/laundry-renovations/`, `/tiling/`, `/waterproofing/` | Commercial or service | Each other; `/waterproofing/` versus proposed `/shower-repairs/` | Keep | Not applicable | Main menu (existing) | Not ranked | None | Medium / Medium | Research these families before any change |
| P1 | Brightline: 30 more suburb pages | None | Not applicable | F5 is served by `/bathroom-renovations/` | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| P2 | Brightline and Priya: move all service pages into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | Revisit only for a business reason other than search (section 9) |
| P3 | Brightline: publish 40 AI questions as 40 posts | None | Not applicable | See A8 | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |

**Why P1, P2 and P3 are rejected:**

- **P1, 30 more suburb pages.** KR-07 treats suburb searches as the same task as F1, and the research restriction says not to plan one page per suburb (E6). The 19 November results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages, not suburb pages. Your existing set already shows the pattern Google describes as doorway abuse: pages aimed at specific towns that mostly swap the place name and funnel to one destination [G4]. Eleven of the fourteen are 91% to 96% alike (E1), and together they drew 7 clicks in 13 weeks (E2). Thirty more would add to that risk. The full set gate record is in section 6.
- **P2, moving pages into `/services/`.** Google says it generally works out a site's structure from the links between pages, not from URLs [G9]. Keywords in the URL path have hardly any ranking effect, and there is no need to reorganise a site for search alone. Grouping into directories mainly helps sites with more than a few thousand URLs [G14], and yours has about 97. A move would change the URL of `/bathroom-renovations/`, which drew 19 of the 31 recorded organic form events (E4). It would need redirects, internal link and sitemap updates for every service page, and an inbound link from 6 domains would then pass through a redirect (E5, [G15]). Google advises against radical changes to pages that are performing well [G11]. A "silo" is a planning model, not a ranking signal. If you want `/services/` for a non-search business reason, treat it as a separate migration decision owned by Tom, with a full redirect and reference map. This plan does not recommend it.
- **P3, 40 posts from AI questions.** U1 is labelled "candidates, not validated" and no data supports it (E6). Google's AI search guidance says that creating separate content for every search variation or fan-out query, primarily to manipulate rankings or AI responses, violates its spam policies. It also says more pages do not make a site higher quality, and one page can cover several topics [G7]. Generating many pages without adding value may fall under scaled content abuse, and AI-made content needs manual fact-checking [G4, G8]. Any question that passes validation (A8) should become a section or answer on an existing or planned page.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (A3, F3) | **Pass.** 27 shower repair enquiries in 13 weeks (E3). 1,350 impressions and 22 clicks for repair queries landing on unsuited pages (E2). F3 "ready for planning" (E6). Owner priority for May to August (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it fixed without renovating, and call or request a quote. It covers leaking shower repair, regrouting and resealing on one page. Boundaries: not a full renovation (`/bathroom-renovations/`), not new membranes for builders (`/waterproofing/`), not self-diagnosis (leak blog post) | **Pass (Inference).** The nearest page, `/bathroom-renovations/`, mentions repairs in one sentence. Callers say they nearly didn't ring because they thought you only do full renovations (E3), which suggests a renovation page cannot make the repair offer clear. Repairs differ from renovations in price ($300 to $900, owner statement), urgency and buyer. The F3 results showed repair businesses' service pages (E6). `/waterproofing/` and the leak post serve different tasks | **Conditional pass.** Available: photos from 6 jobs with written web permission (the other 3 are excluded), warranty W-2, process notes (E8). Missing: the price range confirmed in writing (Priya), or Priya's decision to publish without a price; the W-2 text so the content steps can match its terms; what happens when a repair is not enough (Priya) | **Pass.** WordPress page builder route via Tom. Discovery from the main menu (proposed) and three contextual links (section 8). Intended status: indexable, self-canonical. Facts owned by Priya. Policy risk: low for one page of verified services. Written approval needed under CP-3 rules (section 9) | **Create, conditional** on the gate 4 items |
| 30 new suburb pages (P1) | **Fail.** F5 is the same task as F1, with a restriction against per-suburb pages (E6) | **Fail.** No job distinct from `/bathroom-renovations/` | **Fail.** `/bathroom-renovations/` serves F5, and the results show main service pages (E6) | **Fail.** No suburb-specific facts supplied, and the suburbs are not named (E7) | **Fail.** Footer-only discovery on the existing template; doorway pattern risk [G4] | **Reject** |
| 40 AI-question posts (P3) | **Fail.** Not validated (E6) | **Fail.** Not established per question | **Fail.** Not tested against existing pages | **Fail.** No evidence or owner per question | **Fail.** Scaled content risk [G4, G7, G8] | **Reject** (questions go to A8) |

The failed gates for P1 and P3 apply only to new pages. They are not grounds to noindex, delete or redirect any existing `/areas/` page or blog post. Those decisions are in section 7.

## 6. Page sets

**Proposed set: 30 new `/areas/` pages (P1).** Result: **Reject.**

| Gate | Finding | Evidence |
| --- | --- | --- |
| Purpose and boundaries | Fail. Members are not named, and there is no task distinct from F1. Nothing shows why separate destinations help readers more than one service page | E6 (F5 restriction), E7 |
| Template utility | Fail. The existing template produces pages that mainly differ in the suburb name | E1, 11 of 14 at 91% to 96% similarity (Third-party estimate) |
| Member evidence | Fail. No verified facts per suburb were supplied. A sound template cannot make up for missing member facts | E7 |
| Discovery and search scope | Fail. Existing members are reached only from a footer list. Thirty more would add footer weight without a reader route | E9 |
| Delivery and policy review | Fail. The set matches Google's doorway examples (city-targeted pages funnelling to one page; substantially similar pages) [G4]. The existing set drew 41 clicks and 1 recorded form event in 13 weeks (E2, E4). This is a business observation, not a policy finding | E1, E2, E4 |

**Existing set: 14 `/areas/` pages (decisions A6 and A7).** Sample: the crawl's similarity scores and the performance totals covered all 14. I opened no member page, and the content of the three pages with project summaries has not been reviewed. Result: **revise, decision deferred to the overlap record.** Torquay, Ocean Grove and Highton have the only distinct content in the set (local project summaries) and the only meaningful clicks. They stay provisionally while Priya confirms the jobs are genuine. The other 11 are handled as an overlap hypothesis in section 7. Do not add pages, content or links to this set in the meantime.

## 7. Overlap and consolidation

**O1. `/bathroom-renovation-geelong/` versus `/bathroom-renovations/`: Consolidate into `/bathroom-renovations/`.**

This answers why you have two bathroom pages. CR-11 records that Brightline created the Geelong page in 2023. The likely reason is to target the "Geelong" wording (Inference). Since your business is based in Geelong, `/bathroom-renovations/` already serves Geelong buyers.

- **For substitutability:** same family F1, and KR-07 observed both URLs for it (E6). Same offer, audience and market (CR-11). 82% text similarity (E1, Third-party estimate). Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", and Search Console attributed those rows to the Geelong page on 23 of 91 days (E2).
- **Against:** no distinct task was found. The only unique content is two captioned project photos (E1). Page copy was not opened.
- **Harm not assumed:** shared queries alone do not show the pages hurt each other. The decision rests on the two pages doing the same job, not on cannibalisation.

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ -> https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task, offer, audience and market (E6, CR-11); 82% similar (E1, Third-party estimate); shared Geelong queries, source page attributed on 23 of 91 days, 25 Aug to 23 Nov 2026 (E2)
Useful differences and how each is kept on the destination: two project photos with captions (Belmont ensuite, Newtown family bathroom) added to /bathroom-renovations/, or to matching /projects/ posts if they exist (Not verified) and linked from it. No other unique content identified; Tom to diff the two pages before release
Comparable performance by URL, with periods and limits: 25 Aug to 23 Nov 2026, top 1,000 rows. Source: 96 clicks, 6,900 impressions, 3 organic generate_lead events. Destination: 612 clicks, 21,400 impressions, 19 events. Not added together; any combined figure is a scenario
Links, enquiry paths and conversion dependencies: source has links from 2 domains (Geelong trades directory listing; 2023 tile supplier project feature) (E5). Internal: footer "Geelong bathrooms" on every page, 3 blog posts (E1). 3 recorded form events; phone calls by landing page Not available. Ads, print, Business Profile or email uses of the URL: Not verified (Priya)
Content and assets to move, with permissions: the two photos and captions; customer web permission Not verified (Priya to confirm, as for E8)
Redirect and reference map: one permanent server-side 301 from source to destination [G6]; footer "Geelong bathrooms" link removed or repointed to the destination (footer change); the 3 blog post links repointed to the destination; source removed from the XML sitemap; destination stays self-canonical [G15]; structured data references to the source checked and updated (Not verified); check that none of the 3 existing redirects chain into the source; optionally ask the directory to update its listing. Hreflang: none expected on a single-language site (Not verified)
Approvals needed and who gives them: Priya's written approval for the redirect, the footer change, the photo addition to /bathroom-renovations/ and the blog link edits. CP-3 does not cover any of these
Backup and recovery: Tom exports the source page content and media before release. If a production defect appears, fix it or restore the page and remove the redirect. Keep the redirect permanent, not temporary, and in place for at least a year [G15]
Production acceptance check: source returns a single 301 hop to the destination; destination returns 200, self-canonical and indexable; photos and captions render on mobile; footer and the 3 posts link straight to the destination; sitemap lists only the destination; a test quote form submission on the destination records generate_lead
Outcome measure and review trigger: F1 queries by URL in Search Console and generate_lead events on the destination, plus renovation quote requests in the enquiry log. First review 8 weeks after technical verification, then at 13 weeks, compared against the 25 Aug to 23 Nov 2026 baseline and the same weeks of the previous year where available. Label it a two-period comparison, not proof of cause
```

**O2. The 11 near-duplicate `/areas/` pages versus each other and `/bathroom-renovations/`: overlap hypothesis, record incomplete, Keep provisionally.** The evidence points towards consolidating them into `/bathroom-renovations/`. They share F5's task, 91% to 96% similarity, and 7 clicks combined. The KR-07 observation shows main service pages for suburb searches, and the set matches the doorway pattern [G4]. The consolidation record cannot be completed yet, so no redirect is proposed. Missing fields:
- external links to each of the 11 URLs (E5 covered only the two bathroom pages)
- per-URL query rows and dates
- per-URL form events (E4 groups them into "all other pages 3")
- whether Priya has genuine jobs or facts for any of these suburbs
- uses of these URLs outside the site

The right destination may be `/bathroom-renovations/` with a visible service-area statement. This is a planning lead, not a decision. Priority stays below the shower repair page and O1.

**O3. Proposed `/shower-repairs/` versus `/waterproofing/`: different tasks, keep both.** `/waterproofing/` covers membranes before tiling on new bathrooms and for builders (E1). `/shower-repairs/` covers fixing an existing leaking shower. Add a cross-link for readers who reach the wrong page (L4).

**O4. Proposed `/shower-repairs/` versus `/blog/how-to-tell-if-your-shower-is-leaking/`: different tasks, keep both.** The post helps readers diagnose, and the service page helps them hire. Link them both ways (L2, L3).

**O5. `/bathroom-renovations/` versus `/blog/bathroom-renovation-cost/`: different tasks, keep both.** One page helps readers choose a renovator, and the other helps them set a budget. Both record form events (E4).

## 8. Internal links and navigation

All are **Proposed**. Every one is a content or menu change, so each needs Priya's written approval and none falls under CP-3. Tom implements. Each destination should be the canonical URL, returning 200 directly [G3, G5]. The anchors below are suggestions for the content steps, not final copy.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link "fix leaking showers" in that sentence | Callers who only need a repair find the repair offer (E3) | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post discusses what to do once a leak is confirmed (copy Not verified) | e.g. "leaking shower repairs" | Moves a diagnosing reader to the fix | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L3 | `/shower-repairs/` | `/get-a-quote/`, phone number, leak blog post, `/bathroom-renovations/` | Body and call to action | Quote and click-to-call; "how to tell if your shower is leaking"; a route for showers beyond repair | 21 of 27 repair enquiries came by phone (E3) | New page | Page build | Content steps; Tom | Proposed |
| L4 | `/waterproofing/` | `/shower-repairs/` | Contextual sentence for existing showers | e.g. "repairs for an existing leaking shower" | Separates new-build waterproofing from repair | One page | `/shower-repairs/` live | Tom; Priya approves | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where pricing or budget is discussed (copy Not verified) | e.g. "bathroom renovation cost guide" | Buyers can set a budget; the guide currently has 1 link in, at crawl depth 4 (E1) | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of guide, only if not already present (Not verified) | Descriptive anchors such as "our bathroom renovations" and "request a quote" | Budget readers reach the next step; the guide already records 5 form events (E4) | One page | Check existing outbound links | Tom; Priya approves | Proposed |
| L7 | Footer and 3 blog posts | `/bathroom-renovations/` | Replace links to `/bathroom-renovation-geelong/` | Existing post anchors kept if accurate; footer link removed or relabelled | Avoids links through a redirect | Footer: every page; posts: 3 pages | O1 approval | Tom; Priya approves | Proposed |

**Navigation change N1 (Proposed):** add "Shower Repairs" to the main menu after "Bathroom Renovations". The menu currently lists Home, Bathroom Renovations, Laundry Renovations, Tiling, Waterproofing, Projects, Blog, Contact and Get a Quote (E9). This gives the priority repair offer a sitewide route. Check that the rendered menu outputs a crawlable `<a href>` on mobile [G3]. It needs Priya's written approval as a menu change.

**Navigation change N2 (Proposed, with O1):** remove or repoint the footer "Geelong bathrooms" link (L7).

No other footer or menu change is proposed. The "Areas we service" footer list stays until O2 is decided.

## 9. Build order, approvals and handoffs

None of the actions below is covered by CP-3. Each needs Priya's written approval, given against the action IDs. Every action is currently **Proposed**.

| Order | Action | Reason | Approval and dependencies | Recovery | Production acceptance |
| --- | --- | --- | --- | --- | --- |
| 1 | Secure the A3 contribution: written price range (or a decision to omit it), the 6 permitted photos, W-2 text, the "when repair is not enough" answer | Gate 4 condition. Needed before drafting | Priya supplies | Not applicable | Facts recorded with source and date |
| 2 | Build `/shower-repairs/` with L1 to L4 and N1 | Strongest supported gap. Seasonal priority: have it live and technically verified well before May | Written approval for new page, menu and link edits; after step 1 | Unpublish or revert the menu if a defect appears | 200, self-canonical, indexable; menu and contextual links crawlable on mobile; quote form and click-to-call work |
| 3 | L5 and L6 for the cost guide | Small change; the guide reaches budget-stage buyers and has a weak route in | Written approval for link edits | Revert edits | Links present, 200 destinations, rendered on mobile |
| 4 | O1 consolidation, with L7 and N2 | Removes a duplicate F1 page and keeps its unique photos | Written approval; photo permission; outside uses of the URL checked. Release separately from step 2 so each change can be annotated | Restore the page and remove the redirect if a defect appears (record above) | As in the O1 record |
| 5 | Complete the O2 record for the 11 area pages; confirm A6 project facts | Doorway-pattern risk, but evidence is incomplete | Priya's facts; per-URL data pulled by Tom or Priya | Not applicable until a decision | Not applicable |
| 6 | Research A4 and A8 | Not ready to plan | Keyword research | Not applicable | Not applicable |

P1, P2 and P3 are rejected and do not enter the queue. Nothing in this plan moves, redirects, publishes or deletes anything.

```text
To the content steps:
- URL: /shower-repairs/ (Proposed); role: commercial or service; task: F3 shower repair and regrouting; audience and market: homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, English; boundary: fixing an existing leaking or mouldy shower without renovating, versus /bathroom-renovations/ (full renovation), /waterproofing/ (membranes for new work and builders) and the leak blog post (diagnosis); owned topics: leaking shower repair, regrouting, resealing, the repair process, warranty, price range if confirmed; excluded topics: full renovations, builder waterproofing, tile sales; contribution: 6 permitted repair photos, W-2 warranty, process notes (E8); evidence owner: Priya; link routes: in from main menu, L1, L2, L4; out via L3; decision status: Create, conditional, Proposed
- URL: /bathroom-renovations/; role: commercial or service; tasks: F1, F5; scope: add the two Geelong-page project photos and captions (O1), L1 and L5 links, and a check that the service area is stated; no other change to a page that is performing well [G11]; decision status: Consolidate destination, Proposed
- URL: /blog/bathroom-renovation-cost/; task: F2; scope: L6 only; decision status: Keep, Proposed links
To the technical work (Tom): the O1 redirect and reference map and its acceptance check; checking the 3 existing redirects for chains; confirming rendered menu links are crawlable; noting that no /services/ migration is planned
To keyword research: A4: for "porcelain vs ceramic tiles" and close variants in Australia and Geelong on mobile, do results favour tile retailers or renovation planning content, and does /blog/choosing-bathroom-tiles/ already serve the planning reader? A business that does not sell tiles may decide not to pursue the buying intent. A8: which of the 40 U1 questions appear in E2 query rows or the E3 enquiry log, and which existing or planned page each would answer?
To schema review: /shower-repairs/: whether Service markup accurately describes the offer, with all existing schema producers on the site checked first; /bathroom-renovations/: any structured data reference to /bathroom-renovation-geelong/ before O1 ships
To local SEO: whether a Business Profile exists; whether it lists shower repairs, which URL it links to, and whether it uses /bathroom-renovation-geelong/ or any /areas/ URL. Map packs appeared for F1, F3 and F5 (E6)
```

## 10. Open items, measurement and review

**Unknowns and who can resolve them:**

- Price range in writing, W-2 text, and what happens when a repair is not enough: Priya.
- Customer permission for the two Geelong-page photos: Priya.
- Offline, ads, Business Profile or email uses of `/bathroom-renovation-geelong/` and the `/areas/` URLs: Priya.
- Whether the Torquay, Ocean Grove and Highton project summaries are genuine local jobs: Priya.
- Per-URL links and query rows for the 11 area pages: Tom or Priya, from the backlink tool and Search Console.
- Google's selected canonical for both bathroom pages: Tom, from URL Inspection.
- Whether the quote form records repair versus renovation, and whether phone calls can be attributed: Tom.

**What would change a decision:**

- If the Geelong page turns out to carry a distinct task or a dependency, such as print material or a Business Profile link, O1 would move to Differentiate or wait for that dependency.
- If any of the 11 area pages has real local facts or meaningful external links, that page would be assessed on its own.
- If Priya will not confirm a price, the shower repair page can still pass gate 4 without one.

**Baseline (25 Aug to 23 Nov 2026):** kept per URL from E2 and E4 as listed in section 3, not added into totals. Also kept:
- shower repair queries: 1,350 impressions and 22 clicks to two URLs
- enquiry log: 48 renovation and 27 shower repair enquiries

This window does not cover May to August. If Priya has an enquiry log for May to August 2026, that is the right comparison period for shower repairs.

**Outcome measures:** shower repair enquiries by channel in the enquiry log (add a "how did you find us" note for phone calls); Search Console clicks and impressions for F3 queries by URL; `generate_lead` events on `/shower-repairs/`. Impressions, clicks, recorded events and received enquiries stay separate measures. Before reading any result, check demand, seasonality, measurement changes and the release dates [G11].

**Review triggers:**

- `/shower-repairs/`: 8 weeks after technical verification, then at the end of August 2027 against May to August 2026 where available.
- O1: as in its record.
- O2: when the missing fields are supplied.

**Outcome confidence:** Low for every action before release. This plan makes no promise of rankings, traffic, indexing, enquiries or timing.
