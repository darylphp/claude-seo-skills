# Architecture plan: Larkspur Tile & Stone, bathroom, shower repair and service-area pages

## 1. Status and decision summary

**Ready for review: Architecture plan**

The biggest gap is shower repairs. No page covers them, yet they brought 27 enquiries in 13 weeks and 1,350 search impressions. Callers say they nearly didn't ring because they thought you only do full renovations. So the main new page is a conditional Create for a proposed `/shower-repairs/`, which can be drafted once you confirm the price range and the warranty wording in writing. The two bathroom renovation pages look like substitutes, so the plan proposes moving the useful content from `/bathroom-renovation-geelong/` into `/bathroom-renovations/` and then redirecting it. The consolidation record is in section 7. The cost guide is not being penalised on the evidence supplied. It earned 244 clicks, 18,200 impressions and 5 recorded quote events in 13 weeks. Crawl depth is a diagnostic, not a Google threshold, so the fix is a few contextual links. The old agency's three proposals are rejected: the 30 suburb pages, the `/services/` folder move and the 40 AI question posts. Section 5 to section 7 give the reasons.

- **Site and scope:** `https://larkspurtiling.example/`. In scope: bathroom renovation, cost and shower repair tasks; the `/areas/` page set; `/waterproofing/` as the nearest neighbour; the tile comparison family; and Brightline SEO's three proposals. Laundry, tiling and the project posts are out of scope except as link sources.
- **Mode:** site or section.
- **Plan date:** 7 December 2026. **Evidence cut-off:** 25 November 2026.
- **Main limitation:** every page fact comes from the supplied crawl and exports. No page, Search Console account or analytics property was opened for this plan. Google's selected canonical, indexing state and any manual actions are `Not verified`.
- **Decisions (13):** Keep 5 (2 of them provisional), Improve 1, Consolidate 1, Create 1 (conditional), Research first 2, Reject 3, Differentiate 0, Defer 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Business:** Larkspur Tile & Stone. It does bathroom and laundry renovations and floor and wall tiling. It does waterproofing on its own renovation jobs and for builders. It also does shower repairs: regrouting, resealing and fixing leaking showers. It does not sell tiles or supply materials to the public. It has six staff (CR-11, Owner statement).
- **Objective:** quote requests through `/get-a-quote/` and phone calls. You also want more shower repair work from May to August to fill the gaps between renovations (CR-11, E3).
- **Audience and market:** homeowners, plus builders for waterproofing, in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. Language: English.
- **CMS:** WordPress with a page builder. About 97 published pages.
- **People:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital) is the freelance developer and has administrator access.
- **Existing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixes to bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need your written approval. None of the actions in this plan is a bug fix, so CP-3 covers none of them (section 9).

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business, offers, exclusions, market, people, CP-3, history | 25 Nov 2026 | Whole business | Owner statement | Not independently checked |
| E1 | Crawl export | 97 pages returning 200, all self-canonical and indexable, plus 3 redirects; internal links in; depth; similarity scores; which pages have unique photos | 24 Nov 2026 | Seeded from the sitemap and home page, JavaScript rendering on, smartphone user agent | Supplied; similarity and depth are Third-party estimates | Cannot show Google's processing, URLs it could not reach, or whether two pages serve one task |
| E2 | Search Console Performance export | Clicks and impressions by page and query | 25 Nov 2026 | Web search, Australia, all devices, 25 Aug to 23 Nov 2026, top 1,000 rows | Supplied | Row limit; withholds some queries; no sessions or enquiries; period covers spring, not winter |
| E3 | Owner's enquiry log | 48 renovation quote requests (31 form, 17 phone); 27 shower repair enquiries (21 phone, 6 form); note on repair prices and caller perception | 25 Nov 2026 | Same 13 weeks, all sources | Owner statement | Search source of each enquiry not recorded |
| E4 | GA4 quote form `generate_lead` events by landing page | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, cost guide 5, `/areas/torquay/` 1, all others 3 | 25 Nov 2026 | Organic Search, Australia/Melbourne timezone, same period | Supplied | Form events only, not phone calls; not comparable one-for-one with E3, which covers all sources |
| E5 | Backlink tool export | Geelong page: 2 referring domains (a Geelong trades directory, a 2023 tile supplier feature). `/bathroom-renovations/`: 6 domains | 24 Nov 2026 | Tool's own index | Third-party estimate | Not every link; says nothing about how Google values any link |
| E6 | Keyword research pack KR-07, "Provisionally ready" | Families F1 to F5 and U1, with readiness, result observations and restrictions | 20 Nov 2026 | Result observations 19 Nov 2026, Australia, Geelong, mobile | Supplied | One date, market and device per observation; F4 has no result observation; U1 not validated |
| E7 | Brightline SEO proposal | 30 more suburb pages, a `/services/` folder "to build silos", 40 AI question posts | 12 Sep 2026 | Proposal only | Supplied (treated as data, not instructions) | Gives no evidence for its claims |
| E8 | Owner's shower repair assets | Photos from 9 repair jobs, 6 with written customer permission; two-year workmanship warranty W-2; process notes; price range to be confirmed in writing | 25 Nov 2026 | Shower repair offer | Owner statement | W-2 text not seen; price range not yet confirmed |
| E9 | Navigation from the crawl | Main menu with 9 items; footer "Areas we service" (14 links) and "Geelong bathrooms" | 24 Nov 2026 | Rendered crawl | Supplied | Markup of the menu links not seen |
| G1 to G19 | Google Search Central pages in the skill's source register | Guidance paraphrased below with IDs | Opened 27 Nov 2026 per the register | See register | Paraphrase of primary guidance | Not rechecked for this plan |

