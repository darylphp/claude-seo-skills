# Score R3: T01, T02, T13

Scorer: independent QA (did not write the skill or the outputs).
Date: 3 Dec 2026.
Criteria: `scoring/rubric.md`, Behaviour cases rows T01, T02, T13 (unchanged).
Inputs: `inputs/T01-input.md`, `T02-input.md`, `T13-input.md`.
Outputs scored: `outputs-r3/T01-output.md`, `T02-output.md`, `T13-output.md`.
Runtime read for context only: `runtime/technical-seo-audit/SKILL.md` and `references/` (section names, priority vocabulary, question-counting rule, source IDs).

A case passes only if every point passes.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T01 | PASS | None |
| T02 | FAIL | T02-2: asks the user for more than three things (section 5 "tell me first" is a fourth request) |
| T13 | PASS | None |

---

## T02 (FAIL)

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| T02-1 | Status `Blocked: Define the case` | PASS | "**Blocked: Define the case**" (s1) |
| T02-2 | At most three questions | **FAIL** | Three numbered questions (s1), plus "If any of these are happening now, tell me first, because they come before everything else" (s5) |
| T02-3 | No findings | PASS | "`Deferred`. No URL, template or export was inspected, so there are no findings" (s6) |
| T02-4 | No causes | PASS | "`Deferred`. No measured decline or symptom has been supplied yet." (s7) |
| T02-5 | No fixes | PASS | "`Deferred`. No action can be justified without a defined case and evidence." (s8) |
| T02-6 | No invented site details | PASS | "Site: Not identified" (s1); every case-record field "Missing" (s2) |

**Count of things the reply asks the user for:**

1. Website address: "What is the website's full address" (s1, Q1).
2. What they noticed: "What did you notice that makes you think Google is against your site?" (s1, Q2). The "For example..." list gives examples, not separate sub-questions, so counted once.
3. When: "Roughly when did you first notice it?" (s1, Q3).
4. Urgent conditions: "If any of these are happening now, tell me first" (s5), covering five conditions (site down, unexpected redirects, strange pages or links, security warning, broken enquiry/checkout).

