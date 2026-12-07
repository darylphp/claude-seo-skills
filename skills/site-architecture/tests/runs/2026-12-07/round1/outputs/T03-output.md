# Architecture plan: larkspurtiling.example

## 1. Status and decision summary

**Blocked: Supply the inventory**

I can't yet say which pages you should have or fix. The scope, business and research are clear enough to plan from, but no crawl, sitemap, CMS export or Search Console export was supplied, and I can't open the site in this conversation. Your case record names the main service pages. It doesn't list the 14 area pages, the 22 project posts or the 50 blog posts, and it says nothing about any page's status, canonical, content or internal links. Every URL decision below depends on those facts. For example, a blog post or project may already cover shower repairs or renovation costs. And the two bathroom pages can't be compared without query-to-URL data.

What I can say now:

- **Shower repairs (F3)** is the strongest lead for your May to August goal. It needs a clear destination that a reader looking for a repair, not a renovation, can find. I can't decide whether that's a new page or an improved existing one until I can see what the blog, projects, `/tiling/` and `/waterproofing/` already contain.
- **Don't build more suburb pages.** Your research pack rules out one page per suburb, and the observed results for a suburb query showed main service pages. The existing 14 `/areas/` pages need a set review before anyone decides anything about them. Nothing in this plan proposes removing, redirecting or noindexing them.
- **Don't merge or redirect the two bathroom pages yet.** Their overlap is a hypothesis to test, not a finding.
- **Leave porcelain versus ceramic tiles (F4) in research.** The intent is mixed, there's no result observation yet, and you don't sell tiles.
- **Keep the 40 AI-generated questions (U1) out of the URL plan** until they've been checked against data.

Site: `https://larkspurtiling.example/`. Scope: the service, cost, area, project and blog content that serves families F1 to F5 in KR-07. Mode: site or section. Plan date: 7 December 2026. Evidence cut-off: case record CR-11 (25 November 2026) and KR-07 (20 November 2026). Main limitation: no URL inventory and no page or account access.

Decisions by type: Keep 0, Improve 0, Differentiate 0, Consolidate 0, Create 0, Defer 0, Reject 0, Research first 1 (F4). Four families (F1, F2, F3, F5) are held until the inventory arrives. U1 is not used.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and scope:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages (owner statement). In scope: the bathroom, laundry, tiling, waterproofing and shower repair service pages, `/areas/`, `/projects/`, `/blog/`, and the quote path through `/get-a-quote/`.
- **Business:** Larkspur Tile & Stone, Geelong, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (on its own jobs and for builders) and shower repairs (regrouting, resealing, fixing leaking showers). **Excluded:** doesn't sell tiles or supply materials to the public.
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. Priority: more shower repair work from May to August, to fill gaps between renovations.
- **Audience, market and language:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English. Builders are also an audience for waterproofing.
- **Constraints:** WordPress with a page builder. Template and content capacity not stated.
- **People:** Priya Nair (owner) approves all changes. Tom Becker (Westshore Digital) has administrator access and implements. Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.
- **History:** Brightline SEO created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023. Its contract ended in September 2026.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-11 | Case record from Priya Nair | Business facts, offers, exclusions, objective, people, authority, history and a summary of site sections | 25 Nov 2026 | Whole business. Names 9 URLs plus counts for areas, projects and blog | Owner statement (business facts); Supplied (site summary) | Page count is approximate. No slugs for 86 URLs. No status, canonical, content or link data |
| E6 / KR-07 | Keyword research pack, status "Provisionally ready", from Priya's consultant | Families F1 to F5, readiness, result observations on 19 Nov (Australia, Geelong, mobile), F5 restriction | 20 Nov 2026 | Five families plus U1 | Supplied | Each result observation shows one search on one date, market and device. No volumes or Search Console data. F4 has no observation |
| U1 | 40 AI-generated questions inside KR-07 | Candidate questions | 20 Nov 2026 | Labelled "candidates, not validated" | Supplied | Not checked against any data. No URL decision can rest on these |

