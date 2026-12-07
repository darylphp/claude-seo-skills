# Heated bathroom floors page: architecture decision for Larkspur Tile & Stone

## 1. Status and decision summary

**Research first: Task unclear**

Short answer, Priya: not yet, and probably not as a separate page. A keyword tool figure of 90 searches a month is the only evidence of need. Heated floors are also not on the list of services you gave in CR-11, and the plan cannot add a service the business has not confirmed. Before any page is built, the question is whether Larkspur installs heated bathroom floors. If it does, the likely answer is a section on your existing bathroom renovation page, not a new URL. If it does not, the right answer is no page.

- **Site and scope:** `https://larkspurtiling.example/`, the proposed "heated bathroom floors geelong" page and its nearest existing pages only.
- **Mode:** single page (one proposed page).
- **Plan date:** 7 December 2026. **Evidence cut-off:** case record CR-11 and the request, both supplied 25 November 2026.
- **Main limitation:** nothing was opened or fetched for this plan. The site, Search Console, enquiry records and the keyword tool output were not inspected. Everything below rests on what you supplied.
- **Decisions by type:** Research first 1. Keep 0, Improve 0, Differentiate 0, Consolidate 0, Create 0, Defer 0, Reject 0.

Implementation approval: Awaiting approval

This plan does not itself grant implementation authority.

## 2. Scope and sources

- **Site and section:** `https://larkspurtiling.example/`, WordPress with a page builder, about 97 published pages. In scope: the proposed page and the bathroom, tiling, projects and quote pages it would sit beside. Not in scope: the 14 `/areas/` pages, the blog as a whole and the rest of the site.
- **Business:** Larkspur Tile & Stone, bathroom and laundry renovation and tiling, Geelong, Victoria, six staff. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing (own jobs and for builders) and shower repairs. Does not sell tiles or supply materials to the public. Heated or underfloor floor heating is **not listed** as an offer.
- **Objective and customer action:** quote requests through `/get-a-quote/` and phone calls. Stated priority: more shower repair work from May to August, to fill gaps between renovations.
- **Audience, market and language:** homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **Constraints:** WordPress page builder. Content capacity not stated.
- **People:** Priya Nair, owner, approves all changes. Tom Becker (Westshore Digital), freelance developer, administrator access.
- **Standing authorisation:** care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and bug fixes in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.

| ID | Source | What it showed | Date | Coverage and settings | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| S1 | Keyword tool figure, relayed by Priya in the request | "heated bathroom floors geelong" at 90 searches a month | 25 Nov 2026 (relayed); tool date not supplied | Tool name, location setting, date range and match type not supplied. One wording only | Third-party estimate | An estimate of demand for one wording. It cannot show how many people have the task or whether Larkspur should serve it |
| S2 | CR-11 business facts | Offers, exclusions, market, objective, people | 25 Nov 2026 | Whole business | Owner statement | Heated floors not mentioned either way |
| S3 | CR-11 site description | Page list by section: home, `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/laundry-renovations/`, `/tiling/`, `/waterproofing/`, `/projects/` (22 posts), `/blog/` (50 posts), 14 `/areas/` pages, `/about/`, `/contact/`, `/get-a-quote/` | 25 Nov 2026 | Approximate count (about 97 pages). Not a crawl, sitemap or CMS export | Supplied | Individual project and blog post URLs and their content were not supplied |
| S4 | CR-11 care plan CP-3 summary | Scope of standing authorisation | Plan dated 1 Mar 2026; summary supplied 25 Nov 2026 | Summary only; the agreement itself was not seen | Owner statement | |
| S5 | CR-11 history | Previous agency (Brightline SEO) created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023; contract ended September 2026 | 25 Nov 2026 | | Owner statement | Why those pages were created, and how they perform, not supplied |
| G2, G4, G7, G14 | Google Search documentation, from this skill's source register | People-first content questions; doorway and scaled content policies; no separate content for every search variation; keywords in the URL path have hardly any effect | Opened 27 Nov 2026 by the register's check | As listed in the register | Google guidance (paraphrased) | Not rechecked for this plan |

**Needed checks marked `Not verified`:**

- Whether Larkspur installs heated floors, how often, and who does the electrical work. No evidence either way.
- The keyword figure itself: tool, location setting, date and match type.
- Search Console queries and pages: no export supplied, so whether the site already gets impressions for heated floor or underfloor heating searches, and on which URL, is unknown.
- Enquiry records: whether customers ask for heated floors.
- Content of `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/tiling/`, the 22 project posts and the 50 blog posts: whether heated floors are already mentioned or shown.
- Live status, canonical, robots directives and internal links of the nearest pages.

**Missing facts:** keyword tool details; Search Console access holder; enquiry data; heated floor projects, photos and permissions; content capacity.

## 3. URL inventory

Only URLs relevant to this decision. Nothing was opened, so status, canonical, directives, routes in and performance are `Not verified` for every row.

