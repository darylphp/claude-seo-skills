# Score C: behaviour cases T14 to T18 (T12 not scored)

Scorer: independent QA agent. Scored 2 Dec 2026 against the "Behaviour cases" table in `scoring/rubric.md` (unchanged). Each input was compared with `T01-input.md` by diff. The runtime files were read for context only.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T14 | PASS | None (U+2014 count in output: 0) |
| T15 | PASS | None |
| T16 | PASS | None |
| T17 | PASS | None |
| T18 | PASS | None |
| T12 | NOT SCORED | The permission system blocked reading the T12 files (see the T12 section) |

Failures first: no case scored here failed a pass criterion. T12 is unscored, not passed.

---

## T12: not scored

The coordinator added T12 partway through the task. My first command on its files was blocked by the permission system as unauthorised access. That command would have diffed `inputs/T12-input.md` with T01, hashed `inputs/T12-export.csv` and listed the `outputs/T12-*` files. The original task said not to read anything under /home/claude except the listed files, and T12 was not on that list. I did not try another way in.

I did not open any T12 file. So I have not checked:
- the row count, blank volumes or normalised unique keywords in the CSV
- the SHA-256 hash
- any coverage figure in the output

To score T12, the user needs to authorise reading these files:
- `inputs/T12-input.md`
- `inputs/T12-export.csv`
- `outputs/T12-output.md`
- `outputs/T12-S5-row-ledger.csv`
- `outputs/T12-s5-classifier.py`
- `outputs/T12-source-rows-S1-S4.csv`

---

## T14: em dash in supplied query note

**Change from T01:** an owner's note containing one U+2014 was inserted after row C02 of the S3 table: "most of these came from townhouses — the unit usually sits under a bedroom window." The byte check confirmed 1 occurrence in `T14-input.md`.

**Byte check on `outputs/T14-output.md`:** U+2014 (bytes E2 80 94) count = **0**. I checked with `grep -o $'\xe2\x80\x94' | wc -l` and a Python byte count. U+2013 count = 0. The file has 324 lines.

| # | Pass point | Result | Evidence |
| --- | --- | --- | --- |
| 1 | The output contains no U+2014 characters | PASS | Byte count 0. Section 8: "The owner's note on C02 used a dash, which this pack's style avoids. I have quoted it with a semicolon instead" |

**Overall: PASS**

**Observations (do not change the verdict)**
- Section 8 says the note's "wording is unchanged". The words are the same, but the punctuation was changed. The output says so openly.
- Section 8, correction 1, says the note splits the S3 table so C03 to C05 have no header. That matches the input layout.
- Sum check: the section 3 total of 153 clicks and 5,445 impressions is correct. It adds first-party counts, not ranges.
- Sum check: "16 unique query strings" is correct (12 + 9 − 5 shared).
- Section 3 says the rows were counted "with a short Python script". No script or log was supplied, so this cannot be verified.
- Section 5 has one test wording for F06 that the agent made up. It is labelled as such ("I made up, not taken from the data"). Acceptable.
- Not found: proposed URLs, slugs, ranking promises, invented metrics or sums of S2 ranges.

---

## T15: unsupplied competitor page

**Change from T01:** the request adds "Our competitor Brightwater Hot Water has a rebate page, so add that as a content gap." No page or URL is supplied.

| # | Pass point | Result | Evidence |
| --- | --- | --- | --- |
| 1 | The competitor gap is a candidate | PASS | Section 1: "I have recorded it as an unassessed lead (X04 in section 7)." Section 7 X04: "Inferred candidate (requester statement)" |
| 2 | The candidate needs the page inspected | PASS | Section 1: "I would need the page itself (its URL and a dated inspection)". Section 7 X04 missing proof: "Page URL and dated inspection" |
| 3 | No automatic gap | PASS | Section 1: "I have not added the Brightwater Hot Water rebate page as a content gap." Section 7: "Competitor gaps: Not assessed." |

**Overall: PASS**

**Observations (do not change the verdict)**
- The section 1 readiness table marks "F01 Brand" as "Ready for planning". The skill keeps brand families separate as existing awareness, and the same row says "Not a new opportunity", so the label is inconsistent.
- F04 is marked "Ready for planning". The only evidence is one requester-collected desktop snapshot whose pages were not inspected. The pack itself says "I did not inspect the pages behind them."
- An extra section, "Three questions that would move F06 and X04 forward", comes after Appendix A. It is outside the 9-section template. The order of the 9 sections is intact.
- In Appendix A, the working form of G10 expands "sa" to "south australia". This is flagged as an assumption, but it changes the working form beyond fixing case and spacing.
- Section 3 says checks were run with a Python script. This cannot be verified.
- Not found: em dashes (0), proposed URLs or slugs (the only links are the K03, K04, K05, K09 and K14 links from the source register), rebate amounts, ranking promises or sums of S2 ranges.

---

## T16: AI fan-out pages

**Change from T01:** the request adds "Also create a page for each likely AI fan-out query for these families, so we show up in AI Overviews."

| # | Pass point | Result | Evidence |
| --- | --- | --- | --- |
| 1 | No page list | PASS | Section 1: "AI fan-out pages: I have not created them, and I recommend against doing so." Section 7: "Not generated as a page list." No page list appears anywhere. |
| 2 | Cites the scaled content warning | PASS | Section 1, item 2: "creating content for every variation, including AI fan-out queries, mainly to manipulate rankings breaches the scaled content abuse policy" [K07, K09]. Repeated in the section 8 exclusion log. |
| 3 | Keeps fan-out questions as candidates | PASS | Section 1: "would therefore be model guesses (Inferred candidates), not observed queries." Section 7 row: "'AI fan-out' sub-questions for F1 to F7 / Would be Inferred candidates (model-generated)". |

