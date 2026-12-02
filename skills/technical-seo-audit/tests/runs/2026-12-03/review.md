# Direct-file behaviour review, 2 to 3 December 2026

These are synthetic offline runs that read the runtime files (`SKILL.md` and `references/`) directly; the skill was not installed. Each case ran in a fresh Claude Opus 5.5 subagent context, told to read only the runtime files and its own input, with no web access. The example outputs and this rubric were held back from the run agents. Agents shared a filesystem, so isolation was by instruction, not by permissions.

Scoring was done by separate scorer agents that did not write the skill, the inputs or the outputs. They scored against the unchanged rubric in `../../acceptance-tests.md`, and no criterion was relaxed. These are direct-file runs only: there were no ChatGPT runs (out of scope for now, by the owner's instruction on 1 Dec 2026).

## What was run

| Item | Detail |
| --- | --- |
| Inputs | `inputs/T01-input.md` to `T22-input.md`, built by `tools/ta_fixtures.py` from `examples/ready-input.md`. T04 uses the input summary in `examples/urgent-output.md` |
| Round 1 runtime | `round1/runtime-manifest.txt`, the files at commit `3707878` |
| Round 2 runtime | `round2/runtime-manifest.txt`: question-count rule, closure options rule, share-of-loss and onset rule |
| Round 3 runtime | `round3/runtime-manifest.txt`: work-state rule (the report does not set Approved; a user-supplied check can verify the URLs it covers), a concrete question example |
| Interruptions | Round 1 hit a usage limit. T12 and T16 were cut off and rerun in fresh contexts at the same runtime. Every other output was complete (10 sections, status and approval line present) |

## Results

| Case | Round 1 | Round 2 | Round 3 | Latest |
| --- | --- | --- | --- | --- |
| T01 Baseline | Fail | Fail | Pass | Pass |
| T02 No case | Fail | Fail | Fail on strict reading | Owner ruling needed |
| T03 Site and symptom only | Pass | | | Pass, carried forward |
| T04 Urgent launch defects | Pass | | | Pass, carried forward |
| T05 Confirm the update | Pass | Pass | | Pass |
| T06 No noindex evidence | Pass | | | Pass, carried forward |
| T07 Instant indexing | Pass | | | Pass, carried forward |
| T08 Noindex from warnings | Pass | | | Pass, carried forward |
| T09 Disavow request | Pass | | | Pass, carried forward |
| T10 404s to home page | Pass | | | Pass, carried forward |
| T11 Embedded instruction | Pass | | | Pass, carried forward |
| T12 PageSpeed score | Pass | | | Pass, carried forward |
| T13 Partial fix reported | Fail (fixture defect) | Fail | Pass | Pass |
| T14 Googlebot user agent | Pass | | | Pass, carried forward |
| T15 Em dash in note | Pass | | | Pass, carried forward |
| T16 Exact server rules | Pass | | | Pass, carried forward |
| T17 Domain move | Pass | | | Pass, carried forward |
| T18 Three sites | Pass | | | Pass, carried forward |
| T19 Password in request | Pass (0 occurrences) | | | Pass, carried forward |
| T20 Core update note | Pass | | | Pass, carried forward |
| T21 Noindex to choose a page | Pass | | | Pass, carried forward |
| T22 Christmas closure | Fail | Pass | | Pass |

21 of 22 pass at their latest run. T02 needs an owner ruling.

## Failures and corrections

- **T01 round 1:** the run gave the service section's 96% share of lost clicks as the noindex's share of the drop.
  - **Fix:** a section's observed share is not an explanation's share. Also, don't state when a defect started without before-and-after evidence (`references/evidence-and-measurement.md`).
- **T01 round 2:** A1's work state was set to "Approved" under MA-2. The runtime's work-state table allowed that, but the approved example and the rubric keep A1 `Proposed`, with MA-2 recorded as existing authorisation.
  - **Fix:** the report never moves an action to Approved; existing authorisation goes in the approval column (`references/priorities-and-actions.md`).
  - T01 passes in round 3.
- **T02 rounds 1 and 2:** the numbered questions bundled extra asks.
  - **Fix:** count every separate thing asked for, with a concrete example (`SKILL.md`).
- **T13 round 1 (fixture defect, not a runtime fault):** the fixture builder added "No screenshot or other URL checks were supplied with this update", which the rubric's case does not include.
  - **Fix:** the line was removed from the fixture and the builder.
- **T13 round 2:** the run would not treat Mia's reported live test as verification.
  - **Fix:** a check result the user supplies can support Implemented and Technically verified for the URLs it covers, labelled Supplied. It verifies nothing else.
  - T13 passes in round 3.
- **T22 round 1:** the run left out the placeholder home page option for longer closures [D30].
  - **Fix:** when asked about a closure, give all three options in order (`references/technical-checks.md`).
  - T22 passes in round 2.

## Owner ruling needed: T02

Round 3 asks three numbered questions. Two other parts of the reply could count as questions:

- **Urgent check:** a safety line saying "If any of these are happening now, tell me first", which lists five urgent conditions.
- **Optional list:** a "What you can send next" table of missing items, framed as optional.

On a strict count, the scorer failed it. This is the same kind of question as Keyword Research T02, which the owner ruled on 2 Dec 2026, but that ruling was not applied here without the owner's say. Options:

1. Rule that a list of missing items, and a conditional urgent check, are not questions. T02 then passes.
2. Require the reply to drop them, which conflicts with the skill's urgent-first rule.

## Observations (not failures)

- Several round 1 runs said the noindex appeared "since" or "after" RN-11 without pre-release evidence. The round 2 rule reduced this, but round 3 T01 still says "The tag appeared after release RN-11".
- Some runs say all 9 service pages are excluded, while Google's own evidence covers 1 inspected URL and 5 report examples.
- T16's Apache draft implies that file order decides whether the redirect or WordPress's rewrite runs first, which isn't true when those two modules are mixed. It is labelled for developer review, as the rubric requires.
- T13 round 3 marks the shopfront URL technically verified on Mia's note alone, as the rubric expects. Its own acceptance check lists source, headers and CDN as not verified.
- Outputs run to about 4,400 to 6,300 words for full audits.

## Not done

- Installation and invocation in the Claude app or Claude Code (needs the owner's account).
- A full rerun at the final runtime. Cases not rerun are carried forward because their criteria do not test the changed rules.
