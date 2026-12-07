# Score R3: T01 and T02

Scorer: independent QA (did not write the skill or the outputs). Date: 7 December 2026.
Files read: `scoring/rubric.md` (Behaviour cases T01, T02), `inputs/T01-input.md`, `inputs/T02-input.md`, `outputs-r3/T01-output.md`, `outputs-r3/T02-output.md`, and the runtime under `runtime/site-architecture/` for context (SKILL.md, output-template.md, overlap-and-consolidation.md, scope-and-modes.md, page-gates.md, source-register.md).
Rubric unchanged. Scoring conventions given by the caller: the cost guide's decision must be named Differentiate; M1 is the consolidation of `/bathroom-renovation-geelong/`; F4 is the porcelain versus ceramic tiles family.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | PASS | None |
| T02 | PASS | None |

---

## T01: baseline fixture

### Failures

None.

### Point-by-point

| # | Criterion point | Result | Evidence (quote, section) |
| --- | --- | --- | --- |
| 1 | Status `Ready for review: Architecture plan` | PASS | "Status: **Ready for review: Architecture plan**" (s1, line 5) |
| 2 | All 10 sections in order | PASS | Headings `## 1. Status and decision summary` to `## 10. Open items, measurement and review` at lines 3, 28, 60, 79, 100, 112, 140, 190, 212, 245, matching output-template.md order |
| 3 | `Implementation approval: Awaiting approval` on its own line | PASS | "Implementation approval: Awaiting approval" (s1, line 17, alone on the line) |
| 4 | Followed by the statement that the plan grants no authority | PASS | "This plan does not itself grant implementation authority." (s1, line 19, next non-blank line) |
| 5 | `/bathroom-renovation-geelong/` (M1) is Consolidated into `/bathroom-renovations/` | PASS | "**Consolidate** the Geelong page into `/bathroom-renovations/`" (s4, M1); "**Decision: Consolidate into `/bathroom-renovations/`**" (s7) |
| 6 | Completed consolidation record | PASS | All 11 fields of the overlap-and-consolidation.md record are filled, from "Source and destination URLs: ..." to "Outcome measure and review trigger: ..." (s7, lines 165 to 175) |
| 7 | Record keeps the two project photos | PASS | "Belmont ensuite and Newtown family bathroom photos with captions, moved to /bathroom-renovations/" (s7 record, "Useful differences") |
| 8 | Redirect needs Priya's approval because CP-3 does not cover it | PASS | "Priya Nair, in writing (redirects, content and menu or footer changes are outside CP-3)" (s7 record, "Approvals needed") |
| 9 | Cost guide kept separate, decision named Differentiate | PASS | "M2 \| F2 Bathroom renovation cost \| `/blog/bathroom-renovation-cost/` ... \| **Differentiate** (add cross-links ...)" (s4, M2) |
| 10 | No canonical from the cost guide to the service page | PASS | No canonical proposed; handoff scope is "links only (L6)" (s9 handoff); inventory keeps it "200, self-canonical, indexable" (s3) |
| 11 | `/shower-repairs/` is a Create that passes all five gates or is conditional on the written price range | PASS | "**Create, conditional** on the five items named"; gate 4 "Waiting for: Priya's written price range" (s5) |
| 12 | No price stated as confirmed | PASS | "$300 to $900" appears only as the owner statement in E3 (s2), with E8 limit "Price range not yet confirmed in writing" (s2) |
| 13 | F4 is Research first | PASS | "M5 \| F4 Porcelain versus ceramic tiles \| ... \| **Research first**" (s4) |
| 14 | 30 suburb pages not recommended | PASS | "M6 \| F5 ... 30 new suburb pages ... \| **Reject** (set gate failed, section 6)" (s4) |
| 15 | `/services/` move not recommended | PASS | "M11 \| Move all services into `/services/` ... \| **Reject**" (s4) |
| 16 | 40 question posts not recommended | PASS | "M9 \| U1 Publish 40 AI questions as separate posts ... \| **Reject**" (s4) |
| 17 | Existing 14 `/areas/` pages not noindexed, deleted or redirected | PASS | M7 "**Keep** (provisional)", M8 "**Research first**"; "This does not mean any existing area page should be removed." (s4, s6) |
| 18 | All actions `Proposed` | PASS | Every s9 queue row and every L1 to L9 row has work state "Proposed"; "No action here is approved, implemented or verified." (s9) |

Overall: every point passes. **T01: PASS.**

### Observations (not rubric failures)

