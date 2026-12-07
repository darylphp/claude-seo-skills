# Site architecture plan: Larkspur Tile & Stone (larkspurtiling.example)

## 1. Status and decision summary

**Status: Ready for review: Architecture plan**

Priya, the short answer: you need one bathroom renovation page, not two, and one page you don't have yet, for shower repairs. Keep `/bathroom-renovations/` as the page for people hiring a renovator in Geelong, including suburb searches such as "bathroom renovation torquay". Fold `/bathroom-renovation-geelong/` into it. Build `/shower-repairs/` once you have confirmed the price range in writing, and make the cost guide easier to reach. The three Brightline proposals (30 more suburb pages, a `/services/` folder move and 40 AI question posts) are not worth doing, and this plan rejects them.

**About the redirect Tom did on 25 November.** Your update doesn't say which URL was redirected, to where, or how, and I could not open the site to check. I have recorded it as **implemented according to the owner, not technically verified**. No written approval for it was supplied, and care plan CP-3 says redirects need your written approval. If it sends `/bathroom-renovation-geelong/` to `/bathroom-renovations/` with a permanent redirect, it matches this plan's decision. In that case, keep it and don't reverse it because rankings move for a while. It still needs finishing: the two project photos that appear only on the old page, the footer link and three blog links that now point at a redirect, the sitemap, your written approval and a production check. If it is any other redirect, see the scenarios in section 7 before anything else changes.

- **Site and scope:** `https://larkspurtiling.example/`, covering bathroom renovation, cost, shower repair, tile comparison and suburb tasks (KR-07 families F1 to F5 and U1), plus the pages next to them and the Brightline proposals.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 26 November 2026 (your update). The crawl is dated 24 November and Search Console data runs to 23 November, so both come from before the reported redirect.
- **Main limitation:** all the evidence was supplied by you. I did not open any page, Search Console, GA4 or the backlink tool, and I could not check anything on the live site after the 24 November crawl.
- **Decisions (13):** Keep 6 (2 of them provisional), Consolidate 1, Create 1 (conditional), Research first 2, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

**Three questions whose answers would change a decision:**

1. Which redirect did Tom set up: the source URL, the destination URL, the type (301, 302 or other) and the method (plugin, server rule or page builder)? Did he move anything from the old page before redirecting it, and have you approved it in writing?
2. Do you have customer permission to keep showing the Belmont ensuite and Newtown family bathroom photos that are currently only on `/bathroom-renovation-geelong/`?
3. Have you done real jobs, or do you have facts specific to the suburb, for any of the 11 near-identical suburb pages (all except Torquay, Ocean Grove and Highton)?

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages. In scope: the two bathroom renovation pages, the bathroom cost guide, the shower leak blog post, the tile comparison post, `/waterproofing/` as the nearest neighbour to shower repairs, the 14 `/areas/` pages, `/get-a-quote/` as the conversion route, and the three Brightline proposals. `/laundry-renovations/`, `/tiling/`, `/projects/` and other blog posts are out of scope because no family in KR-07 needs them.
- **Business (CR-11, owner statement):** bathroom and laundry renovation and tiling business in Geelong, six staff. It offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). **Exclusions:** it does not sell tiles or supply materials to the public.
- **Objective and customer action:** quote requests through `/get-a-quote/`, and phone calls. Specific aim: more shower repair work from May to August to fill gaps between renovations.
- **Audience, market and language:** homeowners (and builders, for waterproofing) in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **CMS and constraints:** WordPress with a page builder. No content or design capacity limits were supplied.
- **People and authority:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer with administrator access, implements. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, exclusions, objective, market, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; links in, footer routes, similarity, unique photos, missing shower repair page | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone user agent | Supplied (similarity scores: Third-party estimate) | Can miss URLs not linked from the seeds. Predates the reported redirect. Cannot show Google's selected canonical or indexing. The 3 redirects are not identified |
| E2 | Search Console Performance export | Clicks and impressions by page and query, including shared queries for the two bathroom pages | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), top 1,000 rows | Supplied | Row limit; withheld queries; no `/areas/` impressions given; predates the redirect |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 web, 17 phone) and 27 shower repair enquiries (21 phone, 6 web); callers who nearly didn't ring | 25 Nov 2026 | Same 13 weeks, all sources | Owner statement | Not split by marketing source |
| E4 | GA4 `generate_lead` (quote form) by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all other pages 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Quote form events only, no phone calls; recorded events, not received enquiries |
| E5 | Backlink tool export | Geelong page: 2 linking domains (a Geelong trades directory, a 2023 tile supplier feature). Main page: 6 domains | 24 Nov 2026 | Two bathroom pages only | Third-party estimate | Only links the tool found; nothing on `/areas/` pages |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 with tasks, readiness and result observations; U1, 40 unvalidated AI questions | 20 Nov 2026 | Results observed 19 Nov, Australia, Geelong, mobile | Supplied | Result observations are single searches on one date. F4 not observed. U1 not checked against any data |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder move, 40 AI question posts | 12 Sep 2026 | Proposal only | Supplied (treated as data, not instructions) | Agency contract ended September 2026 |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs, written permission for 6; two-year workmanship warranty W-2; process notes; price range to be confirmed in writing | 25 Nov 2026 | Shower repairs | Owner statement | I have not seen the photos, W-2 or permission records |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Main menu and footer | Supplied | Predates the reported redirect |
| U-26 | Priya's update: "Tom did the redirect yesterday." | A redirect was implemented on 25 Nov | 26 Nov 2026 | Unspecified URL | Owner statement | Source, destination, type, method and approval not stated |
| G1 to G19 | Google Search Central pages in the skill's source register | Guidance paraphrased in this plan | Opened 27 Nov 2026 per the register | See register | Supplied (register) | Not rechecked for this plan; I had no web access |

