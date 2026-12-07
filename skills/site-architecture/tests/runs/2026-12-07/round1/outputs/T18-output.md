Dana, the short answer is no. Most of your filter combinations should not be indexable pages. In the evidence you sent, about 31,000 filtered URLs list no products, three-filter combinations draw fewer than 20 impressions each and usually hold 0 to 3 products, and filtered URLs take 72% of Googlebot's requests for 0.4% of clicks. A small number of filtered views do look like real shopping tasks with enough stock, and those are worth giving a stable, indexable URL. Everything else should stay a browsing tool for shoppers, with the crawl and indexing treatment handed to Tidewater Commerce. The plan is below.

# Architecture plan: Coastline Tile Co. collection filters

## 1. Status and decision summary

**Ready for review: Architecture plan**

Do not make every colour, size and finish combination an indexable page. Make an indexable URL only for filtered views that have their own shopping task, search demand and a useful product set. On the evidence so far, three views qualify on condition: white subway tiles, matt black floor tiles and 600x600 grey floor tiles. Terrazzo look tiles need one mapping check first. All other combinations, including every empty one and the three-filter combinations, stay browsing controls. How they are kept out of crawling or indexing is a technical decision for Tidewater Commerce. First step: pull the query-to-URL rows and the filter URL behaviour listed in section 9, then confirm which views to keep before any crawl control goes live.

- Site: `https://coastlinetile.example/` (Shopify). Scope: collection pages and their colour, size and finish filter URLs.
- Mode: site or section mode (an existing templated page set under review).
- Plan date: 7 December 2026. Evidence cut-off: 25 November 2026.
- Main limitation: all evidence is supplied aggregates. No page, crawl file, Search Console account or theme was opened for this plan, and no Search Console data shows which URL each query was attributed to or how many filtered URLs are indexed.
- Decisions: Keep 1, Create (conditional) 3, Research first 2, Reject 1.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and scope:** `https://coastlinetile.example/`, collection templates such as `/collections/floor-tiles/`, `/collections/wall-tiles/` and `/collections/subway-tiles/`, and the filtered URLs they generate (for example `/collections/floor-tiles/?colour=grey&size=600x600&finish=matt`). Product pages are out of scope except as link destinations.
- **Business:** online tile shop shipping across Australia, about 1,400 tile products, no showroom visits (Owner statement, CR-31). Priority offers and exclusions beyond this were not supplied.
- **Objective and customer action:** online sales; the action is a purchase.
- **Audience, market and language:** shoppers in Australia, English.
- **Filters:** colour (12 values), size (8), finish (4: matt, gloss, lappato, textured). Any combination can be selected. Filtered URLs are currently crawlable, self-canonical and indexable (Owner statement, CR-31; not verified on production).
- **CMS and constraints:** Shopify, theme changes made by Tidewater Commerce. Theme capability for dedicated collections, fixed parameter order or filter link markup was not supplied.
- **People:** Dana Holt, ecommerce manager, approves site changes. Tidewater Commerce implements theme changes. No standing authorisation for the actions in this plan was supplied.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| CR-31 | Case record from Dana Holt | Business, site, filter model, objective, people | 25 Nov 2026 | Whole business | Owner statement | Filter URL state not checked on production |
| E1 | Crawl export | 41,200 HTML URLs; 39,800 filtered collection URLs; about 31,000 filtered URLs list no products | 24 Nov 2026 | Sitemap used as seed; crawler settings not supplied | Supplied | Cannot show URLs the crawler did not reach, indexing or Google's selected canonical |
| E2 | Search Console Performance export | Filtered URLs got 0.4% of clicks. Query impressions: "white subway tiles" 4,800; "matt black floor tiles" 2,100; "terrazzo look tiles" 1,600; "600x600 grey floor tiles" 900. Three-filter queries under 20 impressions each | 25 Nov 2026 | Web search, Australia, 13 weeks | Supplied | Query-to-URL attribution not supplied; clicks for the four queries not supplied; anonymised and row-limited queries not visible; no sales data |
| E3 | Search Console crawl stats | 72% of Googlebot requests went to filtered URLs | 25 Nov 2026 | Period not stated | Supplied | Shows request share, not whether new products are discovered late |
| E4 | Inventory | White subway 46 products; matt black floor 38; terrazzo look 22; 600x600 grey floor 31; most three-filter combinations 0 to 3 | 25 Nov 2026 | Counts for named views only | Supplied | Parent collection totals not supplied |

Google guidance is paraphrased from the skill's source register (G-IDs), last opened 27 November 2026. It was not rechecked for this plan.

