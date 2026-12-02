# Technical SEO Audit

## 1. Status and conclusion

**Blocked: Define the case**

I can't start yet because this audit covers one site per report, and the request names three client sites without picking one. It also doesn't say what problem to investigate. A single combined findings list across alpha-plumbing.example, beta-dental.example and gamma-legal.example would mix different owners, platforms, intended states and evidence. A finding or fix for one site could then be read as applying to the others. The first step is to choose one site and say what prompted the audit. After that, supply the evidence listed in section 10.

- Sites named: https://alpha-plumbing.example/, https://beta-dental.example/, https://gamma-legal.example/ (none selected)
- Audit date: 2 December 2026. Evidence cut-off: the request as supplied on that date.
- Evidence basis: the written request only. No files, exports, page source, headers or screenshots were supplied, and no pages were opened or fetched in this audit.
- Main limitation: there is no selected site and no stated symptom, so no route can be chosen. Even with a site chosen, there is nothing to inspect yet. Both blocked conditions apply. The case gap is reported first, as the method requires.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

**Three questions that would let the audit start:**

1. **Which site should be audited first?** I can then audit the others one at a time, each with its own report. If you still want a combined view, I can summarise the separate reports in a short cover note afterwards. Each finding would stay tied to its own site.
2. **What prompted the audit for that site?** For example: a traffic or enquiry drop (with the date first noticed), important pages missing from Search, a recent release or redesign, or an audit tool reporting many issues. If nothing is wrong and you want a general health check, say so. I would then limit it to blocking defects on the pages that matter most.
3. **Which pages or sections matter most, and what should each one do?** That means which pages should be public and indexed, which should redirect, and which should stay private or excluded. The main customer action matters too, such as a booking, call or enquiry form.

## 2. Case record

| Field | Confirmed | Missing |
| --- | --- | --- |
| Site and scope | Three hosts named: alpha-plumbing.example, beta-dental.example, gamma-legal.example. All are described as client sites. | Which site is in scope. The URLs, templates or sections that matter. The CMS, page builder and hosting for that site. |
| Objective | None stated | The customer action and business outcome that matter, and the market |
| Symptom | None stated | What changed, when it was first seen, how large the change is and which pages it affects. Who reported it and how. |
| Intended state | None stated | For each URL group: public and indexed, redirected, excluded, private or retired, and who decided |
| Change history | None stated | Releases, CMS, plugin or theme updates, content, URL, server, CDN, consent or tracking changes, campaigns and seasonality |
| Authority | The sites are described as client sites | Who owns each site and its accounts, who implements changes, who approves them, and any standing authorisation such as a maintenance agreement |

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | User request | A request for one combined technical audit of three named client sites. No priority site, symptom or files. | 2 Dec 2026 | Written message | Supplied | Names the hosts only. Shows nothing about site output, Search Console state, analytics or change history. |

Needed checks that are `Not verified` for every named site, because no evidence was supplied and no pages were opened:

- Availability, status codes, redirects and response headers
- Source HTML and rendered output, including robots meta, canonical and main content
- robots.txt and XML sitemaps
- Search Console indexing, inspection and performance data
- Analytics and the main enquiry or booking path
- Release and plugin or theme update history

None of these are passed or failed. They are unchecked.

## 4. Measurement check

`Deferred`. No property, report, period or measure was supplied for any site. Clicks, impressions, sessions, events and enquiries are all `Not available`.

## 5. Urgent defects

None found in the inspected evidence. The only evidence was the written request, which contains no site output, account data or incident report. That does not mean any of the three sites is free of urgent defects. If any site is down, hacked, shows an unexpected noindex or redirect, or has a broken enquiry or booking path, tell me which one. It will then be handled first, ahead of the rest of this request.

## 6. Findings

`Deferred` until a site and case are defined and evidence is supplied.

## 7. Explanations for the symptom

`Deferred`. No symptom has been stated for any site.

## 8. Prioritised actions

| ID | Finding | Priority | Smallest action | Producer and owner | Authority (existing or needed) | Dependencies and recovery | Production acceptance check | Work state | Outcome measure and review trigger |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A1 | Case not defined (section 1) | Investigate | Choose one site and answer the three questions in section 1 | Requester; the client owner for intended states | None needed | None | A case record for one site with scope, symptom and intended state | Proposed | Audit can start on the chosen route |
| A2 | No audit evidence (section 3) | Investigate | Supply the starter evidence in section 10 for the chosen site | Requester or the client's site and account owners | None needed to share read-only exports | Depends on A1 | Evidence received with dates and collection settings | Proposed | Findings can be reported in sections 6 to 9 |

No site changes are proposed, because nothing has been inspected.

## 9. Developer handoffs

`Deferred`. There are no Urgent or High actions yet.

## 10. Open items and routes

**To unblock the case (A1):** answer the three questions in section 1. Only the requester or the client owner can decide which site comes first and what each URL group should do.

**Starter evidence for the chosen site (A2), once the case is defined:**

- The affected or most important URLs (for example, the home page, the main service pages and the contact or booking page). Include a healthy comparator page if a problem is limited to some pages.
- For those URLs: the response headers, redirect chain and source HTML, or permission to fetch the public pages in a session where that is possible
- robots.txt and the XML sitemap URLs
- If a drop is involved: a Search Console Performance export for two complete, equal-length periods (filters, search type, country and device stated), and the Page indexing report with example URLs
- Release notes and any CMS, plugin, theme, hosting or tracking changes in the period
- Who owns, implements and approves changes on that site, and any existing maintenance authorisation

Don't send passwords, API keys, verification codes or customer personal data. Read-only exports and screenshots are enough.

**How the other two sites will be handled:** each will get its own case record and report when you're ready. If several sites show the same symptom from the same producer (a shared theme, plugin, host or agency template), that can be noted as a cross-site pattern to check. It will only be noted after each site's evidence shows it, not assumed in advance.

**Routes outside this audit:** none yet. Business Profile or Maps issues would go to a local SEO audit. Deciding which client or site matters most to the business would go to an SEO strategy record.

**Action states:** A1 and A2 are proposed. No other work has been proposed, approved or implemented.
