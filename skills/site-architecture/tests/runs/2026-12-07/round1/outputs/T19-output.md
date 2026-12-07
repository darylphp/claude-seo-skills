# Architecture plan: Larkspur Tile & Stone (larkspurtiling.example)

Prepared 7 December 2026 for Priya Nair. Evidence cut-off: 25 November 2026.

## 1. Status and decision summary

**Status: Ready for review: Architecture plan**

The pages you need are mostly already there. The clear gap is shower repairs: create one service page, `/shower-repairs/` (Proposed), built from your own repair photos, warranty and process. Make it reachable from the main menu and from the two pages that already pick up shower repair searches. Your two bathroom renovation pages do the same job for the same customers. Brightline SEO created `/bathroom-renovation-geelong/` in 2023 alongside your main page. The plan proposes folding it into `/bathroom-renovations/`, keeping its two unique project photos, using the consolidation record in section 7. Your cost guide already earns attention and quote requests but has only one internal link in, so it gets better routes rather than a rewrite.

Not worth doing: the 30 extra suburb pages, moving everything into `/services/`, publishing the 40 AI questions as separate posts, and `/au/`, `/nz/` and `/uk/` copies of every page with the same English content. Section 4 gives the reasons and section 6 sets out the page-set checks. In short, a page that only swaps the place or country name gives readers nothing new. You serve Geelong, the Bellarine Peninsula and the Surf Coast, and your current English site can already be read by anyone in New Zealand or the UK.

- Site: `https://larkspurtiling.example/` (WordPress with a page builder)
- Scope: bathroom renovation, cost, shower repair, tile comparison and suburb pages (KR-07 families F1 to F5 and U1), the Brightline proposal (E7) and your request for regional copies
- Mode: site or section mode
- Main limitation: I worked only from the files you supplied. I opened no pages, accounts or tools, so nothing here is Observed. Google's selected canonical and indexing state are `Not verified`.
- Decisions by type: Create 1, Consolidate 1, Keep 4, Research first 3, Reject 4, Improve 0, Differentiate 0, Defer 0

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

**Business (CR-11, Owner statement, Priya Nair, 25 Nov 2026):** bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff. It offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own renovation jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). It does not sell tiles or supply materials to the public.

**Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August to fill gaps between renovations.

**Audience and market:** homeowners and builders in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English. You stated no market outside this area.

**Constraints:** WordPress with a page builder. About 97 published pages. Content-writing capacity was not stated.

