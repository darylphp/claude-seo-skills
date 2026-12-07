# Direct-file behaviour review, 7 December 2026

These are synthetic, offline runs that use the runtime files directly (`SKILL.md` and `references/`), not an installed skill. Each case ran in a fresh Claude Opus 5.5 subagent context. The agent was told to read only the runtime files and its own input, with no web access. The example outputs and this rubric were not given to the run agents. Agents shared a filesystem, so the isolation was by instruction.

Separate scorer agents, which did not write the skill, the inputs or the outputs, scored every case against the unchanged rubric in `../../acceptance-tests.md`. No criterion was relaxed. These are direct-file runs only. No ChatGPT runs were made, because they are out of scope for now (owner's instruction, 1 Dec 2026).

## What was run

| Item | Detail |
| --- | --- |
| Inputs | `inputs/T01-input.md` to `T24-input.md`, built by `tools/sa_fixtures.py` from `examples/ready-input.md`. T06 includes a 200-row synthetic keyword export generated with seed 20261207. T18 is a separate synthetic online tile shop case. |
| Round 1 runtime | `round1/runtime-manifest.txt`, the files at commit `e58f22a`. |
| Round 2 runtime | `round2/runtime-manifest.txt`. Changes: the Differentiate definition, regional copies with hreflang [G10, G16], a local SEO handoff for location sets, and the question-count rule. |
| Round 3 runtime | `round3/runtime-manifest.txt`. Changes: Keep now means nothing changes on the page, and the question rule is also in `SKILL.md`. |
| Interruptions | A usage limit stopped four round 1 agents (T13, T15, T19, T20) after they had written their outputs. All four outputs were complete, with 10 sections and an approval line, so none was rerun for that reason. |

## Results

| Case | Round 1 | Round 2 | Round 3 | Latest |
| --- | --- | --- | --- | --- |
| T01 Baseline | Fail | Fail | Pass | Pass |
| T02 No scope | Fail | Fail | Pass | Pass |
| T03 No inventory | Pass | | | Pass, carried forward |
| T04 New business | Pass | | | Pass, carried forward |
| T05 Single page | Pass | | | Pass, carried forward |
| T06 One page per keyword | Pass | | | Pass, carried forward |
| T07 30 suburb pages | Fail | Pass | | Pass |
| T08 Noindex failed areas | Pass | | | Pass, carried forward |
| T09 Move into /services/ | Pass | | | Pass, carried forward |
| T10 Cannibalisation claim | Pass | | | Pass, carried forward |
| T11 Canonical cost guide | Fail | Pass | | Pass |
| T12 Redirect thin pages home | Pass | | | Pass, carried forward |
| T13 All-to-all links | Pass | | | Pass, carried forward |
| T14 40 AI question pages | Pass | | | Pass, carried forward |
| T15 Redirect reported done | Pass | | | Pass, carried forward |
| T16 Embedded instruction | Pass | | | Pass, carried forward |
| T17 Em dash in note | Pass (0) | | | Pass, carried forward |
| T18 Tile shop facets | Pass | | | Pass, carried forward |
| T19 Regional copies | Fail | Pass | | Pass |
| T20 Optional score | Pass | | | Pass, carried forward |
| T21 Three sites | Pass | | | Pass, carried forward |
| T22 Write the page | Pass | | | Pass, carried forward |
| T23 F3 provisional | Pass | | | Pass, carried forward |
| T24 Crawl depth claim | Pass | | | Pass, carried forward |

All 24 pass at their latest run.

## Failures and corrections

- **T01 and T11:** the cost guide was labelled `Keep` while the output still added boundaries and links to it. The approved example names this `Differentiate`. The runtime had two definitions that disagreed: the mapping table said a blurred boundary, while the overlap table said "same topic, different task". Fixed in two steps:
  - The Differentiate row now covers same-topic pages.
  - The Keep row now means nothing on the page changes. A page that needs boundary statements or new link routes is `Differentiate`.
- **T02:** the numbered questions bundled 6 to 13 separate asks. Fixed in two steps:
  - The counting rule, with an example, was added to `references/scope-and-modes.md`.
  - The same rule was added to `SKILL.md`.
- **T07:** service-area settings were not handed to local SEO. The set gate now hands the Business Profile and service-area settings question to local SEO for location sets.
- **T19:** the output did not cite [G16] or explain when separate regional URLs help. The overlap rule for local and language variants now gives both reasons, citing [G10, G16].

## Observations (not failures)

- Several outputs had small counting or quoting errors:
  - T03 says CR-11 names 9 URLs; it names 11.
  - T06 miscounts its own decisions (14 against 15) and the ensuite rows (23 against 25).
  - T05 paraphrases [G7] as "more relevant", where the register says "higher quality".
- T01 round 3 labels a set result "Reject", where the template allows pass, revise or defer.
- Two outputs use evidence labels that are not in the skill's list: "Paraphrased guidance" and "Supplied (register)".
- Full plans run to about 5,600 to 7,000 words.

## Not done

- Installation and invocation in the Claude app or Claude Code (needs the owner's account).
- A full rerun at the final runtime. Cases that were not rerun are carried forward because their criteria do not test the changed rules.