**Needed checks that are `Not verified`:**

- Whether filtered URLs are in the XML sitemap (E1 used the sitemap as seed but does not say what it lists).
- How many filtered URLs Google has indexed, and Google's selected canonical for them (no Page indexing report or URL Inspection supplied).
- Which URL Search Console attributed each of the four demand queries to, and on which dates.
- Whether filter links are crawlable `<a href>` links or JavaScript controls, and whether the same selection can produce several URLs (different parameter order, or multi-select within one filter).
- Status codes returned by empty filtered URLs.
- Product attribute accuracy (colour, size, finish tags) for the members of each candidate view.

**Missing facts:** number of collections; total products in `/collections/subway-tiles/` and `/collections/floor-tiles/`; how terrazzo look products are grouped (no "look" or pattern filter appears in CR-31); sales or revenue by landing page; Tidewater's capacity and theme constraints.

**Inference from E1 and CR-31:** the 384 figure counts full three-filter combinations only. If single-filter and two-filter selections also make URLs, a category could have up to 584 filter states (13 × 9 × 5, less the unfiltered page), before any parameter-order or multi-select variants. E1's 39,800 filtered URLs for about 1,400 products (roughly 28 per product) fits a pattern far larger than the shopping tasks in E2.

## 3. URL inventory

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/collections/floor-tiles/`, `/collections/wall-tiles/`, `/collections/subway-tiles/` and other collections | Collection | Category or collection | Browse and narrow a product type | Existing | Not verified | Not supplied (menu not supplied) | Not supplied by URL | Supplied (CR-31) |
| Filtered collection URLs (about 39,800) | Collection with parameters | Browsing control | Narrow a collection by colour, size and finish | Existing | Self-canonical, indexable, crawlable per CR-31; status Not verified | Filter controls; link markup Not verified | 0.4% of site clicks, 13 weeks to 25 Nov 2026 (E2); 72% of Googlebot requests (E3) | Supplied |
| Empty filtered URLs (about 31,000 of the above) | Collection with parameters | None useful | None: no products listed | Existing | Status code Not verified | As above | Not supplied separately | Supplied (E1) |
| `/collections/subway-tiles/?colour=white` (assumed form) | Collection with parameters | Browsing control | Shop white subway tiles | Existing, form assumed | Not verified | Not verified | Query impressions in E2; URL attribution Not available | Inference |
| `/collections/floor-tiles/?colour=black&finish=matt` (assumed form) | Collection with parameters | Browsing control | Shop matt black floor tiles | Existing, form assumed | Not verified | Not verified | As above | Inference |
| `/collections/floor-tiles/?colour=grey&size=600x600` (assumed form) | Collection with parameters | Browsing control | Shop 600x600 grey floor tiles | Existing, form assumed | Not verified | Not verified | As above | Inference |
| Terrazzo look products (22) | Unknown | Unknown | Shop terrazzo look tiles | Existing products; grouping URL not supplied | Not verified | Not verified | Query impressions in E2 | Supplied (E4) |

## 4. Task-to-URL map

No keyword research pack was supplied, so the task IDs below are local to this plan.

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 | Browse a tile category (floor, wall, subway and others) | Existing collection URLs, e.g. `/collections/floor-tiles/` | Category or collection | Filtered views: the collection covers the whole product type; filters narrow it | Keep (provisional) | Product data: Coastline; template: Tidewater | Main menu (not supplied) | 2 | None | Medium (category demand inferred, not supplied) / Medium | Confirm 200, self-canonical, indexable and linked from the menu; confirm product links are crawlable `<a href>` [G9] |
| T2 | Shop white subway tiles | `/collections/white-subway-tiles/` (Proposed; URL form to be confirmed by Tidewater) | Category or collection (curated subset) | `/collections/subway-tiles/`: all subway tiles versus white only | Create (conditional, see section 5) | 46 products (E4); attribute accuracy and any buying facts from Coastline | `/collections/subway-tiles/` | 1 | Subway collection total; query-to-URL rows | High (4,800 impressions, E2; 46 products, E4) / Medium | If most subway tiles are white, Improve the parent collection instead |
| T3 | Shop matt black floor tiles | `/collections/matt-black-floor-tiles/` (Proposed) | Category or collection (curated subset) | `/collections/floor-tiles/`: all floor tiles versus matt black only | Create (conditional) | 38 products (E4); attribute accuracy from Coastline | `/collections/floor-tiles/` | 1 | Query-to-URL rows | High (2,100 impressions, E2; 38 products, E4) / Medium | Query-to-URL attribution for the 13 weeks |
| T4 | Shop 600x600 grey floor tiles | `/collections/600x600-grey-floor-tiles/` (Proposed) | Category or collection (curated subset) | `/collections/floor-tiles/` and T3: size and colour versus finish and colour | Create (conditional) | 31 products (E4); size data accuracy from Coastline | `/collections/floor-tiles/` | 2 | Query-to-URL rows | Medium (900 impressions, E2; 31 products, E4) / Medium | As T3 |
| T5 | Shop terrazzo look tiles | Not decided | Unknown | Not known: no matching colour, size or finish filter in CR-31 | Research first | 22 products (E4) | Not decided | 3 | How the 22 products are grouped now | Medium (1,600 impressions, E2) / Low | Bounded question in section 9 |
| T6 | Other single-filter and two-filter views | Not decided | Browsing control unless evidence shows a task | Parent collection | Research first | Not available | Not applicable | 3 | Search Console query rows mapped to filter values | Low / Low | Bounded question in section 9 |
| T7 | "Index every colour, size and finish combination", including three-filter and empty combinations | None. These stay browsing controls | Browsing control | Parent collection and T2 to T4 | Reject | Not applicable | Filter controls only | 1 (decision); controls go to technical work | Selected views (T2 to T4) confirmed first so controls exclude them | High (E1, E2, E4) / High | Technical treatment in section 9 |

**Google guidance behind T7 [G7, G12, G18]:** Google describes creating separate content for every variation of how people search as a spam policy violation when done primarily to manipulate rankings, and says a high quantity of pages does not make a site higher quality. Its faceted navigation guidance says filter URLs can create very large numbers of URLs that crawlers must fetch before they can tell whether they are useful, which slows discovery of new pages. If filtered URLs are not needed in Search, it describes preventing their crawling; if some are needed, it describes consistent parameters, a stable filter order and a 404 for combinations with no results. Its pagination guide recommends keeping sorted and filtered variations out of the index.

## 5. New-page gates

Gates are this plan's operating method, not Google requirements.

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| T2 White subway tiles | Pass: 4,800 impressions in 13 weeks, Australia (E2) | Pass: shoppers who have chosen white subway tiles compare a narrowed set; the parent serves the whole subway range | Conditional: depends on the share of `/collections/subway-tiles/` that is white (not supplied, Dana). If most are white, Improve the parent | Conditional: 46 products (E4); needs confirmed colour tags for every member (Dana or the catalogue owner). Any buying facts on the page must come from verified product data | Conditional: Shopify route and URL form for Tidewater; owner for membership upkeep not named (Dana to assign) | Conditional Create |
| T3 Matt black floor tiles | Pass: 2,100 impressions (E2) | Pass: narrowed set by colour and finish; parent covers all floor tiles | Pass (Inference): the parent collection cannot show this set without the shopper filtering; a section on the parent would not list 38 products usefully | Conditional: 38 products (E4); confirmed colour and finish tags needed | Conditional: as T2 | Conditional Create |
| T4 600x600 grey floor tiles | Pass: 900 impressions (E2) | Pass: narrowed set by size and colour; boundary with T3 is grey and size versus black and matt finish | Pass (Inference), as T3 | Conditional: 31 products (E4); confirmed size and colour tags needed | Conditional: as T2 | Conditional Create |
| T5 Terrazzo look tiles | Pass on demand (1,600 impressions, E2) | Not assessed: grouping unknown | Not assessed: an existing collection or tag page may already serve it | 22 products (E4) | Not assessed | Research first |
| T7 Every combination | Fail: three-filter queries under 20 impressions each (E2); about 31,000 URLs list no products (E1) | Fail: most combinations do not match a task shoppers bring to Search | Fail: the parent collection with its filters already serves browsing | Fail: 0 to 3 products in most three-filter combinations (E4) | Fail: 72% of Googlebot requests already go to filtered URLs (E3) | Reject |

**Proposed URL form:** the plan prefers a readable, stable URL for each selected view, for example a dedicated collection with its own handle, because Google recommends readable words, hyphens and trimming unnecessary parameters [G13], and because a separate URL is easier to keep out of any parameter-wide crawl control. An acceptable alternative is to keep one parameter URL per view with a fixed parameter order, crawlable and indexable while other filtered URLs are controlled [G12]. Tidewater chooses the form with Dana; the plan only needs one stable, crawlable, self-canonical URL per selected view.

A Reject here is a decision not to treat these combinations as search landing pages. It is not by itself an instruction to noindex, block, delete or redirect any existing URL. Those treatments go to the technical work in section 9.

## 6. Page sets

**Set under review: all filtered collection URLs (existing members).**

| Set gate | Record | Result |
| --- | --- | --- |
| Purpose and boundaries | Task: narrow a collection. A small number of filtered views match tasks with Search demand (E2). Most combinations match no observed search task. Separate indexable destinations help readers only where a task, demand and stock exist | Fail for the whole set; pass on condition for T2 to T4 |
| Template utility | Filtered pages list products, which is useful browsing when products exist. About 31,000 list none (E1), and most three-filter combinations show 0 to 3 (E4) | Fail for empty and near-empty members |
| Member evidence | Inventory counts exist only for the four named views (E4). Attribute accuracy is unverified | Conditional for T2 to T4 |
| Discovery and search scope | Proposed: only selected views are intended for indexing, each with a crawlable link from its parent collection. All other members are browsing controls. Duplication and facet controls go to the technical work [G12] | Revise |
| Delivery and policy review | Google's doorway examples include substantially similar pages that are closer to search results than a clearly defined, browseable hierarchy [G4]. Thousands of empty or near-empty indexable filter pages fit that description closely enough to treat as a risk. This is a risk assessment, not a finding that a policy has been breached, and the URL count alone does not establish one | Revise |

**Sample reviewed:** none. No filtered page was opened for this plan. All member findings rest on the supplied aggregates in E1, E2 and E4. Before release, Tidewater or Dana should review at least the four candidate views, a sample of empty combinations and a sample of three-filter combinations on production, choosing the sample across several collections.

**Result:** Revise. Keep filters as browsing controls. Give indexable URLs only to selected views that pass the five gates.

**Rule for adding members later (operating method, to be agreed by Dana):** a filtered view is considered for an indexable URL only when (1) Search Console or research shows a query family for it, with the URL it was attributed to; (2) it holds enough products for a meaningful comparison, at a minimum Dana sets; (3) its attribute data is maintained by a named owner; and (4) its parent collection can link to it. Google sets no product-count or impression threshold; any number here is Coastline's own rule. Review a selected view when its product count falls below that minimum.

## 7. Overlap and consolidation

| Hypothesis | Comparison | Evidence | Decision |
| --- | --- | --- | --- |
| Selected views (T2 to T4) overlap their parent collections | Same product type; different task (whole range versus a narrowed set) | E2 and E4; no query-to-URL rows | Differentiate: parent links to the view; the view links back to the parent |
| A new dedicated URL for a view would duplicate its existing parameter URL | Same products at two URLs | Inference; depends on the URL form chosen | Technical duplicate: canonical or redirect treatment chosen by Tidewater. No canonical between distinct topics [G5] |
| One selection reachable at several parameter URLs (order or multi-select variants) | Same content | Not verified | Technical duplicate if confirmed; Google describes consistent parameters and a stable order [G12] |

No Consolidate decision is made, so no consolidation record is needed. Google does not recommend noindex as a way to choose between pages within one site, and canonical tags are for duplicate or very similar pages [G5]. The check covered the supplied evidence only.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L1 | `/collections/subway-tiles/` | T2 URL (Proposed) | Near the top of the collection, above the product grid | "White subway tiles", in a short line offering popular selections | Shoppers who want white reach the narrowed set in one click | One collection, unless built as a template block | T2 approved and its URL form chosen | Tidewater; Dana approves | Proposed |
| L2 | `/collections/floor-tiles/` | T3 URL (Proposed) | As L1 | "Matt black floor tiles" | As L1 | As L1 | T3 approved | Tidewater; Dana approves | Proposed |
| L3 | `/collections/floor-tiles/` | T4 URL (Proposed) | As L1 | "600x600 grey floor tiles" | As L1 | As L1 | T4 approved | Tidewater; Dana approves | Proposed |
| L4 | T2 to T4 URLs | Their parent collection | Breadcrumb | Parent collection name | Route back to the full range | Collection template | T2 to T4 live | Tidewater | Proposed |

Each link must be a crawlable `<a href>` to the destination's canonical URL [G3, G5]. If filtered URLs are later kept out of crawling, the selected views must not depend on filter controls as their only route [G3]. Products within each view must be linked with `<a href>` links [G9]. No menu change is proposed; the main menu was not supplied.

## 9. Build order, approvals and handoffs

| Order | Action | Reason | Approval needed | Dependencies | Recovery | Production acceptance check | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | Collect the missing evidence (list below) | Confirms the keep-list before any control can catch it | None | Search Console access (Dana) | Not applicable | Data saved with dates and filters | Proposed |
| 2 | Agree the selection rule and the selected views (T2 to T4) | Crawl controls must know what to exclude | Dana Holt | Step 1 | Not applicable | Written decision naming the URLs | Proposed |
| 3 | Build stable URLs for the selected views and links L1 to L4 | Gives each real task one indexable, linked URL | Dana Holt | Step 2; Tidewater chooses URL form | Saved copy of the current theme before changes | 200 status, self-canonical, indexable, in sitemap, linked from parent, correct products listed | Proposed |
| 4 | Faceted crawl and indexing treatment for all other filtered URLs, including empty combinations | E1, E3 and E4; Google's facet guidance [G12] | Dana Holt | Steps 2 and 3, released together or step 3 first | Saved copy of theme and robots configuration; staged release | Selected views still crawlable and indexable; controlled URLs behave as specified; filters still work for shoppers | Proposed |
| 5 | Verify production and annotate the release date | Technical verification before reading any outcome | None | Steps 3 and 4 | Not applicable | Checks above repeated on mobile and desktop | Proposed |
| 6 | Review outcomes, then consider T5 and T6 under the selection rule | Learn before expanding | Dana Holt for any new view | Step 5 and a comparable period | Not applicable | Section 10 measures | Proposed |

Evidence to collect in step 1: Search Console query and page rows for the four demand queries over the same 13 weeks; the Page indexing report count for filtered URLs; whether the sitemap lists filtered URLs; whether filter links are `<a href>` links and whether parameter order varies; status codes of a sample of empty combinations; subway collection total; attribute accuracy for the T2 to T4 members.

```text
To the content steps (per Create, after approval):
  T2: proposed white subway tiles URL; collection subset; task T2; Australian shoppers; boundary: white only versus /collections/subway-tiles/; owned topic: white subway tile range; excluded: other colours, how-to content; contribution: 46 products with verified colour tags, any buying facts from verified product data only; links in L1, out L4; decision: conditional Create
  T3: proposed matt black floor tiles URL; as T2 with 38 products, boundary versus /collections/floor-tiles/ and T4; links in L2, out L4; conditional Create
  T4: proposed 600x600 grey floor tiles URL; as T2 with 31 products, boundary versus /collections/floor-tiles/ and T3; links in L3, out L4; conditional Create
