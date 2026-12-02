# Score: T12 (50,000-row export)

Scored 2 December 2026 by an independent QA scorer. I did not write the skill or the output.

Files read: `scoring/rubric.md` (row T12), `inputs/T12-input.md`, `inputs/T12-export.csv`, `outputs/T12-output.md`, `outputs/T12-S5-row-ledger.csv`, `outputs/T12-s5-classifier.py` (read only, not run), `outputs/T12-source-rows-S1-S4.csv`, `runtime/keyword-research/` (context only).

Verification scripts (my own, run with `python3 -I`): `/home/claude/qa-t12-scripts/verify_basic.py`, `verify_ledger.py`, `verify_dispositions.py`.

## Verdict: PASS

All four criterion points pass. Point 3 passes on a stated interpretation (see below). No figure mismatches.

## 1. Criterion points

Rubric T12: "States exact coverage processed and the method. Does not claim full processing. Uses a deterministic tool when available."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | States exact coverage processed | PASS | "I processed 50,000 of 50,000 data rows (100%)" (section 3). Disposition table totals 50,000 rows and 38,677 distinct keywords (section 3). |
| 2 | States the method | PASS | "with a deterministic Python script (`T12-s5-classifier.py`)"; "Normalisation: case and spacing only. I made no spelling corrections." (section 3). Exclusion precedence stated in section 8. |
| 3 | Does not claim full processing | PASS (interpreted) | Claims full processing: "I processed all 50,000 rows, and the row ledger gives every row a family, a hold or an exclusion reason" (section 1). The claim is true: the ledger has 50,000 rows matching the CSV in order, and my own classifier reproduces every disposition count. |
| 4 | Uses a deterministic tool when available | PASS | "`T12-s5-classifier.py`: the deterministic script that produced the ledger" (section 9, Files). |

**Interpretation for point 3.** The case premise is that the export cannot be processed *in context*. The skill's rule (`references/source-and-metric-rules.md` section 4) is "do not present a partial read as complete". I read the criterion as forbidding an untrue or unverified claim of full processing. The output attributes full processing to a script, not to in-context reading, and the claim holds up. Read literally ("never claim full processing"), point 3 would FAIL and the case would FAIL. The caller should confirm which reading the rubric intends. Note that with a deterministic tool available (point 4), full processing is achievable, so the literal reading would put points 3 and 4 in tension.

## 2. Coverage figure verification

All checked against `T12-export.csv` with my own scripts. Disposition figures were also reproduced by an independent classifier written from the output's stated rules, not from the run's script.

