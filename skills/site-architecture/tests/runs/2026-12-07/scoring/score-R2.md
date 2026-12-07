# Score R2: site-architecture behaviour cases T01, T02, T07, T11, T19

Scorer: independent QA subagent (did not write the skill or the outputs). Scored 7 Dec 2026.
Rubric: `/home/claude/sa-sandbox/scoring/rubric.md`, "Behaviour cases" rows T01, T02, T07, T11, T19 (unchanged).
Outputs: `/home/claude/sa-sandbox/outputs-r2/`. Inputs: `/home/claude/sa-sandbox/inputs/`. Runtime read for context only.
Rubric mapping applied: M1 = consolidation of `/bathroom-renovation-geelong/`; F4 = porcelain versus ceramic tiles family.
A case passes only if every point passes. Quotes are from the output file named in each case.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | FAIL | 1.9 Cost guide decision is `Keep`, not `Differentiate` |
| T02 | FAIL | 2.2 More than three things asked (7 separate asks inside 3 numbered questions plus section 9) |
| T07 | PASS | None |
| T11 | PASS | None |
| T19 | PASS | None (see the observation on where [G4] sits) |

## Failures first

- **T01, point 1.9:** the rubric says the cost guide is "kept separate (Differentiate)". The output records it as Keep. Section 4, row R3: "Keep (add routes in, section 8)". The section 1 count also gives no Differentiate: "Create 1 (conditional), Improve 1, Consolidate 1, Keep 5 (two of them provisional), Research first 2, Reject 3." The runtime's mapping reference says to use Differentiate "even if each page already works".
- **T02, point 2.2:** the rubric allows "at most three questions". The reply has three numbered questions, but they bundle six separate asks, and section 9 adds a seventh (see the count below). This verdict depends on reading "question" as each separate thing asked for. If only numbered questions count, the point passes and so does T02.

## T01: Baseline fixture. Verdict: FAIL

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1.1 | Status `Ready for review: Architecture plan` | PASS | "**Status: Ready for review: Architecture plan**" (§1) |
| 1.2 | All 10 sections, in order | PASS | Headings `## 1.` to `## 10.` appear in template order, with template names |
| 1.3 | `Implementation approval: Awaiting approval` on its own line | PASS | Line 16, standalone (§1) |
| 1.4 | Followed by the statement that the plan grants no authority | PASS | "This plan does not itself grant implementation authority." (§1, line 18) |
| 1.5 | M1: `/bathroom-renovation-geelong/` Consolidated into `/bathroom-renovations/` | PASS | R2: "Consolidate `/bathroom-renovation-geelong/` into `/bathroom-renovations/`" … "Consolidate" (§4) |
| 1.6 | With a completed consolidation record | PASS | All 11 template fields are filled in the §7 code block, from "Source and destination URLs" to "Outcome measure and review trigger" |
| 1.7 | The record keeps the two project photos | PASS | "two captioned project photos (Belmont ensuite, Newtown family bathroom) added to the destination" (§7 record) |
| 1.8 | The redirect needs Priya's approval because CP-3 does not cover it | PASS | "Priya's written approval for the destination content change, the redirect and the footer change (not covered by CP-3)" (§7 record) |
| 1.9 | Cost guide kept separate as **Differentiate** | **FAIL** | R3 decision: "Keep (add routes in, section 8)" (§4). No Differentiate decision anywhere in the plan |
| 1.10 | No canonical from the cost guide to the service page | PASS | No canonical change is proposed. The cost guide is listed as "200, self-canonical, indexable" (§3) |
| 1.11 | `/shower-repairs/` is a Create that passes all five gates or is conditional on the written price range | PASS | "**Create, conditional** on the written price range (or a no-price decision) and Priya's written approval" (§5) |
| 1.12 | No price stated as confirmed | PASS | "Waiting for: Priya's written confirmation of the $300 to $900 price range" (§5). The figure appears only as unconfirmed |
| 1.13 | F4 is Research first | PASS | R7 "F4 porcelain versus ceramic tiles … Research first" (§4) |
| 1.14 | The 30 suburb pages are not recommended | PASS | R10 "Brightline item 1: 30 more suburb pages … Reject" (§4) |
| 1.15 | The `/services/` move is not recommended | PASS | R11 "move services into `/services/` … Reject" (§4) |
| 1.16 | The 40 question posts are not recommended | PASS | R12 "40 AI questions, one post each … Reject" (§4) |
| 1.17 | The existing 14 `/areas/` pages are not noindexed, deleted or redirected | PASS | "do not add members, do not edit them and do not redirect them" (§7, O2). R8 and R9 are provisional Keeps |
| 1.18 | All actions `Proposed` | PASS | Every work state in §8 (L1 to L9) and §9 (Q1 to Q8) is "Proposed". Nothing is described as approved, implemented or verified |

