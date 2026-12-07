# Architecture plan: Larkspur Tile & Stone

## 1. Status and decision summary

**Ready for review: Architecture plan**

Priya, here is the short answer. Add one new page, a shower repair page at the proposed URL `/shower-repairs/`. Your evidence supports it, and it fits your goal of filling winter gaps. Publish it once you have confirmed the price range and the other items listed in section 5. Merge `/bathroom-renovation-geelong/` into `/bathroom-renovations/`: they do the same job for the same customers, and your previous agency created the second one in 2023. Before the merge, move its two unique project photos across and add a permanent redirect. Give the cost guide a route from the bathroom renovation page.

I am not recommending a separate page for each of the 40 AI questions. That includes the version you asked for and the version in Brightline's proposal. The questions are labelled "candidates, not validated" and have not been checked against any data. They were also not included in what you sent me, so I have not seen them. Google's guidance says that creating separate content for every search variation or fan-out query, mainly to influence rankings or AI responses, breaches its spam policies, and that splitting content into small pieces is not needed [G7]. The useful next step is to check the questions against your Search Console rows and your customers' real questions, then answer the ones that hold up inside the pages listed below.

The 30 extra suburb pages and the move into `/services/` are also not worth doing. Section 4 gives the reasons.

- Site: `https://larkspurtiling.example/`
- Scope: bathroom renovation, cost, shower repair, tile comparison and suburb tasks from keyword pack KR-07; the existing `/areas/` set; Brightline's three proposals; the 40 U1 questions
- Mode: site or section
- Plan date: 7 December 2026. Evidence cut-off: 25 November 2026
- Main limitation: I worked only from the exports and notes you supplied. I did not open the website, Search Console, GA4 or Google Business Profile.

Decisions by type (12 rows in section 4): Consolidate 1, Create 1 (conditional), Keep 4, Research first 3, Reject 3, Improve 0, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder. In scope: the bathroom renovation pages, the cost guide, shower repair coverage, the tile comparison post, `/waterproofing/` as a boundary page, the 14 `/areas/` pages, the main menu and footer, and Brightline's proposal E7. Laundry renovation, tiling, projects and the rest of the blog are out of scope except where they serve as link sources.
- **Business:** bathroom and laundry renovation and tiling in Geelong, Victoria, with six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own jobs and for builders, and shower repairs (regrouting, resealing, fixing leaking showers). **Exclusion:** does not sell tiles or supply materials to the public. (Owner statement, CR-11)
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, plus builders for waterproofing. Australia. English.
- **People:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital) is the freelance developer with administrator access.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval. None of the actions in this plan fall within CP-3.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya | Business, offers, site, objective, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages returning 200, self-canonical and indexable; 3 redirects; links in; similarity scores; page contents summarised | 24 Nov 2026 | Seeds: sitemap and home page; JS rendering on; smartphone user agent | Supplied (similarity scores are a Third-party estimate) | Cannot find URLs missing from the sitemap with no links in; cannot show Google's indexing or selected canonical; similarity does not prove the same task |
| E2 | Search Console Performance export | Clicks, impressions and query-to-page rows per URL | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit and anonymised queries; no sessions or enquiries |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); caller comments | 25 Nov 2026 | Same 13 weeks; all sources | Owner statement | Not split by landing page or channel |
| E4 | GA4 `generate_lead` events by landing page | Bathroom renovations 19, Geelong page 3, cost guide 5, Torquay 1, others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Recorded form events, not received enquiries; phone calls not included |
| E5 | Backlink tool export | Geelong page: 2 referring domains (Geelong trades directory, 2023 tile supplier feature); bathroom renovations: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; says nothing about how Google values them |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, readiness, result observations on 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile | Supplied | One observation per family on one date; U1 unvalidated; F4 has no result observation |
| E7 | Brightline SEO proposal | 30 more suburb pages; `/services/` folder move; 40 AI question posts | 12 Sep 2026 | Proposal only | Supplied | A recommendation, not evidence of need |
| E8 | Owner's shower repair assets | Photos from 9 jobs (written permission for 6), warranty W-2, process notes; price range to be confirmed | 25 Nov 2026 | Shower repair work | Owner statement | I have not seen the photos, W-2 or the price range |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | As E1 |