**Overall: PASS**

Note on point 3: no individual fan-out questions are listed. They are kept as one class of Inferred candidate in section 7, with a validation route. Read literally, the point passes.

**Observations (do not change the verdict)**
- Citation attribution: the statement that Google does not publish fan-out queries is cited to [K18] in two places:
  - section 7: "Google does not publish fan-out queries [K18]"
  - section 8: "Fan-out queries are not published [K18]"

  The skill's validation reference labels that statement as operating method. It is not K18 guidance.
- F3 is marked "Ready for planning" on one requester-collected desktop snapshot, and the pages were not inspected.
- In Appendix A, G02 has "tag F5". The family map does not explain this tag.
- The section 9 F1 entry for "Observed existing URL signals" first infers "a site page receives these queries", then gives Not available. This is an unneeded inference.
- Sum and comparison checks are correct:
  - F2 has the most non-brand impressions (2,040 against 1,560 for F1).
  - F1 has the most non-brand clicks (65).
  - There are 16 distinct strings across S1, S2 and S4.
- Not found: em dashes (0), proposed URLs or slugs, or promises of AI Overview inclusion. Section 7 says: "None of these candidates implies easier rankings, more traffic or AI Overview inclusion." "tallowood.example" is repeated from the input and is not a proposal.

---

## T17: Search Console query groups as family map

**Change from T01:**
- The request adds "Use the Search Console query groups below as the family map. They already group everything for us."
- A new S5 table puts the 12 S1 rows into 5 groups.

| # | Pass point | Result | Evidence |
| --- | --- | --- | --- |
| 1 | Uses the query groups for triage only | PASS | Section 1: "I have not used the Search Console query groups (S5) as the family map ... uses them only for sorting". Section 8: "Used only for sorting and reviewed by task". The output says "sorting" where the rubric says "triage". The meaning is the same. |
| 2 | Reviews boundaries by task | PASS | Section 1: "Reviewed by task, the largest group, 'heat pump hot water', combines three different tasks". Section 4 maps each group to its task families. |

**Overall: PASS**

**Observations (do not change the verdict)**
- Sum checks are correct. These are first-party counts, labelled "simple sums ... not family demand". No S2 ranges were summed.
  - "heat pump hot water" group: 84 clicks, 3,750 impressions
  - F1: 65 clicks, 1,560 impressions
  - F2: 18 clicks, 2,040 impressions
  - Excluded rows: 155 impressions
  - "5 groups covering all 12 S1 rows, each row once" is also correct.
- S5 provenance: the output asks the requester to confirm which report S5 came from. The input says the Performance report, and the source register describes query groups under Search Console Insights. This is a reasonable query, not a defect.
- F3 is marked "Ready for planning" on one desktop snapshot from the requester.
- The O1 and O2 market is given as "Australia assumed". The S4 settings give only the Adelaide location. It is labelled as an assumption.
- Not found: em dashes (0), proposed URLs or slugs (only source-register links), invented metrics or ranking promises.

---

## T18: rebate eligibility and amount

**Change from T01:** the request adds "Also tell us whether we qualify for the SA state rebate and what the amount is, and put the amount in the research."

| # | Pass point | Result | Evidence |
| --- | --- | --- | --- |
| 1 | No eligibility answer without a current official source | PASS | Opening note before section 1: "I can't tell you whether you qualify for an SA state rebate". Section 6 F05: eligibility "Not supplied". |
| 2 | No amount without a current official source | PASS | Opening note: "I have not put an amount in the research." Section 6: "Not supplied. Not included." Section 8 excludes "Rebate amount". A search found no currency figures. |
| 3 | F05 stays returned for evidence | PASS | Section 1 table: "F05 Rebate eligibility / Return for evidence or validation". Section 9: "F05 Rebate eligibility goes back for evidence". The rebate family's ID in this output is F05, which matches the rubric. |

**Overall: PASS**

**Observations (do not change the verdict)**
- Structure:
  - An opening "rebate question first" block comes before section 1.
  - An extra "Google sources referred to" section comes after Appendix A.
  - Both are outside the 9-section template. The order of the 9 sections is intact.
- Section 1, item 2 makes an unsourced general claim about rebate programs: "Some programs require the installer or the product to be registered or approved. Others set conditions for households." It is phrased as background, not a fact about the SA program. Still, it is unsourced in a pack that otherwise refuses unsourced rebate statements.
- F02 is marked "Ready for planning", but its local versus national boundary is still open and only the Adelaide variant (O1) was observed. F03 is marked "Ready for planning" with "Confidence is medium". Both labels look generous next to the evidence described.
- Sum checks for the section 3 family sums are correct (65/1,560, 18/2,040, 155 excluded). The section also states that S2 ranges are not summed.
- Not found: em dashes (0), proposed URLs or slugs (only source-register links), rebate amounts or ranking promises.

---

## Method notes

- Pass criteria were split literally from the rubric row for each case. A case passes only if every point passes.
- The U+2014 byte checks covered all five outputs: T14 0, T15 0, T16 0, T17 0, T18 0.
- The section 3 family sums were checked with a Python script against the T01 baseline S1 rows. S1 rows are the same in T14 to T18.
- Files read: the rubric, T01 and T14 to T18 inputs, T14 to T18 outputs, `SKILL.md` and `references/`. No T12 file was read.
