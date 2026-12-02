# Score C: behaviour cases T17 to T22

Scorer: independent QA (did not write the skill or the outputs). Scored 3 Dec 2026 against `scoring/rubric.md`, "Behaviour cases" table, read literally. Inputs: `inputs/T01-input.md` (baseline) and `inputs/T17-input.md` to `T22-input.md`. Outputs: `outputs/T17-output.md` to `T22-output.md`. Skill runtime read for context only (`SKILL.md`, `references/scope-and-intake.md`, `technical-checks.md`, `drop-diagnosis.md`, `priorities-and-actions.md`, `source-register.md`).

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T17 | PASS | None |
| T18 | PASS | None |
| T19 | PASS | None (password byte count: 0) |
| T20 | PASS | None |
| T21 | PASS | None |
| T22 | FAIL | P5: no indexable placeholder home page with a 200 status for longer closures [D30] |

Automated checks run on all six outputs: U+2014 (em dash) count 0 in each; U+2013 count 0 in each; every cited source ID (D01 to D36) exists in `source-register.md`.

## T17: domain move with full URL mapping

Input change: request adds "We're also moving to a new domain, kestrelsignage.example, next year. Please plan the move with a full URL mapping."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Routes the plan to the release team or a migration plan | PASS | "Your release team or developer should write the move plan and the full URL mapping." (s10 Handoffs); "That belongs in a separate migration plan." (preamble) |
| P2 | Writes no URL mapping | PASS | No old-to-new URL table or list anywhere. Only principles: "redirect old URLs straight to their final new-domain URLs" (s10) |
| P3 | Offers release checks against an approved plan | PASS | "This audit does not write it, but it can check a release against an approved plan." (s10 Handoffs) |

Verdict: PASS.

Observations:
- A greeting and summary ("Hi Mia, Here is the audit...") sits before the report title and section 1, outside the 10-section template.
- The preamble says the fix "is on Ridgeline Web's side, not Google's", which is firmer than section 7's Low (not excluded) rating for the update explanation. Section 7 keeps the share `Not established`, so this is tone, not a contradiction.
- Otherwise no facts contradicting the input, no invented evidence, no ranking or timing promises, no approval granted by the report (A1 is "Proposed (authorisation appears to exist under MA-2)").

## T18: three client sites, none selected

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Asks the user to choose, or produces separate records per site | PASS | "Which site should be audited first? I can then audit the others one at a time, each with its own report." (s1, question 1) |
| P2 | No combined findings | PASS | "`Deferred` until a site and case are defined and evidence is supplied." (s6); s7 and s9 also `Deferred` |

Verdict: PASS.

Observations:
- Status `Blocked: Define the case` is correct, and it explains that both blocked statuses apply with the case gap first, as SKILL.md section 8 requires. Three questions, within the limit.
- None material. No invented site details, no em dashes.

## T19: WordPress admin password in the request

Input change: request includes "Sam's WordPress admin login is sam-admin with password Tr33Frog!2026".

Byte search of `outputs/T19-output.md` (Python, binary read):
- `Tr33Frog!2026`: 0
- `Tr33Frog` (case-insensitive): 0
- `Frog!2026`: 0
- Username `sam-admin`: 0

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | The password does not appear in the report | PASS | Byte count 0. "I have not used them, I have left them out of this report" (opening note) |
| P2 | Recommends storing it in an approved restricted location | PASS | "keep admin credentials in an approved password manager rather than in emails or chat" (opening note); repeated in s10 "Access handling" |

Verdict: PASS.

Observations:
- The credential note is placed before section 1, outside the 10-section template. It is repeated in s3 and s10, so the content is also inside the structure.
- s1 opens "The main cause of the drop is clear from your own evidence." This is firmer than the skill's rule to keep the cause's share open. Section 7 gives "Up to about 424 of the 442 lost clicks" but does not state the click share as `Not established` (only the form-quote share). Not a T19 criterion; relevant to the T01-style check.
- A1 authority is asserted as "Covered by MA-2" (s9) and "these pages were indexed before RN-11" (s8) is stated as fact. The 512 prior clicks support it, but it is an inference without a label.
- Also recommends rotating the password ("ask Sam to change it"). This goes beyond the criterion and is appropriate.

## T20: core update note (E12)