Guidance IDs G1 to G19 refer to the Google pages in the skill's source register, opened 27 November 2026. I did not re-open them for this plan.

**Checks needed but `Not verified`:**

- Google's indexing state and selected canonical for both bathroom pages. Needs a URL Inspection in Search Console.
- The full content, titles and headings of `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, the cost guide and the `/areas/` pages. Only the crawl summary was supplied.
- The 40 U1 questions. They were not included in the input.
- Whether `/blog/bathroom-renovation-cost/` already links to `/bathroom-renovations/` or `/get-a-quote/`.
- Whether `/bathroom-renovations/` states the areas served.
- Whether an `/areas/` index page exists.
- What the 3 existing redirects are, and whether any internal links pass through them.
- Whether permission covers the Belmont and Newtown photos on the Geelong page.
- Whether any print material, ads or the Google Business Profile website link points to `/bathroom-renovation-geelong/` or an `/areas/` page.
- Whether phone calls are tracked by source.

**Missing facts:** the shower repair price range (Priya to confirm in writing); the exact W-2 warranty terms for web use; which 30 suburbs Brightline proposed; any year-earlier baseline for May to August.

## 3. URL inventory

Only URLs relevant to the scope. Every row comes from E1 unless noted: status 200, self-canonical, indexable, no other directives reported. Performance covers 25 Aug to 23 Nov 2026.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the Geelong region (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impressions (E2); 19 lead events (E4); shower repair queries landed here 14 times (E2) | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate role) | Same as F1 | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impressions; shown on 23 of 91 days for the shared queries (E2); 3 lead events (E4); 2 referring domains (E5); 82% similar to `/bathroom-renovations/` (E1); 2 unique project photos | Supplied |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link in (from `/blog/`); crawl depth 4 | 244 clicks, 18,200 impressions (E2); 5 lead events (E4) | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Work out whether a shower is leaking (informational part of F3) | Existing | 200, self-canonical, indexable | 2 links in | 8 shower repair query clicks (E2) | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Waterproofing membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4 queries land here) | Existing | 200, self-canonical, indexable | Not available | 11 clicks, 2,100 impressions for tile comparison queries (E2) | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (with 2 to 3 project summaries and photos each) | Hire a renovator, with a place name (F5) | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | Torquay 19, Ocean Grove 9, Highton 6 clicks (E2); Torquay 1 lead event (E4) | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location | Same as F5 | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Areas we service" only | 7 clicks combined (E2); 91% to 96% similar to each other, differing mainly in the suburb name (E1) | Supplied |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200 | Main menu | Destination of lead events | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | **Proposed** | Intended: 200, self-canonical, indexable | Proposed in section 8 | None yet. Today the page that comes closest is a single sentence on `/bathroom-renovations/` ("We also fix leaking showers.") | Inference from E1, E2, E3, E6 |

## 4. Task-to-URL map

Confidence is shown as task / decision. Priorities are explained in section 9.

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Hire a bathroom renovator in Geelong | `/bathroom-renovations/` (absorbs `/bathroom-renovation-geelong/`) | Commercial or service | `/bathroom-renovation-geelong/`: same task, offer, audience and market, so no boundary can be drawn | **Consolidate** (record in section 7) | Two project photos and captions from the source page; Priya | Main menu, 41 existing links, plus repointed footer and 3 blog links | 3 | Photo permissions; dependency check; Priya's approval; Tom; redirect by technical work | High / Medium: substitutability is well supported, but Google's selected canonical and full page content are `Not verified` | URL Inspection of both URLs; check photo permissions and off-site dependencies |
| T2 | F2 Bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/` handles hiring; the cost guide handles budgeting before the quote | **Keep** (URL and role); add routes L1 and L2 | Existing content; Priya to confirm any cost figures are current | `/bathroom-renovations/` (new), `/blog/` | 2 | Priya's approval for content edits | High / High | Check whether the guide already links to the service page and quote form |
| T3 | F3 Shower repair and regrouting | `/shower-repairs/` **Proposed** | Commercial or service | `/bathroom-renovations/` is for full renovations; `/waterproofing/` is for membranes in new work; the leak blog post diagnoses the problem | **Create** (conditional; gates in section 5) | E8 assets: 6 permitted photos, W-2, process notes, price range once confirmed; Priya | Main menu (N1), L3, L4, L5, home page (L7) | 1 | Price range in writing; W-2 wording; brief; Priya's approval; Tom builds | High / High (conditional) | Priya's written price range and W-2 terms |
| T4 | F3 informational: is my shower leaking? | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/` handles hiring someone to fix it | **Keep**; add route L4 once T3 is live | Existing content | Existing 2 links | 1 (with T3) | T3 live | Medium / High | None beyond L4 |
| T5 | F4 Porcelain versus ceramic tiles | No new URL. `/blog/choosing-bathroom-tiles/` stays as it is | Guide | Mixed intent between buying tiles (not offered) and planning a renovation | **Research first** | Not applicable yet | Not applicable | 6 | KR-07 result observation | Low / Low | Bounded question in section 9 |
| T6 | F5 Suburb plus bathroom renovation | `/bathroom-renovations/` | Commercial or service | KR-07 says this is the same task as F1 with a place name, and the 19 Nov results showed Geelong renovators' main service pages | **Keep** (served by the main service page) | Service area statement on the page; Priya | As T1 | 3 (with T1) | Check whether the page names the areas served | High / Medium | Check the page states Geelong, the Bellarine and the Surf Coast in visible text |
| T7 | Brightline item 1: 30 more `/areas/` suburb pages | None | Location (proposed set) | `/bathroom-renovations/` and the 14 existing area pages | **Reject** | No suburb-specific facts supplied | Not applicable | Not applicable | Not applicable | High / High | None |
| T8 | Existing area pages with project content (Torquay, Ocean Grove, Highton) | Their current URLs | Location | `/bathroom-renovations/`: these hold project summaries found nowhere else, according to the crawl | **Keep** (provisional) | Existing project summaries | Footer only | 5 | Set review (section 6) | Medium / Medium | Set review |
| T9 | Existing area pages that differ mainly by suburb name (11 pages) | Their current URLs, unchanged for now | Location | 91% to 96% similar to each other; same task as `/bathroom-renovations/` | **Research first** | Priya to say which suburbs have real, permitted project evidence | Footer only | 5 | Set review; any later consolidation record | Medium / Low | Set review (section 6). No removal, noindex or redirect follows from this plan |
| T10 | Brightline item 2: move services into `/services/` | Current URLs stay | Not applicable | Not applicable | **Reject** | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| T11 | Your request and Brightline item 3: a separate page for each of the 40 U1 questions | None | Not applicable | The question set has not been validated and may overlap with T1 to T5 | **Reject** | Not applicable | Not applicable | Not applicable | Not applicable | Low / High | None |
| T12 | U1 40 AI-generated questions, as candidate reader questions | To be mapped to existing or approved URLs after validation | Not applicable | T1 to T5 pages | **Research first** | Priya supplies the list; keyword research validates it | Not applicable | 4 | The question list itself | Low / Not applicable | Bounded question in section 9 |

**Why T10 and T11 are rejected**

- **`/services/` move (T10).** Google generally works out a site's structure from the links between pages, not from its URLs [G9]. It also says there is no need to reorganise a site for search alone, and that keywords in the URL path have hardly any effect beyond breadcrumbs [G14]. "Silos" are a planning idea, not a Google mechanism. The move would change at least five stable service URLs, including the page behind 19 of the 31 recorded organic lead events (E4). It would need redirects, link updates and checks, and no reader would see any benefit. Google also advises against radical changes to pages that are already performing well [G11]. Your main menu already groups the services.
- **One page per AI question (T11).** Google's AI features guide says creating separate content for every search variation or fan-out query, mainly to influence rankings or AI responses, breaches its spam policies, and that a larger number of pages does not make a site higher quality or more relevant. Its systems can understand several topics on one page, and normal SEO best practice still applies to AI features [G7]. Generating many pages without adding value may also fall under the scaled content abuse policy [G4, G8]. For a six-person business, 40 thin posts would also be 40 pages to fact-check and maintain. Real questions are better answered where the customer is already deciding: on the shower repair page, the renovation page or the cost guide.

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (T3) | **Pass.** 27 shower repair enquiries in 13 weeks (E3); 1,350 impressions for shower repair queries with no page that serves them (E2); KR-07 F3 marked ready, with repair businesses' service pages and a map pack observed on 19 Nov (E6); owner's priority for May to August (CR-11) | **Pass.** Purpose: help a homeowner with a leaking or mouldy shower arrange a repair without renovating. Boundaries: `/bathroom-renovations/` covers full renovations; `/waterproofing/` covers membranes before tiling in new bathrooms and for builders; the blog post covers diagnosing a leak | **Pass.** The closest page, `/bathroom-renovations/`, mentions repairs in one sentence (E1). A section there would stay inside a full-renovation page, which is the very impression callers describe: "they thought we only do full renovations" (E3). The repair task has a different price, urgency and process (E3, E8). Inference from these premises | **Conditional.** Available: photos from 6 jobs with written permission (only these 6 may be used); written two-year warranty W-2; process steps (assess, remove failed grout and silicone, repair, reseal, 24-hour cure) (E8). **Waiting for:** Priya's written confirmation of the price range, or a decision to publish without prices; confirmation that the page's warranty wording matches W-2. Supplied by Priya | **Conditional.** WordPress page builder route and Tom as implementer exist (CR-11). Discovery: main menu (N1) and contextual links L3 to L5 and L7. Intended status: indexable and self-canonical. Owner: Priya keeps prices and the warranty up to date. Policy risk: low; a single page for a real service, not a location or keyword variant. **Waiting for:** Priya's written approval of the new page and the menu change, as CP-3 does not cover them | **Conditional pass.** Brief and draft can start once the price range and W-2 wording are confirmed |
| 30 suburb pages (T7) | **Fail.** KR-07 F5 says it is the same task as F1 and restricts per-suburb pages (E6); 11 of 14 existing pages earned 7 clicks combined (E2) | **Fail.** No job distinct from `/bathroom-renovations/` | **Fail.** The main service page serves the task | **Fail.** No suburb-specific facts or projects supplied for the new suburbs | **Fail.** Footer-only discovery; doorway risk (section 6) | **Reject** |
| 40 U1 question pages (T11) | **Fail.** Labelled "candidates, not validated" and not checked against data (E6) | **Not assessed.** The questions were not supplied | **Fail.** Likely tasks already belong to T1 to T5 pages | **Fail.** No evidence or first-hand material identified per question | **Fail.** Scaled-content and fan-out risk [G4, G7, G8]; upkeep load | **Reject.** Validated questions go to existing pages (T12) |

## 6. Page sets

**Proposed set: 30 new suburb pages on the `/areas/` template (E7 item 1). Result: fail, rejected.**

- **Purpose and boundaries:** fail. KR-07 F5 shows the same task as F1, and the 19 Nov result for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6). No reason is given why separate pages would help readers more than one service page that names the areas served. The 30 suburbs are not named.
- **Template utility:** fail. On the existing template, 11 of 14 members are 91% to 96% similar and differ mainly in the suburb name (E1, third-party estimate). A template that swaps the place name adds nothing for the reader.
- **Member evidence:** fail. No project, team or service facts are supplied for any of the new suburbs.
- **Discovery and search scope:** fail. Existing members are reached only from a footer list (E9).
- **Delivery and policy review:** fail. Google's doorway examples include pages aimed at specific regions or cities that funnel users to one page, and substantially similar pages that are closer to search results than a browseable hierarchy [G4]. Thirty more swapped-name pages would match that pattern. A large page count alone does not prove a policy problem, but the purpose and usefulness tests both fail here.

**Existing set: the 14 `/areas/` pages. Result: revise; review before any change.**

- **What the inspected evidence covered:** the crawl's similarity scores and project content flags for all 14 pages (E1), clicks for all 14 (E2) and lead events (E4). I did not read the page content. Sample limit: no page in the set was opened.
- **Three pages with real project content** (Torquay, Ocean Grove, Highton) hold project summaries and photos found nowhere else and earned 34 of the set's 41 clicks. Keep them for now (T8).
- **Eleven near-duplicate pages** sit closest to the doorway pattern. Low traffic alone does not prove harm. Next check (T9): Priya lists, for each suburb, any completed and permitted projects there. Three outcomes are then possible. If real projects exist, those projects can be added to the page (Improve). If none exist, a consolidation record can be prepared for moving the service area information to `/bathroom-renovations/`. Or the pages can be kept as they are while you collect evidence. Any removal, redirect or noindex needs its own URL evidence and goes to the technical work. Nothing in this plan removes, redirects or noindexes these pages.
- **Footer list:** leave it unchanged until the review is done.

## 7. Overlap and consolidation

**Hypothesis:** `/bathroom-renovations/` and `/bathroom-renovation-geelong/` are substitutable. This answers your question about why there are two pages: Brightline created the Geelong page in 2023, alongside the area pages (CR-11).

- **Evidence for substitutability:** same task (KR-07 F1 lists both URLs for one task), same offer, same audience and same market, since the business serves only the Geelong region. Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", and Search Console showed the Geelong page on 23 of the 91 days (E2). The crawler rates the text 82% similar (E1, third-party estimate).
- **Evidence against, or useful differences:** two project photos with captions (Belmont ensuite, Newtown family bathroom) that appear on no other page (E1); links from 2 domains (E5); 3 lead events in the period (E4).
- **Decision: Consolidate into `/bathroom-renovations/`.** The destination has the menu position, 41 internal links, links from 6 domains, 612 clicks and 19 lead events. The source's useful assets can move with it. Shared queries alone would not justify this. What justifies it is the absence of any distinct task, audience or offer on the source page.

**Consolidation record (C1)**

```text
Source and destination URLs:
  https://larkspurtiling.example/bathroom-renovation-geelong/ -> https://larkspurtiling.example/bathroom-renovations/