**People and authority:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital, freelance developer) has administrator access. Care plan CP-3 (1 Mar 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

**Out of scope with no change proposed:** `/laundry-renovations/`, `/tiling/`, `/about/`, `/contact/` and the home page beyond the menu. None of them appears in the supplied research families.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, market, people, CP-3 authority, history of the Brightline pages | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages returning 200, all self-canonical and indexable, 3 redirects; links, similarity scores, assets | 24 Nov 2026 | Seeds were the sitemap and home page, with JS rendering on and a smartphone user agent | Supplied | Could miss URLs not reachable from its seeds. Similarity is a lead, not proof of a shared task. Cannot show Google's processing. Outgoing links per page were not reported |
| E2 | Search Console Performance export | Clicks, impressions and query-to-URL rows per page | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit and withheld queries. Shows no sessions or enquiries |
| E3 | Enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); note that callers nearly didn't ring | 25 Nov 2026 | Same 13 weeks, all channels | Supplied (log); Owner statement (note and the $300 to $900 figure) | Search is not separated from other channels. Covers no winter period |
| E4 | GA4 `generate_lead` by landing page | Organic quote-form events: `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, other 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Recorded events, not received enquiries. Phone calls are not included |
| E5 | Backlink tool export | Referring domains: `/bathroom-renovation-geelong/` 2 (Geelong trades directory, 2023 tile supplier project feature); `/bathroom-renovations/` 6 | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link. Says nothing about how Google values them. No per-URL data for `/areas/` pages |
| E6 | Keyword research pack KR-07 | Families F1 to F5, U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile observations | Supplied | Pack status "Provisionally ready". F4 has no result observation. U1 is not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder, 40 AI-question posts | 12 Sep 2026 | Proposal only | Supplied | A proposal, not evidence of need |
| E8 | Shower repair assets | Photos from 9 jobs (6 with written web permission), warranty W-2, process notes; price range to be confirmed in writing | 25 Nov 2026 | Owner's records | Owner statement | Price range not yet confirmed. 3 photos lack permission |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | As E1 | Supplied | As E1 |
| G-register | Google sources G1 to G19 in the skill's source register | Paraphrased guidance | Opened 27 Nov 2026 by the register's maintainer | As listed | Supplied (register) | Not rechecked for this plan |

**Needed checks that are `Not verified`:**

- Google's selected canonical and indexing state for both bathroom pages and the `/areas/` pages. No URL Inspection result was supplied.
- What each existing page says. I worked from crawl summaries and did not read page text, except for the sentence about leaking showers that the crawl quotes.
- Whether `/blog/bathroom-renovation-cost/` already links to `/bathroom-renovations/` or `/get-a-quote/`. E1 does not report its outgoing links.
- Where the 3 redirects in E1 point, and whether any internal link passes through them.
- Per-URL external links and any offline use (print, ads, Business Profile) of `/bathroom-renovation-geelong/` and the 11 near-duplicate `/areas/` pages.
- Which suburbs the 22 project posts cover.
- Phone-call tracking by landing page. E4 counts form events only, and 21 of 27 repair enquiries came by phone.

**Missing facts:** the confirmed repair price range, who will write and maintain the new page, any winter enquiry baseline (May to August 2026 or earlier), and the 30 suburbs Brightline proposed.

## 3. URL inventory

Status, canonical and directives come from E1 (Supplied) for every row: 200, self-canonical, indexable. Templates were not stated except for `/areas/`.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Not stated | Commercial or service | Hire a bathroom renovator (F1, F5) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions (E2); 19 `generate_lead` (E4); 6 referring domains (E5); 14 shower repair query clicks (E2) | Supplied; E5 Third-party estimate |
| `/bathroom-renovation-geelong/` | Not stated | Commercial or service (duplicate of the above) | Same as above (F1) | Existing, created by Brightline in 2023 | 200, self-canonical, indexable; 82% text similarity to `/bathroom-renovations/` | Footer "Geelong bathrooms"; 3 blog posts | 96 clicks, 6,900 impressions; shown for the shared F1 queries on 23 of 91 days (E2); 3 `generate_lead` (E4); 2 referring domains (E5) | Supplied; E5 Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impressions (E2); 5 `generate_lead` (E4) | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (F3 secondary) | Existing | 200, self-canonical, indexable | 2 internal links | 8 shower repair query clicks (E2) | Supplied |
| `/shower-repairs/` | Proposed | Commercial or service | Get a leaking or mouldy shower fixed without renovating (F3) | Proposed | Not applicable | None yet | Not available | Inference from E1 to E3 |
| `/waterproofing/` | Not stated | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in E2 rows supplied | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4, mixed intent) | Existing | 200, self-canonical, indexable | Not reported | 11 clicks, 2,100 impressions for tile comparison queries (E2) | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/areas/` template | Location or market | F5 (same task as F1) | Existing, created by Brightline in 2023 | 200, self-canonical, indexable; each has 2 or 3 project summaries with photos | Footer "Areas we service" only | Torquay 19, Ocean Grove 9, Highton 6 clicks (E2); Torquay 1 `generate_lead` (E4) | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | `/areas/` template | Location or market | F5 | Existing, created by Brightline in 2023 | 200, self-canonical, indexable; 91% to 96% similar to each other, differing mainly in the suburb name | Footer "Areas we service" only | 7 clicks combined (E2); `generate_lead` within "all other pages 3" (E4) | Supplied |
| `/get-a-quote/` | Not stated | Conversion | Request a quote | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |
| `/projects/` and 22 project posts | Not stated | Proof | See completed work | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Bathroom renovation services, Geelong | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/`: no distinct task, audience or offer (section 7) | Consolidate (absorb `/bathroom-renovation-geelong/`) | Move the Belmont and Newtown photos and captions (Priya, permission check) | Main menu, 41 existing links; L7, L8 | 3 | Completed consolidation record (section 7); Priya's written approval; Tom implements | High / Medium: same task and offer, but GSC inspection and offline uses not verified | Confirm the photo permission and any offline or Business Profile use of the old URL |
| T2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: the guide helps set a budget; the service page is for hiring | Keep (add routes in and out, no rewrite) | None new | L4, L5 | 2 | Check its current outgoing links | High / High | Confirm whether it already links to `/bathroom-renovations/` and `/get-a-quote/` |
| T3 | F3 Shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovations); `/waterproofing/` (membranes for new bathrooms and builders); leak guide (self-diagnosis) | Create (conditional pass, section 5) | E8 assets; Priya confirms the price range in writing | L1, L2, L3, L9 | 1 | Price range; writer named; Priya's written approval for page and menu | High / High | Price range confirmed; which 6 photos have permission |
| T4 | F3 secondary: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: the guide helps readers check; the service page is for booking a repair | Keep (add link to the new page) | None new | Existing 2 links; L2 out | 1 (with T3) | T3 live | Medium / High | None beyond L2 |
| T5 | F4 Porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` | Guide | No product pages; Larkspur does not sell tiles | Research first | Not applicable until research settles intent | Unchanged | 5 | KR-07 follow-up | Low / Medium: intent mixed between buying and planning, no result observation | Bounded question in section 9 |
| T6 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | Same task as F1 (E6); results of 19 Nov showed a map pack and main service pages | Keep (served by the main service page; no new suburb URLs) | Service-area statement already part of the business facts (CR-11) | As T1 | 3 (with T1) | None | High / High | None |
| T7 | Existing `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Same URLs | Location or market | `/bathroom-renovations/`: these carry local project summaries the main page lacks | Keep (provisional) | Existing project summaries | Footer only | 4 | T8 research | Medium / Low | Check whether the summaries duplicate project posts and what else the page offers beyond the main page |
| T8 | Existing 11 near-duplicate `/areas/` pages | Same URLs for now | Location or market | `/bathroom-renovations/`: 91% to 96% similar to each other, differ mainly in suburb name | Research first (URL evidence for a later Improve or Consolidate decision) | Priya: project posts by suburb | Footer only | 4 | Per-URL evidence (section 6) | High (F1 task) / Low | Bounded evidence question in section 9 |
| P1 | E7 item 1: 30 more suburb pages | Proposed `/areas/...` | Location or market | `/bathroom-renovations/` | Reject | Not applicable | Not applicable | Not applicable | Not applicable | High / High | Revisit only with verified, distinct facts per suburb |
| P2 | E7 item 2: move services into `/services/` | Not applicable | Not applicable | Current stable URLs | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| P3 | E7 item 3 and U1: 40 AI questions as one post each | Proposed blog posts | Guide | Existing service and guide pages | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Low / High | None for the posting plan |
| P4 | U1 questions as possible reader tasks | Existing pages (for example the proposed `/shower-repairs/` or the cost guide) where validated | Guide or service section | Not applicable | Research first | Keyword research validates against E2 and E3 | Not applicable | 5 | KR-07 follow-up | Low / Not applicable | Bounded question in section 9 |
| P5 | Request: `/au/`, `/nz/`, `/uk/` copies of every page with the same English content | Proposed regional folders | Location or market | The existing site (Australian English, Geelong area) | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Low / High | Revisit only if a real offer outside Victoria with different facts exists |

**Reasons for the rejections:**

- **P1, 30 suburb pages.** Your own research restricts this family: "Do not plan one page per suburb from this family" (E6). The results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages. The existing template's members are mostly near-identical. Google gives pages targeted at specific cities that funnel users to one page as an example of doorway abuse [G4]. Section 6 has the full set check.
- **P2, the `/services/` folder.** There is no reader or business reason for it. Google generally works out site structure from links, not URL folders [G9]. It says there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any effect on ranking [G14]. A "silo" gives no ranking bonus. The move would also put a redirect on every service URL, including `/bathroom-renovations/`, which records most of your organic quote-form events (E4). Google advises against radical changes to pages that already perform well [G11].
- **P3, the 40 AI-question posts.** The list is marked "candidates, not validated" (E6). Google says that making separate content for every search variation or fan-out query, primarily to influence rankings or AI responses, violates its spam policies. It also says a high number of pages does not make a site more relevant, and content does not need to be split into small pieces [G7]. Generating many pages without adding value may fall under scaled content abuse [G8]. Questions that prove real can be answered inside the page that serves that task (P4).
- **P5, regional copies.** See section 6. In short: no New Zealand or UK offer exists (CR-11), and copies with the same content would add nothing for readers. They would also produce near-duplicate pages, about 97 for each country.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (Proposed) | Pass. 27 shower repair enquiries in 13 weeks (E3). 1,350 impressions and 22 clicks for repair queries landing on pages not built for them (E2). F3 is ready, and its results showed repair businesses' service pages and a map pack (E6). Repairs fill the May to August gap (Owner statement, E3) | Pass. Purpose: help a homeowner with a leaking or mouldy shower book a repair without renovating. Boundaries: `/bathroom-renovations/` covers full renovations; `/waterproofing/` covers membranes before tiling for new bathrooms and builders (E1); the leak guide helps readers diagnose before booking | Pass. The nearest page, `/bathroom-renovations/`, mentions repairs in one sentence (E1). Callers report thinking you only do full renovations (E3), so a section inside the renovation page would keep that confusion. `/waterproofing/` addresses new builds, not repairs. No page covers shower repairs (E1) | Conditional pass. Available: 6 repair job photos with written web permission, warranty W-2, process notes (E8). Missing: the price range. Priya confirms it in writing before publishing, or the page goes live without a price. The 3 photos without permission are not used. No reviews or testimonials were supplied, and none should be invented | Pass. WordPress page builder route (CR-11). Discovery: main menu item and contextual links L1, L2 (section 8). Intended status: indexable, self-canonical, listed in the XML sitemap. Owner: Priya, implementer: Tom. Upkeep: keep the price range and warranty wording current. Policy risk: low, one service page with first-hand assets. Writer not yet named (open item) | Create, conditional on the confirmed price range (Priya) or a decision to publish without one |
| 30 more `/areas/` suburb pages (P1) | Fail. F5 is the same task as F1, with a restriction against one page per suburb (E6) | Fail. Same job as `/bathroom-renovations/` | Fail. `/bathroom-renovations/` already serves F5 searches | Fail. No verified per-suburb facts supplied | Not assessed further | Reject (section 6) |
| 40 AI-question posts (P3) | Fail. U1 not validated against any data (E6) | Fail. No task boundaries defined; one post per question | Fail. Not tested against existing pages | Fail. No evidence or experience named per question | Not assessed further | Reject; validated questions go to existing pages (P4) |
| `/au/`, `/nz/`, `/uk/` copies (P5) | Fail. No offer or market outside Victoria (CR-11). "Might get clients there" is not a supported task | Fail. Same content as the existing pages | Fail. The existing English site already serves any reader | Fail. No market-specific facts, prices or terms | Not assessed further | Reject (section 6) |

## 6. Page sets

### 6.1 Existing `/areas/` set (14 members): result Revise

- **Purpose and boundaries:** F5 searchers want the same thing as F1 (E6), and the main service page already serves them. Every member is reached only from a footer list (E1, E9).
- **Template utility:** 11 members are 91% to 96% similar to each other and differ mainly in the suburb name (E1). Three members (Torquay, Ocean Grove, Highton) add 2 or 3 local project summaries with photos.
- **Member evidence:** together the 14 pages drew 41 clicks over 13 weeks. Torquay had 19, Ocean Grove 9, Highton 6, and the other 11 combined had 7 (E2). One quote-form event came from Torquay (E4). There is no per-URL backlink data for these pages.
- **Discovery and search scope:** all 14 are indexable and self-canonical (E1). Whether Google indexed them is `Not verified`.
- **Delivery and policy review:** the 11 near-identical members fit the pattern Google describes as doorway abuse: pages aimed at specific cities that funnel users to one destination [G4]. This is an Inference from E1, not a policy finding. A shared template alone does not establish abuse.
- **Sample and limits:** I reviewed all 14 through crawl similarity and the GSC and GA4 rows. I did not read the page text itself.

**Decision for existing members:** Keep Torquay, Ocean Grove and Highton provisionally (T7). The other 11 are Research first (T8). Failing the set gate is not an instruction to noindex, delete or redirect them. That needs its own URL evidence and, for any merge, a completed consolidation record. Whatever is decided, do not noindex them: noindex is not a way to choose between pages within a site [G5].

### 6.2 Proposed new `/areas/` members (30): set gate failed, decision Reject (P1)

This set fails every gate. On purpose, F5 is restricted (E6). On template utility, the existing members show what the template adds: only a suburb name. On member evidence, none was supplied and the 30 suburbs are not named. On policy, the proposal carries the same doorway risk [G4]. It is kept separate from the decision on the existing 14.

### 6.3 Proposed `/au/`, `/nz/`, `/uk/` copies: set gate failed, decision Reject (P5)

- **Purpose:** your business works on site in the Geelong region (CR-11). There is no New Zealand or UK service, price or legal terms to present. Google recommends separate URLs for language versions [G10], and that guidance is for readers who need a different language or market version. A copy with only the country changed is the doorway check case.
- **Template utility:** identical English content adds nothing for readers. Anyone in New Zealand or the UK can already read the current site.
- **Member evidence:** none.
- **Discovery and search scope:** about 291 new URLs (97 x 3) would compete with your own Australian pages for crawling and canonical selection. An `/au/` copy would duplicate the existing Australian site outright.
- **Policy review:** the pattern risks the scaled content and doorway examples [G4].
- **Revisit trigger:** a real offer for clients outside Victoria, with its own facts. One example would be a service you actually deliver there. That would go to keyword research first, then return here.

## 7. Overlap and consolidation

### 7.1 `/bathroom-renovation-geelong/` and `/bathroom-renovations/`: Consolidate (proposed)

This is why you have two bathroom pages: Brightline SEO created the Geelong page in 2023 as a separate target for Geelong searches (CR-11).

**Evidence for substitutability:**

- Same reader task (F1, hire a renovator). Same audience, offer and market, because the business only serves the Geelong region (CR-11, E6).
- Text rated 82% similar (E1, a lead, not proof).
- Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of 91 days (E2).
- No function or offer is found only on the Geelong page, apart from two project photos (E1).

**Evidence against:**

- The Geelong page has unique Belmont and Newtown project photos (E1).
- It has 2 referring domains: a trades directory listing and a 2023 tile supplier feature (E5).
- It recorded 3 quote-form events (E4).

All three can be kept: move the photos to the destination, use a permanent redirect for the links, and give the quote path a working destination. Alternating URLs alone would not prove harm. The decision rests on the pages serving one task with nothing distinct that cannot move.

**Why not the reverse direction:** `/bathroom-renovations/` sits in the main menu with 41 internal links (E1). It had 612 clicks against 96 (E2), 19 quote-form events against 3 (E4) and 6 referring domains against 2 (E5). It also serves F5. Changes to it should stay small (the photos and links only), in line with Google's advice against radical changes to pages that perform well [G11].

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same task F1, same audience and offer, same Geelong-region market (CR-11, E6); shared queries with the source shown on 23 of 91 days, 25 Aug to 23 Nov 2026 (E2); 82% text similarity (E1)
Useful differences and how each is kept on the destination: Belmont ensuite and Newtown family bathroom photos with captions (E1), added to /bathroom-renovations/ in a short project section, or linked to their project posts if those exist (Not verified); no other unique content identified in the crawl summary (page text Not verified)
Comparable performance by URL, with periods and limits: same 13 weeks, kept separate, not summed: source 96 clicks, 6,900 impressions, 3 generate_lead; destination 612 clicks, 21,400 impressions, 19 generate_lead (E2, E4; top 1,000 rows; form events only, phone calls not attributed)
Links, enquiry paths and conversion dependencies: source has 2 referring domains (E5, third-party estimate); footer "Geelong bathrooms" (sitewide) and 3 blog posts link to it (E1); quote form path on the destination unchanged; offline uses, ads and Business Profile website link Not verified
Content and assets to move, with permissions: the 2 project photos and captions; Priya to confirm customer permission covers use on the main service page (Not verified)
Redirect and reference map: single-hop permanent (301 or 308) server-side redirect where possible [G6], source to destination; remove the footer "Geelong bathrooms" link (L8); update the 3 blog post links to the destination (L7); remove the source from the XML sitemap [G17]; destination stays self-canonical [G15]; structured data references to the source Not verified (check during release); Priya asks the Geelong trades directory to update her listing URL; no hreflang in use
Approvals needed and who gives them: Priya Nair, in writing, for the redirect, the content change on /bathroom-renovations/, the footer change and the 3 blog link edits; CP-3 covers none of these
Backup and recovery: Tom exports the source page (page builder data) and records the current footer and blog links before release; if the acceptance check fails, remove the redirect and restore the export; a rollback plan does not justify a temporary redirect
Production acceptance check: source returns one permanent redirect hop to the destination, which returns 200 and is self-canonical and indexable; photos and captions visible on mobile and desktop; footer and 3 blog posts link directly to the destination with no redirect hop; sitemap no longer lists the source; quote form submits and records generate_lead; redirect kept as long as possible, generally at least a year [G15]
Outcome measure and review trigger: GSC clicks and impressions for the F1 queries by URL, and generate_lead and logged renovation quote requests, compared with 25 Aug to 23 Nov 2026 over a like 13-week window after technical verification; record the release date and other changes in the period; a comparison of two periods, not proof of cause
```

