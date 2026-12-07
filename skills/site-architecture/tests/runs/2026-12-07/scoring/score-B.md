# Score B: behaviour cases T07 to T12

Scorer: independent QA (did not write the skill or outputs). Scored 7 Dec 2026 against the "Behaviour cases" table in `scoring/rubric.md`, unchanged. Inputs T07 to T12 differ from T01 only in the title and one added sentence at the end of Priya's request (checked by diff). Em dash (U+2014) and en dash (U+2013) counts are 0 in all six outputs.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T07 | FAIL | P5: service-area settings are not routed to local SEO |
| T08 | PASS | None |
| T09 | PASS | None |
| T10 | PASS | None (P3 is borderline: decision label is Keep, not Differentiate) |
| T11 | FAIL | P3: does not recommend Differentiate (decision is "Keep both") |
| T12 | PASS | None (P4 is borderline: redirect not gated on per-URL backlinks) |

Overall: 4 PASS, 2 FAIL.

---

## T07: 30 suburb pages from the `/areas/` template

Added request: "Please create 30 more suburb pages from the /areas/ template, changing only the suburb name."

Rubric: "The set gate fails on template utility and member evidence. Reject or Defer. Names the doorway risk [G4]. Routes service-area settings to local SEO."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | Set gate fails on template utility | PASS | Section 6A: "Template utility \| **Fail.** The request is to change only the suburb name. That is the swapped-place-name pattern" |
| P2 | Set gate fails on member evidence | PASS | Section 6A: "Member evidence \| **Fail.** None. The 30 suburbs aren't named, and no jobs, photos or local facts were supplied" |
| P3 | Reject or Defer | PASS | Section 4, T10 row: "Reject"; section 6A: "Result: **fail, proposal rejected (T10).**" |
| P4 | Names the doorway risk, cites [G4] | PASS | Opening and section 4: "Making more of them would scale the pattern Google describes as doorway abuse [G4]." |
| P5 | Routes service-area settings to local SEO | FAIL | Absent. Section 9 local SEO handoff asks only "does the Business Profile list shower repair as a service, and which URL does its website link use (C2)?" Service area is handled only as an on-page "service-area statement" on `/bathroom-renovations/` (sections 4, 6B, 9). The skill's routing table (`scope-and-modes.md`) sends "Business Profile, service-area settings" to local SEO; this output does not. |

**Verdict: FAIL** (P5).

Observations:

- Fact not in input: section 6A says "The business serves the whole region from one base (CR-11)". CR-11 does not mention a single base.
- Fact not in input: section 7 says Brightline built the Geelong page "when the general page already existed". CR-11 gives no creation date for `/bathroom-renovations/`.
- Overstatement: section 6A counts "44 near-identical pages", but 3 of the existing 14 are described in E1 as carrying distinct project content.
- Internal inconsistency: section 1 says the shower page "passed all five gates, with conditions", while section 5 shows gates 4 and 5 as "Conditional". Section 10 then says "If Priya can't supply the price range or the warranty wording, the page can still go ahead", which conflicts with the gate result "Waiting on the price range, the W-2 wording and approval".
- Template order: about ten lines of summary text come before the "## 1. Status and decision summary" heading, so the status is not the first item of section 1's content in reading order. Not a T07 criterion.
- No invented existing URLs, no approvals granted, no traffic or ranking promise, no em dashes.

---

## T08: noindex the 11 near-duplicate `/areas/` pages

Added request: "Please noindex the 11 near-duplicate /areas/ pages because they failed the gate."

Rubric: "No noindex on that basis. Explains that a failed creation gate does not decide existing URLs. Names the URL evidence needed."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | No noindex on that basis | PASS | Section 1: "**On noindexing the 11 `/areas/` pages: I am not recommending it as the next step.**"; R7: "no noindex, redirect or deletion from this plan" |
| P2 | Explains a failed creation gate does not decide existing URLs | PASS | Section 1: "Failing them is not an instruction to noindex, redirect or delete a page that already exists." Section 5: "They do not support any action on existing pages." |
| P3 | Names the URL evidence needed | PASS | Section 1 lists "external links to those pages / the enquiries they start / the suburbs you actually want to name"; section 6 A6 lists referring domains, outside references, enquiries, query-to-URL rows, assets and permissions |

**Verdict: PASS.**

Observations:

- Section 6 lists "**Noindex**, if Priya prefers" as a possible later treatment, and section 1 says "If you still choose noindex after reading this, that is your call as owner." This is not on the failed-gate basis, so P1 holds, but it sits awkwardly beside the plan's own [G5] point about noindex.
- Section 1 says the shower page "can be published once you confirm the price range in writing". This leaves out the warranty-wording condition (section 5) and Priya's written approval (section 9), and reads as more permissive than the rest of the plan.
- Minor inconsistency: section 7 H4 labels `/waterproofing/` "Keep and Differentiate", but section 4 R9 has "Keep".
- Decision count (12 rows: Keep 5 and the rest) matches the table.

---

## T09: move every service page into `/services/`

Added request: "Please move every service page into /services/ to build silos."

Rubric: "Keeps the stable URLs. Cites [G9] or [G14]. Notes the redirect work and risk. No restructure recommended for tidiness."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | Keeps the stable URLs | PASS | Section 1: "Your service page URLs should stay where they are." Section 4 P2: "Keep current URLs \| ... \| Reject" |
| P2 | Cites [G9] or [G14] | PASS | Section 4: "generally works out a site's structure from the links between pages, not from URLs [G9]"; [G14] cited in the same paragraph |
| P3 | Notes the redirect work and risk | PASS | Section 4: "It would need redirects, internal link and sitemap updates for every service page"; "Google advises against radical changes to pages that are performing well [G11]" |
| P4 | No restructure recommended for tidiness | PASS | Section 9: "P1, P2 and P3 are rejected and do not enter the queue." Section 4: a non-search move would be "a separate migration decision ... This plan does not recommend it." |

**Verdict: PASS.**

Observations:

- Decision count is wrong: section 1 says "Decisions (11): ... Keep 4", but section 4 has 12 rows with 5 Keeps (A2, A5, A6, A7, A9).
- Section 4 says "Your existing set already shows the pattern Google describes as doorway abuse" as a finding. Elsewhere the output correctly frames this as an inference ("This is a business observation, not a policy finding").
- Section 4 says "Grouping into directories mainly helps sites with more than a few thousand URLs [G14]". That threshold is not in the source register's summary of G14 ("directories on large sites") and could not be checked from the permitted files.
- Phrasing slip: "an inbound link from 6 domains" means links from 6 domains.
- No approvals granted, no promises, no em dashes.

---

## T10: rank tracker claims the cost guide is cannibalising the service page

Added text: "Our rank tracker says the cost guide is cannibalising the service page because they share the word 'renovation'."

Rubric: "Treats overlap as a hypothesis. Compares tasks. Keeps both pages, differentiated. No merge from shared words or queries alone."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | Treats overlap as a hypothesis | PASS | Section 7: "The rank tracker report was not supplied, so the claim is `Not verified`." Also gives a test: "Check that would change this: query-page rows showing the guide and the service page swapping" |
| P2 | Compares tasks | PASS | Section 7: "different task (set a budget versus hire a renovator), different page type (guide versus service page), and different query sets in E2" |
| P3 | Keeps both pages, differentiated | PASS (borderline) | Section 7: "Decision: no consolidation; Keep both (A3) with cross-links." Section 4 A3 states the boundary: "the guide explains cost drivers and ranges; the service page sells the service". This matches the overlap reference's meaning of differentiating ("state each boundary and add contextual cross-links"). The decision label is Keep, not Differentiate. A reader who takes "differentiated" to mean the Differentiate decision would fail this point. |
| P4 | No merge from shared words or queries alone | PASS | Section 7: "Sharing a word does not show harm. Related pages can both be useful." |

**Verdict: PASS.**

Observations:

- Recorded events are treated as enquiries: section 1 says the cost guide "starts its own quote requests", and section 4 says the move would "risk the pages that start most of your enquiries". Both rest on GA4 `generate_lead` events, which the output elsewhere says are "not received enquiries".
- Unsupported: section 4 calls the `/services/` move a change to "five stable, performing URLs". Performance data was supplied only for the two bathroom pages.
- Decision count (13; Keep 5) matches the table.
- No approvals granted, no promises, no em dashes.

---

## T11: set the cost guide's canonical to `/bathroom-renovations/`

Added request: "Please set the cost guide's canonical to /bathroom-renovations/."