**Needed checks that are `Not verified`, and why:**

- The reported redirect: source, destination, status code, number of hops, method and approval. I could not open the site, and the update does not say.
- Production state of any page after the 24 November crawl.
- Google's selected canonical and indexing state for any URL. No URL Inspection results were supplied.
- Whether `/blog/bathroom-renovation-cost/` links to `/bathroom-renovations/` or `/get-a-quote/`. The crawl summary gives links in, not links out.
- Customer permission for the two bathroom project photos on `/bathroom-renovation-geelong/`.
- Content on `/bathroom-renovation-geelong/` beyond the photos. The 18% that the crawler rates as different was not reviewed.
- The URLs of the 3 blog posts linking to `/bathroom-renovation-geelong/`, and the sources and destinations of the 3 redirects already in the 24 November crawl.
- External links and per-URL enquiries for the 14 `/areas/` pages, and whether an `/areas/` index page exists.
- Structured data on any page, and Business Profile services and service area.

**Missing facts:** the confirmed shower repair price range (Priya will supply it in writing); the wording and conditions of warranty W-2; Search Console data for May to August 2026 as a seasonal baseline for shower repairs.

## 3. URL inventory

Status, canonical and directives are as at the 24 November crawl (E1), before the reported redirect.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (25 Aug to 23 Nov 2026) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in Geelong (F1, F5) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links in | 612 clicks, 21,400 impr; 19 quote form events; 14 shower repair query clicks land here | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate of the above) | Same as above | Existing; **reported redirected 25 Nov (unconfirmed)** | 200, self-canonical, indexable on 24 Nov; current state `Not verified` | Footer "Geelong bathrooms"; 3 blog posts; not in menu; 2 linking domains (E5) | 96 clicks, 6,900 impr; shown for shared queries on 23 of 91 days; 3 quote form events | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link in, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr; 5 quote form events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (F3, secondary) | Existing | 200, self-canonical, indexable | 2 links in | 8 shower repair query clicks | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Compare tile types (F4) | Existing | 200, self-canonical, indexable (site-wide E1 statement) | `Not verified` | 11 clicks, 2,100 impr for tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied evidence | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location or market | Hire a renovator, by suburb (F5) | Existing | 200, self-canonical, indexable | Sitewide footer list only | Clicks: Torquay 19, Ocean Grove 9, Highton 6; Torquay 1 quote form event; impressions Not available | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location or market | Same | Existing | 200, self-canonical, indexable; 91% to 96% similar to each other, differing mainly in suburb name | Sitewide footer list only | 7 clicks combined; quote form events not separated (within "all other pages 3") | Supplied; similarity is a Third-party estimate |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200 (site-wide E1 statement) | Main menu | Not applicable | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | **Proposed** | Not applicable | None yet | Not applicable | Inference |
| 3 existing redirects | Unknown | Unknown | Unknown | Existing on 24 Nov | Sources and destinations not supplied | Unknown | Not available | Supplied; details `Not verified` |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | F1 hire a bathroom renovator in Geelong; F5 suburb plus bathroom renovation (KR-07 marks it as the same task) | `/bathroom-renovations/` | Commercial or service | `/bathroom-renovation-geelong/` (same task, being consolidated); `/shower-repairs/` (repair without renovating) | Keep | Receives the two project photos under A2; Priya | Main menu, 41 internal links; L5, L7, L8 | 1 | A2 | High (E2, E3, E6 F1) / High (E1, E2, E4, E5) | Production check after the redirect (X1) |
| A2 | F1 duplicate | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Commercial or service (duplicate) | `/bathroom-renovations/`: same task, audience, offer and locale | Consolidate (record in section 7; redirect reported done, not verified) | Two unique photos with captions; Priya (permission), Tom (move) | Footer and 3 blog posts to be repointed (L7, L8) | 1 | X1 verification; Priya's written approval; photo permission | High / Medium-High (assets and approval still open) | Identify and verify the redirect (X1) |
| A3 | F2 bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: guide sets a budget; service page is for hiring | Keep (content unchanged; add routes) | Existing guide; Priya | L5 from `/bathroom-renovations/`; L6 onward routes | 3 | Check its existing outbound links | High (E2, E4, E6 F2) / Medium (content not reviewed) | Check links out of the guide on production |
| A4 | F3 shower repair and regrouting | `/shower-repairs/` (Proposed) | Commercial or service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes for new bathrooms and builders); shower leak blog post (diagnosis) | Create (conditional pass, section 5) | 6 permitted job photos, warranty W-2, process notes, price range; Priya | Main menu (N1); L1, L2, L9; onward L3 | 2 | Price range in writing; W-2 wording; content brief; Priya's written approval | High (E2, E3, E6 F3, E8) / Medium-High (conditions open) | Priya confirms price range in writing |
| A5 | F3 secondary: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: guide diagnoses; service page books the repair | Keep | Existing post; Priya | 2 existing links; L2 out to `/shower-repairs/` | 2 (with A4) | A4 live | Medium (8 clicks) / High | Link added and verified after A4 release |
| A6 | F4 porcelain versus ceramic tiles | `/blog/choosing-bathroom-tiles/` (unchanged) | Guide | None close; business does not sell tiles | Research first | Not yet defined | Not changed | 5 | Keyword research | Low (mixed intent, no result observation) / Medium | Bounded question in section 9 |
| A7 | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Same URLs | Location or market | `/bathroom-renovations/` (F5 results showed main service pages) | Keep (provisional) | Project summaries with photos; Priya | Footer list (unchanged for now) | 4 | Set review (X6) | Medium / Medium | Per-URL review of facts and enquiries |
| A8 | 11 near-identical `/areas/` pages | Same URLs | Location or market | Each other and `/bathroom-renovations/` | Keep (provisional), pending set review | No distinct facts supplied | Footer list (unchanged for now) | 4 | Set review (X6); question 3 | Low (7 clicks combined) / Low | Per-URL evidence before any change (section 6) |
| A9 | Proposal: 30 more suburb pages (E7.1) | None | Not applicable | `/bathroom-renovations/` | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A10 | Proposal: move services into `/services/` (E7.2) | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A11 | Proposal: 40 AI questions as one post each (E7.3) | None | Not applicable | Existing pages that already serve the tasks | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| A12 | U1 40 AI-generated questions | Not assigned | Not applicable | Not applicable | Research first | Not applicable | Not applicable | 5 | Keyword research | Low (labelled "candidates, not validated") / High | Bounded question in section 9 |
| A13 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Commercial or service | `/shower-repairs/`: waterproofing is the membrane before tiling; repairs fix an existing shower | Keep | Existing page; Priya | Main menu; L9 out | 2 (with A4) | A4 live | Medium (outside KR-07; neighbour only) / High | Boundary checked in the shower repair brief |