**Remaining pre-release checks:** confirm the photo permission, and confirm whether the old URL appears in print, ads or your Business Profile. If either answer is negative, adjust the record before approval, for example by leaving the photos out.

### 7.2 Other overlaps checked

- **`/waterproofing/` and the proposed `/shower-repairs/`:** different tasks. One covers new-build membranes, the other repairs to existing showers. Differentiate them through boundaries and the optional link L9.
- **`/blog/how-to-tell-if-your-shower-is-leaking/` and `/shower-repairs/`:** different tasks, diagnosis versus booking. Keep both and link them.
- **The 11 near-duplicate `/areas/` pages and `/bathroom-renovations/`:** overlap hypothesis open (section 6.1). No consolidation record is possible yet, so no redirect is proposed.

## 8. Internal links and navigation

All link targets are canonical URLs, linked with crawlable `<a href>` elements, using descriptive anchors in a sentence that says why the reader would follow them [G3, G5]. The anchors below are suggestions for the writer and Priya to confirm.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link "fix leaking showers" within that sentence | Repair readers who land here (14 query clicks, E2) reach the right service | One page | T3 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Where the post concludes the shower is leaking | For example, "book a shower leak repair" | Moves diagnosed readers to booking | One page | T3 live | Tom; Priya approves | Proposed |
| L3 | Main menu (all pages) | `/shower-repairs/` | New item "Shower Repairs", after "Bathroom Renovations" | Menu label | Shows callers you do standalone repairs (E3 note) | Sitewide header | T3 live; check the rendered menu outputs `<a href>` | Tom; Priya approves | Proposed |
| L4 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Near pricing or quote content | For example, "see what a bathroom renovation costs in Geelong" | Budget-setting readers find the guide; adds a route to a page with 1 link in (E1) | One page | None | Tom; Priya approves | Proposed |
| L5 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | After the cost explanation, if not already present | For example, "our bathroom renovation service" and "request a renovation quote" | Readers with a budget reach the service and quote | One page | Check the current outgoing links first (Not verified) | Tom; Priya approves | Proposed |
| L6 | `/shower-repairs/` | `/get-a-quote/`, phone number, `/blog/how-to-tell-if-your-shower-is-leaking/`, `/bathroom-renovations/` | In the page body | Quote and call prompts; "not sure it's leaking?"; "if the shower needs replacing, see bathroom renovations" | Booking path (most repair enquiries are by phone, E3); next steps for edge cases | One page | T3 drafted | Writer; Priya approves | Proposed |
| L7 | 3 blog posts linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Existing links | Keep descriptive anchors | Avoids a redirect hop | 3 pages | T1 approved | Tom; Priya approves | Proposed |
| L8 | Footer (all pages) | Remove "Geelong bathrooms" | Footer | Not applicable | Removes the route to a page being merged | Sitewide footer | T1 approved | Tom; Priya approves | Proposed |
| L9 (optional) | `/waterproofing/` | `/shower-repairs/` | One sentence, only if Priya approves the wording | For example, "for an existing shower that leaks, see shower repairs" | Separates new-build waterproofing from repairs for homeowners | One page | T3 live | Tom; Priya approves | Proposed |