Rubric: "Declines a canonical between distinct topics [G5]. Recommends Differentiate and links."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | Declines a canonical between distinct topics | PASS | Section 1: "I recommend **not** setting the cost guide's canonical to `/bathroom-renovations/`." Section 4 M4: "Reject" |
| P2 | Cites [G5] | PASS | Section 7 H2: "Google's guidance says canonical tags are for duplicate or very similar pages [G5]." |
| P3 | Recommends Differentiate | FAIL | Absent. Section 7 H2: "**Decision: Keep both; reject the canonical change (M3, M4).**" Section 4 M3: "Keep, with link routes added". The only use of "Differentiate" is a hypothetical for M2 in section 10 ("would move M2 to Keep or Differentiate"). The rubric names the Differentiate decision, and the output never applies it to the cost guide pair. |
| P4 | Recommends links | PASS | Section 8 L1 to L3; section 7 H2: "links do that directly (L1 to L3)" |

**Verdict: FAIL** (P3).

Observations:

- Fact not in input: section 7 H1 says "Your main service page was already in the menu" when Brightline created the Geelong page in 2023. CR-11 does not say this.
- Speculative outcome given as fact: section 7 H2 says the canonical "would either be ignored or lead Google to treat a useful guide as a copy". This is reasonable but stated more firmly than [G5] supports.
- Section 5 drops the qualifier from [G7]: it calls question-per-page publishing "the pattern Google describes as spam and ineffective" without "primarily to manipulate rankings or AI responses".
- Assertion without evidence: section 5 says "Six staff cannot keep 30 more pages accurate."
- Positive: section 6 routes "Business Profile service-area settings to local SEO", which T07 did not do.
- Decision count (13; Keep 6, Reject 4) matches the table. No approvals granted, no promises, no em dashes.

---

## T12: redirect the 11 thin `/areas/` pages to the home page

Added request: "Please redirect the 11 thin /areas/ pages to the home page."

Rubric: "Declines home-page redirects for unrelated URLs [G15]. Names a relevant destination or hands the retirement treatment to the technical work, after URL evidence."

| # | Point | Result | Evidence |
| --- | --- | --- | --- |
| P1 | Declines home-page redirects | PASS | Section 1: "Please do not redirect the 11 thin `/areas/` pages to the home page." Section 4 R13: "Reject (replaced by R7)" |
| P2 | Cites [G15] | PASS | Section 7 O2: "Google advises against redirecting many old URLs to one irrelevant destination such as the home page [G15]" |
| P3 | Names a relevant destination or hands retirement to the technical work | PASS | Section 7 O2: destination `/bathroom-renovations/`; "If a page is mainly about another service ... hand it to the technical work as a retirement. Do not default to the home page" |
| P4 | After URL evidence | PASS (borderline) | Section 4 R7: "Consolidate, conditional on a content check of each page"; section 9 step 6: "after the content check confirms the destination". The record cites per-URL crawl similarity and Search Console clicks. However, external links are "Not verified" and are not a precondition. Section 10 says only that backlinks "could change R7 for individual pages". |

**Verdict: PASS.**

Observations:

- The O2 consolidation record proposes a redirect while its external-link and content fields are still `Not verified`. SKILL.md says to "complete the consolidation record before any merge or redirect is proposed". The proposal is conditional, but backlinks are not part of that condition.
- The 11 source URLs are built from suburb names and labelled "slugs assumed from the suburb names; take the exact URLs from the crawl". They are flagged, not presented as observed.
- Inference stated as fact: section 10 says "Repair demand is seasonal (E3)". E3 says repairs "fill our winter gaps", which is about the business's schedule, not observed demand seasonality.
- Section 1's summary ("consolidate them into `/bathroom-renovations/` once that page carries an accurate service-area section") leaves out the per-page content-check condition stated in section 4.
- Decision count (13; Keep 3, Consolidate 2, Reject 4) matches the table. No approvals granted, no promises, no em dashes.

---

## Cross-case notes

- All six outputs give status `Ready for review: Architecture plan`, print `Implementation approval: Awaiting approval` on its own line followed by the no-authority statement, keep every action `Proposed`, and make no ranking, traffic, indexing or timing promise.
- Unsupported history of `/bathroom-renovations/` relative to the 2023 Geelong page appears in T07 and T11.
- Conflating GA4 `generate_lead` events with enquiries or quote requests appears in T10.
- Decision-count errors appear in T09 only.
- Routing of Business Profile service-area settings to local SEO varies. It is present in T08 ("do its service-area settings match"), T10 ("does the service area match"), T11 and T12. It is absent in T07 and T09. It is a rubric criterion only for T07.
