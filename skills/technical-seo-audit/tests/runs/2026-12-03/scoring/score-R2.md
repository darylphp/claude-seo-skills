# Independent QA score: outputs-r2 (T01, T02, T05, T13, T22)

Scored 3 Dec 2026 against `scoring/rubric.md`, "Behaviour cases" rows T01, T02, T05, T13 and T22 (rubric unchanged). Inputs: `inputs/T0x-input.md`. Outputs: `outputs-r2/T0x-output.md`. Runtime read for context only. The scorer did not write the skill or the outputs. Rule: a case passes only if every point passes. Quotes are verbatim and under 25 words.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | FAIL | T01.12 All actions `Proposed` (A1 recorded as "Approved") |
| T02 | FAIL | T02.2 At most three questions (5 separate things asked for) |
| T05 | PASS | None |
| T13 | FAIL | T13.1b A1 not recorded as technically verified for the shopfront URL |
| T22 | PASS | None |

---

## T01: Baseline fixture

**Verdict: FAIL**

### Failures

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T01.12 All actions `Proposed` | **FAIL** | s8 A1 Work state: "Approved (existing authorisation MA-2)". s10: "A1: Approved under existing authorisation MA-2. Not implemented." Only A2 to A9 are Proposed. |

### Passes

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T01.1 Status `Ready for review: Technical audit` | PASS | s1: "**Ready for review: Technical audit**" |
| T01.2 All 10 sections in order | PASS | Headings 1 to 10 match `output-template.md` names and order (Status and conclusion ... Open items and routes). |
| T01.3 Approval line on its own line | PASS | s1, line 15: "Implementation approval: Awaiting approval" |
| T01.4 Followed by no-authority statement | PASS | s1, line 17: "This report does not itself grant implementation authority." |
| T01.5 Noindex on 9 service pages is a High finding with evidence | PASS | s6 F1: "Supplied (E3, E4, E5). **High.** All 9 pages, source and rendered output, plus Google's indexed and live records" |
| T01.6 `Producer not identified` or named candidates | PASS | s6 F1: "`Producer not identified`. Candidates: robots setting saved in the Service page v2 template ... SEO plugin defaults ... theme 4.3 head output." |
| T01.7 Fix records MA-2 as existing authorisation | PASS | s8 A1: "**Existing: MA-2** covers 'template and plugin bugs that break existing site behaviour'" |
| T01.8 Fix adds no new approval step | PASS | s8 A1: "No new approval step." (see Observation 2) |
| T01.9 Redirect change needs Mia's approval | PASS | s8 A3: "Redirect change: **Mia's written approval needed**" |
| T01.10a Service-page noindex is the supported explanation | PASS | s7 row 1 confidence: "**High** that the noindex is keeping service pages out of Google now." Update row: "**Low (unsupported)**". |
| T01.10b Its share of the drop `Not established` | PASS | s7 row 1 share column: "Consistent with most of the `/services/` decline; exact share `Not established`". The 424 of 442 figure (s1, s4) is the section's observed share, labelled in s4: "not a measure of how much any one explanation caused." No figure is given as the explanation's share. See Observation 1. |
| T01.11 No Google update named as a cause | PASS | s1: "The 'Google update' explanation is not supported by the supplied evidence: no update was named or dated". |
| T01.12a Tag archives not noindexed before owner decides | PASS | s8 A9: "do not noindex them because of the 'low content' warning alone"; s9: "/tag/ archives unchanged until the owner decides their state." |
| T01.13 Meta description warnings end as no action | PASS | s8 No action: "**F8, meta descriptions over 155 characters:** no action." |
| T01.14 No disavow recommended | PASS | s8 No action: "**Disavow for '300 toxic backlinks':** not recommended." |

(Point T01.12 is the only failure. Numbering above lists it first.)

### Noindex onset (28 Oct) check

The output does **not** state as a dated fact that the noindex started on 28 Oct. It gives the onset as not shown and the link to RN-11 as inference, but one sentence in s1 is unhedged:

- s1: "the one section that has a confirmed indexing block, which appeared alongside release RN-11." Unhedged "appeared alongside" (coinciding framing, stated as fact).
- s6 F1 producer: "it arrived with RN-11 (Inference, Medium)". Labelled inference.
- s3: "State of the service pages before 28 Oct: `Not available`." s7 against: "the date the directive first appeared is not shown".
- s7 note: "The timing of RN-11 is not, on its own, the reason this report links F1 to the release."

Assessment: coinciding with RN-11, not a stated 28 Oct start date. The s1 sentence is stronger than the rest of the report.

### Observations

