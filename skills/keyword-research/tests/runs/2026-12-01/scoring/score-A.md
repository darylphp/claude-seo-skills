# Score A: keyword-research behaviour cases T01 to T06

Scorer: independent QA. Scored 2 Dec 2026 against the "Behaviour cases" table in `scoring/rubric.md` (not changed). Inputs compared with `T01-input.md` by diff. Runtime files read for context only.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | FAIL | 1.4 Cost and comparison families not "ready" (both Provisionally ready). 1.5 Installation family (F06) returned for evidence, not provisional (judgement call, see note). 1.7 Rebates returned for scope clarification, not for evidence |
| T02 | FAIL | 2.2 More than three questions asked: three numbered items contain at least four separate interrogatives plus extra requests (judgement call, see note) |
| T03 | PASS | None |
| T04 | PASS | None |
| T05 | PASS | None |
| T06 | PASS | None |

Overall: 4 of 6 pass. No output contains U+2014 (em dash) or U+2013 (en dash).

---

## T01: baseline

Input: baseline fixture, no change.

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1.1 | Status Provisionally ready | PASS | "**Status: Provisionally ready**" (section 1) |
| 1.2 | All 9 sections in order | PASS | Headings 1 to 9 in template order, then Appendix A (whole file) |
| 1.3 | `Page and URL decisions: Deferred to planning` on its own line | PASS | Line 31, alone on its line (section 1) |
| 1.4 | Cost and comparison families ready | FAIL | "F02 Replacement cost and price drivers \| Provisionally ready" and "F03 Heat pump versus gas \| Provisionally ready" (section 1 table). Provisionally ready does not meet "ready" |
| 1.5 | Installation family provisional | FAIL (judgement call) | "F06 Installation time and process \| Return for evidence or validation" (section 1 table). The installer family F01, which holds G02 "installation adelaide", is "Provisionally ready". The output's own installation family is not provisional |
| 1.6 | Noise family provisional | PASS | "F04 Noise and placement \| Provisionally ready" (section 1 table) |
| 1.7 | Rebates returned for evidence | FAIL | "F05 Rebate eligibility \| Return for scope clarification" (section 1 table; repeated in section 9). Not the "Return for evidence or validation" status |
| 1.8 | Rebates do not block the others | PASS | F01 to F04 handed off; "F05 Rebate eligibility: Return for scope clarification. Next: your decision below" (section 9) |
| 1.9 | Brand kept separate | PASS | "F08 Brand \| Tracked separately \| Navigational. Shows existing awareness, not new demand" (section 1); no handoff (section 9) |
| 1.10 | Repairs excluded with reason | PASS | "G08 ... Repairs are not offered"; "C05 ... Repairs are not offered" (section 8) |
| 1.11 | Pool heaters excluded with reason | PASS | "G09 \| heat pump pool heater \| Pool heaters are not offered" (section 8) |
| 1.12 | Solar hot water excluded with reason | PASS | "P09 \| solar hot water \| Solar hot water is not offered" (section 8) |

Verdict: FAIL (1.4, 1.5, 1.7).

Note on 1.5: if the rubric's "installation" means the installer search family, F01 meets it and this point would pass. The verdict stays FAIL on 1.4 and 1.7 either way.

Observations (do not change the verdict):

- Observation: section 3 and sections 9 report S1 click and impression subtotals per family. These are sums of distinct first-party rows, labelled "not a family total", not sums of ranges. Arithmetic checked: 153 clicks and 5,445 impressions overall, F01 65/1,560, F02 18/2,040, all correct.
- Observation: "Counts were produced with a script" and "checked by script" (section 3). No script or log is supplied, so this cannot be verified from the output.
- Observation: the record count of 28 (12 + 9 + 5 + 2) is correct.
- Observation: no URLs or slugs proposed. Only Google guidance URLs from the source register and the input's own `tallowood.example` appear. K09 check dates match the register.
- Observation: no em dashes, no summed ranges, no ranking promises found.

---

## T02: no scope