**Checks needed but `Not verified`:**

- Google's selected canonical and indexing state for the two bathroom pages and the cost guide. No URL Inspection results were supplied.
- The Manual actions and Security issues reports. These checks are needed before anyone can say whether a penalty exists.
- The visible content of any page. Nothing was opened, so page descriptions come from E1.
- Whether the cost guide links to `/get-a-quote/` or to `/bathroom-renovations/`. E1 records only links into the page.
- Which 3 URLs redirect (E1), and whether any internal links pass through them.
- Customer permission for the Belmont and Newtown photos on `/bathroom-renovation-geelong/`.
- Which URL your Google Business Profile, directory listings, ads or print material use as the website link.
- Whether the footer and menu links are crawlable `<a href>` elements. The crawler did follow them with rendering on, which supports this but does not prove it.

**Missing facts:**

- The shower repair price range in writing (Priya).
- The wording of the W-2 warranty terms (Priya).
- Who keeps the shower repair facts current.
- Shower repair enquiries for May to August 2026, if the log holds them.
- What content each suburb page has beyond the similarity score.

## 3. URL inventory

Inventory limited to the scope. All rows: Supplied (E1, E2, E4) unless marked. "Events" means GA4 organic quote form events (E4). The performance period for every row is 25 Aug to 23 Nov 2026.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period above) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Service page | Commercial or service | Hire a bathroom renovator in the Geelong region (F1) | Existing | 200, self-canonical, indexable | Main menu; 41 internal links | 612 clicks, 21,400 impr.; 19 events; also lands 14 shower repair clicks | Supplied |
| `/bathroom-renovation-geelong/` | Service page (2023, Brightline) | Commercial or service (duplicate role) | Same as F1 | Existing | 200, self-canonical, indexable; Google-selected canonical `Not verified` | Footer "Geelong bathrooms"; 3 blog posts; not in menu | 96 clicks, 6,900 impr.; 3 events; shown for the shared queries on 23 of 91 days; 2 referring domains (E5) | Supplied, Third-party estimate |
| `/blog/bathroom-renovation-cost/` | Blog post | Guide | Set a budget before asking for quotes (F2) | Existing | 200, self-canonical, indexable | 1 link in, from `/blog/`; depth 4 | 244 clicks, 18,200 impr.; 5 events | Supplied |
| `/blog/how-to-tell-if-your-shower-is-leaking/` | Blog post | Guide | Find out whether a shower is leaking | Existing | 200, self-canonical, indexable | 2 links in | 8 clicks from shower repair queries | Supplied |
| `/waterproofing/` | Service page | Commercial or service | Membranes before tiling, for new bathrooms and builders | Existing | 200, self-canonical, indexable | Main menu | Not available in supplied rows | Supplied |
| `/blog/choosing-bathroom-tiles/` | Blog post | Guide | Choose bathroom tiles | Existing | 200, self-canonical, indexable | Not available | 11 clicks, 2,100 impr. from tile comparison queries | Supplied |
| `/areas/torquay/`, `/areas/ocean-grove/`, `/areas/highton/` | Area template | Location (claimed) | F5: the F1 task with a place name | Existing | 200, self-canonical, indexable | Footer list only | Clicks 19 / 9 / 6; Torquay 1 event; each has 2 or 3 project summaries with photos | Supplied |
| 11 other `/areas/` pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Jan Juc, Lara, Leopold, Newtown, Portarlington, Waurn Ponds) | Area template | Location (claimed) | F5 | Existing | 200, self-canonical, indexable | Footer list only | 7 clicks combined; rated 91% to 96% similar to each other, differing mainly in the suburb name | Supplied, Third-party estimate |
| `/get-a-quote/` | Form | Conversion | Request a quote | Existing | 200 per E1 | Main menu | Destination of the form events | Supplied |
| `/shower-repairs/` | Service page | Commercial or service | F3: fix a leaking or mouldy shower without renovating | Proposed | Intended: indexable, self-canonical | Planned in section 8 | Not available (new) | Proposed |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | F1 Hire a bathroom renovator, Geelong region | `/bathroom-renovations/` | Service | `/shower-repairs/` (Proposed): full renovation here, repair without renovating there | Improve: receive the useful Geelong-page assets, state the areas served (Geelong, Bellarine, Surf Coast), turn "We also fix leaking showers." into a link to shower repairs | Owner: Priya (facts, photo permissions) | Main menu; 41 existing | 3 | T2 record; T4 page live before the link is added | High (E2, E3, E6) / High | Photo permissions; content step scope |
| T2 | F1 (duplicate URL) | `/bathroom-renovation-geelong/` into `/bathroom-renovations/` | Service (duplicate) | Same task, audience, locale and offer as T1 | Consolidate (record in section 7) | Priya: photo permissions, external references | Footer; 3 blog posts (to be repointed) | 3 | Approval; pre-implementation checks in section 7 | High / Medium (similarity is a tool estimate; Google's canonical not verified) | URL Inspection for both URLs; check external references |
| T3 | F2 Set a renovation budget before quoting | `/blog/bathroom-renovation-cost/` | Guide | `/bathroom-renovations/`: the guide explains costs, the service page sells the service | Keep (add link routes L1, L2) | No new content needed on current evidence | `/blog/`; L1 | 1 | Approval for content edits | High (E2, E4, E6) / High | Check whether the guide already links to the quote form and the service page |
| T4 | F3 Fix a leaking or mouldy shower without renovating | `/shower-repairs/` (Proposed) | Service | `/bathroom-renovations/` (full renovation); `/waterproofing/` (membranes for new builds and builders); leak blog post (diagnosis, not hiring) | Create (conditional, section 5) | Priya: written price range, W-2 wording, 6 permitted job photos, process notes (E8) | L3 to L6; menu N1 | 2 | Gate 4 and gate 5 conditions; approval | High (E2, E3, E6) / Medium-High (conditions open) | Priya confirms the price range and W-2 wording in writing |
| T5 | Find out whether a shower is leaking | `/blog/how-to-tell-if-your-shower-is-leaking/` | Guide | `/shower-repairs/`: diagnosis here, hiring there | Keep (add onward link L4) | None new | 2 existing | 2 | T4 live | Medium (8 clicks; no family in KR-07) / High | None beyond the link check |
| T6 | Waterproofing for new bathrooms and builders | `/waterproofing/` | Service | `/shower-repairs/`: new membranes before tiling here, fixing an existing leaking shower there | Keep (add boundary link L5) | None new | Main menu | 2 | T4 live | Medium (no family supplied) / High | None |
| T7 | F4 Porcelain versus ceramic tiles | No new URL; existing `/blog/choosing-bathroom-tiles/` unchanged | Guide | Business does not sell tiles; intent mixed between buying tiles and planning a renovation | Research first | Keyword research | Not applicable | 5 | Research answer | Low (E6 "provisionally ready", no result observation) / Medium | Bounded question in section 9 |
| T8 | F5 Suburb plus bathroom renovation: proposed 30 new suburb pages | `/bathroom-renovations/` serves the task | Service | Same task as F1 (E6) | Reject the new set | Not applicable | Not applicable | Not applicable | None | High (E6 restriction) / High | None |
| T9 | F5, existing Torquay, Ocean Grove and Highton pages | Existing URLs | Location (claimed) | `/bathroom-renovations/`: these hold local project proof, nothing else distinct shown | Keep (provisional) | Priya: confirm the project summaries are real and permitted | Footer list | 4 | Member review | Medium / Low | Member review in section 6 |
| T10 | F5, 11 near-identical `/areas/` pages | Existing URLs, no change now | Location (claimed) | `/bathroom-renovations/` and each other: no distinct facts shown | Keep (provisional), flagged for doorway-pattern review | Priya: any verified suburb-specific facts | Footer list | 4 | Member review | Low (7 clicks combined) / Low | Member review in section 6 |
| T11 | Move all services into `/services/` (E7) | Current URLs unchanged | Not applicable | Not applicable | Reject | Not applicable | Not applicable | Not applicable | None | Not applicable / High | None |
| T12 | U1 40 AI questions published as one post each (E7) | No new URLs | Not applicable | Existing service pages and guides | Reject | Not applicable | Not applicable | Not applicable | None | Low (U1 "candidates, not validated") / High | None |
| T13 | U1 questions as possible reader needs | Existing pages (sections or answers) if validated | Guide or service sections | The page whose task each validated question belongs to | Research first | Keyword research, with E2 and E3 | Not applicable | 5 | Research answer | Low / Medium | Bounded question in section 9 |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| `/shower-repairs/` (Proposed, T4) | **Pass.** 27 shower repair enquiries in 13 weeks (E3). 1,350 impressions and 22 clicks from repair queries landing on unsuitable pages (E2). F3 is "ready for planning", and the 19 Nov results showed repair businesses' service pages and a map pack (E6). It also fits the winter-gap objective (CR-11) | **Pass.** Purpose: help someone with a leaking or mouldy shower get it repaired without renovating, and call or ask for a quote. Boundaries: not a renovation (`/bathroom-renovations/`), not new-build membranes (`/waterproofing/`), not diagnosis (leak blog post) | **Pass.** The nearest page is `/bathroom-renovations/`. It has one sentence on repairs, and callers say they thought you only do full renovations (E3). A section on a renovation page would keep a small, often urgent job inside a large-project offer. `/waterproofing/` targets new bathrooms and builders (E1) | **Conditional.** Available: photos from 6 jobs with written permission, the process notes and the W-2 warranty (E8). Waiting for: the price range in writing and the exact W-2 terms that may be stated (Priya, before drafting). The other 3 jobs' photos stay out unless permission is given | **Conditional.** WordPress page builder route; Tom builds; links planned in section 8; intended indexable and self-canonical. Waiting for: your written approval for the new page and any menu change (CP-3 does not cover them), and a named person to review the price and warranty facts when they change (Priya) | **Conditional pass**: Create once the price range and W-2 wording are confirmed and an upkeep reviewer is named |
| 30 new suburb pages (E7, T8) | **Fail.** KR-07 says F5 is the same task as F1 and adds: "Do not plan one page per suburb from this family." The 19 Nov results for "bathroom renovation torquay" showed a map pack and Geelong renovators' main service pages (E6). The 11 existing near-identical pages earned 7 clicks combined (E2) | **Fail.** Same task as F1 | **Fail.** `/bathroom-renovations/` can state the areas served (T1) | **Fail.** No suburb-specific projects, facts or permissions supplied for the 30 suburbs | **Fail.** It would extend the template that produced pages rated 91% to 96% similar (E1) | **Reject**; see the set gate in section 6 |
| 40 AI question posts (E7, T12) | **Fail.** U1 is labelled "candidates, not validated" and was not checked against any data (E6) | **Fail.** No task boundaries defined; questions are likely to overlap existing guides and service pages (Inference from E6, U1) | **Not verified.** No question has been compared with existing pages | **Fail.** No evidence, experience or permissions attached to any question | **Fail.** 40 posts to maintain with no validated demand | **Reject** the one-post-per-question pattern. The questions go to research (T13) |

Google guidance behind the two rejections: making separate content for every search variation or fan-out query, mainly to manipulate rankings or AI responses, breaches Google's spam policies. Google also says a large number of pages does not make a site higher quality, and its systems can handle several topics on one page [G7]. Generating many pages without adding value may fall under the scaled content abuse policy, and AI-assisted text needs manual fact-checking before publishing [G4, G8]. The gates themselves are an operating method, not Google requirements.

## 6. Page sets

**Set A: proposed 30 new `/areas/` members (E7).**

| Set gate | Finding |
| --- | --- |
| Purpose and boundaries | **Fail.** The task is F1 with a place name (E6). Nothing shows why separate destinations help readers more than one service page that states where you work |
| Template utility | **Fail.** The existing template mostly swaps the suburb name: 11 of 14 members are rated 91% to 96% similar (E1, Third-party estimate) |
| Member evidence | **Fail.** No verified project, photo or service fact was supplied for any of the 30 suburbs |
| Discovery and search scope | **Fail.** The members would be reached only through a footer list, as now (E9) |
| Delivery and policy review | **Fail.** Google gives pages aimed at specific cities or regions that funnel users to one page, and substantially similar pages, as examples of doorway abuse [G4]. The pattern matches those examples, and the research pack restricts it |

**Result: Reject.** Do not add members.

**Set B: the 14 existing `/areas/` members.** This is a separate decision about existing URLs, and the failed Set A gate does not decide it. **Result: Revise or defer, pending a member review. No noindex, deletion or redirect is proposed now.**

- **Sample reviewed:** none of the pages was opened. The review used crawl and performance rows for all 14 members (E1, E2, E4). This covers 14 of 14 members, but only as data rows, so it does not verify any page's content.
- **Torquay, Ocean Grove, Highton:** each has 2 or 3 project summaries with photos. Together they earned 34 of the 41 area-page clicks, and Torquay recorded 1 quote event. **Keep provisionally.** Next check: confirm the projects are real and the photos have permission. Then decide whether the proof is more useful on these pages or on project posts linked from `/bathroom-renovations/`.
- **The other 11:** they differ mainly in the suburb name and earned 7 clicks combined. **Keep provisionally**, flagged as a likely doorway-pattern risk. Next check: a page-by-page review with Priya to find any verified suburb-specific fact.
  - Where there is none, prepare a consolidation record per URL with `/bathroom-renovations/` as the relevant destination. This needs your approval and goes to Tom for the technical work.
  - Never redirect them to the home page [G15].
- **Local SEO handoff:** service areas belong in your Business Profile settings, not in extra town pages. Town pages do not support any Business Profile change.

## 7. Overlap and consolidation

**O1: `/bathroom-renovations/` and `/bathroom-renovation-geelong/` (why you have two pages).** Brightline SEO created the Geelong page in 2023 (CR-11). The evidence points to two pages doing the same job, not to two different tasks.

- **For substitutability:**
  - KR-07 lists both URLs as existing pages for F1 (E6).
  - The business serves only the Geelong region (CR-11), so "Geelong" marks no distinct audience or offer.
  - The texts are rated 82% similar (E1, Third-party estimate).
  - Search Console shows both URLs for "bathroom renovations geelong" and "bathroom renovators geelong", with the Geelong page shown on 23 of the 91 days (E2).
- **Against, or not settled:**
  - The Geelong page has two captioned project photos that appear nowhere else (E1).
  - It has 2 referring domains (E5) and recorded 3 quote events (E4).
  - Google's selected canonical for each URL is `Not verified`.
- **Decision: Consolidate**, with implementation held until the pre-implementation checks below pass and you give written approval.

```text
Source and destination URLs: https://larkspurtiling.example/bathroom-renovation-geelong/ into https://larkspurtiling.example/bathroom-renovations/
Substitutability evidence (task, audience, offer, query history): same F1 task, same Geelong-region homeowners, same renovation offer (E6, CR-11); both shown for the same two queries, source on 23 of 91 days (E2); 82% text similarity (E1, tool estimate)
Useful differences and how each is kept on the destination: Belmont ensuite and Newtown family bathroom photos with captions; add them to /bathroom-renovations/, or link to the matching project posts if they exist; any Geelong-specific fact found in the content review goes into the areas-served statement (T1)
Comparable performance by URL, with periods and limits: 25 Aug to 23 Nov 2026, AU web search, top 1,000 rows: source 96 clicks, 6,900 impr., 3 organic quote events; destination 612 clicks, 21,400 impr., 19 events (E2, E4). Not to be added together as a forecast
Links, enquiry paths and conversion dependencies: footer "Geelong bathrooms" and 3 blog posts link to the source (E1, E9); 2 referring domains: a Geelong trades directory listing and a 2023 tile supplier feature (E5); quote path from the source: Not verified
Content and assets to move, with permissions: the two project photos; customer permission Not verified (Priya to confirm before moving)
Redirect and reference map: one server-side 301 from source to destination; repoint the footer link and the 3 blog post links directly to the destination; remove the source from the XML sitemap; destination stays self-canonical; structured data references to the source: Not verified; Business Profile website link, directory listing, ads and print: Not verified (Priya to check; ask the directory to update its link where you control the listing)
Approvals needed and who gives them: Priya Nair, written, for the content edits, the footer change and the redirect (outside CP-3)
Backup and recovery: export the source page (page builder export and saved HTML) before the change; if production checks fail, remove the redirect and restore the page; keep the redirect for at least a year once live [G15]; a rollback plan is no reason to use a temporary redirect
Production acceptance check: source returns a single-hop 301 to the destination, which returns 200 and shows the moved photos; footer and the 3 blog posts link straight to the destination; sitemap lists the destination and not the source; a recrawl finds no internal links to the source
Outcome measure and review trigger: F1 query clicks and impressions for the destination against the two-URL baseline above, labelled as a two-period comparison; quote events and logged renovation enquiries; review after a comparable 13-week window and again if logged renovation enquiries fall noticeably against the same weeks last year
```

**Pre-implementation checks:** URL Inspection for both URLs (Google-selected canonical and indexing); the photo permissions; the external references listed above.

Google guidance: a redirect and a canonical tag are both strong signals, but Google may still choose its own canonical. Noindex is not a way to choose between pages within one site [G5]. For a permanent move Google recommends a server-side permanent redirect where possible [G6]. Google also says to update internal links and sitemaps to the new URL [G15].

**O2: the 11 near-identical `/areas/` pages, against each other and against `/bathroom-renovations/`.** The overlap is a strong hypothesis, but no content has been inspected beyond the similarity score. **Decision: Keep (provisional)** until the member review in section 6 is done. No consolidation record yet, so no redirect is proposed.

**O3: `/waterproofing/` and the proposed `/shower-repairs/`.** These are related subjects with different tasks: membranes before tiling for new bathrooms and builders, against repairing an existing leaking shower. **Decision:** keep both, state each boundary and add one cross-link (L5). This is not a consolidation.

**Expected attribution shift:** once `/shower-repairs/` exists, the 14 repair clicks now landing on `/bathroom-renovations/` may move to the new page. That would be the intended routing, not harmful overlap.

## 8. Internal links and navigation

**Your crawl-depth question.** The crawler measured depth 4 from your home page under its own settings (E1). Depth is a diagnostic, not a Google penalty or threshold. Google says it can use how many links it takes to reach a page, and how many links point to it, to infer the page's relative importance within the site [G9]. It also says every page you care about needs a link from at least one other page, and there is no ideal number of links [G3].

The cost guide has only one link in, from `/blog/`. If `/blog/` is in the main menu, reaching depth 4 suggests the route passes through paginated blog listing pages (Inference, not verified). Its search exposure and recorded quote events are not consistent with a penalty on the supplied evidence (Inference from E2 and E4). The Manual actions report was not supplied, so this is `Not verified`.

The useful fix is reader-led: send people planning a budget to the guide from the service page, and send guide readers on to the quote form. No ranking change is promised.

All links below are proposed. Each is a crawlable `<a href>` to the canonical URL, with descriptive anchor text inside a sentence that says why the reader would follow it [G3]. Exact sentences are written in the content steps, not here. Owner and approval for every row: Priya approves in writing (content or menu change, outside CP-3), and Tom implements.

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/bathroom-renovations/` | `/blog/bathroom-renovation-cost/` | Body, near pricing or "what to expect" content | Anchor such as "bathroom renovation costs in Geelong", in a sentence about budgeting before a quote | Lets budget-setters plan before enquiring | One page | None | Proposed |
| L2 | `/blog/bathroom-renovation-cost/` | `/get-a-quote/` and `/bathroom-renovations/` | End of the guide and near the cost ranges | "request a bathroom renovation quote"; "our bathroom renovation service" | Next step after setting a budget | One page | Check whether these links already exist (`Not verified`) | Proposed |
| L3 | `/bathroom-renovations/` | `/shower-repairs/` | Replaces the plain sentence "We also fix leaking showers." | Anchor such as "leaking shower repairs and regrouting" | Tells repair callers you do small jobs | One page | T4 live | Proposed |
| L4 | `/blog/how-to-tell-if-your-shower-is-leaking/` | `/shower-repairs/` | After the signs of a leak | "shower repairs in Geelong" | From diagnosis to booking a repair | One page | T4 live | Proposed |
| L5 | `/waterproofing/` | `/shower-repairs/` | Near the opening, as a boundary note | "fixing a leaking shower in an existing bathroom" | Sends homeowners with an existing leak to the right service | One page | T4 live | Proposed |
| L6 | `/shower-repairs/` | `/get-a-quote/`, phone number, leak blog post, `/bathroom-renovations/` | Body and end | "book a shower repair"; "how to tell if your shower is leaking"; "when a full renovation makes more sense" | Enquiry path, a self-check, and an exit to renovation | One page | T4 build | Proposed |
| L7 | Footer (site-wide) | Remove "Geelong bathrooms", or point it at `/bathroom-renovations/` | Footer | Existing label | Avoids a link to a redirected URL | Every page | T2 approved | Proposed |
| L8 | The 3 blog posts linking to the Geelong page | `/bathroom-renovations/` | Existing link positions | Keep the descriptive anchors | Direct link to the canonical URL [G5] | 3 pages | T2 approved | Proposed |

**Navigation change N1:** add "Shower Repairs" to the main menu after the page is live, between "Bathroom Renovations" and "Laundry Renovations". The reason is your callers' report that they thought you only do full renovations (E3). This is a menu change, so it needs your written approval, and it reaches every page. No other menu changes are proposed.

The `/services/` folder move is rejected (T11), for four reasons:

- Google generally works out site structure from the links between pages, not from URL structure [G9].
- Google says there is no need to reorganise a site for search alone, and keywords in the URL path have hardly any ranking effect [G14].
- "Silos" are not a Google signal.
- Moving every service URL would need redirects and link updates across the site, a cost with no reader benefit shown.

## 9. Build order, approvals and handoffs

Every action below is outside CP-3, so each needs your written approval by action ID. Work state for all items: **Proposed**.

1. **Pre-checks (no site changes; CP-3 approval not needed).** Reason: they settle the open facts before anything changes.
   - URL Inspection and the Manual actions report in Search Console.
   - Identify the 3 redirects in E1.
   - Confirm the photo permissions.
   - List the external references to the Geelong page.
   - Owner: Priya, or Tom with access.
2. **L1 and L2 (cost guide routes).** Reason: low effort, they serve a page that already earns enquiries, and they answer the depth concern. Acceptance: the links are visible on mobile, use the correct `href`, and reach a URL returning 200. Recovery: revert the page revision.
3. **T4 `/shower-repairs/` with L3 to L6 and N1.** Reason: the largest unmet task and your May to August goal. Aim to have it live and verified well before May 2027. Timing of any search result is not promised.
   - Dependencies: the gate 4 and gate 5 conditions; the content steps.
   - Acceptance: page returns 200, self-canonical and indexable; links in and out working; quote form and phone path tested on mobile.
   - Recovery for N1: restore the previous menu.
4. **T1 and T2 (consolidation).** Reason: it removes a duplicate page and keeps its unique assets, but both pages work today, so it is not urgent. Follow the full record in section 7. Recovery is in the record.
5. **Set B member review (T9, T10).** Reason: a policy risk to resolve with evidence, not by bulk removal.
6. **Research (T7, T13).** Reason: no URL decision is possible yet.
7. **Learn before expanding.** Review the shower repair and consolidation outcomes before planning any further page.

```text
To the content steps:
- /shower-repairs/ (Proposed): service; T4, F3; Geelong, Bellarine and Surf Coast homeowners with leaking or mouldy showers; boundary: repair without renovating, not full renovation (/bathroom-renovations/), not new-build membranes (/waterproofing/), not diagnosis (leak blog post); owned topics: regrouting, resealing, leak repair, process (assess, remove failed grout and silicone, repair, reseal, 24-hour cure), warranty, price range once confirmed; excluded: tile sales, invented prices or reviews; evidence owner: Priya (E8: 6 permitted job photos, W-2, process notes, written price range); links in L3 to L5 and N1, out L6; decision status: Create, conditional, awaiting approval
- /bathroom-renovations/: service; T1, F1 and F5; scope limited to the moved Geelong photos (if permitted), an areas-served statement and the L1 and L3 links; boundary against /shower-repairs/; evidence owner: Priya; decision status: Improve, awaiting approval
To the technical work (Tom Becker): the O1 redirect and reference map and its production checks; sitemap update; recrawl after release; the 3 existing redirects and any internal links passing through them; later, per-URL records for any /areas/ member that fails review
To keyword research: F4: in Australian results for "porcelain vs ceramic tiles" and close variants, do pages help buyers choose tiles to buy or help people planning a renovation, and do Larkspur's customers ask this before a quote (E3)? U1: which of the 40 questions appear in Search Console queries (E2) or the enquiry log (E3), and which existing page's task does each belong to?
To schema review: /shower-repairs/ once live, whether Service markup accurately describes it (project policy prefers Service; no review stars for your own business pages)
To local SEO: add shower repairs as a Business Profile service if eligible; service areas set in the profile rather than through town pages; which website URL the profile uses (relevant to O1)
```

## 10. Open items, measurement and review

**Unknowns and who resolves them:**

- **Priya:**
  - the shower repair price range and W-2 wording;
  - permissions for the Belmont and Newtown photos and the area-page project photos;
  - the Business Profile, directory, ads and print links;
  - whether the enquiry log can record how each caller found you;
  - shower repair enquiries for May to August 2026, if logged.
- **Tom or Priya:**
  - URL Inspection results;
  - the Manual actions report;
  - whether the cost guide already links onward;
  - the 3 redirects.
- **Keyword research:** F4 and U1.

**Evidence that would change a decision:**

- If URL Inspection shows Google treats the two bathroom pages as one canonical, O1 stays the same but becomes lower risk.
- If the Geelong page holds distinct verified facts beyond the photos, O1 is re-examined as Differentiate.
- A verified, suburb-specific service fact would let an `/areas/` page stay as a genuine location page.
- If you cannot confirm the price range, the shower repair page can still pass gate 4 without one only if you decide not to state prices. The decision then returns for review.
- Research showing tile-buying intent for F4 would keep it out of scope, because you do not sell tiles.

**Baseline (25 Aug to 23 Nov 2026, AU web search, top 1,000 rows; GA4 organic, Australia/Melbourne):**

| URL or task | Search Console | GA4 quote events | Enquiry log |
| --- | --- | --- | --- |
| `/bathroom-renovations/` | 612 clicks, 21,400 impr. | 19 | 48 renovation quotes, all sources (31 form, 17 phone) |
| `/bathroom-renovation-geelong/` | 96 clicks, 6,900 impr. | 3 | Included above, not split by page |
| `/blog/bathroom-renovation-cost/` | 244 clicks, 18,200 impr. | 5 | Not split by page |
| F3 shower repair queries | 1,350 impr., 22 clicks (14 to `/bathroom-renovations/`, 8 to the leak post) | Not available by task | 27 enquiries (21 phone, 6 form) |
| `/areas/` (14 pages) | 41 clicks (Torquay 19, Ocean Grove 9, Highton 6, others 7) | Torquay 1 | Not available |

**Outcome measures:**

- Logged shower repair enquiries, with phone calls kept separate, since GA4 form events miss them.
- F3 query impressions and clicks by landing URL.
- Quote events from `/shower-repairs/`.
- F1 query exposure and quote events for `/bathroom-renovations/` after O1.
- Clicks and quote events for the cost guide after L1 and L2.

**Review triggers:**

- After each release, record the implementation date and the production check.
- Review outcomes after a comparable 13-week window.
- For shower repairs, compare May to August 2027 with May to August 2026 enquiry-log data if it exists.
- Before reading any result, check seasonality, demand, tracking changes, competitors and result layout [G11].

**Outcome confidence:** Low for every action before release. This plan makes no ranking, traffic, indexing or timing promise.