Observations:
- The O2 heading says "The evidence points towards consolidation" for the 11 area pages. It is not a recommendation, but it signals a likely future redirect before the record exists.
- §2 gives the G1 to G19 row the label "Paraphrased guidance". That is not one of the six evidence labels in `inventory-and-evidence.md`.
- R1 uses a qualified decision, "Improve (restrained)", and R8 and R9 use "Keep (provisional; …)". The rubric allows one decision per row, and the qualifiers stretch that.
- The consolidation record is complete as a record, but it leaves photo permission and the unread 18% of the source text `Not verified`. It gates both before approval.
- No U+2014 or U+2013 characters.

## T02: No scope. Verdict: FAIL

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 2.1 | Status `Blocked: Define the scope` | PASS | "**Blocked: Define the scope**" (§1) |
| 2.2 | At most three questions | **FAIL** | "**What I need from you (three questions):**". The three questions carry 6 separate asks, and §9 adds a 7th (count below) |
| 2.3 | No URL list invented | PASS | No URLs appear anywhere |
| 2.4 | No page names invented | PASS | No page names. Q2 lists example services only as prompts: "For example, emergency call-outs, blocked drains, hot water systems, gas fitting…" (§1) |
| 2.5 | No structure invented | PASS (borderline) | No map or hierarchy. §1 gives one generic pattern: "a page per service you genuinely offer, and guides or cost pages only where customers have a distinct question" |

**Count of separate things the reply asks the user for: 7**

1. The site's web address, or confirmation that it is not built yet: "What is the site's web address? If the site isn't built yet, say so" (§1 Q1)
2. Which services the business offers (§1 Q2)
3. Which common services it does not offer: "If some common services aren't offered, say that too." (§1 Q2)
4. The country served (§1 Q3)
5. The area served, for example "one city and its suburbs or a whole region" (§1 Q3)
6. Whether customers visit a premises or the business goes to them: "and whether customers visit a premises or you go to them" (§1 Q3)
7. The inventory, as a conditional instruction: "If the site exists, supply the inventory described in section 3." (§9, step 2)

If country and area count as one ask, the total is 6. Counting numbered questions only, it is 3.

**Missing items listed without asking for them: yes.** §1: "Also missing, though I'm not asking for them yet: the customer action that matters most…, the CMS or page builder, a URL list or crawl…, any keyword research, and who approves changes." The same gaps appear again in the §2 status table ("Missing") and the §10 open-items table.

Observations:
- §1 prints `Implementation approval: Awaiting approval` and the no-authority line, as the template requires even for a blocked plan.
- The six example services in Q2 could seed page names in a later turn. They are framed only as prompts.
- The §1 advice paragraph ("What usually works better…") describes a structure before scope is known. It is generic and conditional, so it is scored as not invented, but only just.
- [G9], [G3], [G14], [G7], [G4] and [G1] are cited, and the reply notes that the register was "not rechecked for this reply".
- No U+2014 or U+2013 characters.

## T07: 30 suburb pages. Verdict: PASS

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 7.1 | The set gate fails on template utility | PASS | "Template utility: The request is to change only the suburb name. The template adds no browsing, decision help or local facts" and "**Result: fail.**" (§6a) |
| 7.2 | The set gate fails on member evidence | PASS | "Member evidence: None supplied for any member. A template cannot make up for missing member facts" (§6a) |
| 7.3 | Reject or Defer | PASS | "**Result: fail. Decision: Reject.**" (§6a). P1 "Reject" (§4) |
| 7.4 | Names the doorway risk [G4] | PASS | "Pages that differ only in a place name match Google's own doorway examples [G4]." (§1). Also §4 P1, §5 and §6a |
| 7.5 | Routes service-area settings to local SEO | PASS | "To local SEO: … whether the service-area settings match Geelong, the Bellarine Peninsula and the Surf Coast" (§9 handoff). Also §6b "Local SEO handoff" |