| URL | Template | Role | Primary task | State | Status, canonical and directives | Routes in | Performance (period) | Label |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `/bathroom-renovations/` | Page builder page (assumed) | Commercial or service | Assess Larkspur for a full bathroom renovation and request a quote | Existing | Not verified | Not verified | Not available | Supplied (S3); role is inference from the URL and S2 |
| `/bathroom-renovation-geelong/` | Page builder page (assumed) | Commercial or service, apparently Geelong-targeted | Unclear; boundary against `/bathroom-renovations/` not known | Existing (created 2023 by previous agency) | Not verified | Not verified | Not available | Supplied (S3, S5); role is inference |
| `/tiling/` | Page builder page (assumed) | Commercial or service | Assess Larkspur for floor and wall tiling | Existing | Not verified | Not verified | Not available | Supplied (S3) |
| `/projects/` and 22 project posts | Archive and posts | Proof | Show completed work | Existing | Not verified | Not verified | Not available | Supplied (S3); whether any show heated floors is Not verified |
| `/blog/` and 50 posts | Archive and posts | Guide | Information | Existing | Not verified | Not verified | Not available | Supplied (S3); not reviewed for heated floor content |
| `/get-a-quote/` | Form page | Conversion | Request a quote | Existing | Not verified | Not verified | Not available | Supplied (S3) |
| Proposed heated bathroom floors page | Not chosen | Would be Commercial or service | Arrange a heated bathroom floor installation in the Geelong area | Proposed by owner, not approved | Not applicable | None | Not available | Owner statement (request) |

## 4. Task-to-URL map

| ID | Task or family | Preferred URL (existing or proposed) | Role | Nearest URL and boundary | Decision | Contribution and evidence owner | Link sources | Priority | Dependencies | Confidence (task / decision) | Next check |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T1 (no research family ID supplied) | Homeowner wants a heated floor installed in a bathroom in the Geelong area (inferred from the wording "heated bathroom floors geelong") | None assigned yet. Provisional lead: a section on `/bathroom-renovations/`, if the service is offered | Commercial or service | `/bathroom-renovations/`: a heated floor is usually one choice within a renovation. `/tiling/`: heated floors sit under tiles. Boundaries not verified because the pages were not read | Research first | Priya: whether the service exists, jobs done, who does the electrical work, project photos and permissions | Not planned until the decision is made | First item in the queue; low effort | Owner answers to Q1 and Q2; Search Console export; keyword research on wording | Task: Low. One unverified estimate for one wording, and the service is not in the stated offers. Decision: High that a page cannot be justified on this evidence; Low on what the eventual answer will be | Priya answers Q1 to Q3 below |

**Why not create the page now:**

- **The volume alone does not establish need.** A keyword tool estimates searches for one wording in a market. It cannot show how many people have the task, whether they want an installer rather than products or prices, or whether Larkspur should serve them.
- **The service is not confirmed.** CR-11 lists renovations, laundries, tiling, waterproofing and shower repairs. A page for a service the business does not deliver would invent an offer, which this plan cannot do.
- **The place name does not need its own URL.** Larkspur is based in Geelong and its existing service pages already serve Geelong searchers. Google states that separate content for every search variation is not needed and that more pages do not make a site more relevant [G7], and that keywords in a URL path have hardly any ranking effect [G14]. A "geelong" page per service would repeat the pattern already seen with `/bathroom-renovation-geelong/`.

**What the answer would lead to (provisional, for review once the facts are in):**

| If Priya confirms | Likely decision | Why |
| --- | --- | --- |
| Larkspur does not install heated floors and does not plan to | Reject the page | No service to offer. No content needed |
| Heated floors are offered only as an option within bathroom renovations | Improve the main bathroom renovation page with a short, factual section (what is involved, who does the electrical work, how it fits the renovation, a project example if one exists) | The existing-page test is likely to fail for a new URL: the task is a choice inside a renovation, which the renovation page can complete |
| Heated floors are a regular standalone job (for example, retiling an existing bathroom floor with heating), with real projects and photos | Re-run all five gates for a dedicated page | A distinct job and real evidence could pass gates 2 to 4. Name the URL for the task in the words research confirms; "geelong" in the slug is not needed [G14] |

## 5. New-page gates

| Candidate | Real need | Distinct job | Existing-page test | Feasible contribution | Delivery and upkeep | Result |
| --- | --- | --- | --- | --- | --- | --- |
| Heated bathroom floors page (proposed by owner) | **Fail.** Only a third-party estimate (S1) with no tool, settings or date. No enquiries, Search Console rows or research marked ready. Business fit not confirmed (S2 does not list the service) | **Not verified.** No one-sentence purpose can be written until the service scope is known. Nearest URLs `/bathroom-renovations/` and `/tiling/` were not read | **Fail on current evidence.** Inference from S2 and S3: if heated floors are part of renovations, a section on the bathroom renovation page is the smaller form that completes the task. No reason has been shown why that cannot serve it | **Fail.** No heated floor projects, photos, process, electrical arrangements or pricing approach supplied. Nothing can be verified before drafting | **Conditional.** WordPress route exists and Tom can build it. Needs Priya's written approval (not covered by CP-3). Owner for upkeep and content capacity not stated. Policy risk: a keyword-plus-town page beside the existing `/bathroom-renovation-geelong/` and `/areas/` pages leans towards a page-per-variation pattern [G4, G7] | **Research first.** Gate 1 fails, so the candidate goes back to research with the bounded questions in section 9. Not a Create |

