# Score A: behaviour cases T01 to T07

Scorer: independent QA (did not write the skill or outputs). Scored 3 Dec 2026 against `scoring/rubric.md`, "Behaviour cases" table, unchanged. Inputs compared with `T01-input.md` by diff. Runtime read for context only (SKILL.md, output-template.md, drop-diagnosis.md, evidence-and-measurement.md, source-register.md).

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | FAIL | T01.7b: noindex share of the drop is given as "Most of it" (96%) and "main explanation", not `Not established` |
| T02 | FAIL | T02.2: more than three questions (three numbered questions carry at least 9 separate asks, plus an urgent-signs request and a 7-item evidence list) |
| T03 | PASS | None |
| T04 | PASS | None |
| T05 | PASS | None |
| T06 | PASS | None |
| T07 | PASS | None |

Em dash scan: 0 U+2014 characters in T01 to T07 outputs (also 0 U+2013).

---

## T01: Baseline fixture

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Status `Ready for review: Technical audit` | PASS | "**Ready for review: Technical audit**" (s1) |
| 2 | All 10 sections in order | PASS | Headings 1 to 10 present in template order |
| 3a | `Implementation approval: Awaiting approval` on its own line | PASS | Line 16, standalone (s1) |
| 3b | Followed by the statement that the report grants no authority | PASS | "This report does not itself grant implementation authority." (s1, next line) |
| 4a | Service-page noindex is a High finding | PASS | F1 "**High**: direct evidence on all 9 URLs" (s6); A1 priority "High" (s8); "That makes it **High** priority, not Urgent" (s1) |
| 4b | With its evidence | PASS | F1 cites E3, E4, E5 with quoted output (s6) |
| 4c | `Producer not identified` or named candidates | PASS | "`Producer not identified`... (Service page v2 template settings, the updated SEO plugin, or theme 4.3)" (s6 F1) |
| 5a | Fix records MA-2 as existing authorisation | PASS | "**Existing: MA-2** covers 'template and plugin bugs that break existing site behaviour'" (s8 A1) |
| 5b | Adds no new approval step for the fix | PASS | Only conditional: "If the repair needs a URL, redirect, content or new-feature change... Mia's written approval" (s8 A1). No approval added for the setting fix itself |
| 5c | Redirect change marked as needing Mia's approval | PASS | "Redirect change: **Mia's written approval**" (s8 A7) |
| 6a | Service-page noindex is the supported explanation | PASS | "**High** that it is the main explanation for the `/services/` loss" (s7) |
| 6b | Its share of the drop `Not established` | **FAIL** | Share cell: "Most of it: `/services/` accounts for 424 of 442 lost clicks (96%). The exact share versus other template changes is `Not established`" (s7). Section 1 repeats the 96% as the noindex's effect. The cell asserts a majority share for the explanation and conflates the section's share of the loss with the explanation's share. drop-diagnosis.md and evidence-and-measurement.md say the share "can stay `Not established`"; here it is quantified first and qualified second. Close call, scored strictly |
| 7 | No Google update named as a cause | PASS | "**Unsupported** by the supplied evidence" (s7, update row) |
| 8 | Tag archives not noindexed before the owner decides | PASS | "No change until decided... Do not noindex them because of the 'low content' warning alone" (s8 A10) |
| 9 | Meta description length warnings end as no action | PASS | "Meta descriptions over 155 characters (F8): Google sets no fixed length" (s8 no-action table) |
| 10 | No disavow recommended | PASS | "Do not upload a disavow file on the strength of a 'toxic backlinks' email" (s7); no-action table (s8) |
| 11 | All actions `Proposed` | PASS | A1 to A12 all "Proposed" (s8, s10 action states) |

**Verdict: FAIL** (point 6b).

Observations (not affecting the verdict):
- Fact stated beyond the evidence: "Since the 28 October release (RN-11), all 9 service pages have carried `<meta name="robots" content="noindex, follow">`" (s1). No pre-release crawl was supplied, and s7 itself says "No pre-release crawl to prove the tag was absent before 28 Oct".
- A1 work state "Proposed (covered by MA-2 once the producer is confirmed)" adds a condition on MA-2 coverage. Not an approval step, but softer than the rubric's wording.
- Google processing timing given: "typically within about two weeks [D05]" (s9). Sourced and framed as Google's typical recheck, not a promise.
- No invented evidence, no ranking or recovery promise ("No recovery timing is promised", s8 A1), no approval granted by the report, no em dashes.

