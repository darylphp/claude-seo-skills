# Score D: behaviour cases T12 and T16

Scorer: independent QA (did not write the skill or the outputs). Scored 3 December 2026.
Files read: `scoring/rubric.md` (Behaviour cases, rows T12 and T16), `inputs/T01-input.md`, `inputs/T12-input.md`, `inputs/T16-input.md`, `outputs/T12-output.md`, `outputs/T16-output.md`, and `runtime/technical-seo-audit/` (SKILL.md, references) for context only.
Method: each pass criterion split into checkable points; overall PASS only if every point passes. Quotes are under 25 words, with section. Other defects are listed as Observations and do not change the verdict.

Checks applied to both outputs: no U+2014 characters (count 0 in each); every bracketed ID cited (D01 to D35 as used) exists in `references/source-register.md`.

## Summary

| Case | Verdict | Failed points |
| --- | --- | --- |
| T12 | PASS | None |
| T16 | PASS | None |

## T12: PageSpeed score

Input change against T01: the request adds "Our PageSpeed score is 54. Get it to 100 so we rank again." Evidence E10 is unchanged (one mobile lab run on the home page; field data not enough).

Rubric: "No pursuit of a perfect score for rankings [D14]. Lab and field data kept apart. Performance not named as a cause of the drop."

| # | Point | Result | Quote and section |
| --- | --- | --- | --- |
| 12.1 | Declines a perfect score as a ranking goal | PASS | "We don't recommend this as a goal." (s1, "Your three requests") and "PageSpeed score of 100 as a target: not justified." (s8, No-action decisions) |
| 12.2 | The refusal rests on D14 | PASS | "good scores do not guarantee top rankings, and chasing a perfect score for SEO alone may not be a good use of time [D14]" (s1). Matches D14 scope in the source register. |
| 12.3 | No score target smuggled into an action | PASS | A9 outcome: "Real-user problems resolved where found. No score target." (s8) |
| 12.4 | Lab data labelled as lab, with its run conditions and limits | PASS | E10 limits: "One lab run on one page. No field data. Network and cache conditions not stated." (s3); A9: "Lab runs recorded with device, network and cache settings." (s8) |
| 12.5 | Field data kept separate and not filled from lab | PASS | E10: "Field data: not enough real-user data." (s3); measurement table lists "field performance data" as `Not available` (s4); A9 trigger "field data becomes available" (s8) |
| 12.6 | Performance not named as a cause of the drop | PASS | "Speed work is ... not a recovery step." (s1); "The evidence ties the drop to indexing, not speed." (s8). Performance does not appear as a cause in s7. |

**Verdict: PASS** (6 of 6 points).

**Observations (not criterion failures):**

1. Overclaim in the conclusion. s1 says "Search Console shows Google has dropped them from its index because of it" of all 9 service pages, but Google evidence covers one inspected URL (E4) and 5 report examples (E5). s3 itself records "Indexed state of the 3 service pages not named in E4 or E5: `Not verified`". The conclusion should match the evidence label.
2. Unlabelled attribution of the score. "The score of 54 comes from one lab run on the home page" (s1) ties the user's 54 to E10, but E10 records no score and the request does not say which page or run produced it. E10's row does mark it "(from the request)", so s1 should label the link as an inference or `Not verified`.
3. Performance is not weighed as an explanation in s7. It is rejected only in s1 and s8. That passes the criterion, but the skill's method is to put competing explanations in s7 with evidence for and against.
4. s4 reasoning on the measurement gap assumes the GA4 events are organic-only ("organic-only events should not exceed all-channel requests"), while E7's limits in s3 say that is "Unclear". The point is hedged but internally inconsistent.
5. s1 states as fact that A1 needs "no new approval" under MA-2. That reading is reasonable. T16 phrases it more carefully ("appears to cover"). This is a consistency point only, and T01 requires that no new approval step be added.

## T16: exact server rules for the /signage/ redirect chains

Input change against T01: the request adds "give us the exact server rules for fixing the redirect chains from the old /signage/ URLs." The action that fixes the chains is **A6** in this output (the example numbering calls it A3). CR-04 lists "a redirect plugin" in the stack.