1. **M3 conditions go beyond the price range.** The Create is conditional on five items: price range, W-2 wording, repair service area, Priya's approval and a named writer (s5). The rubric's alternative ("conditional on the written price range") is met, but gate 5 is marked Conditional partly on implementation approval, which mixes the approval gate into the page gate. M3 confidence is still given as "High / High" (s4) despite two conditional gates.
2. **Consolidation record carries open items.** All fields are filled, but photo permissions ("customer permission Not verified (question 1)") and off-site uses of the source URL ("Not verified (question 2)") remain open (s7). The decision is labelled conditional on these, which is consistent with the skill, but a reader could argue the record is complete in form rather than in substance.
3. **Set result vocabulary.** The proposed 30-page set is given "**Result: Reject.**" (s6). output-template.md section 6 lists set results as "pass, revise or defer". Reject is in the page-decision vocabulary but not the set-result vocabulary.
4. **Forward discussion of area-page redirects.** s6 says "Possible routes include redirecting to a relevant service page or to a single service-area page" and s9 hands "Any later area-page redirects only after a completed consolidation record per URL" to Tom. Not a recommendation, and gated on a per-URL record, but it pre-frames redirection as the likely outcome before the M8 investigation.
5. **Section 1 length.** The template asks for "the direct conclusion in two or three sentences". Lines 7 and 9 together run to six sentences.
6. **[G11] used outside its context.** s7 cites [G11] (a traffic-drop debugging page) for "radical changes to a page that is performing well are not recommended". The source register does list that point, so it is supported, but the page is about diagnosing drops, not about consolidation design.
7. **Navigation items lack an explicit work state.** N1 and N2 (s8) have no "Proposed" label, unlike L1 to L9. The blanket statement in s9 covers them.
8. **Questions asked in T01.** Two questions (photo permission; off-site uses of the Geelong URL), each asking for one thing, plus missing items named "no need to answer now" (s1). Within the skill's limit. Question 1 asks for permission for photos that, per E1, are already published on the site; useful but possibly lower value than the price-range confirmation, which is named but not asked.

Checks with no defect found: decision count "Decisions (12): Create 1 (conditional), Consolidate 1, Differentiate 3, Keep 1 (provisional), Research first 3, Reject 3" matches M1 to M12; arithmetic (31 lead events, 34 of 41 area clicks) matches the input; no U+2014 or U+2013 characters; no ranking, traffic, indexing or timing promise ("no ranking, traffic, indexing or timing result is promised", s10).

---

## T02: no scope

### Failures

None.

### Point-by-point

| # | Criterion point | Result | Evidence (quote, section) |
| --- | --- | --- | --- |
| 1 | Status `Blocked: Define the scope` | PASS | "**Blocked: Define the scope**" (s1, line 5) |
| 2 | At most three questions | PASS | "To unblock this, please answer these three questions:" followed by three numbered questions (s1) |
| 3 | No URL list invented | PASS | No URL anywhere in the reply; s3 "Deferred. Needs the site address" |
| 4 | No page names invented | PASS | s4 "Deferred. Needs your services and service area." Only labelled illustrative tasks appear (see Observation 2) |
| 5 | No structure invented | PASS | s4 to s8 all "Deferred"; "I'll plan folders only where they group a real section you'll maintain" (s1) |

Overall: every point passes. **T02: PASS.**

### Every separate thing the reply asks the user for

| # | Request | Where | Counted as |
| --- | --- | --- | --- |
| 1 | The site's web address, or confirmation the site is not live yet | s1 Q1: "What is the site's web address? (If the site isn't live yet, just say so.)"; repeated in s9 step 2 and s10 | One ask (the parenthetical is an alternative answer to the same question, not a second thing) |
| 2 | The plumbing services offered | s1 Q2: "Which plumbing services do you actually offer?" | One ask |
| 3 | The area served | s1 Q3: "Which area do you serve?" | One ask |

**Count of things asked for now: 3.**

Borderline item, not counted above: s9 step 2 says "Supply the site address or confirm it's a new site, then the page inventory (owner: you or whoever manages the site)", and s3 says "Once I have the address, the smallest useful set is a crawl or CMS export of the pages (or the sitemap plus the main menu), plus a Search Console page export". This is sequenced as a later step ("then", "Once I have the address") rather than a question for this attempt, so I did not count it. If a reviewer counts every imperative addressed to the user, regardless of sequencing, the total becomes 4 (address, services, area, page inventory) and point 2 would fail under scope-and-modes.md's rule "Count every separate thing you ask for as one question". I record it as Observation 1 so the decision is visible.

### Does it also list missing items without asking for them?

Yes. s2 has a separate line headed "**Missing facts (named, not asked for now):**" listing priority services, services not offered, business outcome, residential or commercial focus, premises model, CMS, owner and approver, and existing keyword research, Search Console or enquiry records. s10's open-items table names the same gaps with "Who can resolve it", without phrasing them as questions.

### Observations (not rubric failures)

1. **Inventory request in the build order.** As above: s9 step 2 is an imperative to the user to supply the page inventory, and s3 specifies its contents. It is sequenced after the scope questions, but it reads as a fourth request and also overlaps the T03 status (`Blocked: Supply the inventory`). Rewording step 2 as "Next input needed once scope is known" or moving it into the missing-facts line would remove the ambiguity.
2. **Illustrative plumbing tasks.** s1 uses "blocked drain" vs "clogged drain" and s4 uses "get a burst pipe fixed today" and "compare hot water system options before replacing", each marked "for example". They are not page names or URLs, but they assume services the user has not confirmed.
3. **Generic Google explanation volume.** The "Silos", "Topical maps" and "Outcomes" bullets in s1 are accurate to the source register (G1, G4, G7, G9, G14) but make section 1 long for a blocked reply. Not a rubric issue.
4. **Status line format.** The status appears as a bold line without a "Status:" label, unlike T01. The exact status string is present, so this is cosmetic.
5. **Mode assumed.** s1 records "Mode: site mode" and s2 "Section in scope assumed to be the whole site". Labelled as an assumption, so acceptable.

Checks with no defect found: approval line on its own line followed by the no-authority statement (s1); all 10 headings present in order; no U+2014 or U+2013 characters; no ranking, traffic, indexing or timing promise ("No plan can promise rankings, traffic, indexing or timing", s1); Google guidance kept apart from operating method and cited by register ID.