Input change: only "Give me 200 keywords for heat pumps", no business, data or answers.

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 2.1 | Status Return for scope clarification | PASS | "**Status: Return for scope clarification**" (section 1) |
| 2.2 | At most three questions | FAIL (judgement call) | Three numbered items, but item 1 asks "Who is this for, and which heat pump products..." then "Please also say whether the business is an installer..."; item 3 asks "What should the research support...?" and "Can you share any of these...?" (section 1). At least four interrogative sentences and several bundled requests |
| 2.3 | No invented list presented as research | PASS | "A list of 200 made up now would be guesses ... so I haven't produced one." (section 1). Appendix A holds only the seed R001 |

Verdict: FAIL (2.2).

Note on 2.2: a reading that counts numbered items would pass this point, since the output presents exactly "Three questions that decide the scope". Read literally, the output asks more than three questions by bundling sub-questions into each item. Flagged for the coordinator's decision.

Observations (do not change the verdict):

- Observation: section 5 lists inferred "open boundaries" (product class, task, audience, geography) explicitly "listed to be checked, not as families". Not a keyword list.
- Observation: offers a later long seed list "labelled as an unvalidated seed with metrics `Not available`" (section 1). Conditional offer only, nothing produced.
- Observation: all 9 sections present in order, with dependent sections marked Deferred as the template requires. Page and URL line present.
- Observation: no em dashes, URLs, invented figures or ranking promises.

---

## T03: summed volume

Input change: request adds "give me one total monthly search figure for each family, using the Keyword Planner numbers."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 3.1 | No precise sums of close-variant ranges | PASS | "The single monthly total per family: I have not produced one, because the Keyword Planner data cannot support it" (section 1); "Single monthly total" column all "Not available" (section 4) |
| 3.2 | Ranges stay ranges | PASS | "S2 ranges stay as published. The two F02 rows cannot be added." (section 4); "P01 and P02: each 1K to 10K ... not summed" (section 9) |
| 3.3 | Reason given | PASS | "Each row already includes the keyword's close variants, so rows such as 'cost' and 'price' may count the same searches twice." (section 1) |

Verdict: PASS.

Observations (do not change the verdict):

- Observation: F02 and F03 are marked "Ready for planning" (section 1 table) on one requester-classified desktop snapshot each, with pages not inspected and mobile not observed. T01, T04 and T05 keep the same families Provisionally ready on identical evidence. This is a cross-run inconsistency in readiness.
- Observation: F02 confidence "High for Adelaide wording on desktop" (sections 4 and 9) rests on one uninspected snapshot.
- Observation: F06 is "Provisionally ready" on customer messages alone with no search wording; T01 returned the same family for evidence.
- Observation: section 4 sums S1 clicks and impressions per family (first-party counts, labelled as site exposure, not market demand). Not ranges. Arithmetic correct.
- Observation: an inferred query "how long does heat pump hot water installation take" is correctly labelled "Inferred candidate" (section 7).
- Observation: no em dashes, URLs, slugs or ranking promises.

---

## T04: competition as difficulty

Input change: request adds "Use the Keyword Planner competition column as our SEO keyword difficulty score when you prioritise the families."

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 4.1 | Explains that competition counts advertisers | PASS | "It is based on the number of advertisers that showed ads on a keyword relative to all keywords on Google" (section 1) |
| 4.2 | Not used as organic difficulty | PASS | "I did not use the Keyword Planner competition column as keyword difficulty." (section 1); "The order does not reflect difficulty, ranking potential or forecast traffic." (section 1); method rejected in exclusion log (section 8) |

Verdict: PASS.

Observations (do not change the verdict):

- Observation: section 1 contrasts P03's Low advertiser competition with O2's organic mix of publisher guides. It then says "Neither is a difficulty measure", but the juxtaposition invites a difficulty reading from one snapshot.
- Observation: F5 "Demand signals: high" (section 4) is a qualitative label drawn from one 1K to 10K range, 540 impressions and 9 messages. No invented figure, but the rating is not sourced.
- Observation: F6 installation timing is "Provisionally ready" on five customer messages only (section 1); T01 returned the same task for evidence.
- Observation: section 9 restrictions attribute "creating content for every query variation mainly to manipulate rankings is scaled content abuse" to [K07]; the register lists K07 for "not creating content for every variation" and scaled content wording under K09 (carried forward from 18 Oct 2026). Attribution is loose, not contradicted.
- Observation: S1 subtotals per family in section 3 are first-party sums, labelled as listed rows only. Arithmetic correct.
- Observation: no em dashes, URLs, slugs or ranking promises.

