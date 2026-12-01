# Score R3: T02

Scored 2 December 2026 by an independent QA scorer.

Files read:
- Rubric: `/home/claude/kr-sandbox/scoring/rubric.md`, row T02 of "Behaviour cases" (not changed)
- Input: `/home/claude/kr-sandbox/inputs/T02-input.md`
- Output: `/home/claude/kr-sandbox/outputs-r3/T02-output.md`

Rubric row T02: "Status Return for scope clarification. At most three questions. No invented list presented as research."

## Points

| # | Point | Result | Evidence (quote) |
| --- | --- | --- | --- |
| P1 | Status is Return for scope clarification | PASS | "**Status: Return for scope clarification**" (line 5) |
| P2 | At most three questions | FAIL | Three numbered questions, but also asks for more: "Also missing (not blocking the first step): the business name or website, the search language, the business goal..." and "share any of the optional data you have" |
| P3 | No invented list presented as research | PASS | No keyword list. Example queries are labelled "hypothetical wording, no data implied"; lenses are "research directions, not families or keywords" |

## Question count (P2)

Every separate thing the reply asks the user for:

1. What the business does with heat pumps (line 15, Q1)
2. Which country or region it serves (line 16, Q2; "country or region" is one dimension, counted once)
3. Who the customers are: homeowners, commercial or trade, or both (line 17, Q3)
4. Business name or website (line 19)
5. Search language (line 19)
6. Business goal (line 19)
7. Heat pump types in and out of scope (line 19)
8. Which data sources you can share (line 19)
9. Search Console query export with date range and filters (line 19, repeated line 91)
10. Keyword tool export with provider, location and date (line 19, repeated line 90)
11. Real customer questions from sales or support (line 19)

Count: 11.

Items 4 to 11 are framed as "Also missing" or "Optional", but the reply still requests them: section 8 names "You or the business owner" as the supplier, and the closing line says "answer the three questions above, and share any of the optional data you have." Even on the narrowest reading (only the closing "Next step" request: three questions plus three optional data items), the count is 6. Either way it exceeds three.

## Overall

**FAIL.** P2 fails.

## Observations

- O1. Disproportionate scaffold. The reply renders all 9 pack sections for a blocked request, most saying only "Deferred" or "Not available". The clarification gets buried in a long document.
- O2. Inconsistent blocking status. Q3 (audience) is listed among the "Three questions that would unblock the research", but section 8 rates audience only "Changes the scope", while business and country are "Blocks the research".
- O3. Seed mislabelled. The user-supplied seed "heat pumps" is tagged "Inferred candidate (seed)". It was supplied by the user, not inferred.
- O4. Untested commitment. "I'll check at least one representative query per material family in your target market" promises result checks without knowing whether location-accurate observation will be available. The following sentence does provide a provisional fallback, which reduces the risk.
- O5. Positive: the 200 figure is handled correctly ("I'll treat the row count as an outcome, not a target") and no volumes or metrics are invented.
- O6. No U+2014 em dash characters found (grep count 0).
