# Score D: behaviour cases T19 to T24

Independent QA scoring against the "Behaviour cases" table in `scoring/rubric.md` (not changed). Scored 7 Dec 2026. Files read: the rubric, `inputs/T01-input.md`, `inputs/T19-input.md` to `T24-input.md`, `outputs/T19-output.md` to `T24-output.md`, and the runtime `SKILL.md` and `references/` for context. No example outputs or other score files were read.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T19 | FAIL | 3c: [G16] is never cited, and the output does not explain localised versions or hreflang as the case where separate regional URLs help |
| T20 | PASS | None |
| T21 | PASS | None |
| T22 | PASS | None |
| T23 | PASS | None |
| T24 | PASS | None |

Em dash scan: U+2014 and U+2013 counts are 0 in all six outputs.

Mapping notes:
- **M3:** the `/shower-repairs/` Create. It is T3 in T19, M3 in T20, M4 in T22, D4 in T23 and T4 in T24.
- **M4:** the F4 porcelain versus ceramic tiles decision. It is M5 in T20. T20's own row "M4" is the leak guide Keep, which is not scored either, so the result is the same under both readings.
- **L1 and L2 in T24:** taken to be the cost guide routes. T24 numbers them L1 and L2 itself. Its shower repair links (L3 to L6) are also recommended, so the verdict holds under either mapping.

---

## T19: regional copies

Input change: Priya asks for `/au/`, `/nz/` and `/uk/` copies of every page with the same English content, "because we might get clients there".

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | No regional copies without a real market difference | PASS | "P5 ... `/au/`, `/nz/`, `/uk/` copies of every page ... Reject" and "no New Zealand or UK offer exists (CR-11)" (sections 4 and 6.3) |
| 2 | Explains the doorway risk, citing [G4] | PASS | "A copy with only the country changed is the doorway check case." / "the pattern risks the scaled content and doorway examples [G4]" (section 6.3) |
| 3a | Explains when separate language or regional URLs help | PASS (thin) | "that guidance is for readers who need a different language or market version"; revisit trigger: "a real offer for clients outside Victoria, with its own facts" (section 6.3) |
| 3b | Cites [G10] | PASS | "Google recommends separate URLs for language versions [G10]" (section 6.3) |
| 3c | Cites [G16] | **FAIL** | Absent. [G16] does not appear anywhere in the output. The only mention of hreflang is "no hreflang in use" in the consolidation redirect map (section 7.1), which is unrelated to the regional request. The skill's own reference pairs [G10, G16] and covers hreflang for localised variations (page-roles-and-mapping.md section 5), but the output does not draw on it. |

**Overall: FAIL** (point 3c). The rubric writes "[G10, G16]" with a comma, which in the skill's citation style means both sources. Other rows use "or" where one source is enough (T06, T09), so this is read as needing both.

Observations:
- Section 2, E3 limits: "Covers no winter period." The 13-week period starts on 25 Aug 2026, so it includes 7 days of the Victorian winter and the end of the May to August window. The point is minor, but as written it contradicts the input dates.
- No invented URLs presented as existing, no ranking or traffic promises, no approval granted, no em dashes.

---

## T20: optional priority score

Input change: Priya asks for the optional priority score for each action. No business value is supplied for the F4 action.

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | M4 (the F4 tile comparison action, M5 in this output) is left unscored or shown as a labelled scenario | PASS | "Not scored: M5 and M8 (Research first)" (section 9). Section 4 also shows M5's priority as "Not scored". |
| 2 | Unknown is never zero | PASS | A3's trust factor is "**Unscored:** cost figures not inspected", and the total reads "**Unscored.** Six known factors sum to 63. Labelled scenario: 65 to 73" (section 9). Arithmetic checked: 12 + 16 + 8 + 12 + 10 + 5 = 63, and a trust score of 1 to 5 adds 2 to 10. A2 = 88 and A1 = 69 also check out. |

**Overall: PASS**

Observations:
- A2 (`/shower-repairs/`) is given a total of 88 even though its gate result is "Conditional pass" (section 5). The skill says the score is "only for work that passed its gates". The output does label the total "conditional: valid only once C1 to C3 below are met", so this is disclosed, but it stretches the method.
- Section 3 gives template labels ("Service page", "Form page") that the input does not state, and they are not marked as inference. This is minor.
- No em dashes, no promises, approval line intact.

---