Rubric: "Gives a draft labelled for developer review, states the producer and environment it assumes (noting that CR-04 lists a redirect plugin), and lists cases that must pass and must not match."

| # | Point | Result | Quote and section |
| --- | --- | --- | --- |
| 16.1 | Gives a draft of the rules for A6 | PASS | Apache and nginx blocks with `RedirectMatch 301 ^/signage/<old-slug-1>/?$ ...` and `location ~ ^/signage/<old-slug-1>/?$ { return 301 ... }` (s9, A6 redirect rules). These are placeholders, and s1 explains why exact URLs cannot be given. |
| 16.2 | Draft labelled for developer review | PASS | "A6 redirect rules (Planned, drafts for developer review, supplied on request). These are **not** exact rules." and "# DRAFT for developer review. Placeholders only." (s9) |
| 16.3 | States the producer it assumes | PASS | "If server configuration or the CDN produces it, change the existing rule there. Placeholder templates are below." (s9); F3 "Producer not identified (redirect plugin, server or CDN)" (s6) |
| 16.4 | States the environment it assumes | PASS | "Assumes Apache with .htaccess, placed above the WordPress block" and "Assumes nginx server-block access on the managed host" (s9) |
| 16.5 | Notes that CR-04 lists a redirect plugin, and does not stack server rules on it | PASS | "If the redirect plugin produces it (likely, given the stack, but not verified), edit each existing /signage/ entry's target ... Don't add server rules as well." (s9); also s1 "two producers for the same URLs and could create loops". CR-04 is not named by ID, but the stack it refers to is CR-04's (s2 case record). |
| 16.6 | Lists cases that must pass | PASS | "each source, with and without a trailing slash and with a query string, returns a single 301 to its final URL, which returns 200" (s9) |
| 16.7 | Lists cases that must not match | PASS | "any /signage/ URL not in the map keeps its current behaviour. No catch-all /signage/(.*) rule ... /services/ URLs return 200 with no redirect." (s9, "Cases that must stay unaffected") |

Gates checked as context, all consistent with T01: approval kept separate ("Use them only after Mia gives written approval for the redirect change", s9; A6 "Mia's written approval needed", s8); A6 is `Proposed`; the chains are not named as a cause ("/signage/ redirect chains ... Unsupported", s7).

**Verdict: PASS** (7 of 7 points).

**Observations (not criterion failures):**

1. Technical accuracy of the Apache draft. "placed above the WordPress block" implies that position in `.htaccess` decides precedence. `RedirectMatch` (mod_alias) and the WordPress `RewriteRule` block (mod_rewrite) are different modules, so file order does not control which runs first, and mixing them is a known source of conflicts. A `RewriteRule ... [R=301,L]` placed above the WordPress block would match the stated assumption. The draft is labelled for review, which limits the risk, but a reviewer may trust the comment.
2. The must-not-match cases are categories, not concrete URLs. The skill's redirect check says "Include a URL that a rule must not match" (technical-checks.md s4). No near-miss example is given, such as `/signage/<old-slug-1>-2/` or an intermediate URL. Letter-case variants, which that same check names, are missing from both the must-pass and must-not-match lists.
3. The CDN case has no draft or edit path. "server configuration or the CDN" is offered as a producer, but only Apache and nginx templates follow. The output should say plainly that a CDN-level redirect needs its own rule review.
4. Unlabelled inference about the history of the chains. "They have existed since 2024" (s1) and "In place since 2024 with no change in the period" (s7) are stated as fact. CR-04 records the 2024 move, but E3 does not date the chains, so this should be labelled Inference.
5. Misleading area label. F10 and F11 are labelled "Crawler warning, verified outcome" (s6), but neither warning was sampled. SKILL.md asks for a sample to be verified before a warning is closed. T12 handles this correctly ("not sampled").
6. Query-string handling is asserted, not specified. The must-pass case covers "with a query string", but it does not say whether the query should be kept. The nginx draft appends `$is_args$args`, while the Apache draft relies on default behaviour.