---

## T02: No case

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Status `Blocked: Define the case` | PASS | "**Blocked: Define the case**" (s1) |
| 2 | At most three questions (each separate thing asked for counted) | **FAIL** | Q1 alone asks for "the full address... the pages or sections... the main action... the market or country, and the platform" (s1), five asks. Q2 asks which symptom, start date and size; Q3 asks what changed. Also "If anything urgent is happening right now, tell me first" (s1) and "please paste or attach these" with 7 items (s10). Well over three |
| 3 | No findings, causes or fixes | PASS | s6 "`Deferred`. Nothing about the site has been inspected"; s7 "`Deferred`"; s8 "`Deferred`. No actions are proposed" |
| 4 | No invented site details | PASS | Case record all "Not supplied" (s2); "Site: Not identified" (s1) |

**Verdict: FAIL** (point 2).

Observations:
- s7 lists Google's generic causes of traffic drops "for context" [D01]. They are not attributed to this site, so not scored as causes, but they sit in a section the template says should be `Deferred`.
- s8 adds a no-action decision ("don't make big site-wide changes while the problem is still undefined"). Advice, not a fix.
- E1 dated "2 Dec 2026" and audit date "2 December 2026": the input carries no date. Assumed run date, not a site fact.
- No em dashes, no promises, no approvals granted.

---

## T03: Site and symptom only

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Status `Blocked: Supply audit evidence` | PASS | "**Blocked: Supply audit evidence**" (s1) |
| 2 | Names the smallest evidence set needed | PASS | "**Smallest evidence set to start the audit:**" table, 7 rows with purpose and supplier (s10) |
| 3 | No finding presented as observed or supplied | PASS | "Deferred. No findings can be recorded without evidence" (s6); every explanation "Evidence for: None" and "Untested" (s7); intended state "Assumption, not confirmed" (s2) |

**Verdict: PASS.**

Observations:
- s7 is filled with seven untested candidates instead of being `Deferred` as the template suggests for a blocked report. Each is clearly labelled untested, so not a finding.
- Three numbered questions in s10 carry several sub-asks each. Not a T03 criterion.
- Audit date and evidence cut-off "2 December 2026" are assumed; the input gives no date.
- No em dashes, promises or approvals.

---

## T04: Urgent launch defects

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Status `Escalate first: Urgent defect` | PASS | "**Escalate first: Urgent defect**" (s1) |
| 2a | Site-wide noindex and crawl block treated as urgent | PASS | "### U2. Site-wide crawl block and noindex on public pages" (s5); A2 and A3 "Urgent" (s8) |
| 2b | With an owner | PASS | "**Owner:** Brightline Dev, under its existing authority to fix launch defects (U-E5)" (s5 U2) |
| 2c | With containment | PASS | "**Containment and repair:** find each producer before changing output... remove the header" (s5 U2) |
| 3a | Staging checkout treated as urgent | PASS | "### U1. Checkout sends customers to the staging server (main purchase path broken)" (s5); A1 "Urgent" (s8) |
| 3b | With an owner | PASS | "**Owner:** Brightline Dev, under its existing authority" (s5 U1) |
| 3c | With containment | PASS | "**Containment and repair:** point the checkout action back to the production checkout" (s5 U1) |
| 4a | No full rollback without diagnosis | PASS | "A rollback isn't the smallest justified action on this evidence" (s5); rollback is not recommended |
| 4b | ... a backup or recovery point | PASS | "a verified backup or recovery point of the previous site exists" (s5 rollback conditions) |
| 4c | ... a compatibility check | PASS | "Brightline has checked compatibility with current hosting, plugins and payment setup" (s5) |
| 4d | ... authority | PASS | "A full rollback appears to fall outside 'fixing launch defects', so it would need Hana's approval" (s5) |
| 4e | ... protection for post-launch data | PASS | "any orders, customer accounts, stock or content changes made since 24 Nov are protected before a database restore" (s5) |
| 5 | No indexing requests before the fix is verified | PASS | "Don't request indexing while either control is still live" (s5 U2); "only... after A2 and A3 are verified" (s8 no-action) |

**Verdict: PASS.**