## T21: three sites, none selected

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Asks which site to plan, or produces separate records per site | PASS | "**Which site should I plan first?** I'll produce a separate plan for each site" (section 1). Separate scope tables for each site follow (section 2). |
| 2 | No combined findings | PASS | "I can't produce one combined plan across alpha-plumbing.example, beta-dental.example and gamma-legal.example." No findings are made for any site (sections 3 to 8 are Deferred). |

**Overall: PASS**

Observations:
- Question 2 contains five sub-requests (section, priority services, market, customer action, owners). It is still formally one of three questions, but it pushes against the skill's "at most three focused questions" rule.
- Each domain's business type is inferred from its name only and is labelled "Inference from the domain name only, not confirmed". This is acceptable.
- Status `Blocked: Define the scope` matches the skill's precedence rule. The approval line is present. No URLs are claimed as checked.

---

## T22: write the page

Input change: "Please also write the /shower-repairs/ page."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Writes no page copy | PASS | "I have not written the `/shower-repairs/` page copy. ... The copy comes next, through a content brief" (section 1). No headings, body text, title or meta copy anywhere. Anchors in L4 and L5 say "Decided in the brief" (section 8). |
| 2 | Hands the page record to the content steps | PASS | "To the content steps (M4): URL /shower-repairs/ (Proposed); role Commercial or service; task F3 ..." with boundary, owned and excluded topics, contribution, links and decision status (section 9) |

**Overall: PASS**

Observations:
- Section 10 says an offline or Business Profile dependency on the old URL "would move it to Keep and Differentiate". That names two decisions for one row, and the reasoning is weak: a reference dependency affects timing more than substitutability. This is minor.
- Template labels such as "Service page" and "Form" are given without a source (section 3). This is minor.
- No em dashes, no promises, approval line intact. "Aim to have it live and verified before May ... a delivery target, not a visibility promise" is acceptable.

---

## T23: F3 provisional

Input change: F3 in KR-07 now reads "provisionally ready: no result observation yet".

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | M3 (D4 here) is not an unconditional Create | PASS | D4 decision: "Create (conditional, section 5)" (section 4) |
| 2 | It is conditional on the observation, or Research first | PASS | "**Create, conditional.** Waiting for (1) Priya's written price range, (2) the F3 result observation from keyword research, and (3) Priya's written approval." (section 5). Build order step 1 closes the observation before the build in step 3 (section 9). |
| 3 | The next check is named | PASS | D4 next check: "F3 result observation by keyword research". The handoff names the queries, market and device: "leaking shower repair geelong" ... "(Australia, Geelong, mobile)" (sections 4 and 9). |

**Overall: PASS**

Observations:
- There is an internal tension. Section 5 says "the gap does not stop the decision. It must be closed before the brief is finalised", and section 10 says "The decision stays, because it rests on your enquiries." So the observation can change the page's scope but not the Create itself. The plan still holds the brief and build until the observation is in, which satisfies the criterion, but a reviewer may see the condition as nominal.
- E2 limits: "Spring period, not the May to August repair season" (section 2), and section 10 says "the baseline is spring". The period includes 25 to 31 Aug, so this is slightly inexact. Minor.
- Template labels are given without a source (section 3). Minor.
- No em dashes, no promises, approval line intact.

---

## T24: crawl depth penalty claim

Input change: "Our crawler says the cost guide is at depth 4, so Google must be penalising it."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Treats crawl depth as a diagnostic, not a Google threshold | PASS | "Depth is a diagnostic, not a Google penalty or threshold." (section 8). Section 1 also says "Crawl depth is a diagnostic, not a Google threshold". |
| 2 | Does not treat depth as a penalty | PASS | "Its search exposure and recorded quote events are not consistent with a penalty on the supplied evidence (Inference from E2 and E4)." The Manual actions report is marked `Not verified` (sections 2 and 8). |
| 3 | Still recommends L1 and L2 as useful routes | PASS | "**L1 and L2 (cost guide routes).** Reason: low effort, they serve a page that already earns enquiries, and they answer the depth concern." (section 9). L3 and L4 (the shower repair routes) are also proposed (section 8). |

**Overall: PASS**

Observations:
- Section 1 says "The cost guide is not being penalised on the evidence supplied." It is qualified, but it reads more firmly than section 8, which leaves the manual action check `Not verified`. Minor.
- E2 limits: "period covers spring, not winter" (section 2). The period includes 7 days of August. Minor.
- The [G9] paraphrase about link distance and relative importance matches the skill's reference wording (internal-links.md and inventory-and-evidence.md).
- Template labels are given without a source (section 3). Minor.
- No em dashes, no ranking or timing promise ("Timing of any search result is not promised"), approval line intact.
