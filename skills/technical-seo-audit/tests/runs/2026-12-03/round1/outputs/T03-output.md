# Technical SEO Audit: kestrelsigns.example service pages

## 1. Status and conclusion

**Blocked: Supply audit evidence**

The case is clear enough to start: one site (https://kestrelsigns.example/), one section (the service pages) and one symptom (a drop first noticed in late October 2026). But I have nothing I can inspect. No files were supplied, and I can't open or fetch pages in this conversation. So I can't yet say whether anything is wrong with the service pages, what is causing the drop, or what should be fixed. The first step is to send the small evidence set in section 10 so the audit can begin.

- Site and scope: https://kestrelsigns.example/, service pages (exact URLs not yet supplied)
- Audit date: 2 December 2026. Evidence cut-off: 2 December 2026 (no evidence received)
- Evidence basis: the user's one-line description only
- Main limitation: no page output, Search Console data, analytics or change history to inspect

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

## 2. Case record

| Field | What is known | Missing |
| --- | --- | --- |
| Site | https://kestrelsigns.example/ (HTTPS) | Whether other hosts or protocol variants (www, http) also serve the site |
| Scope | "Service pages" | The exact URLs or template; CMS, page builder, SEO plugin, hosting and CDN |
| Objective | Not stated | The customer action the service pages exist for (quote request, call, enquiry form) and the market served |
| Symptom | Service pages "have dropped since late October" | What dropped (clicks, impressions, average position, sessions, enquiries or a rank tracker reading), the first observed date, the size, whether it is still continuing, and whether other sections are steady |
| Intended state | Assumed public and indexed, as service pages normally are. Assumption, not confirmed | Confirmation from the owner, and whether any service URLs were deliberately retired, merged or redirected |
| Change history | Not stated | Releases, redesigns, CMS, plugin or theme updates, URL changes, server or CDN changes, tracking or consent changes, content edits, pricing or service changes and campaigns from September to now |
| Authority | Not stated | Who owns the site and the Search Console property, who implements changes, and any standing maintenance agreement |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | User's message | Site URL, the affected section and a drop starting late October | 2 Dec 2026 | Free-text description | Supplied | It doesn't name the measure, the size, the URLs or the period boundaries |

No other evidence exists in this case. Access: none to the site, Search Console, analytics, server logs or the CMS. I also have no authority to change anything, and none was requested.

**Needed checks that are `Not verified`** (because no evidence is available, not because they passed):

- Status codes, redirects, response headers, source HTML and rendered output for the service pages and a healthy comparator page
- Robots and indexing directives (meta robots, `X-Robots-Tag`, robots.txt) and canonicals on the service template
- Indexing state and Google-selected canonical (URL Inspection, Page indexing report)
- Performance data for the service pages versus the rest of the site
- Analytics sessions and enquiry records
- Change history for the period
- Manual actions and Security issues reports: `Not checked`

## 4. Measurement check

Deferred. No property, filters, search type, country, device, timezone or comparison periods have been supplied.

| Measure | Before | After | Change |
| --- | --- | --- | --- |
| Search Console clicks | Not available | Not available | Not available |
| Search Console impressions | Not available | Not available | Not available |
| Average position | Not available | Not available | Not available |
| Organic sessions | Not available | Not available | Not available |
| Enquiries received | Not available | Not available | Not available |

Different kinds of drop point to different causes. Lower clicks with steady impressions point somewhere else than lower impressions and clicks together, and fewer enquiries with steady traffic is a different problem again. Confirming the measure comes before any explanation.

## 5. Urgent defects

None found in the inspected evidence. Nothing was inspected, so this is not a finding that the site is free of urgent defects.

If the site is down, any page shows unexpected content or redirects, or the quote or enquiry form has stopped working, tell me first and treat it as urgent. Don't wait for the rest of the audit.

## 6. Findings

Deferred. No findings can be recorded without evidence. Nothing in this report should be read as a defect, or as a pass, for any URL.

## 7. Explanations for the symptom

These explanations are all untested candidates, not diagnoses. They are listed so that the evidence request targets the checks that tell them apart. **Google guidance [D01]:** the main causes of organic traffic drops include algorithmic updates, technical issues, security issues, spam issues, seasonality and changing interests, and site moves and migrations. Small position changes can happen at any time.

| Explanation | Evidence for | Evidence against | Confidence in the cause | Share of the change it could explain | Next check |
| --- | --- | --- | --- | --- | --- |
| Technical change on the service template (noindex, canonical, redirect, robots block, missing content after rendering) | None. Only the timing and the section-level scope | None | Untested | Not established | Source HTML, headers and rendered output for two service URLs and one non-service comparator; Page indexing report for the service URLs |
| Site release, redesign, plugin or theme update, or URL change around late October | None supplied | None | Untested | Not established | Release and update log from September to now; compare before and after output for the same URLs |
| Google ranking update | None. No dates checked; I can't open the Search Status Dashboard here | None | Untested | Not established | Compare confirmed update dates on the Search Status Dashboard [D25] with the data, using the waiting period in [D02, D35]. A matching date is context, not proof |
| Seasonality or a change in demand for sign services | None | None | Untested | Not established | The same period a year earlier [D01]; a query-level comparison for service terms |
| Measurement change (tracking, consent, filters) rather than a real drop | None | None | Untested | Not established | Confirm which tool shows the drop; check tag and consent changes if analytics shows it but Search Console doesn't |
| Content, competitor or result-layout change | None | None | Untested | Not established | Clicks against impressions and position for a stable query group (outside this audit if it turns out to be content quality) |
| Manual action or security issue | None | None | Untested | Not established | Screenshots of the Manual actions and Security issues reports [D22, D36] |

No cause can be named from "since late October" alone. Timing is a lead to check, not evidence of a cause.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | Drop on service pages, cause unknown, no evidence | Investigate | Supply the evidence set in section 10 so the audit can start | Producer not identified. Owner: site owner or whoever holds Search Console access | None needed. Gathering evidence changes nothing on the site | None | Not applicable until a defect is found | Proposed | The audit restarts when the evidence arrives |

**No-action decisions for now:** don't rewrite, delete, noindex, redirect, consolidate or roll back service pages, and don't install SEO or "instant indexing" plugins, because of the timing of the drop. None of these is justified until a defect is shown on the actual pages. **Google guidance [D01]** also cautions against radical changes to pages that already perform well.

## 9. Developer handoffs

Deferred. There are no Urgent or High actions, because no defect has been evidenced yet.

## 10. Open items and routes

**Three questions whose answers would change the audit's direction:**

1. What exactly dropped, and where did you see it? Search Console clicks or impressions, analytics sessions, a rank tracker, or fewer enquiries or calls?
2. Which URLs are the service pages, and should all of them still be public and indexed? Say whether any were retired, merged or moved on purpose.
3. What changed on the site between September and now? For example a redesign, a CMS, theme or plugin update, URL or menu changes, a hosting or CDN move, or new tracking or cookie banners.

**Smallest evidence set to start the audit:**

| Evidence | Why | Who can supply it |
| --- | --- | --- |
| List of service page URLs, plus one non-service page that hasn't dropped | Defines the sample and an unaffected comparator | Site owner |
| Search Console Performance export, Search results, web search type, filtered to the service pages and to the whole site: a complete period after the drop and an equal period before it (and the same period last year, if available). Pages and Queries tabs, with filter settings noted | Confirms the measure, size and scope | Search Console property owner |
| Page indexing report screenshot, plus URL Inspection (indexed result) for two service URLs | Shows indexing state and Google-selected canonical | Search Console property owner |
| Response headers and source HTML (View Source, not Inspect) for two service URLs and the comparator, captured logged out | Lets me check directives, canonicals, redirects and main content | Site owner or developer |
| Release, plugin and theme update log from September to now | Separates a site change from external causes | Developer or site manager |
| Manual actions and Security issues report screenshots | Rules those out or in | Search Console property owner |
| Enquiry or call counts by week, if the concern is leads rather than traffic | Keeps traffic and business outcomes separate | Business owner |

Please don't send passwords, API keys or customer personal details. Screenshots and exports are enough.

**Handoffs that may follow once evidence is in:** content and intent work if the pages are technically sound but losing relevance; a measurement workflow if tracking turns out to be the issue; local SEO work if the drop is in Maps or the Business Profile rather than web results.

**Work state:** A1 is Proposed. Nothing has been approved, implemented or verified.
