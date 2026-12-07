# Larkspur Tile & Stone: site architecture plan

## 1. Status and decision summary

**Status: Ready for review: Architecture plan**

Short answer, Priya: you need one new page and one merge, not 70 new URLs. Build a shower repair service page (proposed `/shower-repairs/`) once you confirm the repair price range in writing. It is the only missing page the evidence supports, and it fits your winter gap. Merge `/bathroom-renovation-geelong/` into `/bathroom-renovations/`. Brightline created the second page in 2023 for the same job, the same customers and the same area, so the two pages compete for the same searches without serving anyone differently. Move its two unique project photos across before the redirect. Keep the cost guide and give it proper links, keep the three suburb pages that show real local projects, and leave the other 11 suburb pages alone until a short evidence check is done. Do not take up any of the three Brightline proposals.

- **Site and scope:** `https://larkspurtiling.example/`. Bathroom and shower services, the cost guide, the tile comparison post, the `/areas/` pages and the Brightline proposals. Laundry renovations, tiling, projects and about pages were not assessed beyond their role as link sources.
- **Mode:** site or section mode.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026 (E1 to E9).
- **Main limitation:** I worked only from the files you supplied. I did not open the site, Search Console, GA4 or any page. Page content beyond the crawl summary, Google's selected canonicals and indexing state are `Not verified`.