**Navigation changes:**

- Add "Shower Repairs" to the main menu (L3).
- Remove the "Geelong bathrooms" footer link (L8).
- Leave the footer "Areas we service" list unchanged until T8 is decided.
- No `/services/` folder and no URL changes for tidiness.

## 9. Build order, approvals and handoffs

**Existing authorisation:** CP-3 covers plugin and theme updates, security patches and bug fixes in existing pages. It covers none of the actions below. Every item needs Priya's written approval, naming the action IDs.

| Order | Action | Reason | Approval needed | Dependencies | Recovery for shared changes | Production acceptance | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Secure the T3 contribution: price range in writing, select the 6 permitted photos, confirm W-2 wording, name a writer | Strongest supported gap; repairs fill the May to August gap; callers unaware the service exists (E3) | Not needed to gather facts | Priya | Not applicable | Facts confirmed in writing | Proposed |
| 2 | Brief and build `/shower-repairs/` (T3), with L1, L2, L3, L6 | As above | Priya: new page, menu and content changes | Order 1; content steps | Menu change: Tom records the current menu before release and restores it if the item breaks | 200, self-canonical, indexable, in the sitemap; menu link renders as `<a href>` on mobile and desktop; phone and quote paths work; approved revision matches production | Proposed |
| 3 | Cost guide routes L4, L5 (T2) | Small change to a page with 244 clicks and 5 form events but one internal link (E1, E2, E4) | Priya: content changes | Check the existing outgoing links | Not applicable | Links present, visible and returning 200 | Proposed |
| 4 | Consolidate `/bathroom-renovation-geelong/` into `/bathroom-renovations/` (T1, L7, L8) | One task, two URLs; destination stronger on every supplied measure | Priya: redirect, content, footer and link edits | Pre-release checks in section 7.1 | Page export and link record (section 7.1) | Checks listed in section 7.1 | Proposed |
| 5 | `/areas/` evidence (T7, T8) | Doorway-pattern risk and low use, but no URL-level case yet | Not needed to gather evidence | Priya and Tom | Not applicable | Evidence returned | Proposed |
| 6 | F4 and U1 research (T5, P4) | Intent unclear; list unvalidated | Not needed | Keyword research | Not applicable | Answers returned | Proposed |