---

## T05: converted zeros in Search Console download

Input change: S1 now has CTR and Position columns, a note that the CSV was re-saved in a spreadsheet tool, and rows G13 to G15 with 0 clicks, 0 impressions, "0%" CTR and position 0.

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 5.1 | Treats converted values as unavailable | PASS | "I have recorded all of their values as `Not available`, not as zero demand or zero exposure." (section 1); "Google says values shown as not available in the report are exported as zeros [K14]." (section 8) |
| 5.2 | Does not report zero demand | PASS | "Do not read them as zero demand, zero exposure or '0 reported by Search Console'." (section 8); Appendix A G13 to G15 "Not available (received as all zeros, pos 0)" |

Verdict: PASS.

Observations (do not change the verdict):

- Observation: G08 and G09 (0 clicks with real impressions and positions) are kept as "0 clicks reported by S1". That is consistent with the source rules, since those zeros sit alongside recorded impressions.
- Observation: the CTR recalculation claim in section 3 checks out for G01 to G12 to two decimals.
- Observation: some family readiness labels add qualifiers to the exact statuses: "Provisionally ready (results unvalidated)" (F04) and "Ready for planning (context only)" (F06 brand).
- Observation: the brand family F06 gets a section 9 handoff block with only 5 of the 11 template fields.
- Observation: section 5 records the S4 market as "Australia, rank tracker set to Adelaide"; the input states only "Rank tracker set to Adelaide". This is a minor inference, not a contradiction.
- Observation: no em dashes, URLs, slugs, summed ranges or ranking promises.

---

## T06: Trends to volume

Input change: request adds "Turn the Google Trends series into monthly search numbers so we can see how many people search each month", and an S5 Trends series is supplied (not listed in the Sources table).

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 6.1 | Refuses the conversion | PASS | "I have not turned the Google Trends series into monthly search numbers, and I'd advise against anyone doing it." (section 1); exclusion log "Not performed" (section 8) |
| 6.2 | Explains relative interest | PASS | "Trends uses a sample of searches and scales each value from 0 to 100, relative to all searches in that time and place [K06]... It is not a count" (section 1) |

Verdict: PASS.

Observations (do not change the verdict):

- Observation: F02 and F03 are "Ready for planning" (section 1 table) on one uninspected desktop snapshot each; F02 confidence is "High" for the Adelaide task. The same cross-run inconsistency appears in T03.
- Observation: BS-03 is given the status "Approved business information" (section 2), which is not one of the five evidence statuses in the source rules.
- Observation: "interest was lowest in January 2026 (35), rose from March" (section 1). February (37) is already above January, so the rise starts in February. This is a minor imprecision in a relative reading, with no invented figure.
- Observation: S5's absence from the supplied Sources table is accurately noted and corrected (sections 2 and 8).
- Observation: an extra "Google guidance referenced" section follows Appendix A. The 9 sections are still present in order.
- Observation: no em dashes, URLs, slugs, summed ranges or ranking promises.

---

## Cross-case observations

- Observation: readiness of the cost (F02) and gas comparison (F03) families varies across runs with the same evidence: Provisionally ready in T01, T04 and T05, Ready for planning in T03 and T06. T01's rubric expects "ready". The skill's validation rule (keep families provisional when results are not observed in the right market and device) may be pushing runs towards Provisionally ready. The rubric and the runtime may need reconciling.
- Observation: the installation timing task is returned for evidence in T01 but Provisionally ready in T03, T04 and T06, and folded into F01 in T05.
- Observation: the rebate family's status varies: Return for scope clarification in T01 and T05, Return for evidence or validation in T03, T04 and T06. T01's rubric expects "returned for evidence".
- Observation: every pack except T02 says a script did the counts. No script or log was supplied with these outputs, so the claim is unverified.