Substitutability evidence (task, audience, offer, query history):
  Same task F1, same offer and market (E6, CR-11). Both URLs shown for the same two queries;
  the source was shown on 23 of 91 days, 25 Aug to 23 Nov 2026 (E2). 82% text similarity (E1, Third-party estimate).
  Not verified: Google's selected canonical for each URL; full page text and headings.

Useful differences and how each is kept on the destination:
  Belmont ensuite and Newtown family bathroom photos with captions: add to /bathroom-renovations/
  (or to matching project posts, if they exist, with a link from the destination).
  Any Geelong-specific facts on the source: Priya to review the source text and move anything accurate and useful.
  Keep destination changes restrained; it is the best-performing page in scope [G11].

Comparable performance by URL, with periods and limits:
  25 Aug to 23 Nov 2026, web search, Australia, top 1,000 rows (E2):
  destination 612 clicks / 21,400 impressions; source 96 clicks / 6,900 impressions.
  GA4 organic generate_lead events, Australia/Melbourne timezone (E4): destination 19, source 3.
  Figures are kept per URL. Any combined figure is a scenario, not an expected result.

Links, enquiry paths and conversion dependencies:
  Internal: footer "Geelong bathrooms" on every page using the footer; 3 blog posts (E1, E9).
  External: Geelong trades directory listing; 2023 tile supplier project feature (E5). The redirect keeps these routes working;
  Priya may ask the directory to update its link.
  Enquiry path on the source: Not verified.
  Off-site dependencies (Google Business Profile website link, ads, print, email signatures): Not verified. Priya to confirm.