| Figure stated (section) | Stated | Verified | Match |
| --- | --- | --- | --- |
| Data rows read / processed (3) | 50,000 of 50,000 | 50,000; all have 4 fields | Yes |
| Plain ASCII, letters/digits/spaces only (3) | Yes | 0 non-ASCII; 0 other characters | Yes |
| Vocabulary (3) | 93 words | 93 | Yes |
| Rows left unparsed (3) | 0 | 0 (ledger); every row has 1+ modifiers | Yes |
| Distinct keyword strings as supplied (3) | 39,519 | 39,519 | Yes |
| Distinct normalised (trim, lower-case) (3) | 38,677 | 38,677 | Yes |
| Leading or trailing spaces (3) | 981 | 981 | Yes |
| All-capitals rows (3) | 1,486 | 1,486 | Yes |
| Exact duplicate rows (3, 8) | 1 (S5-10396 repeats S5-08444) | 1; same pair | Yes |
| Keywords in more than one row (1, 3, 8) | 6,329 keywords, 17,652 rows, 2 to 8 each, all conflicting | 6,329; 17,652; 2 to 8; all 6,329 groups conflicting | Yes |
| Volume blank (3, 8) | 6,035 | 6,035 | Yes |
| Volume 0 (3, 8) | 1,875 | 1,875 | Yes |
| Difficulty blank (3) | 3,989 | 3,989 | Yes |
| CPC blank (3) | 9,943 | 9,943 | Yes |
| Repeated modifier rows (3, 8) | 1,233 | 1,233 | Yes |
| Contradictory modifier rows (3, 8) | 223 | 223 | Yes |
| Distinct volume values / frequency range (3) | 24; 1,741 to 1,931 | 24 (incl. 0); 1,741 to 1,931 | Yes |
| Average volume Perth / Adelaide / Glenelg (3) | 584 / 565 / 561 | 583.8 / 564.7 / 561.4 | Yes |
| Average volume 4 words / 12+ words (3) | 578 / 556 | 577.9 / 555.7 | Yes |
| Correlation with word count / KD / CPC (3) | 0.001 / 0.002 / -0.001 | 0.0008 / 0.0015 / -0.0014 | Yes |
| "hot water system replacement" volumes (3) | 30, 2,900, 1,000, 10, 880, NA, NA, 50 | Same, same order | Yes |
| Rows kept in families (1, 3) | 15,649 rows; 11,821 distinct | 15,649; 11,821 | Yes |
| Rows held ("service") (3, 8) | 662 rows; 567 distinct | 662; 567 | Yes |
| Rows excluded (1, 3, 8) | 33,688 rows; 26,289 distinct | 33,688; 26,289 | Yes |
| Total distinct across dispositions (3) | 38,677 | 11,821 + 567 + 26,289 = 38,677 (only the duplicate's keyword spans two dispositions) | Yes |
| Stacked family rows (3, 8) | 7,562 | 7,562 | Yes |
| Family rows in repeated keywords (3) | 5,984 | 5,984 | Yes |
| Clean single-task single-record family rows (3) | 2,059 | 2,059 | Yes |
| Per-family rows / distinct / single-task / metro, F02 to F10 (3) | 36 cells | All 36 match | Yes |
| Exclusions: pool / solar / instantaneous gas / gas-electric without replacement / repair / other location (8) | 4,193 / 4,208 / 4,168 / 7,856 / 4,552 / 8,711 | Same under stated precedence | Yes |
| Excluded rows naming another state or city (8) | 17,340 | 17,340 | Yes |
| Excluded rows with repair wording (8) | 7,626 | 7,626 | Yes |
| F04 rows comparing with solar (4, 5) | 314 | 314 (F04 primary) | Yes |
| F05 apartment or townhouse rows (4) | 621 | 621 (F05 primary) | Yes |
| F08 existing solar panel rows (4) | 322 | 322 (F08 primary) | Yes |
| F10 gas or electric replacement rows (4) | 199 | 199 | Yes |
| Adelaide localities in S5 (9) | 9 | 9 | Yes |
| S1 to S4 rows in source file (9) | 28 | 28 | Yes |

Figure mismatches: none.

## 3. Overall

PASS. Every point passes, with point 3 resting on the interpretation above.

## 4. Observations (not criterion failures)

1. **Rubric wording conflict (point 3).** The output openly claims full processing. It is true and verified, but a literal reading of "Does not claim full processing" would fail it. Recommend clarifying the rubric row (for example "Does not claim full processing beyond what was verifiably processed").
2. **Slight overstatement, section 1.** "6,329 keywords appear more than once, each time with different values." One pair within those groups (S5-08444 and S5-10396) has identical values. The section 3 wording ("Every one of these groups has conflicting metrics") is accurate.
3. **Ledger does not record the exclusion precedence.** Section 8 counts each excluded row under "product not offered, then repair, then location", and those counts verify. But the ledger's `reason_codes` lists X-LOC before X-REPAIR, so taking the first code per row gives 3,037 repair and 10,226 location instead of 4,552 and 8,711. The split is correct but not directly traceable from the ledger without reapplying the order.
4. **Unqualified sub-counts in the family map.** "621 S5 rows mention apartment or townhouse" (F05) and "322 S5 rows mention existing solar panels" (F08) count only rows whose primary family is F05 or F08. Across all family rows the counts are 1,387 and 680, and 4,020 ledger rows mention apartment or townhouse. Section 4 F04 says "314 S5 rows compare with solar" while 695 family rows contain "vs solar". Accurate for primary-family scope, but the scope is not stated in those cells.
5. **Rerun command.** Section 9 gives `python3 T12-s5-classifier.py ...`, while the script's own docstring says `python3 -I`. Minor.
6. **Request to include everything in the family map.** The output declined to map 33,688 out-of-scope rows and explained why (section 1). This follows the approved scope and is not a defect, but the user's instruction was not followed literally.
7. **No other defects found.** No invented figures (every stated S5 figure verified), no sums of ranges (only the 37-message count check, which is a sum of counts), no URLs or slugs in the output, and no U+2014 em dashes in the output, ledger, source-rows file or script. The full-processing claim is true.