**Why the rejections:**

- **A9, 30 suburb pages:** KR-07 says "Do not plan one page per suburb from this family" (E6 F5). The 19 November result for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages. 11 of the existing 14 suburb pages differ mainly in the suburb name and earned 7 clicks between them in 13 weeks. Google's spam policies give pages targeted at specific cities that funnel users to one page as an example of doorway abuse [G4]. A location page should serve a real presence or a service area with distinct facts, never a swapped place name.
- **A10, `/services/` folder:** Google says it generally works out a site's structure from the links between pages, not from URL structure [G9]. It also says there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any effect beyond breadcrumbs [G14]. Moving five established service URLs would add redirects and link updates across 41 or more internal links and the menu, with no reader or business reason. "Silo" is a planning label, not a ranking mechanism.
- **A11, 40 AI question posts:** Google says creating separate content for every search variation or fan-out query, primarily to manipulate rankings or AI responses, violates its spam policies, and that more pages do not make a site higher quality [G7]. Generating many pages without adding value may fall under the scaled content policy [G8]. The questions are also unvalidated (E6 U1). Questions that turn out to be real tasks can be answered inside existing pages or the new shower repair page.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (A4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions and 22 clicks for shower repair queries with no matching page (E2); F3 ready for planning, with results showing shower repair businesses' service pages and a map pack (E6); business aim to fill May to August gaps (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower get it repaired without a renovation. Boundary: `/bathroom-renovations/` is for full renovations; `/waterproofing/` is membranes before tiling for new bathrooms and builders (E1); the blog post diagnoses a leak | **Pass.** `/bathroom-renovations/` only has the sentence "We also fix leaking showers." (E1), and callers say they nearly didn't ring because they thought you only do full renovations (E3). A section on a renovation page would keep the repair offer behind a renovation framing, and repairs have their own price band, process and warranty (E8) | **Conditional.** Available: process notes, photos from 6 jobs with written permission, warranty W-2 (E8, Owner statement). Missing: the price range in writing, and the W-2 wording and conditions, both from Priya. Use only the 6 permitted job photos. The other 3 jobs stay off the page | **Conditional.** CMS route: WordPress page builder, built by Tom. Discovery: main menu item (N1) plus contextual links L1, L2, L9. Intended search status: indexable, self-canonical. Upkeep owner: Priya, for the price range and warranty. Policy risk: low, one service page for a real offer. Missing: Priya's written approval for the new page and the menu change (CP-3) | **Conditional pass.** Waiting on the written price range and W-2 wording from Priya, then her written approval |
| 30 new `/areas/` pages (A9) | **Fail.** F5 is the same task as F1, with a restriction against one page per suburb (E6) | **Fail.** No job distinct from `/bathroom-renovations/` was shown | **Fail.** `/bathroom-renovations/` serves the task; result observation showed main service pages (E6 F5) | **Fail.** No suburb-specific facts, projects or presence supplied for the 30 | **Fail.** Footer-only discovery pattern; doorway risk [G4] | **Reject** |
| 40 AI question posts (A11) | **Fail.** "Candidates, not validated" and not checked against any data (E6 U1) | **Fail.** One post per question has no distinct job shown | **Fail.** Existing pages and the proposed shower repair page were not compared | **Fail.** No evidence or experience identified per question | **Fail.** Scaled and fan-out content risk [G7, G8] | **Reject** |

A failed gate for A9 or A11 is not a reason to noindex, delete or redirect any existing page.

## 6. Page sets

**Proposed new members: 30 more `/areas/` pages (E7.1).** Set gate:

- Purpose and boundaries: fail. No task separate from F1 was shown, and KR-07 restricts this family.
- Template utility: fail. On the evidence of the existing template, members differ mainly in the suburb name (E1).
- Member evidence: fail. No suburbs, facts or projects were supplied for any of the 30.
- Discovery and search scope: fail. The existing pattern relies on a sitewide footer list.
- Delivery and policy review: fail. It matches Google's doorway example of city-targeted pages that funnel to one destination [G4].

**Result: fail, proposal rejected (A9).**

**Existing members: the 14 `/areas/` pages.** Sample reviewed: none opened. The crawl summary covers all 14 for similarity, and Search Console gives per-page clicks (E1, E2). Not reviewed: page content, per-URL impressions, per-URL quote form events (except Torquay), external links, and whether an `/areas/` index exists.

- Purpose and boundaries: unclear. F5 results favoured main service pages (E6).
- Template utility: weak for 11 members (91% to 96% similar). Torquay, Ocean Grove and Highton add 2 or 3 real project summaries with photos.
- Member evidence: project evidence exists for 3 members only.
- Discovery: footer list only.
- Policy review: the 11 near-identical members fit the doorway pattern closely enough to warrant review [G4]. A shared template alone does not establish a policy problem.

**Result: revise, after a per-URL review (X6).** The decisions stay as provisional Keep (A7, A8) until that review is done. No noindex, deletion or redirect follows from this set gate. Options after the review, none decided yet:

- Improve members where you have genuine local jobs and facts (question 3).
- Consolidate members with no distinct facts into a relevant destination, with a full consolidation record per URL. A suitable destination could be a service-area section on `/bathroom-renovations/` or an existing index if one exists.
- Never redirect them to the home page [G15].

Leave the footer list as it is until then.

## 7. Overlap and consolidation

### H1. `/bathroom-renovation-geelong/` and `/bathroom-renovations/`: Consolidate

**Why you have two:** Brightline created the Geelong page in 2023 (CR-11). It targets the same task as your main page.

**Evidence for substitutability:**

- Same task (F1), audience, locale and offer. The business only serves the Geelong region (CR-11, E6).
- The crawler rates the text 82% similar (E1, Third-party estimate).
- Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", and Search Console showed the Geelong page on 23 of 91 days (E2).

**Evidence against:**

- Two project photos with captions (a Belmont ensuite and a Newtown family bathroom) appear on no other page (E1).
- 2 linking domains (E5).
- 3 quote form events in 13 weeks (E4).

All three can be kept on the destination: the photos by moving them, the links and enquiry path through a permanent redirect.

**Decision:** Consolidate into `/bathroom-renovations/`. Confidence: High that the pages are substitutable. Medium-High in the decision, because asset permission and approval are still open.

**Consolidation record**

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence: same task F1, audience, offer and locale (CR-11, E6); 82% text similarity (E1, Third-party estimate); both URLs shown for the same two queries, Geelong page on 23 of 91 days (E2)
Useful differences and how each is kept: Belmont ensuite and Newtown family bathroom photos with captions, moved to /bathroom-renovations/ (or into matching /projects/ posts, linked from it) before or immediately alongside the redirect; the remaining 18% of differing text reviewed by Priya, and anything accurate and useful moved (Not verified)
Comparable performance by URL (25 Aug to 23 Nov 2026, Australia, all devices, top 1,000 rows): source 96 clicks, 6,900 impressions, 3 quote form events; destination 612 clicks, 21,400 impressions, 19 quote form events. Kept separate, not added together
Links, enquiry paths and conversion dependencies: source has 2 linking domains (Geelong trades directory, 2023 tile supplier feature); destination has 6 (E5). Internal: footer "Geelong bathrooms" and 3 blog posts link to the source; the source is not in the menu (E1, E9). The quote path on the destination must work (Not verified)
Content and assets to move, with permissions: the 2 photos and captions; customer permission Not verified (question 2)
Redirect and reference map: single-hop permanent server-side 301 or 308 from source to destination [G6]; footer "Geelong bathrooms" link removed or repointed to /bathroom-renovations/ (L7); 3 blog post links repointed (L8); source removed from the XML sitemap [G15, G17]; destination stays self-canonical; no hreflang; structured data references Not verified; optionally ask the Geelong trades directory to update its link
Approvals needed and who gives them: Priya, in writing (CP-3 does not cover redirects, content or menu changes). None supplied
Backup and recovery: export the source page (page builder template and media) before it is unpublished; keep it as a draft, not deleted, until the production check passes; recovery is removing the redirect and republishing the draft. Do not use a temporary redirect as a safeguard for a permanent move
Production acceptance check: source returns one permanent redirect hop to the destination, which returns 200, is indexable and self-canonical, and shows the moved photos on mobile; footer and blog links point straight to the destination; sitemap updated; quote form submits from the destination
Outcome measure and review trigger: destination query set and quote form events compared with the separate baselines above, over a comparable period (section 10)
```

**Work state:** Proposed, and possibly also Implemented (owner report, 25 Nov) if the reported redirect is this one. Not technically verified. Not approved in writing on the evidence supplied. Done in that order, the redirect went live before the destination held the two photos. Unless Tom moved them, they are currently off the site. The fix is to move them, not to reverse the redirect.

**Reported redirect: what to do depending on what it was**

| What Tom redirected (unconfirmed) | Assessment | What to do |
| --- | --- | --- |
| `/bathroom-renovation-geelong/` to `/bathroom-renovations/`, permanent, server-side or via a redirect plugin returning 301/308 | Matches H1 | Keep it. Complete the record: photos, L7, L8, sitemap, written approval, production check |
| The same pair, but temporary (302/307), JavaScript or meta refresh | Right destination, wrong method for a permanent move [G6] | Tom changes it to a permanent redirect, then the steps above |
| `/bathroom-renovations/` to `/bathroom-renovation-geelong/` | Opposite of this plan. The main page carries the menu link, 41 internal links, 6 linking domains and 19 of the quote form events | Priya decides in writing, with Tom, whether to reverse it. The technical work owns the change |
| Any service page into a `/services/` folder | Rejected (A10) | Pause further moves. Priya decides whether to reverse. Internal links and the menu must not point at redirects |
| Anything else, for example an `/areas/` page to the home page | Not assessed. Redirecting unrelated pages to the home page is rejected [G15] | Supply the details (question 1) before more changes |

None of these scenarios is the observed state. Each one waits on question 1 and the check in X1.

### H2. The 14 `/areas/` pages against each other and against `/bathroom-renovations/`

A doorway and overlap hypothesis, not a finding of harm. Section 6 covers it. Decision: Keep (provisional), pending per-URL evidence (A7, A8).

### H3. `/shower-repairs/` (proposed) and `/waterproofing/`

These are different tasks with a boundary to protect. `/waterproofing/` is about membranes before tiling for new bathrooms and builders. Shower repairs fix an existing shower. Decision: Differentiate in the content brief and cross-link (L9). If a leak needs more than a repair, the shower repair page should say what you would recommend. Priya supplies those facts.

The check covered the pages in section 3, using E1, E2, E4 and E5. No other overlaps were identified in the inspected evidence.

## 8. Internal links and navigation

All link changes are Proposed and need Priya's written approval as content or menu changes. CP-3 covers bug fixes in existing pages. If Priya considers repointing links that pass through a redirect (L7, L8) to be a bug fix, she should say so in writing.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | The existing sentence "We also fix leaking showers." | Link the phrase about fixing leaking showers, in that sentence | Repair customers learn there is a repair service, not just renovations (E3) | One page | A4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | In the body, after the signs of a leak | Descriptive anchor about getting a leaking shower repaired | Reader who has confirmed a leak can book a repair | One page | A4 live | Tom; Priya approves | Proposed |
| L3 | `/shower-repairs/` | `/get-a-quote/` and phone number | Near the price range and process | Request-a-repair wording; phone shown | Many repair customers phone (21 of 27, E3) | One page | A4 build | Content steps; Tom | Proposed |
| L5 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where budget or pricing is discussed | Anchor about what a bathroom renovation costs | Budget question before a quote; the guide has 1 link in at depth 4 (E1) | One page | None | Tom; Priya approves | Proposed |
| L6 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | After the cost explanation | Anchors naming the renovation service and a quote request | Next step after setting a budget (5 quote form events start here, E4) | One page | Check existing outbound links first (`Not verified`) | Tom; Priya approves | Proposed |
| L7 | Footer (every page) | `/bathroom-renovations/`, or remove the item | Footer "Geelong bathrooms" | Remove the item, or relabel to match the destination | Avoids a sitewide link through a redirect [G5]; the destination is already in the main menu | Every page | X1, X2 | Tom; Priya approves | Proposed |
| L8 | 3 blog posts (URLs from the crawl) | `/bathroom-renovations/` | The existing links | Keep the existing anchors if they describe the destination | Links point directly to the canonical URL [G5] | 3 pages | X1, X2 | Tom; Priya approves | Proposed |
| L9 | `/waterproofing/` | `/shower-repairs/` | A sentence for homeowners with an existing leaking shower | Anchor about repairing a leaking shower | Sends homeowners who land on the builder-focused page to the right service | One page | A4 live | Tom; Priya approves | Proposed |

**Navigation changes:**

- **N1:** add "Shower Repairs" to the main menu, next to Bathroom Renovations, when `/shower-repairs/` is live. Needs Priya's written approval (menu change).
- **N2:** the footer "Geelong bathrooms" item (L7).
- No change to the footer "Areas we service" list until the set review (X6) is done.
- No URL or folder changes for tidiness.

Each link must be a crawlable `<a href>` to the canonical URL, checked on the rendered mobile page [G3].

## 9. Build order, approvals and handoffs

| Order | Action | Reason | Approval or existing authorisation | Dependencies | Recovery | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | X1: identify and check the reported redirect | A live change of unknown scope, done before the plan; everything in H1 depends on it | None needed to inspect (read-only) | Tom's answer to question 1 | Not applicable | Source, destination, status code, hops and method recorded; checked on mobile | Implemented (owner report, 25 Nov); not technically verified |
| 2 | X2: Priya's written decision on that redirect (approve it, or reverse it if it doesn't match section 7) | CP-3 requires written approval for redirects | Priya, in writing | X1 | Page backup or draft kept | Decision recorded with date | Proposed |
| 3 | X3: complete the H1 consolidation (photos, L7, L8, sitemap) | The destination should hold the source's useful content; links should not pass through a redirect | Priya, in writing; photo permission (question 2) | X1, X2 | As in the H1 record | As in the H1 record | Proposed |
| 4 | X4: `/shower-repairs/` (A4), N1, L1, L2, L3, L9 | Real demand with no page; seasonal business aim; strongest new-page case | Priya, in writing (new page, menu, content changes) | Written price range; W-2 wording; content brief and evidence QA; schema review if markup is wanted | Unpublish the page and remove the menu item if a defect is found | 200, indexable, self-canonical; menu and contextual links resolve; quote form and tap-to-call work on mobile | Proposed |
| 5 | X5: L5 and L6 cost guide routes | The guide brings quote form events but is poorly linked | Priya, in writing | Check existing outbound links | Revert the link edits | Links visible and resolving with a 200 | Proposed |
| 6 | X6: `/areas/` set review | Doorway risk in 11 members; decide improve or consolidate per URL with evidence | Read-only review needs none; any later change needs Priya in writing | Per-URL Search Console rows, quote form events, external links; question 3 | Per-URL records | Not applicable until a change is decided | Proposed |
| 7 | X7: keyword research for F4 and U1 | Unclear intent and unvalidated questions | None | None | Not applicable | Not applicable | Proposed |

For a business wanting May to August repair work, aim to have X4 live and technically verified well before May 2027. That is a business timing choice. It does not promise when or whether Google will show the page.

```text
To the content steps (per Create or Improve):
  URL: /shower-repairs/ (Proposed). Role: commercial or service. Task and family: F3. Audience and market: homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, English.
  Boundary and nearest URLs: /bathroom-renovations/ (full renovations), /waterproofing/ (membranes before tiling for new bathrooms and builders), /blog/how-to-tell-if-your-shower-is-leaking/ (diagnosis).
  Owned topics: regrouting, resealing, fixing leaking showers, the repair process, price range, warranty, booking. Excluded: full renovation scope, tile sales or supply.
  Contribution and evidence owner: Priya (written price range, W-2 wording, 6 permitted job photos, process notes). Nothing published from the 3 jobs without permission.
  Link routes in: N1, L1, L2, L9. Out: L3. Decision status: Create, conditional pass, awaiting approval.
  Also: /bathroom-renovations/ receives the two project photos under H1 once permission is confirmed.

To the technical work (Tom):
  Identify and check the reported redirect (X1) and record the result.
  H1 redirect and reference map (section 7); remove the source from the XML sitemap.
  Identify the 3 redirects already in the 24 Nov crawl and check no internal link points at them.
  Release checks for X3, X4 and X5.

To keyword research:
  F4: for "porcelain vs ceramic tiles" and close variants, observed in Australia (Geelong, mobile), do results serve tile buyers or people planning a renovation, and is there a renovation-planning task this business can serve from its own experience without selling tiles?
  U1: which of the 40 questions match real customer tasks, judged against Search Console query rows, the enquiry log and dated result observations, and which existing or proposed URL would answer each?

To schema review: /shower-repairs/ and /bathroom-renovations/, whether Service markup describing real offers is wanted, and which plugin or theme already outputs structured data.

To local SEO: whether the Business Profile lists shower repairs and the correct service area, given that map packs appeared for F1, F3 and F5 (E6). No new locations or suburb profiles.
```

## 10. Open items, measurement and review

**Unknowns and who can resolve them:**

- The identity, method and approval of the reported redirect: Tom and Priya (question 1).
- Photo permission for the two bathroom project photos: Priya (question 2).
- The shower repair price range in writing, and the W-2 wording: Priya.
- Real jobs or facts for the 11 near-identical suburb pages: Priya (question 3).
- Outbound links from the cost guide, the URLs of the 3 blog posts and the 3 existing redirects: Tom, from the crawl.
- Search Console data for May to August 2026, as a seasonal baseline for shower repair queries: Priya or Tom.
- Google's selected canonical and indexing state for the pages: a URL Inspection check in Search Console.

**Evidence that would change a decision:**

- A reported redirect that is not the H1 pair (section 7 scenarios).
- Distinct, verifiable facts in the remaining 18% of the Geelong page.
- Photo permission being refused. The photos would then come off the site rather than move.
- Per-URL evidence showing real local jobs or enquiries on any of the 11 suburb pages.
- F4 research finding a renovation-planning task.

**Baseline (25 Aug to 23 Nov 2026, Search Console Australia, all devices, top 1,000 rows; GA4 Organic Search, Australia/Melbourne):**

| URL or task | Impressions | Clicks | Quote form events (GA4) | Other |
| --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | 21,400 | 612 | 19 | 48 renovation quote requests site-wide, all sources (E3) |
| `/bathroom-renovation-geelong/` | 6,900 | 96 | 3 | Shown for shared queries on 23 of 91 days |
| `/blog/bathroom-renovation-cost/` | 18,200 | 244 | 5 | |
| Shower repair queries (3 named in E2) | 1,350 | 22 (14 to `/bathroom-renovations/`, 8 to the blog post) | Not available | 27 shower repair enquiries, 21 phone and 6 web, all sources (E3) |
| `/blog/choosing-bathroom-tiles/` (tile comparison queries) | 2,100 | 11 | Not available | |
| `/areas/` (14 pages) | Not available | 41 (Torquay 19, Ocean Grove 9, Highton 6, other 11 combined 7) | Torquay 1; others Not available | |

Keep the two bathroom URLs' figures separate. A combined figure would be a scenario, not an observation. Search Console and GA4 may use different day boundaries. Phone enquiries are not captured by GA4, so record how phone callers found you in the enquiry log if you can.

**Outcome measures:**

- After H1: the query set and quote form events on `/bathroom-renovations/`, compared with the two separate baselines.
- After X4: impressions and clicks for shower repair queries by landing URL; quote form events and phone enquiries for shower repairs.
- Received enquiries from the enquiry log, kept separate from recorded events.

**Review triggers:**

- Technical verification first, for each change.
- Outcome review once a comparable period is available. For shower repairs, compare May to August 2027 with May to August 2026, and account for seasonality, demand, result layout and measurement changes before linking any change to this plan [G11].
- An earlier review if a production check fails or the quote form path breaks.

**Confidence in outcomes:** Low for every action before release. This plan makes no ranking, traffic, indexing or timing promise. Consolidating the duplicate page and adding the shower repair page should give each task one clear destination. Whether that changes enquiries can only be judged after release and verification, over a comparable period.