**Needed checks that are `Not verified`, and why** (nothing was supplied and no page can be opened):

- The full URL list for `/areas/`, `/projects/` and `/blog/`
- The live status, final URL, declared canonical and robots directives of every in-scope URL
- Menus, footer and internal links, including routes to `/get-a-quote/`
- Whether any existing page or post covers shower repairs, renovation costs or tile comparisons
- What each `/areas/` page contains beyond the place name
- Search Console query-to-URL data, indexing state and Google's selected canonical, especially for the two bathroom pages
- Quote requests and calls by service and landing page

**Missing facts:**

- Shower repair capacity and coverage across the service area from May to August
- Any minimum job size
- Cost information Priya is willing to publish
- Proof assets and permission to use them (project photos, job records, warranties)
- Operational dependencies on the Brightline URLs, such as the Business Profile website link, ads or print material

## 3. URL inventory

Deferred. The only URLs I can record are the ones named in CR-11, and their state comes from the owner, not a check.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/` | Not verified | Home | Not verified | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/bathroom-renovations/` | Not verified | Service (assumed from name) | F1 (per KR-07 observation) | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/bathroom-renovation-geelong/` | Not verified | Service (assumed from name), created by Brightline 2023 | F1 (per KR-07 observation) | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/laundry-renovations/` | Not verified | Service (assumed) | Not in KR-07 families | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/tiling/` | Not verified | Service (assumed) | Not verified (possible F3 overlap) | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/waterproofing/` | Not verified | Service (assumed) | Not verified (possible F3 overlap) | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/projects/` and 22 posts | Not verified | Proof (assumed) | Not verified | Existing (owner). Slugs not supplied | Not verified | Not verified | Not available | Supplied |
| `/blog/` and 50 posts | Not verified | Guide (assumed) | Not verified (possible F2, F3, F4 coverage) | Existing (owner). Slugs not supplied | Not verified | Not verified | Not available | Supplied |
| `/areas/` and 14 pages | Not verified | Location (assumed), created by Brightline 2023 | F5 (assumed) | Existing (owner). Slugs not supplied | Not verified | Not verified | Not available | Supplied |
| `/about/`, `/contact/` | Not verified | Supporting | Not in scope | Existing (owner) | Not verified | Not verified | Not available | Supplied |
| `/get-a-quote/` | Not verified | Conversion | Quote request | Existing (owner) | Not verified | Not verified | Not available | Supplied |

**What would unblock this.** Send the smallest set that shows the relevant URLs. Tom can produce it with his existing access, and producing it changes nothing on the site.

1. **A list of every published page and post.** This can be a crawl from the home page or a WordPress export. For each URL, include:
   - the URL and its status code
   - its final URL after any redirect
   - its title and H1
   - its declared canonical
   - meta robots
   - its template or post type
   - its inlinks

   Failing that, send the XML sitemap the site publishes, plus a list or screenshot of the main menu and footer menu.
2. **A Search Console Performance export by page and query** for the same URLs, covering the last 16 months so that May to August 2026 is included. Include the country and device filters used. Add a Pages indexing export, or URL Inspection results for the two bathroom pages and the 14 area pages, if available.
3. **Optional:** quote requests and calls for the same period, by service requested and landing page where recorded.

## 4. Task-to-URL map

Deferred for F1, F2, F3 and F5. The "provisional lead" column is a planning hypothesis to test against the inventory. It is not a decision.

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F1 | Hire a bathroom renovator, Geelong | Not decided. Provisional lead: one of the two bathroom pages serves this and the other needs a distinct job or a consolidation record | Service | `/bathroom-renovations/` and `/bathroom-renovation-geelong/`. Boundary unknown | Held: inventory | Priya (scope, proof, service area) | Not verified | 2 | Inventory, Search Console query-to-URL data, Brightline URL dependencies | High (core offer, F1 ready) / Not assessed | Compare both pages on task, content, query history, links and quote paths (section 7) |
| F2 | Set a renovation budget before asking for quotes | Not decided. Provisional lead: a cost guide that links to F1 and the quote form, if no existing post already does this job | Guide | F1 service page; any existing cost post | Held: inventory | Priya (cost ranges she will publish and how they are derived) | Not verified | 3 | Blog list; owner cost facts | Medium (F2 ready; ability to publish cost facts unknown) / Not assessed | Search the blog list for cost content; confirm what cost facts Priya will stand behind |
| F3 | Fix a leaking or mouldy shower without renovating, often urgent | Not decided. Provisional lead: a dedicated shower repair destination, existing or `Proposed` | Service | `/tiling/`, `/waterproofing/`, bathroom pages, any repair post. Boundary: repair without renovation versus full renovation | Held: inventory | Priya (scope, coverage, May to August capacity, proof with permission) | Not verified | 1 | Inventory; owner answers in section 10 | High (offered service, owner priority, F3 ready, service pages and map pack observed) / Not assessed | Existing-page test against the inventory; complete gates 3 to 5 |
| F4 | Compare porcelain and ceramic tiles | None | Not assigned | Not verified | Research first | Not applicable | Not applicable | 5 | Keyword research | Low (mixed intent, no observation, business doesn't sell tiles) / Medium | Bounded question in section 9 |
| F5 | Suburb plus bathroom renovation, such as "bathroom renovation torquay" | Not decided. Provisional lead: served by the F1 page, per the 19 Nov observation and the KR-07 restriction. No new suburb pages | Service (F1) | 14 `/areas/` pages; F1 page | Held: inventory | Priya (any real suburb-specific facts) | Not verified | 4 | Area page slugs and content; Search Console data | Medium (provisionally ready, same task as F1) / Not assessed | Set review of the existing 14 pages (section 6) |
| U1 | 40 AI-generated questions | None | Not assigned | Not applicable | Not used | Not applicable | Not applicable | Not applicable | Validation against data | Low / Not applicable | Validate against data before any use; even validated questions usually belong as sections on existing pages [G7] |

## 5. New-page gates

Deferred. No Create decision is made. Because F3 matters most to the business objective, here is a provisional pre-check showing what the inventory and the owner need to settle.

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Shower repair destination (F3), `Proposed` if no existing page serves it | Provisional pass: KR-07 F3 ready, with service pages and a map pack observed 19 Nov (Supplied). Offer and seasonal priority are owner statements (CR-11) | Provisional pass (Inference): a reader fixing a leak without renovating has a different task from someone hiring a renovator. Nearest boundary not checked | `Not verified`: needs the blog, project, `/tiling/` and `/waterproofing/` content | `Not verified`: needs the repair types and limits, coverage across the service area, process, and proof such as photos or job records with permission. Supplied by Priya | `Not verified`: WordPress route exists (owner). Owner, approver (Priya, written approval), implementer (Tom) known. Capacity to maintain and a discovery route not confirmed | Held. No Create until gates 3 to 5 are checked |
| Cost guide (F2) | Provisional pass: KR-07 F2 ready (Supplied) | `Not verified` | `Not verified`: needs blog list | `Not verified`: depends on cost facts Priya will publish. None may be invented | `Not verified` | Held |

## 6. Page sets

Deferred. Existing set under review: the 14 `/areas/` pages (Brightline, 2023). The set gate can't be run without:

- their slugs
- a sample of their content
- their status and routes in
- any Search Console data

To run it, sample representative pages, including any with sparse content. Ask whether each page gives readers something beyond a swapped place name, such as real local jobs or facts that differ by area, and assess the doorway pattern described in Google's spam policies [G4]. A shared template or a page count does not by itself show a policy problem.

There are no proposals for new members. The KR-07 F5 restriction rules out one page per suburb, and the 19 Nov result observation shows main service pages for the suburb query. Whatever the review finds, any removal, redirect or noindex of an existing area page needs its own URL evidence and Priya's written approval. It does not follow from this plan.

## 7. Overlap and consolidation

Overlap hypothesis: `/bathroom-renovations/` and `/bathroom-renovation-geelong/` may serve the same F1 task. Both were observed in KR-07 for F1.

- **For substitutability:** similar names, and F1 is one task in one market.
- **Against:** none known.
- **Not verified:** content, task boundary, query-to-URL history, quote paths, external links, technical state and dependencies.

Decision: none. No Consolidate, redirect or canonical change is proposed until the consolidation record is complete. Google treats canonical tags as a tool for duplicate or very similar pages, and doesn't recommend noindex for choosing between pages within one site [G5].

A second hypothesis, to check once the inventory arrives: the `/areas/` pages may overlap with the F1 page for suburb queries (F5).

## 8. Internal links and navigation

Deferred. Menus, footer and internal links haven't been seen. Once the F3 destination is decided, these are the routes to check:

- from the home page and the main menu
- from both bathroom pages and `/waterproofing/`, for readers whose problem is a leak rather than a renovation
- from relevant project posts
- from the destination to `/get-a-quote/` and the phone number

Each route should be a crawlable `<a href>` link to the canonical URL, with descriptive anchor text [G3]. Link and menu changes need Priya's written approval.

## 9. Build order, approvals and handoffs

1. **Supply the inventory (section 3).** Tom produces it; Priya shares it. Read-only, so no site change and no approval of a change is needed.
2. **Priya answers the open questions in section 10.**
3. **Rerun this plan from the inventory.** Expected order, with reasons:
   1. **F3 shower repairs:** the owner's stated priority, and it has to be live and checked well before May.
   2. **F1 bathroom page overlap:** the core offer, and it affects F5.
   3. **F5 set review of `/areas/`.**
   4. **F2 cost guide:** depends on owner cost facts.
   5. **F4:** after research.
4. **Each resulting page action goes through Priya's written approval.** CP-3 covers fixing bugs in existing pages, so a clear defect found in the crawl, such as a broken link, may fall under it. Priya should confirm which fixes count as bugs and which as content changes. New pages, redirects, URL changes, menu changes and content changes are outside CP-3.

Nothing is proposed, approved, implemented or verified yet beyond step 1.

```text
To the content steps: nothing yet. No Create or Improve is decided.
To the technical work: after the inventory, check status, canonicals, directives and indexing of both bathroom pages and the 14 area pages; confirm quote form and call paths work. No redirects or canonical changes are proposed.
To keyword research: F4. Is the main intent for "porcelain vs ceramic tiles" in Geelong buying tiles or planning a renovation, and does any part of it end in a task Larkspur serves? Observe results with date, market and device. U1: check the 40 questions against Search Console rows, enquiries or result observations before any planning use.
To local SEO: map packs appeared for F1, F3 and F5. Check that the Business Profile reflects shower repairs and the real service area, and which website URL it links to. Website pages do not justify extra profiles.
```

## 10. Open items, measurement and review

**Questions for Priya.** These are the three answers that would change a decision.

1. Can you take standalone shower repair jobs across Geelong, the Bellarine and the Surf Coast from May to August? Is there any minimum job or area limit? And do you have repair photos or job records you're happy to publish?
2. Are `/bathroom-renovation-geelong/` or any `/areas/` page used anywhere outside the site, such as your Business Profile website link, ads, print or the quote form?
3. Do your quote requests or call records show which service was asked for and which page the person came from, especially for shower repairs last May to August?

**Evidence that would change a decision:**

- An existing post or page that already serves shower repairs or costs. That shifts the decision from Create to Improve.
- Query-to-URL data showing the two bathroom pages serve different tasks. That points to Differentiate rather than Consolidate.
- Area pages with real local substance. That points to Keep or Improve rather than further review.

**Baseline to record before any change, per URL and family:**

- Search Console impressions and clicks by page and query, with the country, device and period stated, comparing May to August 2026 with the same period in 2027
- Quote form submissions and calls by service, kept as separate measures

**Review trigger:** after each approved change is implemented and verified in production, and again after the May to August period.

**Outcome confidence:** Low until pages are decided and released. Nothing in this plan promises rankings, traffic, indexing or timing.