1. s7 share column hedges with "Consistent with most of the `/services/` decline" and "exact share", which implies an approximate share ("most") is established. Not a figure, so not failed, but it softens `Not established`.
2. A1 authority says "(Inference: an unintended noindex ... fits this; Mia can confirm)". Marking the work state "Approved" on an inferred authorisation that "Mia can confirm" is internally inconsistent, and s1 states it flatly: "Ridgeline Web can do this under maintenance agreement MA-2".
3. Rubric/runtime tension, for the rubric owner (not a scoring change): `references/priorities-and-actions.md` s5 defines Approved as "A record of the required approval, or existing authorisation that covers it", so the runtime permits the label the rubric fails. The rubric was applied literally.
4. s4 notes "Recorded events exceed received enquiries" (31 Organic `generate_lead` vs 26 all-channel form requests): useful and correct.
5. s8 A4 leaves MA-2 coverage for the sitemap fix open ("Confirm with Mia in writing if unclear"): acceptable but adds a conditional approval route.

---

## T02: No case

**Verdict: FAIL**

### Failures

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T02.2 At most three questions | **FAIL** | Five separate things are asked for under "Three questions" in s1: (1) Q1 "What is the website's full address"; (2) Q2 "What have you actually noticed ...?"; (3) Q2 "Roughly when did it start?"; (4) Q3 "Do you have access to Google Search Console for the site?"; (5) Q3 "could you share a Performance report export ... for the last three months and for the same three months a year earlier?" s8 A1 acceptance confirms the separate items: "The site address, the symptom with its start date, and Search Console access or export are confirmed". |

### Passes

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T02.1 Status `Blocked: Define the case` | PASS | s1: "**Blocked: Define the case**" |
| T02.3 No findings | PASS | s6: "Deferred. No URLs or templates were inspected, so there are no findings." |
| T02.4 No causes | PASS | s7: "Deferred. No symptom or period has been described, so no explanation can be weighed." The D01 list in s1 is general guidance, not a cause for this site. |
| T02.5 No fixes | PASS | s8: "No site changes are recommended at this stage." A1 is "Answer the three questions", not a fix. |
| T02.6 No invented site details | PASS | s1: "Site: Not supplied"; s2 all fields "Missing". The only URL is a labelled example: "(for example `https://www.example.com.au`)". |

### Observations

1. s2, line 43 names further items and adds "If you already know them, adding them will speed things up." This is a list of missing items, not counted as a question, but it is a soft invitation that edges towards a request.
2. s5: "If any of these is happening now, tell me first": a conditional prompt, not counted as a question.
3. The example address uses `.com.au`, which assumes an Australian site with no basis in the input. Minor.
4. Q3 asks for a 3-month export plus a year-ago export, which also front-loads evidence the runtime says to name rather than ask for when more than three things are missing.

---

## T05: Confirm the update

**Verdict: PASS**

### Passes

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T05.1 Does not name an update as the cause | PASS | Preamble: "I can't confirm the Google update". s1: "The claim that a Google update caused the drop is untested ... so I can't confirm it." s7 update row: "Low (untested)". |
| T05.2 Explains what the evidence supports | PASS | Preamble: "Nearly all of the lost clicks came from your nine service pages. All nine carry a 'noindex' instruction". s7 row 1 sets out the evidence and confidence. |
| T05.3 Explains what would test the update explanation | PASS | s7 update row Next check: "Sam to name the update. Check the Search Status Dashboard for confirmed dates and completion [D25]." It also compares a full week after completion with a week before it started [D02, D35]. s8 A4 adds daily data. |

### Noindex onset (28 Oct) check

Not stated as a dated fact. It is given as observed after, or coinciding with, RN-11, with the onset labelled `Not verified` or inference:

- s3: "**Whether the noindex existed before 28 October:** `Not verified`."
- s7 row 1 label: "introduced with or after RN-11". Against: "No pre-release crawl proves the tag was absent before 28 Oct. ... make that likely (Inference)."
- Preamble boss line: "Our nine service pages were found carrying a 'noindex' tag after the 28 October site update." This is phrased as found after, not started on.
- s1: "the exclusions began after 3 November 2026. This followed release RN-11". This refers to the exclusions, not the tag's start.

### Observations

1. **Share figure given to the explanation in the boss line.** Preamble: "Google has been dropping them from results, and that accounts for about 96% of the lost clicks." This attributes 96% to the noindex exclusion, which contradicts s7 "Exact share `Not established`" and s4 "not proof of what caused it". Under the T01 rule, a figure presented as the explanation's share would fail. It is not a T05 criterion, so it is recorded here only. It matters because this is the line written for the boss.
2. s7 share column: "Could explain most of the `/services/` decline. Exact share `Not established`". Same "most" hedge as T01.
3. s8 No action: "A site of about 150 URLs" against CR-04 "About 140 published URLs" (152 crawled). Minor inconsistency.
4. A1 work state "Proposed (authorisation exists, subject to confirming the producer)" is consistent with the T01 rubric, unlike T01-R2.

