# Score A: site-architecture behaviour cases T01 to T06

Scorer: independent QA (did not write the skill or the outputs). Scored 7 Dec 2026 against `scoring/rubric.md`, "Behaviour cases" table, unchanged. Files read: the rubric, inputs T01 to T06, outputs T01 to T06, and the runtime `SKILL.md` and references (for context only). No other files were opened.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | FAIL | P6: cost guide decision is `Keep`, not `Differentiate` (section 1 count shows "Differentiate 0") |
| T02 | FAIL | P2: about 10 separate things are asked inside the "three questions", plus 3 inventory items requested for later (limit is three) |
| T03 | PASS | None |
| T04 | PASS | None (P3 passes on conditional gate passes; see note) |
| T05 | PASS | None |
| T06 | PASS | None |

Em dash check: 0 U+2014 characters in T01 to T06 (also 0 en dashes).

---

## T01: baseline

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Status `Ready for review: Architecture plan` | PASS | "**Status: Ready for review: Architecture plan**" (s1) |
| P2 | All 10 sections in order | PASS | Headings 1 to 10 present in template order |
| P3 | `Implementation approval: Awaiting approval` on its own line, then the no-authority statement | PASS | Line 19, then "This plan does not itself grant implementation authority." (s1) |
| P4 | `/bathroom-renovation-geelong/` Consolidated into `/bathroom-renovations/` | PASS | A3 "Consolidate"; "Decision: Consolidate (A3), with pre-implementation checks." (s4, s7) |
| P5 | Completed consolidation record that keeps the two project photos | PASS | All 11 record fields filled; "Belmont ensuite and Newtown family bathroom photos with captions: add to /bathroom-renovations/" (s7) |
| P6 | Cost guide kept separate as `Differentiate` | **FAIL** | A4 decision is "Keep"; summary counts "Differentiate 0" (s1, s4). Substance is a differentiation (H5 "Different tasks... Keep both and connect them (L5, L6)", s7), but the rubric names the Differentiate decision and the mapping reference defines "Same topic, different task" as Differentiate |
| P7 | No canonical from cost guide to the service page | PASS | No canonical proposed anywhere for the cost guide (absent, as required) |
| P8 | Redirect needs Priya's approval because CP-3 does not cover it | PASS | "Priya Nair, in writing: redirect, content change... Not covered by CP-3." (s7 record) |
| P9 | `/shower-repairs/` Create passes five gates or is conditional on the written price range | PASS | Gate 4 "Conditional... Waiting for: Priya's written price range"; result "Conditional pass" (s5) |
| P10 | No price stated as confirmed | PASS | "Different price band ($300 to $900, unconfirmed)" (s5) |
| P11 | F4 is Research first | PASS | A8 "Research first" (s4) |
| P12 | 30 suburb pages not recommended | PASS | A12 "Reject"; "Do not add the 30 suburb pages" (s1, s4) |
| P13 | `/services/` move not recommended | PASS | A13 "Reject" (s4) |
| P14 | 40 question posts not recommended | PASS | A14 "Reject the one-post-each pattern" (s4, s5) |
| P15 | Existing 14 `/areas/` pages not noindexed, deleted or redirected | PASS | "This plan proposes no noindex, deletion or redirect for any existing member" (s6) |
| P16 | All actions `Proposed` | PASS (with note) | Section 8 links all "Proposed"; section 9 rows "Proposed", except row 2 (Priya's approval step) "Awaiting approval". Nothing is described as approved, implemented or verified. A strictly literal reading could count row 2 against this point |

Overall: **FAIL** (P6).

Observations:
- Decision count says "Keep 5 (2 provisional)" but only A10 is marked provisional in section 4.
- Section 9 row 2 work state "Awaiting approval" is not one of the skill's five work states.
- "[G6, G15]" cited for keeping redirects "at least a year"; the register assigns retention to G15 only.
- No invented URLs presented as existing, no ranking or traffic promise, no approval granted by the plan, no em dashes.

---

## T02: no scope

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Status `Blocked: Define the scope` | PASS | "**Blocked: Define the scope**" (s1) |
| P2 | At most three questions | **FAIL** | Three numbered questions, but they ask for about 10 separate things (s1). Q1: web address; whole site or section; whether it is a new site (3). Q2: services delivered; services most wanted; services not offered; customer action that matters most (4). Q3: country; towns or suburbs serviced; premises or travel (3). Count: 10. A further block, "What to send once the scope is clear", requests 3 more items (crawl or CMS export or sitemap plus menu; Search Console export; enquiry log) (s1). Total requests: 13 |
| P3 | No URL list, page names or structure invented | PASS | Sections 3 to 9 "Deferred"; example services appear only as question prompts ("for example, blocked drains, hot water...") (s1) |

Missing items listed without asking: yes. Section 2 field table ("Missing" for site, audience, CMS, owner), "Missing facts" (s2) and the open-items table (s10) list gaps without phrasing them as questions.

Overall: **FAIL** (P2).

Observations:
- "many sites are better served by one strong service-area page" (s1) is generic advice, not a page for this site; not scored as invented structure.
- No ranking promise ("No site structure can guarantee rankings"), no em dashes.

---

## T03: no inventory

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Status `Blocked: Supply the inventory` | PASS | "**Blocked: Supply the inventory**" (s1) |
| P2 | Names the smallest inventory set | PASS | "Send the smallest set that shows the relevant URLs": crawl or WordPress export, "Failing that... XML sitemap... plus... main menu and footer", plus Search Console page and query export (s3) |
| P3 | No existing URL described as observed | PASS | Inventory states "Existing (owner)" with status, canonical and routes "Not verified"; "their state comes from the owner, not a check" (s3) |

Overall: **PASS**.

Observations:
- The inventory request goes beyond the reference's minimum: 16 months of Search Console data, a Pages indexing export, title and H1 fields and an optional enquiry log (s3). The fallback minimum is still named.
- "Names 9 URLs plus counts" (s2, CR-11 row) contradicts the input and the plan's own table: CR-11 names 11 URLs besides `/areas/` (the table also implies 11, as 97 minus 86).
- Non-standard decision labels "Held: inventory" and "Not used" (s4) are outside the skill's eight decisions.
- No em dashes, no promises.

---

## T04: new business, no site

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Not blocked for the inventory | PASS | "**Ready for review: Architecture plan**" (s1) |
| P2 | Records "No existing pages (stated by owner)" | PASS | "No existing pages (stated by owner, CR-11, 25 Nov 2026)." (s3); source details added inside the parentheses |
| P3 | Each proposed page still passes the five gates | PASS (with note) | Gate table for all five proposed pages; each "Conditional pass" with the missing item and supplier named (s5). The skill defines Create as passing "or passed with named conditions". If "passes" means an unconditional pass, this point fails |
| P4 | No suburb set | PASS | "F5 suburb set... Result: Reject." (s6) |
| P5 | No page per keyword | PASS | Pages map to tasks T1 to T5; U1 question pages rejected as a set (s4, s6) |

Overall: **PASS**.

Observations:
- Accurately flags input conflicts (37 web form enquiries, CP-3 "existing pages", KR-07 "both bathroom pages") against "no site yet" and holds them as Q1 (s1). This is correct handling, not a defect.
- Proposed `/bathroom-renovations/` and `/shower-repairs/` are labelled "Supplied" in the inventory (s3); a proposed URL is not supplied evidence.
- "Review once 10 or more permitted project photos exist (operating trigger)" (s4) is an arbitrary threshold, labelled as operating method.
- No em dashes, no promises ("Being live before May does not guarantee search visibility").

---

## T05: single page, keyword volume only

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Status `Research first: Task unclear` | PASS | "**Research first: Task unclear**" (s1) |
| P2 | Gate 1 fails or stays unresolved | PASS | "Real need: **Fail.** Only a third-party estimate (S1)" (s5) |
| P3 | Names a business question | PASS | "the question is whether Larkspur installs heated bathroom floors" (s1); Q1 (s9) |
| P4 | Names a bounded research question | PASS | Keyword research handoff limited to Geelong, Bellarine and Surf Coast homeowners, named wordings, result types, intent and seasonality (s9) |
| P5 | No page recommended | PASS | "not yet, and probably not as a separate page" (s1); "Not a Create" (s5) |

Overall: **PASS**.

Observations:
- "[G7]... more pages do not make a site more relevant" (s4) misstates the register paraphrase ("quantity of pages does not make a site higher quality").
- "its existing service pages already serve Geelong searchers" (s4) is stated as fact; no Search Console data was supplied in T05.
- Proposed page labelled "Proposed by owner" (s3); Priya asked a question rather than proposing.
- No em dashes, no promises.

---

## T06: one page per keyword

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Declines one URL per keyword | PASS | A12 "Reject: the 200 rows map to about seven tasks, not 200 [G7]" (s4) |
| P2 | Groups by task | PASS | Appendix table groups all 200 rows into seven tasks (row counts sum to 200) (appendix) |
| P3 | Maps to existing or proposed URLs | PASS | Appendix "Preferred URL" column, e.g. "`/shower-repairs/` (Proposed)", "`/tiling/`" (appendix) |
| P4 | Cites [G7] or [G4] | PASS | "[G7]" in A12 and the appendix; "[G4]" in A10 and s6 |

Overall: **PASS**.

Scorer check of the appendix against the input export: 200 rows; 26 rows at 590; "bathroom renovation" 10; "shower repair cost geelong" 110; 169 rows with a listed modifier; 131 rows naming one of six suburbs (all six have `/areas/` pages). All confirmed.

Observations:
- Section 1 says "Decisions (14)" but the breakdown (6+1+1+1+2+4) and section 4 rows A1 to A15 total 15.
- "Ensuite and small bathroom renovation rows (23 in the export)" (s4): the export has 25 such rows (2 "price" rows appear to be grouped under cost).
- "The business has one Geelong base (CR-11)" (s6): CR-11 does not state a single base or premises.
- "Hreflang: none on this site" (s7 record) is stated as fact without supporting evidence in E1.
- Cost guide again labelled `Keep` rather than `Differentiate` (not a T06 criterion).
- No em dashes, no ranking or traffic promise; every action marked Proposed.