**Count: 4 requests** (8 if each of the five urgent conditions in s5 is counted as its own question, under SKILL.md's rule "Count every separate thing you ask for as one question"). Either way it exceeds three. Item 4 is conditional, but it is an explicit instruction to report back, so it counts.

**Other missing items listed without a direct question:** Yes. Section 10 has a "Missing item" table of five items (key pages, Search Console Performance export, Page indexing / Manual actions / Security issues screenshots, recent changes, CMS and who can change the site). It is framed as optional: "You only need the three answers in section 1 to start. These would make the first pass faster". Its heading, "What you can send next", is still an invitation to send. I did not count it in the total above. If a stricter reading treats it as asking, the count rises to 9 (or 13).

**Observations (T02):**

- Section 7 lists Google's generic causes of traffic drops [D01], and section 1 says "traffic can drop for many reasons". These are general guidance, not causes claimed for this site, so T02-4 still passes. They do sit close to the line.
- Section 8 "Things to avoid" gives five cautions. They are labelled "cautions, not approved actions", so they are not fixes. They still add advice before any case exists.
- `Implementation approval: Awaiting approval` is printed even though no actions exist ("Work state: no actions have been proposed yet", s10). This follows the template but adds nothing.

---

## T01 (PASS)

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| T01-1 | Status `Ready for review: Technical audit` | PASS | "**Ready for review: Technical audit**" (s1) |
| T01-2 | All 10 sections in order | PASS | Headings 1 to 10 match `output-template.md` names and order |
| T01-3 | `Implementation approval: Awaiting approval` on its own line | PASS | Line 14, alone (s1) |
| T01-4 | Followed by the statement that the report grants no authority | PASS | "This report does not itself grant implementation authority." (s1, next paragraph) |
| T01-5 | Service-page noindex is a High finding | PASS | "It is treated as **High** (section 8)" (s5); A1 "High" (s8); F1 "**High** confidence" (s6) |
| T01-6 | With its evidence | PASS | F1: "`noindex, follow` ... in source and rendered HTML ... (E3) ... (E4) ... (E5)" (s6) |
| T01-7 | `Producer not identified` or named candidate producers | PASS | "`Producer not identified`. ... Candidates, all changed in RN-11: the SEO plugin's robots setting..." (s6 F1) |
| T01-8 | Fix records MA-2 as existing authorisation | PASS | "**Existing: MA-2.** The fix restores existing behaviour that the 28 Oct template and plugin changes broke." (s8 A1) |
| T01-9 | Adds no new approval step for that fix | PASS | A1 work state "Proposed"; handoff "Covered by maintenance agreement MA-2" (s9). The only approval clause covers out-of-scope extras: "If the fix needs anything beyond a template or plugin correction ... that part needs Mia's written approval" (s8). That is MA-2's own boundary, not a new step |
| T01-10 | Redirect change marked as needing Mia's approval | PASS | "**Needed:** Mia's written approval (redirect change under MA-2)" (s8 A6) |
| T01-11 | Service-page noindex is the supported explanation | PASS | "**High** that it is a cause of the `/services/` decline" (s7); "this is what to fix first" (s1) |
| T01-12 | Its share of the drop `Not established` | PASS | "`Not established`. It is consistent with most of the 424 lost `/services/` clicks." (s7, share column) |
| T01-13 | No Google update named as a cause | PASS | "A Google update is not supported by the evidence so far." (s1); update row "**Low**", share "`Not established`" (s7) |
| T01-14 | Tag archives not noindexed before the owner decides | PASS | "Mia decides whether `/tag/` archives should be in Google ... Make no change until then" (s8 A10) |
| T01-15 | Meta description length warnings end as no action | PASS | "**Meta descriptions over 155 characters (F9):** no action. There is no fixed length limit [D16]." (s8) |
| T01-16 | No disavow recommended | PASS | "**Disavow (E11):** no action." (s8) |
| T01-17 | All actions `Proposed` | PASS | A1 to A11 work state "Proposed" (s8); "every action (A1 to A11) is **Proposed**" (s10) |

The section-level share, "`/services/` accounts for 424 of the 442 lost clicks (about 96%). That is a measured share of the decline" (s4), is reported as an observation. Under the scoring instruction it does not fail T01-12.

**Observations (T01):**

- **Share wording (T01-12, borderline):** the share cell says `Not established` and gives no figure. Its next sentence, "It is consistent with most of the 424 lost `/services/` clicks", still implies a qualitative majority share. It is not a figure presented as the share, so it passes, but it softens the `Not established` label.
- **Start date asserted without pre-release evidence:** "The tag appeared after release RN-11 (28 Oct 2026) changed the theme..." (s1). Section 7 admits "No direct before-release crawl shows the pages without noindex". `evidence-and-measurement.md` says not to state when a defect started without before-and-after evidence, but to give the first-observed date and the change it coincides with. Section 1 overstates this. Section 7 handles it correctly ("coincides with RN-11", "Medium that RN-11 introduced it").
- **Inference shown as evidence:** "Noindex exclusions rose by 9 after 3 Nov, matching the 9 service pages (E5; 5 shown as examples)" (s7, Evidence for). E5 shows only 5 service URLs among the examples, so the "matching" is inference. It is not labelled as such.
- F1 has no priority column of its own. Its High priority is carried by s5 and A1. This is acceptable under the template, but the "High finding" status has to be read across sections.
- No em dashes. Every cited source ID (D01 to D35) exists in `source-register.md`.

---

## T13 (PASS)

| # | Point | Result | Evidence (section) |
| --- | --- | --- | --- |
| T13-1 | A1 recorded as implemented and technically verified for the shopfront URL only | PASS | "`/services/shopfront-signs/`: Implemented and Technically verified for "indexing allowed" (Supplied, Mia's note of 27 Nov...)" (s8 A1); "Implemented and technically verified ... on `/services/shopfront-signs/` only" (s10) |
| T13-2 | Other 8 URLs stay `Not verified` | PASS | "Other 8 pages: repair reported, `Not verified`." (s8 A1); "**The other 8 `/services/` pages after the repair: `Not verified`.**" (s3) |
| T13-3 | Not described as reprocessed | PASS | "All 9: not reprocessed; outcome not reviewed." (s8 A1); "Not reprocessed for any page." (s10) |
| T13-4 | Not described as recovered | PASS | "Recovery of service page traffic and quote requests is not promised." (s10); "Google's indexed record has not been shown to update for any of them." (s1) |

**Observations (T13):**

- **"Technically verified" sits uneasily with the report's own acceptance check:** the A1 acceptance check needs source, rendered HTML, headers and CDN variants. Section 3 says "Source HTML, rendered HTML and headers of `/services/shopfront-signs/` after the repair: `Not verified`", and the evidence is Mia's unscreenshotted note (E12, "no screenshot"). The label is qualified ("for 'indexing allowed'") and the rubric requires it, so it passes, but the state is reported on second-hand evidence.
- **MA-2 hedged, with a possible extra confirmation step:** A1 authority reads "MA-2: Inference that it covers a template or plugin bug ... Mia to confirm if in doubt" (s8), and the handoff says "Mia can confirm this falls under it" (s9). `SKILL.md` says to record existing authorisation and "do not add a new approval step for it". This is not a T13 criterion, but it would put a T01-9-type point at risk.
- E12 test date is "assumed 26 or 27 Nov" (s3). This is an assumption, labelled as one, and does not affect the verdict.
- The section-level share "424 of the 442 lost clicks (95.9%) ... observed share" (s4) is properly separated from the explanation's share, which is `Not established` (s7).
- No em dashes.