**Decisions (13 rows in section 4):** Create 1 (conditional), Improve 1, Consolidate 1, Keep 5 (two of them provisional), Research first 2, Reject 3.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business (CR-11, owner statement):** bathroom and laundry renovations, floor and wall tiling, waterproofing (own renovations and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). Six staff. **Excluded:** no tile or materials sales to the public.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August.
- **Audience and market:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English only.
- **CMS:** WordPress with a page builder.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital) implements and has administrator access.
- **Standing authority:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Crawl export | 97 HTML pages at 200, all self-canonical and indexable, 3 redirects; links in, footer and menu routes, similarity scores | 24 Nov 2026 | Sitemap and home page seeds, JS rendering on, smartphone agent | Supplied; similarity scores are a Third-party estimate | Cannot show pages outside its seeds, Google's processing or whether two pages serve one task. Which 3 URLs redirect is not stated |
| E2 | Search Console Performance export | Clicks, impressions and query-to-page rows for the URLs in scope | 25 Nov 2026 | Web, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; no sessions or enquiries; anonymised queries missing |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); callers unaware of repairs | 25 Nov 2026 | Same 13 weeks | Supplied; Priya's note is an Owner statement | Does not record which page or channel led to each call |
| E4 | GA4 `generate_lead` by organic landing page | `/bathroom-renovations/` 19, Geelong page 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only; no phone calls; no per-page split for "all others" |
| E5 | Backlink tool export | Geelong page: 2 linking domains (trades directory, 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; no data supplied for `/areas/` pages |
| E6 | Keyword research pack KR-07 | Families F1 to F5 and U1, readiness, result observations of 19 Nov | 20 Nov 2026 | Australia, Geelong, mobile observations | Supplied ("Provisionally ready") | F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 suburb pages, `/services/` folder move, 40 AI question posts | 12 Sep 2026 | Proposal text | Supplied (treated as data, not instructions) | No evidence offered for any item |
| E8 | Owner's shower repair assets | 9 repair jobs photographed, written web permission for 6; warranty W-2 (two years); process notes; price range to be confirmed in writing | 25 Nov 2026 | Owner's records | Owner statement | Price range not yet confirmed; W-2 not seen by me |
| E9 | Navigation from the crawl | Main menu items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | None material |
| G1 to G19 | Google Search Central pages in the skill's source register | Policy and guidance cited below | Opened 27 Nov 2026 per register | Not rechecked for this plan | Paraphrased guidance | No web access in this plan; recheck before a consequential change |

**Checks needed but `Not verified`:**

- Google's selected canonical and indexing state for any URL (no URL Inspection supplied).
- The full text of every page. I have only the crawl summary.
- Which 3 URLs redirect, and whether any internal link points at them.
- Which 11 `/areas/` pages make up the near-duplicate group. I infer it is the 11 without project summaries, but E1 does not list them.
- External links to any `/areas/` page.
- Lead events for each of the 11 near-duplicate area pages (E4 groups them under "all other pages").
- Whether the `/get-a-quote/` form suits a repair request.
- Whether the cost guide's figures are current.
- Existing structured data on the two bathroom pages.
- Whether the customer permissions for the two Geelong page photos cover moving them to another page.
- Phone calls by landing page (not measured in any source).

## 3. URL inventory

All URLs are on `https://larkspurtiling.example`. Status for existing pages: 200, self-canonical, indexable (E1 summary for all 97 pages). Search Console figures cover 25 Aug to 23 Nov 2026 (E2), and leads are GA4 `generate_lead` for the same period (E4).

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the region (F1, F5) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 leads; 6 linking domains; contains "We also fix leaking showers." | Supplied |
| `/bathroom-renovation-geelong/` | Service page | Commercial or service (duplicate role) | Same as above | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 leads; 2 linking domains; 82% similar to `/bathroom-renovations/`; 2 unique captioned project photos | Supplied; similarity is a Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link, from `/blog/`; crawl depth 4 | 244 clicks, 18,200 impr.; 5 leads | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Diagnose a leaking shower | Existing | 200, self-canonical, indexable | 2 internal links | 8 clicks from shower repair queries | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles (F4 lands here) | Existing | 200, self-canonical, indexable | Not available in summary | 11 clicks, 2,100 impr. from tile comparison queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied rows | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (with local project proof) | Renovator for that suburb, shown through local projects | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer list only | Torquay 19 clicks, 1 lead; Ocean Grove 9; Highton 6 | Supplied |
| Other 11 `/areas/` pages | Area template | Location (swapped place name) | Same as F1 with a suburb name | Existing (Brightline, 2023) | 200, self-canonical, indexable | Footer list only | 7 clicks combined; leads not split out | Supplied; similarity 91% to 96% is a Third-party estimate |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | 200 per E1 summary | Main menu | Destination for `generate_lead` | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | Fix a leaking or mouldy shower without renovating (F3) | Proposed | Not applicable | None yet | Shower repair queries: 1,350 impr., 22 clicks, landing on `/bathroom-renovations/` (14) and the leak blog post (8) | Supplied (demand); URL is Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R1 | F1 bathroom renovation services, Geelong; F5 suburb plus bathroom renovation | `/bathroom-renovations/` | Service | Geelong page (same job, to be merged); cost guide owns budgeting; `/shower-repairs/` owns repairs | Improve (restrained) | Add the two Geelong page project photos; make the service area (Geelong, Bellarine, Surf Coast) clear; link to the cost guide and repair page. Priya owns facts | Main menu; 41 existing links; footer and blog links repointed in R2 | 3 | R2 record; R4 page live for the repair link | High / Medium | Check whether the page already states the service area |
| R2 | F1 (duplicate URL) | Consolidate `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Service (retiring) | Same task, audience, offer and market as R1 | Consolidate | Two project photos move to R1; any other unique, accurate text found in a manual comparison | Footer "Geelong bathrooms"; 3 blog posts | 3 | Manual content comparison; photo permission check; Priya's written approval | High / Medium | Record in section 7 |
| R3 | F2 bathroom renovation cost | `/blog/bathroom-renovation-cost/` | Guide | R1 owns hiring; this page owns budgeting before quoting | Keep (add routes in, section 8) | Existing guide. Priya confirms figures are current | `/bathroom-renovations/`; the repair page if repair costs are mentioned | 2 | None for links; figure check for any content edit | High / High | Confirm figures and whether it already links to R1 and `/get-a-quote/` |
| R4 | F3 shower repair and regrouting | `/shower-repairs/` (Proposed) | Service | R1 owns full renovations; `/waterproofing/` owns membranes for new work; leak blog post owns diagnosis | Create (conditional, section 5) | E8: 6 permitted job photos, warranty W-2, process notes, price range once confirmed. Priya owns facts | Main menu; R1 sentence on leaking showers; leak blog post; `/waterproofing/` | 1 | Priya's written price range; Priya's written approval for the page and menu item | High / High | Confirm whether `/get-a-quote/` suits repair requests |
| R5 | Diagnose a leaking shower (F3 secondary) | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | Diagnosis here; the fix is on R4 | Keep | Existing post | Add onward link to R4 | 1 (with R4) | R4 live | Medium / High | None beyond link check |
| R6 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Service | New-work membranes; repairs to existing showers go to R4 | Keep | Existing page | Add one boundary link to R4 | 1 (with R4) | R4 live | High / High | None |
| R7 | F4 porcelain versus ceramic tiles | No decision yet; `/blog/choosing-bathroom-tiles/` stays as is | Guide | Must not drift into tile retail, which the business does not offer | Research first | Not applicable until research returns | Not applicable | 5 | KR-07 result observation | Low / Medium | Bounded question in section 9 |
| R8 | Local project proof for Torquay, Ocean Grove, Highton | Those three `/areas/` URLs | Location with local proof | R1 owns the service; these pages show local work | Keep (provisional) | Existing project summaries and photos | Footer list | 4 | None | Medium / Medium | Check that each links to R1 and `/get-a-quote/`; check the summaries are accurate |
| R9 | F5 suburb variants (11 near-duplicate pages) | Existing 11 `/areas/` URLs, unchanged for now | Location (swapped place name) | Same task as R1 with only the suburb name changed | Keep (provisional; consolidation under investigation) | None distinct identified | Footer list | 4 | Consolidation evidence in section 7 | High / Low | Evidence list in section 7, O2 |
| R10 | Brightline item 1: 30 more suburb pages | None | Not applicable | R1 already serves this task | Reject | None supplied | Not applicable | Not applicable | Not applicable | High / High | None |
| R11 | Brightline item 2: move services into `/services/` | Keep current URLs | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Not applicable / High | None |
| R12 | U1 as proposed: 40 AI questions, one post each | None | Not applicable | Questions belong on R1, R3, R4 or existing guides | Reject | Not applicable | Not applicable | Not applicable | Not applicable | Low / High | None |
| R13 | U1 questions as possible content | Existing preferred URLs (R1, R3, R4) if validated | Sections within pages | Not applicable | Research first | Keyword research and Priya's enquiry records | Not applicable | 5 | Validation | Low / Medium | Bounded question in section 9 |

Reasons for the rejections:

- **R10:** KR-07 says F5 is the same task as F1 and records "Do not plan one page per suburb from this family". The 19 November result observation for "bathroom renovation torquay" showed a map pack and renovators' main service pages. The existing template already produces pages that are 91% to 96% similar. Google's spam policies give pages targeted at specific cities that funnel users to one page, and substantially similar pages, as examples of doorway abuse [G4]. The full set gate is in section 6.
- **R11:** the site has about 97 pages. Google generally works out a site's structure from links rather than URLs [G9]. It says there is no need to reorganise a site for search alone, that keywords in the URL path have hardly any ranking effect, and that directories mainly help on sites with more than a few thousand URLs [G14]. The move would put the page that records 19 of the 31 organic form leads, its 41 internal links and its 6 linking domains behind redirects for no reader benefit. "Silos" have no support in the sources reviewed.
- **R12:** the 40 questions are labelled "candidates, not validated". Google says creating separate content for every search variation or fan-out query, primarily to manipulate rankings or AI responses, violates its spam policies, and that a high quantity of pages does not make a site higher quality [G7]. Generating many pages without adding value may fall under scaled content abuse [G4, G8].

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (R4) | **Pass.** 27 repair enquiries in 13 weeks (E3). 1,350 impressions for repair queries with no matching page (E2). F3 "ready for planning" with repair businesses' service pages observed (E6). Business priority for May to August (CR-11) | **Pass.** Fix an existing leaking or mouldy shower without renovating, often urgently. Boundaries: R1 full renovations; `/waterproofing/` membranes for new work and builders; leak blog post diagnosis only (E1, E6) | **Pass (Inference).** The nearest page, `/bathroom-renovations/`, has one sentence on repairs. A section there would sit inside a full-renovation page, and Priya reports callers who thought you only do renovations (E3). That suggests the repair offer needs its own entry point. `/waterproofing/` covers new work, and the blog post does not sell a service | **Conditional pass.** Available: 6 job photos with written permission, warranty W-2 and process notes (E8). Waiting for: Priya's written confirmation of the $300 to $900 price range, or a decision to publish without prices. The content step must check the warranty wording against W-2. The other 3 photos cannot be used without permission | **Conditional pass.** WordPress page builder, with Tom able to build. Route in via main menu and contextual links (section 8). Intended status: indexable and self-canonical. Owner: Priya, who keeps prices and warranty current. Waiting for: Priya's written approval for the new page and the menu item (CP-3 does not cover them) | **Create, conditional** on the written price range (or a no-price decision) and Priya's written approval |
| 30 suburb pages (R10) | **Fail.** F5 restriction and observation (E6) | **Fail.** Same task as R1 (E6) | **Fail.** R1 serves it | **Fail.** No suburb facts, projects or presence supplied | Not assessed | **Reject.** Set gate in section 6 |
| 40 AI question posts (R12) | **Fail.** Not validated (E6) | **Fail.** No distinct tasks shown | **Fail.** Answers fit existing pages | Not assessed | Not assessed | **Reject.** Validated questions go to R13 |

## 6. Page sets

**Proposed set: 30 new `/areas/` pages (Brightline item 1).** Result: fail. Do not build.

- **Purpose and boundaries: fail.** No reader task beyond F1 with a place name (E6). Why separate destinations would help readers has not been shown. The 30 suburbs are not even named in E7.
- **Template utility: fail.** The existing template produces pages that differ mainly in the suburb name (E1). No browsing, decision help or local function is added.
- **Member evidence: fail.** No local projects, facts or presence were supplied for any proposed member. A sound template cannot make up for missing member facts, and none may be invented.
- **Discovery and search scope: fail.** The only route to existing members is a footer list (E1, E9).
- **Delivery and policy review: fail.** The pattern matches Google's doorway examples [G4]. Passing or failing this gate is an operating judgement, not a policy ruling.

**Sample reviewed:** none of the 30 exist. I relied on E1, E2 and E4 for the existing 14. I opened no page.

**Existing set: 14 `/areas/` pages.** These are assessed separately from the proposal, because a failed creation gate is not a reason to remove existing pages.

- **Torquay, Ocean Grove and Highton:** these carry two or three project summaries with photos and receive 34 of the 41 area clicks (E1, E2). They are Keep, provisional (R8).
- **The other 11:** these show the near-duplicate pattern. They are held as Keep, provisional, while the consolidation evidence is collected (R9, section 7).
- **Local SEO handoff:** the questions about service area and Business Profile settings go to local SEO (section 9).

## 7. Overlap and consolidation

**O1: `/bathroom-renovation-geelong/` and `/bathroom-renovations/`. Decision: Consolidate (R2).**

Comparison:

- **Task, audience and market:** the same task, audience, offer and market. KR-07 maps both pages to F1. The business serves only the Geelong region, so the "Geelong" page has no separate market to serve.
- **Similarity and queries:** the crawler rates the text 82% similar, which is a lead only. Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong", and the Geelong page was shown on 23 of 91 days.
- **Evidence for keeping two pages:** two unique project photos and 18% differing text that I have not read.

Shared queries alone would not show harm. The decision rests on substitutability: no reader task needs the second page.

Consolidation record:

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ to https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same task F1 (E6); same homeowner audience and region (CR-11); same offer; both shown for the same two queries, source on 23 of 91 days (E2); 82% text similarity (E1, Third-party estimate)
Useful differences and how each is kept on the destination: two captioned project photos (Belmont ensuite, Newtown family bathroom) added to the destination; before approval, Tom or Priya compares both pages side by side and lists any other accurate, unique text to move. If the comparison finds a distinct task, stop and return this to Differentiate
Comparable performance by URL, with periods and limits: destination 612 clicks, 21,400 impressions, 19 leads; source 96 clicks, 6,900 impressions, 3 leads; 25 Aug to 23 Nov 2026; GSC top 1,000 rows; GA4 form events only, phone calls not attributed. Combined figures are a scenario, not a forecast
Links, enquiry paths and conversion dependencies: source has links from 2 domains (a Geelong trades directory listing and a 2023 tile supplier feature, E5); internal links from the sitewide footer and 3 blog posts (E1); the source's quote path is Not verified
Content and assets to move, with permissions: two project photos and captions; Priya confirms the customers' permission covers use on the destination page (Not verified)
Redirect and reference map: single-hop 301 from source to destination; footer "Geelong bathrooms" link removed or repointed to the destination (footer change, sitewide); 3 blog post links updated to the destination; source removed from the XML sitemap; destination stays self-canonical; structured data references Not verified; hreflang not applicable; check that none of the 3 existing redirects points at the source
Approvals needed and who gives them: Priya's written approval for the destination content change, the redirect and the footer change (not covered by CP-3); Tom implements
Backup and recovery: Tom exports both pages' current revisions before any change; if the production check fails, restore the source page and remove the redirect while the fault is fixed. The move is meant to be permanent; keep the redirect for at least a year [G15]
Production acceptance check: source returns one 301 to the destination; destination returns 200, self-canonical and indexable, with both photos and captions visible on mobile; footer and the 3 blog posts link straight to the destination; sitemap excludes the source; quote form on the destination submits and records generate_lead
Outcome measure and review trigger: destination clicks and impressions for the two shared queries against the baseline of both URLs, as a comparison of two periods; GA4 leads from the destination; renovation quote requests in the enquiry log. Review after a 13-week period, compared with the same weeks a year earlier where data exists. Investigate if leads or the quote path fall, not because of rank movement alone
```

Note: Google advises against radical changes to pages that are already performing well [G11]. The destination changes are deliberately small.

**O2: the 11 near-duplicate `/areas/` pages, compared with each other and with `/bathroom-renovations/`. Decision: Keep provisionally (R9). The evidence points towards consolidation, but the record cannot be completed yet.**

- **For substitutability:** they are rated 91% to 96% similar and differ mainly in the suburb name (E1). Their task is the same as F1 (E6). They received 7 clicks combined in 13 weeks (E2). Their only route in is the footer list.
- **Missing before any redirect is proposed:**
  - which 11 pages make up the group;
  - what services each page covers, which decides the right destination (`/bathroom-renovations/` may not fit if a page covers tiling or laundries);
  - external links to each URL;
  - GA4 leads for each page;
  - query rows for each page.
- **Until then:** do not add members, do not edit them and do not redirect them. Leave the footer list as it is.

**O3: shower repair queries landing on `/bathroom-renovations/` and the leak blog post.** This is not harmful overlap between two pages. No page serves the task, and it is resolved by R4.

**O4: `/waterproofing/` and the proposed `/shower-repairs/`.** These are different tasks: membranes for new work and builders, compared with repairs to existing showers. Keep both, with one boundary link (L4).

## 8. Internal links and navigation

All links should be crawlable `<a href>` links to the canonical URL, with descriptive anchors in a sentence that explains why the reader would follow them [G3, G5]. Anchors below are suggestions. The content step writes the final wording.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/shower-repairs/` | Existing sentence "We also fix leaking showers." | Link that sentence, e.g. "leaking shower repairs", saying no full renovation is needed | Readers who only need a repair stop assuming you only renovate (E3) | One page | R4 live | Tom; Priya approves | Proposed |
| L2 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the diagnosis steps | "shower repair service" as the next step once a leak is confirmed | Moves a diagnosing reader to the fix | One page | R4 live | Tom; Priya approves | Proposed |
| L3 | `/shower-repairs/` | `/blog/how-to-tell-if-your-shower-is-leaking/` | Near the start, for readers unsure whether they have a leak | "how to tell if your shower is leaking" | Helps uncertain readers check before they call | One page | R4 live | Content step | Proposed |
| L4 | `/waterproofing/` | `/shower-repairs/` | Boundary note | Repairs to existing showers are covered on "shower repairs" | Sends homeowners with an existing leak to the right service | One page | R4 live | Tom; Priya approves | Proposed |
| L5 | `/shower-repairs/` | `/get-a-quote/` or `/contact/`, plus the phone number | Main call to action | Wording set by the content step | 21 of 27 repair enquiries come by phone (E3) | One page | Confirm the quote form suits repairs | Content step; Tom | Proposed |
| L6 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Where budget or quotes are discussed | "bathroom renovation costs in Geelong" | Readers can set a budget before requesting a quote; lifts the guide off depth 4 | One page | None | Tom; Priya approves | Proposed |
| L7 | `/blog/bathroom-renovation-cost/` | `/bathroom-renovations/` and `/get-a-quote/` | End of the guide, if not already present (Not verified) | "our bathroom renovation service", "request a quote" | The page records 5 leads; makes the next step explicit | One page | Check existing links first | Tom; Priya approves | Proposed |
| L8 | 3 blog posts linking to the Geelong page | `/bathroom-renovations/` | Existing links, repointed | Keep the existing anchors if accurate | Avoids a redirect hop | 3 pages | R2 approved | Tom | Proposed |
| L9 | `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | `/bathroom-renovations/` and `/get-a-quote/` | Near the project summaries, if not present (Not verified) | Descriptive service and quote anchors | Moves local readers to the service and the quote | 3 pages | Check existing links first | Tom; Priya approves | Proposed |

**Navigation changes (all need Priya's written approval):**

- **N1:** add "Shower Repairs" to the main menu, next to Bathroom Renovations, linking to `/shower-repairs/` once it is live and verified. Repairs are a distinct, urgent task, and callers did not know you offer them.
- **N2:** remove the footer "Geelong bathrooms" link, or repoint it to `/bathroom-renovations/`, as part of R2. This is a sitewide template change.
- **No change** to the footer "Areas we service" list until O2 is decided.

Set no link quotas or all-to-all blocks. Crawl depth is a diagnostic, not a Google threshold.

## 9. Build order, approvals and handoffs

CP-3 covers none of the actions below, because they are new pages, redirects, menu changes or content changes. Each needs Priya's written approval naming the action IDs. If the redirect check in Q1 finds broken links, Priya and Tom should agree whether fixing them falls under CP-3's bug-fix scope.

| Order | Action | Reason | Approval | Acceptance check | Work state |
| --- | --- | --- | --- | --- | --- |
| Q1 | Record baselines (section 10). Identify the 3 existing redirects and any internal links through them. Confirm whether `/get-a-quote/` suits repair requests | Confirms there are no blockers and gives every change a baseline | None for reading data | Baselines saved, with dates | Proposed |
| Q2 | R4 contribution: Priya confirms the price range in writing (or chooses no prices), selects from the 6 permitted photos and supplies W-2 | Gate 4 condition; the content step cannot draft without it | Not applicable (owner input) | Written confirmation on file | Proposed |
| Q3 | R4 brief, draft, review and build of `/shower-repairs/`, with L1 to L5 and N1 | Highest business value; must be live and verified well before May to count for the 2027 repair season | Priya: new page, links, menu | 200, self-canonical, indexable, in menu on mobile, phone and form paths work, prices and warranty match Priya's written records | Proposed |
| Q4 | L6 and L7 cost guide links | Low effort; high-exposure page with one link in | Priya: content change | Links present, direct, 200 | Proposed |
| Q5 | R2 consolidation with R1 restrained improvements, L8 and N2 | Removes a duplicate URL; keeps photos and links | Priya: content, redirect, footer | Record in section 7 | Proposed |
| Q6 | O2 evidence for the 11 area pages, then a decision | Needed before any redirect | None for collecting evidence | Completed consolidation record or a justified keep | Proposed |
| Q7 | L9 checks on the three kept area pages | Modest route improvement | Priya: content change | Links present | Proposed |
| Q8 | R7 and R13 research | Not ready for a page decision | Not applicable | Research returns | Proposed |

Brightline items R10, R11 and R12 are not queued.

```text
To the content steps:
- /shower-repairs/ (Proposed); service; F3; Geelong, Bellarine and Surf Coast homeowners, English; boundary: repairs to existing showers (regrouting, resealing, leaks), not full renovations (R1), not membranes for new work (/waterproofing/), not diagnosis (leak blog post); evidence: 6 permitted photos, W-2 warranty, process notes, Priya's written price range; links in L1, L2, L4, N1, out L3, L5; status: Create, conditional, awaiting approval
- /bathroom-renovations/; service; F1, F5; same audience; owns full renovations across the region; adds two Geelong page photos and a clear service-area statement, no suburb lists for their own sake; links L1, L6; status: Improve, awaiting approval, tied to R2
- /blog/bathroom-renovation-cost/; guide; F2; Priya confirms the figures are current before any edit; links L7; status: Keep

To the technical work (Tom):
- R2 redirect and reference map (section 7), single-hop 301, sitemap update, production acceptance check
- The 3 existing redirects and any internal links through them
- O2 data pull: area group membership, services per page, external links, GA4 leads per page
- Production checks for Q3 to Q5 on mobile

To keyword research:
- R7 (F4): observe results for "porcelain vs ceramic tiles" and close variants (Australia, Geelong, mobile) and decide whether the task is renovation planning the business can serve or tile retail it does not offer. If planning, assess a section in /blog/choosing-bathroom-tiles/ before any new URL
- R13 (U1): check the 40 questions against Search Console queries and the enquiry log; return only validated questions, each mapped to an existing preferred URL

To local SEO:
- Business Profile services and service area for shower repairs, and the map packs observed for F1, F3 and F5 (E6). Suburb pages do not justify profile changes

To schema review:
- /shower-repairs/ and /bathroom-renovations/: whether any structured data is warranted after publication, and what the two bathroom pages already carry (Not verified)
```

## 10. Open items, measurement and review

**Open items:**

| Item | Who resolves it | Could change |
| --- | --- | --- |
| Written repair price range | Priya | R4 gate 4 |
| Photo permissions for the two Geelong page photos | Priya | R2 asset move |
| Text in the Geelong page that is not on the main page | Tom or Priya, by side-by-side comparison | R2 (a distinct task would mean Differentiate instead) |
| Area page group membership, services, external links and leads | Tom | R9 |
| Whether `/get-a-quote/` suits repair requests | Tom and Priya | L5 |
| Cost guide figures | Priya | R3 content edits |
| Google's indexing and selected canonicals | Search Console URL Inspection (Priya or Tom) | Technical checks only |

**Baseline (25 Aug to 23 Nov 2026):** per-URL Search Console figures from E2 and GA4 leads from E4, as listed in section 3. From E3: 48 renovation quote requests and 27 shower repair enquiries. Shower repair queries: 1,350 impressions and 22 clicks. Phone calls by landing page are `Not available`. May to August 2026 enquiry data was not supplied. If Priya's log has it, it is the right comparison period for the repair page.

**Outcome measures (kept separate):**

- **Shower repairs:** Search Console impressions and clicks for repair queries, by URL; GA4 leads from `/shower-repairs/`; repair enquiries in the log by phone and form, with how the caller found you if Priya can start recording it.
- **Consolidation:** as in the R2 record.
- **Cost guide:** routes in and leads from the guide.

**Review triggers:**

- After each release, check production first.
- Review outcomes after a comparable period, comparing May to August 2027 with May to August 2026 for repairs.
- Before reading a change as caused by these actions, consider seasonality, demand, measurement changes, competitors and result layout [G11].

**Confidence in outcomes:** Low for all items before release. The plan gives repair customers a page that matches their task and removes a duplicate URL. It does not promise rankings, traffic, indexing or timing.