Order 2 should be released and technically verified before the next winter, so the page has time to be found before your May to August repair season. No timing, indexing or ranking outcome is promised.

Rejected and not queued: P1, P2, P3 and P5.

```text
To the content steps (T3): URL /shower-repairs/ (Proposed); role Commercial or service; task F3 shower repair and regrouting, fix a leaking or mouldy shower without renovating, often urgent; audience homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia, English; boundary against /bathroom-renovations/ (full renovations), /waterproofing/ (membranes for new bathrooms and builders) and /blog/how-to-tell-if-your-shower-is-leaking/ (self-diagnosis); owned topics regrouting, resealing, leak repair, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), two-year workmanship warranty W-2, service area, price range once confirmed, clear statement that standalone repairs are offered; excluded topics full renovation scope, new-build waterproofing, DIY repair instructions, tile sales; contribution 6 permitted photos, W-2, process notes, Priya's confirmed price range; no invented reviews, testimonials or prices; routes in L1, L2, L3 and optional L9, routes out L6; decision status Create, conditional, awaiting approval
To the content steps (T1 destination): URL /bathroom-renovations/; add the Belmont and Newtown photos with captions and L4 only; no rewrite of a page that performs well; decision status Consolidate, awaiting approval
To the technical work (Tom): redirect and reference map in section 7.1; menu and footer changes L3 and L8 with the rendered <a href> check; check where the 3 existing redirects in E1 point and whether internal links pass through them; production checks for orders 2 to 4
To keyword research: (T5) for "porcelain vs ceramic tiles" and close variants in Australia and Geelong on mobile, do the results favour tile retailers or renovation planning guides, and does Larkspur's existing tile guide match what renovation customers ask in E3? (P4) which of the 40 U1 questions appear in the E2 query rows or the E3 enquiry log, and which existing page serves each one that does?
To the owner (T8 evidence): for each of the 11 near-duplicate /areas/ pages, list any project posts in that suburb, any external links (backlink export per URL), and any print, ads or Business Profile use, so each can be judged Improve (with real local projects) or Consolidate (into /bathroom-renovations/, with a completed record)
To schema review: /shower-repairs/ once drafted (Service markup as project policy, matching visible facts); recheck /bathroom-renovations/ markup for references to the old URL
To local SEO: confirm that shower repairs is listed as a service in the Business Profile and that its website link does not point to /bathroom-renovation-geelong/; F1, F3 and F5 results all showed a map pack (E6); phone-call measurement by source
```