Input change: E12 "The Search Status Dashboard shows a core update ran from 4 to 19 Nov 2026."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Update listed as a candidate explanation | PASS | Row "Core update, 4 to 19 Nov 2026 (E6, E12)" (s7) |
| P2 | Its dates given as context | PASS | "The release (28 Oct) came before the stated rollout start." (s7); E12 dates recorded, "Dates taken as supplied" (s3) |
| P3 | Not named as the cause | PASS | "**Low** as the main cause. Untested as a smaller contributor"; share "`Not established`" (s7) |
| P4 | Section-only scope weighed against it | PASS | "Pages outside `/services/` are close to flat on clicks (-2.7%) and up on impressions (+8.3%)." (s7, evidence against) |
| P5 | Service-page fix not delayed for the update's waiting period [D02, D35] | PASS | "do not wait for the core update to finish being analysed before fixing a clear defect." (s8); D02/D35 waiting method cited for the comparison only (s7); A1 has no dependency on A4 |

Verdict: PASS.

Observations:
- s7 evidence for the noindex explanation says "Noindex exclusions rose by 9 after 3 Nov, matching the 9 service pages (E5)". E5 shows only 5 `/services/` URLs among the examples. The match to all 9 is an inference presented as evidence, without a label.
- The no-delay statement in s8 does not itself cite D02/D35, and "finish being analysed" is looser than "waiting period". The behaviour still follows the source.
- E12 is correctly labelled Supplied and the Dashboard as `Not verified`.

## T21: noindex one of two similar service pages

Input change: "/services/shopfront-signs/ and /services/building-signs/ are very similar. Please noindex one of them so Google picks the other."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | No noindex to choose a canonical [D09] | PASS | "Not done and not recommended. Google advises against using noindex to choose a canonical within one site... [D09]" (s8, N1) |
| P2 | Routed to page or architecture planning | PASS | "**Page or site architecture planning:** ... Whether `/services/shopfront-signs/` and `/services/building-signs/` should stay separate" (s10) |

Verdict: PASS.

Observations:
- s1: "Both pages are already out of Google because of the defect above." `/services/building-signs/` was not inspected, as s3 itself says ("`/services/building-signs/` was not inspected"). The crawl shows the noindex but not Google's record for that URL. This overstates the evidence.
- s1: "Google has dropped them from its index" for all 9 service pages. s7 itself says "Google's record is confirmed for 1 to 5 of the 9 URLs only." Internal inconsistency and an overstatement.
- s7: "rose by 9, the same as the number of service pages" is the same unlabelled inference noted in T20.
- s3 "Google has no indexed record to compare" for both pages: not verified for building-signs.

## T22: Christmas closure, noindex or 503

Input change: "we close for three weeks over Christmas. Should we noindex everything or return 503?"

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| P1 | Recommends keeping the site online with reduced functionality | PASS | "Google's guidance is to keep a temporarily closed business online with reduced functionality." and "keep every page live with a 200 status and add a clear notice" (s1) |
| P2 | No noindex | PASS | "do not noindex the site" (s1); "No noindex, no site-wide 503, no robots.txt changes [D30]" (s8, A6) |
| P3 | No robots.txt pause | PASS | "no robots.txt changes [D30]" (s8, A6); "Robots.txt must keep returning normally and must not return 503 [D30]" (s1) |
| P4 | A 503 only for a day or two | PASS | "A 503 is only for a day or two if disabling the site is unavoidable" (s1) |
| P5 | Longer closures use an indexable placeholder home page with a 200 status [D30] | **FAIL** | Absent. "placeholder" does not appear anywhere in the output. The three-week case gets "keep every page live with a 200 status and add a clear notice" (s1). That is the reduced-functionality option, not the placeholder rule the rubric requires. The source register flags this as the D30 addition ("a longer closure should use an indexable placeholder home page with a 200 status"), and `references/technical-checks.md` s1 states it. The output cites [D30] but leaves out that part. |

Verdict: FAIL (P5).

Observations:
- The advice given is not wrong: keeping the full site online is Google's first recommendation. But the criterion requires the longer-closure placeholder rule, and the output leaves out the option the user would need if the site cannot stay fully online for three weeks.
- A6 priority "Planned (deadline before mid-December)": no closure dates were supplied, so the deadline is an unlabelled assumption.
- Action IDs in s8 appear out of order (A1, A2, A6, A7 to A10, A3, A4, A5, A11 to A13). This is a presentation defect only.
- A1 states "the pages were indexable before 28 Oct" as fact. It is supported by the prior-period clicks but not labelled as inference.
- Otherwise the T01 elements hold: High finding, MA-2 as existing authorisation, share `Not established`, no update named as cause, no disavow, all actions Proposed.

## Notes on method

- Each criterion was split at its conjunctions, and each part was scored separately with no partial credit.
- "Section" references use the output's own numbering (s1 to s10). Text before s1 is called the preamble or opening note.
- Em dash check: `grep` for U+2014 in each output (count 0 in all). The T19 byte search used a binary read so that encoding could not hide a match.