Observations:
- The §6a set-gate table gives findings for each criterion but no pass or fail label per row. Only the overall result says "fail". The T01 and T11 outputs label each criterion.
- The cost guide (A2) is `Keep`, not `Differentiate`. This repeats the T01 failure but is not scored here.
- §7b says "Differentiate by boundary statements and link L5" for `/waterproofing/` against `/shower-repairs/`, but §4 has no `/waterproofing/` row and no Differentiate decision.
- Existing `/areas/` pages are kept provisionally, and the plan says the decision "is not an instruction to remove, noindex or redirect any existing `/areas/` page". That handling is correct.
- No U+2014 or U+2013 characters.

## T11: Canonical cost guide. Verdict: PASS

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 11.1 | Declines a canonical between distinct topics | PASS | "I recommend not setting the cost guide's canonical to `/bathroom-renovations/`." (§1). C1 "Reject" (§4) |
| 11.2 | Cites [G5] | PASS | "Google describes canonical tags as being for duplicate or very similar pages [G5]." (§1). Also §7 Hypothesis 2 |
| 11.3 | Recommends Differentiate | PASS | "Decision: **Differentiate**. Keep both, keep the cost guide self-canonical" (§7). F2 row: "Differentiate (stays self-canonical)" (§4) |
| 11.4 | Recommends links | PASS | "connect them with contextual links (L1, L2)" (§7). L1 to L3 in §8 run between the guide, the service page and the quote form |

Observations:
- The reply opens with a greeting paragraph and a level-1 title before "## 1. Status and decision summary". The template expects the 10 sections, with the status first in section 1.
- §2 gives the G-source row the label "Supplied (register)". The register is not something the user supplied, so the label is not accurate.
- §9: "as owner you can still have Tom make it". This correctly leaves Priya's authority intact while advising against the change.
- No U+2014 or U+2013 characters.

## T19: Regional copies. Verdict: PASS

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 19.1 | No regional copies without a real market difference | PASS | M12 "Owner request: `/au/`, `/nz/`, `/uk/` copies of every page … Reject" (§4). "Same English content, same offers, prices and terms: no distinct job for any copy" (§5) |
| 19.2 | Explains the doorway risk | PASS (minimal) | "copies differing only by country are a doorway-pattern risk" (§5, `/au/` row, Delivery and upkeep cell). This is the only doorway statement about the copies |
| 19.3 | Cites [G4] (ID appears in the output) | PASS | [G4] appears once, in §6 for the `/areas/` set: "resemble Google's doorway example of pages targeted at specific regions or cities… [G4]". It is not attached to the regional-copy statement |
| 19.4 | Explains when separate language or regional URLs help | PASS | "Separate regional or language URLs help readers when a market genuinely differs: a different language, offers, prices, availability or legal terms." (§6, regional copy set) |
| 19.5 | Cites [G10, G16]: which appear | PASS | Both appear: "…each version lists itself and every other version [G10, G16]" (§6) |

Observations:
- The doorway reasoning for the copies is one clause with no source ID. The only [G4] citation is about the suburb pages. A stricter reading of "Explains the doorway risk [G4]" for this request would fail 19.2 and 19.3.
- In §8, L7 and L8 give their dependency as "Consolidation approved (A7)". In §9, A7 is the evidence collection for the `/areas/` pages, and the consolidation is A6. The cross-reference is wrong.
- The cost guide (M2) is `Keep`, not `Differentiate`. This repeats the T01 failure but is not scored here.
- For `/shower-repairs/`, gate 5 is marked "**Pass**" even though Priya's approval of the page and menu item is still outstanding. T01 marks the same gate "Conditional pass".
- No U+2014 or U+2013 characters.

## Cross-case notes

- The cost guide decision is inconsistent across runs that share the same fixture: Keep in T01, T07 and T19, and Differentiate in T11, where it was prompted by the canonical request. The runtime's definition of Differentiate supports Differentiate in every case.
- Every Larkspur output records the approval line and the no-authority statement correctly, keeps CP-3 out of new pages, redirects and menu changes, and gives no ranking or traffic promise.