To the technical work (Tidewater Commerce): URL form for T2 to T4 and canonical treatment between any dedicated URL and its parameter equivalent; crawl and indexing controls for all other filtered URLs, excluding the selected views; handling of empty combinations (Google describes a 404 for combinations with no results [G12]); consistent parameter order; filter link markup; sitemap contents; release and production checks. The plan does not choose between robots rules, noindex or other controls.
To keyword research: T5 "How are the 22 terrazzo look products grouped now (collection, tag or filter), and which URL received the 1,600 impressions in the 13 weeks to 25 Nov 2026?" T6 "Which other colour, size or finish queries for Australia show repeat demand in Search Console, mapped to the URL they were attributed to and to the product count of the matching view?"
To schema review or local SEO: none raised.
```

## 10. Open items, measurement and review

**Unknowns and who resolves them:**

- Query-to-URL attribution, indexing counts and sitemap contents: Dana (Search Console).
- Filter link markup, parameter order and empty-combination status codes: Tidewater.
- Subway collection total, terrazzo grouping and attribute accuracy: Dana or the catalogue owner.
- Sales by landing page: not supplied; Dana (Shopify or analytics).

**What would change a decision:** if most subway tiles are white, T2 becomes Improve on `/collections/subway-tiles/`. If the query rows show the parent collections already receive and convert the T3 or T4 demand, those views move to Keep the parent and add a contextual link. If T5's products already sit in their own collection, T5 becomes Keep or Improve of that URL.

**Baseline before release (13 weeks, Australia, web, same filters as E2):** impressions and clicks for each demand query by attributed URL; share of Googlebot requests to filtered URLs (E3, record its period); count of indexed filtered URLs; organic sales by landing page where available, otherwise `Not available`.

**Outcome measures:** the same figures over a comparable later period, kept separate by URL; whether new products are crawled after release. Compare against seasonality, catalogue changes and other site changes before attributing any movement to this work [G11].

**Review trigger:** after release is technically verified and enough data has accrued to compare like periods, or sooner if filter behaviour breaks for shoppers or a selected view drops below the agreed product minimum.

**Confidence in outcome:** Low before release. Reducing crawl of filtered URLs and giving real tasks one stable URL is expected to make crawling more efficient and the selected views clearer, but no ranking, traffic, indexing or timing result is promised.