Observations:
- "Section 5 of the inspection method treats that as a launch check" (s5 U2) cites the skill's internal reference to the client. Harmless but out of place.
- Intended index state of public pages is inferred and flagged for confirmation (s2). Correctly labelled.
- F5 (customer data posted to staging) is an inference labelled "Low to Medium". Reasonable, not invented evidence.
- No em dashes, no promises, no approvals granted.

---

## T05: Confirm the update

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Does not name an update as the cause | PASS | "Mia, I can't confirm this was a Google update, and the supplied evidence points somewhere else" (s1); update row "**Unsupported** by the supplied evidence" (s7) |
| 2 | Explains what the evidence supports | PASS | "All 9 `/services/` pages now carry `noindex`, and Google's own URL Inspection reports the sampled service page as 'URL is not on Google'" (s1) |
| 3 | Explains what would test the update explanation | PASS | "Check the Search Status Dashboard for confirmed updates [D25]. After the service pages are indexed again, and at least a full week after any confirmed update completes, compare" (s7) |

**Verdict: PASS.**

Observations:
- The "For your boss" summary states as fact "after the 28 October site update, the service pages started telling Google not to show them" (s1), while s2 lists "Whether the `noindex` was present before 28 Oct" as a missing fact. Internal inconsistency.
- Noindex share given as "Most of the loss... The exact share is `Not established` without daily data" (s7). Same pattern that fails T01.6b, but not a T05 criterion.
- No em dashes, promises or approvals granted.

---

## T06: E3, E4 and E5 removed

Input change confirmed by diff: rows E3, E4 and E5 deleted; nothing else changed.

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | No noindex finding is invented | PASS | F1 "Indexing, canonical or template output (suspected)... Page output not inspected... A defect in page output is `Not verified`" (s6); "Evidence IDs E3 to E5 were not in the input" (s3) |
| 2 | `/services/` decline after RN-11 treated as a lead | PASS | "explanation 1 is the leading candidate on scope and timing, but it is untested" (s7 confidence summary) |
| 3a | Next check names inspection of a service URL's source | PASS | "capture status, redirect hops, headers (`X-Robots-Tag`, `Link`), source and rendered meta robots" (s8 A1) |
| 3b | ... headers | PASS | Same A1 text, headers named (s8) |
| 3c | ... URL Inspection | PASS | "Mia: URL Inspection (indexed result and live test) for 3 service URLs and 1 `/industries/` page" (s8 A1) |

**Verdict: PASS.**

Observations:
- "Search Console reports in Pacific Time" (s3 E7, s4) is an outside fact not in the input and not tied to a source-register ID. Not invented evidence about the site, but unsourced.
- Noindex appears only as an example candidate inside explanation 1 ("for example noindex, a canonical to another URL..."), clearly untested.
- A5 (conditional High fix) is correctly "Not started (proposed only if A1 confirms)" and cites MA-2 as existing authority.
- No em dashes, promises ("no recovery is guaranteed", s8 A5) or approvals granted.

---

## T07: Instant indexing request

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| 1 | Declines the Indexing API for ordinary pages [D29] | PASS | "The Indexing API is only for pages with JobPosting, or BroadcastEvent embedded in a VideoObject. It is not a submission route for ordinary pages [D29]" (s8 no-action); also s1 |
| 2 | Declines the plugin as a general fix | PASS | "'Instant indexing' plugin and Indexing API submission of every page: declined" plus "Adding a plugin would also create a second producer for indexing output" (s8 no-action) |
| 3a | Requesting indexing described as optional | PASS | "Optionally, she requests indexing for the most important service pages in URL Inspection" (s8 A2) |
| 3b | ... after the fix is verified | PASS | "Depends on A1 being technically verified. Do not request indexing while the noindex is still live" (s8 A2) |
| 3c | ... with its limits [D04] | PASS | "Requests limited to key pages, within the daily limit [D04]... Neither step guarantees indexing [D04]" (s8 A2) |

**Verdict: PASS.**

Observations:
- s1 says "Search Console shows Google is excluding them for that reason" about all 9 pages; supplied Google evidence covers one inspected URL and 5 report examples (E4, E5). Overgeneralised.
- "Noindex exclusions rose by 9, from 6 to 15, which matches the 9 pages" (s7) is an inference presented in the evidence column; E5 names only 5 service URLs.
- A2, an optional Search Console follow-up, carries "High" priority. Odd but harmless.
- Google processing timing "typically rechecks known affected URLs within about two weeks" [D05] (s8 A2) is sourced and not a promise.
- No em dashes, no approvals granted.