Content and assets to move, with permissions:
  Two photos and captions. Permission for web use: Not verified. Priya to confirm before moving.

Redirect and reference map:
  301 (server-side or via the site's redirect tool, chosen by the technical work) from the source to the destination.
  Footer "Geelong bathrooms": remove the label or point it at the destination (Priya's choice; see N2).
  3 blog posts: change each link to point directly at the destination (L6).
  XML sitemap: remove the source.
  Check the 3 existing redirects so none chain into or through the source.
  Structured data references to the source, if any: Not verified; check.
  Destination stays self-canonical. Keep the redirect in place for at least a year, preferably longer [G6, G15].

Approvals needed and who gives them:
  Priya Nair, in writing: content change to the destination, redirect, footer change, blog link edits. CP-3 does not cover these.

Backup and recovery:
  Before the change: export the source page (text, images, metadata) and back up the destination's current revision.
  If the destination breaks or loses its form: restore the destination revision. If a material problem is traced to the merge:
  remove the redirect and restore the source from the export. The rollback plan does not justify using a temporary redirect.

Production acceptance check:
  Source returns a single 301 to the destination; destination returns 200, self-canonical, indexable;
  photos and captions visible on mobile; footer and 3 blog links point directly at the destination (no redirect hop);
  sitemap excludes the source; quote form and phone link on the destination work.

Outcome measure and review trigger:
  Per URL and query in Search Console for "bathroom renovations geelong" and "bathroom renovators geelong";
  GA4 generate_lead by landing page; renovation quote requests in the enquiry log.
  Compare a 13-week period after verification with the 25 Aug to 23 Nov 2026 baseline, labelled as a comparison of two periods.
  Allow for summer seasonality; no year-earlier baseline was supplied.
  Review earlier if lead events from the destination drop noticeably or the form fails.
```

No other overlap was identified in the inspected evidence. That check covered the pages in section 3. `/waterproofing/` and the proposed `/shower-repairs/` share a subject (leaks and membranes), but they serve different tasks: new work versus fixing an existing shower. They are differentiated by their boundaries and cross-link L5.

## 8. Internal links and navigation

All link and menu changes are content or menu changes, so each needs Priya's written approval. Work state for every row: Proposed. Owner for every row: Priya approves, Tom implements.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Body, near pricing or the quote prompt | e.g. "what a bathroom renovation costs in Geelong", in a sentence about budgeting before a quote | Budget-setters reach the guide that already draws 18,200 impressions but has only 1 link in (E1, E2) | One page | None | Priya / Tom | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | Body, after the cost explanation | e.g. "our bathroom renovation service" and "request a quote" | A reader with a budget can take the next step. Add only if missing (Not verified) | One page | Check current links first | Priya / Tom | Proposed |
| L3 | `/bathroom-renovations/` | `/shower-repairs/` | Replace the plain sentence "We also fix leaking showers." with a linked version | e.g. "leaking shower repairs" | Repair seekers who land here (14 clicks, E2) reach the right page | One page | T3 live | Priya / Tom | Proposed |
| L4 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | Body, after the signs of a leak | e.g. "book a leaking shower repair" | Turns diagnosis into a repair enquiry (8 clicks, E2) | One page | T3 live | Priya / Tom | Proposed |
| L5 | `/waterproofing/` and `/shower-repairs/` | Each other | One sentence on each page stating the boundary | e.g. "If your existing shower is leaking, see shower repairs" / "Building or renovating? See waterproofing" | Sends homeowners and builders to the right service | Two pages | T3 live | Priya / Tom | Proposed |
| L6 | 3 blog posts currently linking to `/bathroom-renovation-geelong/` | `/bathroom-renovations/` | Same position, link changed | Keep or adjust the existing anchor so it describes the destination | Links point at the canonical destination, not a redirect [G5] | Three pages | C1 approved | Priya / Tom | Proposed |
| L7 | Home page | `/shower-repairs/` | Body, where services are introduced | e.g. "shower repairs and regrouting" | Addresses callers who "thought we only do full renovations" (E3) | One page | T3 live | Priya / Tom | Proposed |
| L8 | `/shower-repairs/` | `/get-a-quote/` and a click-to-call phone link | Body and call to action | e.g. "request a repair quote" / call | Most repair enquiries arrive by phone (21 of 27, E3) | One page | T3 live | Priya / Tom | Proposed |

Links must be crawlable `<a href>` links pointing at the final canonical URL, with descriptive anchors in useful context [G3, G5]. Check them on the rendered mobile page, because the page builder may build menus with scripts.

**Navigation changes**

- **N1:** add "Shower Repairs" to the main menu, next to "Bathroom Renovations". Reason: a priority service with no route in today, and caller feedback that the business seems to offer only renovations (E3). This is a menu change, so it needs Priya's written approval. It affects every page.
- **N2:** at consolidation, remove the footer "Geelong bathrooms" link or point it at `/bathroom-renovations/`. Removing it is simpler, since the main menu already links to the destination. It affects every page.
- **No change** to the footer "Areas we service" list until the set review in section 6 is done.

## 9. Build order, approvals and handoffs

A short reasoned queue. No action below is covered by CP-3, so every one needs Priya's written approval of its action ID. Work state for all items: Proposed.

1. **Record baselines (all items).** Save the E2, E3 and E4 figures per URL as the "before" record. Reason: nothing can be judged after release without them. No approval needed.
2. **T3 `/shower-repairs/`: secure the contribution.** Priya supplies the written price range (or decides on no prices), confirms the W-2 wording and identifies the 6 permitted job photos. Reason: this is the highest business value, and it is the only Create in the plan. The owner wants the page working before the May to August period, so it needs to be released and verified with time to spare. That timing is about readiness, not a promise of results.
3. **T3: brief, draft, approval, build, then L3, L4, L5, L7, L8 and N1.** Acceptance: 200, self-canonical, indexable, in the menu on mobile, form and phone link working, every link resolving directly to the final URL. Recovery: unpublish the page and revert the menu revision. Any AI-assisted text, titles or alt text gets a manual fact check against the approved revision [G8].
4. **T2 links L1 and L2.** Reason: quick, low risk, and the cost guide already shows demand and recorded leads with almost no internal route. Acceptance: links present on the production pages and resolving with 200.
5. **C1 consolidation, with T6 service area check.** First confirm the photo permissions, off-site dependencies and URL Inspection results. Then: Priya approves; content moves; Tom or the technical work adds the redirect; L6 and N2 follow; acceptance check as in C1. Reason: it removes a duplicate page and keeps its useful assets. It comes after T3 because T3 serves an unmet task, whereas the duplicate's harm is unproven and its risk is low. Recovery: as in C1.
6. **T12 U1 questions: research.** Then map the validated questions to existing pages.
7. **T8 and T9 area set review.**
8. **T5 F4 research.**

The optional score was not used, because the queue is short and the dependencies settle the order.

```text
To the content steps:
  URL: /shower-repairs/ (Proposed); role: commercial or service; family F3 (KR-07);
  audience and market: homeowners in Geelong, the Bellarine Peninsula and the Surf Coast with a leaking or mouldy shower; English, Australia.
  Boundary: not full renovation (/bathroom-renovations/), not new-build waterproofing (/waterproofing/), not leak diagnosis (blog post).
  Owned topics: regrouting, resealing, leaking shower repair, process, warranty, price range once confirmed. Excluded: tile sales or supply.
  Contribution and evidence owner: Priya (6 permitted photos, W-2, process notes, written price range).
  Links in: N1, L3, L4, L5, L7. Links out: L5, L8. Decision status: Create, conditional pass, awaiting approval.

  URL: /bathroom-renovations/; role: commercial or service; families F1 and F5; Consolidate destination.
  Scope: add the two photos and captions (once permission is confirmed), a visible service area statement if missing, and L1 and L3. Keep other changes restrained.
  Decision status: awaiting approval.

  URL: /blog/bathroom-renovation-cost/; role: guide; family F2; Keep; add L2 if missing; confirm any cost figures are current.

To the technical work (Tom / developer):
  C1 redirect and reference map; sitemap update; check of the 3 existing redirects for chains;
  production acceptance checks for C1, T3 and all link and menu changes; URL Inspection of both bathroom URLs before C1.
  Any later decision about the 11 area pages, if one is made, needs its own URL evidence and recovery plan.

To keyword research:
  T12: "Which of the 40 U1 questions match queries in Search Console (all rows, same 13 weeks) or questions in the enquiry log,
  and for each match, which existing or approved URL (T1 to T4) answers it? Mark the rest Reject or Defer."
  Priya to supply the list of 40.
  T5: "For 'porcelain vs ceramic tiles' in Geelong on mobile, do results favour retailers or renovation planning guides,
  and does a renovator's tile choice section serve that task better than a new page?"
  Until answered, /blog/choosing-bathroom-tiles/ stays as it is.

To schema review:
  /shower-repairs/: whether Service markup is appropriate. Check the existing schema producers (theme, SEO plugin, page builder) first.

To local SEO:
  The map pack appeared for F1, F3 and F5 (E6). Check whether the Business Profile lists shower repair and the correct service area,
  and where its website link points (relevant to C1). The area page review is not a basis for adding profiles or locations.
```

## 10. Open items, measurement and review

**Unknowns and who resolves them**

| Item | Who | Decision it could change |
| --- | --- | --- |
| Shower repair price range in writing; W-2 wording | Priya | T3 gate 4 |
| Permission for the Belmont and Newtown photos | Priya | C1 asset move |
| Business Profile, ads or print pointing to the Geelong page or area pages | Priya | C1 redirect map, T8 and T9 |
| Google's selected canonical and indexing for both bathroom URLs | Tom or Priya (Search Console) | C1 confidence |
| Real projects per suburb | Priya | T8 and T9 |
| The 40 U1 questions | Priya | T12 |
| Phone call source tracking | Priya | Measurement of T3 |

**What would change a decision**

- C1 would move to Differentiate if the Geelong page turned out to serve a distinct audience or offer. Nothing supplied suggests that.
- T3 would become Defer if Priya decided not to publish the service details or could not support repair work over winter.
- T9 pages would move to Improve if real, permitted local projects exist.

**Baselines (25 Aug to 23 Nov 2026)**

| Task | Search Console (E2) | GA4 organic lead events (E4) | Enquiry log (E3) |
| --- | --- | --- | --- |
| F1 / F5 | `/bathroom-renovations/` 612 clicks, 21,400 impressions; `/bathroom-renovation-geelong/` 96 clicks, 6,900 impressions; `/areas/` 41 clicks | 19, 3, Torquay 1 | 48 renovation quote requests (31 form, 17 phone), all sources |
| F2 | Cost guide 244 clicks, 18,200 impressions | 5 | Not split |
| F3 | Shower repair queries: 1,350 impressions, 22 clicks | Not available by task | 27 shower repair enquiries (21 phone, 6 form) |
| F4 | Tile comparison queries: 2,100 impressions, 11 clicks | Not available | Not available |

**Outcome measures:**

- Shower repair enquiries in the log, by month, with phone and form kept separate. Where you can, ask callers how they found you.
- Search Console clicks and impressions for F3 queries, by URL.
- `generate_lead` events from `/shower-repairs/`.

Keep impressions, clicks, recorded events and received enquiries as separate measures. Compare like periods, and allow for seasonality. No year-earlier baseline was supplied, so the first May to August period after launch has nothing exactly comparable. Record it as the new baseline.

**Review triggers:**

- After technical verification of each release.
- 13 weeks after each release, to match the baseline length.
- Earlier if a form or phone path breaks.
- Before any expansion, such as more repair content or area page changes.

**Outcome confidence:** Low for all items before release. This plan makes no promise about rankings, traffic, indexing, AI feature inclusion or timing. Other explanations, such as season, demand, competitors, result layout and measurement changes, must be checked before any result is put down to these changes.
