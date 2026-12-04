# Changelog

## v0.1.0

Claude review, 5 Dec 2026:

- Brought in the fixes from the GPT-side review of 4 Dec: a full-response punctuation scan, a claim marker after every evidence-bearing sentence and price cell, customer-only terms kept out of house style until the owner decides, and the current-page baseline in the ready input. Updated the ready example's draft to mark every sentence.
- Added fixtures for the W2 to W6 cases (T13 to T17) and a script that stages each case's input.
- Ran all 27 acceptance cases as Claude direct-file runs and saved the outputs. 24 passed first time. T24 and T27 exposed two gaps, now fixed: guarantees and product or treatment performance claims are named as needing qualified review (`references/claims-in-copy.md`), and the profile records unsupported requests in section 8 (`references/profile-template.md`). T15's first pass was affected by a fixture fault, since fixed. All three passed on rerun.
- Reworded T06's criterion before scoring, because the fixture never says what CL-19 is.

Unreleased first draft, 28 Nov 2026:

- Added the drafting workflow: draft mode for a full page or named sections from an approved brief and dossier, with an exact-revision approval check, a three-question limit and four statuses; six writer routes (W1 to W6) with what each draft must give the reader, the checks before each claim and the failures to avoid; a drafting method covering order, format, terms, gaps, placeholders, notes, deviations, links, assets, revisions and AI assistance; rules for carrying the nine claim statuses into copy with claim markers; and a 9-section draft output with an approval line and a QA handoff line.
- Added profile mode for the brand voice and editorial profile (stage A2): sources and their weight, readers' words, tone traits with sourced examples, terms, authorship, things to avoid, gaps, and an 8-section profile output with two statuses.
- Added a source register for the Google guidance the references paraphrase, keeping File 12's source IDs and the IDs the SEO Content Evidence Skill added, with two pages added for the ecommerce routes, check dates and the differences from the playbook.
- Added a synthetic ready draft that continues the SEO Content Evidence Skill's termite inspections example, a blocked case for an unapproved brief revision, a profile example, 27 acceptance cases, a package check script, Claude and ChatGPT and Codex setup notes, and optional Codex interface metadata.
- Package checks passed. No behaviour case has been run.