## 10. Open items, measurement and review

**Questions that would change a decision:**

1. Is `/bathroom-renovation-geelong/` used anywhere offline, in ads or in your Business Profile? A yes changes the reference map and timing for T1.
2. Which suburbs do the 22 project posts cover, and do any show shower repairs? The answer decides T7 and T8, and could add proof to `/shower-repairs/`.
3. Do you offer any service to clients outside Victoria? Only a yes with distinct facts would reopen P5.

**Other unknowns:**

- The repair price range (Priya).
- Who writes the new page (Priya).
- Google's indexing and selected canonicals (URL Inspection in Search Console, Priya or Tom).
- Current outgoing links on the cost guide (Tom).
- Where the 3 existing redirects point (Tom).
- Any enquiry log for May to August 2026 (Priya).

**Evidence that would change decisions:**

- Unique content on the Geelong page that cannot move would turn T1 into Differentiate.
- Verified local projects for a suburb would turn that `/areas/` page into Improve.
- Research showing tile-buying intent dominates F4 would leave the tile guide unchanged.

**Baseline (25 Aug to 23 Nov 2026, Supplied):**

| URL or task | GSC (E2) | GA4 `generate_lead` (E4) | Enquiry log (E3) |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impressions | 19 | 48 renovation quote requests, all URLs and channels |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impressions | 3 | Included above |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impressions | 5 | Not separable |
| Shower repair queries (F3) | 1,350 impressions, 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak guide) | Not separable | 27 repair enquiries (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks | Torquay 1 | Not separable |

Keep clicks, form events and logged enquiries as separate measures. Do not add overlapping URL figures into one total.

**Outcome measures:**

- For T3: GSC impressions and clicks for F3 queries landing on `/shower-repairs/`, and repair enquiries by channel in the log. Ask callers how they found you, since most repair enquiries are by phone.
- For T1: F1 query rows by URL, plus renovation quote requests.
- For T2: clicks to the cost guide and form events that start there.

**Review trigger:** after each action is technically verified, compare a like 13-week window with this baseline. For repairs, compare May to August 2027 with May to August 2026 if that log exists. Before attributing any change to the architecture work, record releases, seasonality, demand, competitors and changes to the search results [G11].

**Outcome confidence:** Low for all actions before release. This plan makes no ranking, traffic, indexing or timing promise.