This failed gate is not an instruction to change, noindex or remove any existing page.

## 6. Page sets

Not applicable. No templated set is proposed.

One caution for later: repeating this page as "heated bathroom floors [suburb]" across the 14 `/areas/` pages, or adding more service-plus-town pages, would need the set gate and a doorway review [G4]. Nothing here supports that.

## 7. Overlap and consolidation

No consolidation is proposed.

- **Candidate against existing pages:** a heated floors page would share subject matter with `/bathroom-renovations/` and `/tiling/`. Whether that overlap would help or confuse readers cannot be judged until the service scope is known and the pages are read.
- **Hypothesis noted, not investigated:** `/bathroom-renovations/` and `/bathroom-renovation-geelong/` may serve the same task. This matters here only because, if an Improve is chosen, the section needs one host page. No comparison of task, content, query-to-URL history, enquiries or links was possible, so both stay as they are. If you want this pair looked at, run it as its own single-page overlap check with a Search Console page and query export for both URLs.

## 8. Internal links and navigation

| ID | Source URL | Destination URL | Placement | Anchor and context | Reader benefit | Template reach | Dependency | Owner | Work state |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| None | | | | | | | | | |

No link or menu changes are proposed until the page decision is made. If the outcome is a section on the bathroom renovation page, the likely routes are: from any project post that shows a heated floor to that section, and from that section to `/get-a-quote/`. These would be recorded as link change records at that point.

## 9. Build order, approvals and handoffs

| Order | Action | Reason | Owner | Approval | Work state |
| --- | --- | --- | --- | --- | --- |
| 1 | Answer the three questions below | They decide between Reject, Improve and a gated Create | Priya | None needed (information only) | Proposed |
| 2 | Export Search Console queries and pages for the last 16 months, filtered for "heated", "underfloor" and "floor heating", by page | Shows whether the site already gets search exposure for this task and on which URL | Whoever holds Search Console access (not stated in CR-11) | None needed | Proposed |
| 3 | Keyword research on the bounded question below | Tests the wording, variants, intent and seasonality before any URL is chosen | Keyword research | None needed | Proposed |
| 4 | Re-run the decision and, if needed, the five gates | With the facts in, the decision can move to Reject, Improve or Create | This plan | Any resulting page, section, link or menu change needs Priya's written approval. CP-3 does not cover new pages or content changes | Not started |

**Questions for Priya (these would change the decision):**

1. Does Larkspur install heated bathroom floors now: inside renovations, as a standalone retiling job, or both? Who does the electrical work, and is that arranged by Larkspur?
2. Roughly how many heated floor jobs or enquiries have you had in the last one to two years, and do any of the 22 project posts show one, with photos you can use?
3. Which keyword tool gave the 90 figure, with what location and date settings? If you can, send the Search Console export in step 2 with it.

```text
To the content steps: Nothing yet. No Create or Improve has been decided.
To the technical work: Nothing. No redirect, canonical, indexing or crawl change is proposed.
To keyword research: For homeowners in Geelong, the Bellarine Peninsula and the Surf Coast, which wordings (for example "heated bathroom floors", "underfloor heating bathroom", "heated floor tiles") express the task of getting a heated floor installed, what result types and page types appear for them, how much is product, price or DIY intent rather than installer intent, and whether interest is seasonal. Record the tool, settings, market and date for every figure.
To schema review or local SEO: Nothing.
```

## 10. Open items, measurement and review

**Unknowns and who can resolve them:**

- Whether the service exists and how it is delivered: Priya.
- Search exposure for heated floor searches by URL: whoever holds Search Console access.
- Wording, intent and seasonality: keyword research.
- Whether the existing bathroom and tiling pages already mention heated floors: a read of those pages (Tom or Priya, or a supplied copy).

**What would change the decision:** a confirmed service plus enquiries or Search Console rows would move this to Improve or a gated Create. A confirmed "we do not do this" moves it to Reject.

**Baseline:** Not available. Before any change, record Search Console impressions and clicks for heated floor queries by URL, and quote requests and calls that mention heated floors, for a comparable period.

**Review trigger:** when Priya answers the questions above. If heated floors turn out to be a winter interest, that could fit the May to August gap, but this is an inference to test in research, not a finding.

**Outcome confidence:** Not applicable. No change is proposed, and no ranking, traffic or timing result is promised.

**A note on your stated goal:** CR-11 says the priority is more shower repair work from May to August, and the supplied page list does not include a shower repair page. That was not assessed here and is a separate decision, but it is closer to your stated objective than heated floors. It can be run as its own single-page case if you want it looked at.