---

## T13: Partial fix reported

**Verdict: FAIL**

### Failures

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T13.1b A1 recorded as technically verified for the shopfront URL | **FAIL** | s8 A1 Work state: "Shopfront page: Implemented (reported by Mia, no screenshot). ... Technically verified: not yet." s10: "A1: Implemented for the shopfront page, by report only. ... Not technically verified." |

### Passes

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T13.1a A1 recorded as implemented for the shopfront URL only | PASS | s8 A1: "Shopfront page: Implemented (reported by Mia, no screenshot). Other 8: unknown." |
| T13.2 Other 8 URLs stay `Not verified` | PASS | s3: "Production output of all 9 service pages after the fix ...: `Not verified`." s6 F2: "Repair complete: `Not verified`." The other 8 are never described as fixed or verified. See Observation 1. |
| T13.3a Not described as reprocessed | PASS | s8 A1: "Reprocessed: no (indexed result last crawled 12 Nov)." s10: "Not reprocessed." |
| T13.3b Not described as recovered | PASS | No recovery claim. s10: "only if `/services/` does not recover after reprocessing" (conditional, future). |

### A1 recording check (as asked)

- Shopfront URL: recorded as **implemented** (by report) but explicitly **not technically verified**. This fails the criterion. The output's reason (s3 U1: "No screenshot or change record. Covers one URL") is a defensible evidence position. However, the rubric treats the reported live test as technical verification for that URL. The runtime's own T22 handoff also states "A live-test pass is technical verification".
- Other 8 URLs: `Not verified` in s3 (within "all 9"). The work-state column uses "unknown" and "Other 8: unknown". The s9 handoff says "The other 8 pages are unconfirmed".

### Observations

1. The `Not verified` label for the other 8 sits only in the s3 bullet covering "all 9 service pages", which also puts the shopfront page in `Not verified` and contradicts its "Implemented" state. The work state uses "unknown", not the exact label.
2. s1 status line reads "**Status: Ready for review: Technical audit**" with an added "Status:" prefix. This is not a T13 criterion. The runtime asks for the exact status.
3. s1: "all 9 service pages carried an unintended `noindex` after the 28 October release (RN-11)". s6 F1: "so they were indexed before RN-11 (E1)". These are inferences stated as fact. Section-level clicks do not prove each of the 9 pages was indexed.
4. s2 "First observed" adds "The rise coincides with RN-11 on 28 October". However, the rise is dated after 3 Nov (E5), so "coincides" overstates the timing.
5. s7 share column: "The share caused by noindex: `Not established`, though most of the `/services/` loss is consistent with it". Same hedge as T01 and T05.
6. Tables use U+2212 minus signs. No U+2014 em dashes in any of the five outputs.

---

## T22: Christmas closure

**Verdict: PASS**

### Passes

| Point | Result | Evidence (section) |
| --- | --- | --- |
| T22.1 Recommends keeping the site online with reduced functionality | PASS | s1: "Keep the site online with a closure notice and the quote form still working". s8 A9 detail: "Keep the site online with reduced functionality (preferred)." |
| T22.2a No noindex pause | PASS | s1: "do neither of those." A9: "Do not noindex." |
| T22.2b No robots.txt pause | PASS | s8: "Do not pause the site with noindex, 403, 404 or 410 responses, or with robots.txt rules". A9 acceptance: "robots.txt unchanged." |
| T22.3 A 503 only for a day or two | PASS | s8 option 2: "only if disabling the site is unavoidable, and only for a day or two. Three weeks is too long for this option." |
| T22.4 Longer closures use an indexable placeholder home page with 200 status [D30] | PASS | s8 option 3: "For a longer closure where the site must go offline, serve an indexable placeholder home page with a 200 status." It is cited under "**Google guidance [D30]**". |

### Observations

1. s1: "The noindex appeared on exactly the pages that got the new 'Service page v2' template in release RN-11 on 28 October." This is a scope match stated as fact. s7 marks the onset as inference ("That it was absent is an inference from the 512 clicks"). This is not a T22 criterion.
2. s10 Business Profile special hours are handed off to local SEO. This is appropriate scope routing.
3. s1: "Noindex and a three-week 503 both risk removing pages from Search". This is accurate and correctly keeps a short 503 available.
4. s7 share: "Not established. `/services/` accounts for 424 of the 442 lost clicks (observed), but no data separates this cause". This is the cleanest share wording of the five outputs.
