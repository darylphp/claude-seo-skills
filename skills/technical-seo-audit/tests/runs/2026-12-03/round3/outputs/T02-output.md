# Technical SEO Audit

## 1. Status and conclusion

**Blocked: Define the case**

I can't start the audit yet because I don't know which website it is, what made you think Google is treating it badly, or when that started. Nothing about the site has been inspected. Google doesn't "hate" sites, but traffic can drop for many reasons: technical faults, security or spam issues, Google updates, seasonality, changing demand or site moves. Each of these is checked differently, so the first step is to pin down what changed and where.

- Site: Not identified
- Scope: Not identified
- Audit date and evidence cut-off: 3 December 2026. The only evidence is your message.
- Evidence basis: None. No site address, pages, exports, screenshots or account data were supplied. I can't open or fetch pages in this conversation.
- Main limitation: There is no site and no symptom to inspect, so every finding, explanation and action is `Deferred`.

Implementation approval: Awaiting approval

This report does not itself grant implementation authority.

**About "fix everything":** this audit finds and explains problems and writes a fix list a developer can act on. It does not change your site, settings, redirects or Search Console, and it does not request indexing or submit anything for you. You or your developer make the changes and decide on them. I can then help check the result on the live site.

**Three questions that would let the audit start:**

1. What is the website's full address (for example, `https://www.example.com`)?
2. What did you notice that makes you think Google is against your site? For example, fewer visitors from Google, fewer enquiries or sales, pages missing from search results, a warning in Search Console, or a ranking you used to have.
3. Roughly when did you first notice it?

## 2. Case record

| Field | Status |
| --- | --- |
| Site, host and protocol | Missing |
| URLs, templates or sections in scope | Missing. A "full audit" isn't a scope on its own. The audit starts from the symptom and the pages that matter, not a full checklist. |
| CMS, page builder and hosting | Missing |
| Objective and customer action (enquiry, booking, sale) and market | Missing |
| Symptom, first observed date, period and size | Missing. "Google hates my site" is a concern, not yet a measured symptom. |
| Intended state of each URL group (indexed, redirected, excluded, private, retired) | Missing |
| Change history (redesign, plugin or theme updates, URL changes, hosting, tracking) | Missing |
| Owner, implementer and approver | Missing |

The confirmed facts are that one person is concerned about their site's performance in Google Search and asked for a full audit and fixes.

## 3. Evidence and access

| ID | Source | What it showed | Date | Collection conditions | Label | Limits |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Your message | A request for a full audit and fixes, plus a concern that Google is treating the site badly | 3 Dec 2026 | Chat message only | Supplied | It names no site, symptom, date or pages, and includes no data |

These checks were needed but are `Not verified`, because there was no site or evidence to check:

- Site availability, status codes and redirects
- robots.txt, meta robots and `X-Robots-Tag` directives
- Canonicals, sitemaps and internal links
- Rendering, mobile output and the main enquiry or purchase path
- Search Console Performance, Page indexing and URL Inspection data
- Manual actions and Security issues reports (`Not checked`)
- Analytics, enquiry and sales records

## 4. Measurement check

`Deferred`. I have no property, filters, search type, country, device, timezone or comparison periods. Clicks, impressions, sessions, enquiries and sales are all `Not available`. I'm not treating any of them as zero or as a fall.

## 5. Urgent defects

None found in the inspected evidence. The inspection covered only your message, which shows no evidence about the site.

If any of these are happening now, tell me first, because they come before everything else:

- the site is down
- the site redirects visitors somewhere unexpected
- the site shows strange pages or links you didn't create
- Google or a browser shows a security warning
- your enquiry form, booking or checkout has stopped working

## 6. Findings

`Deferred`. No URL, template or export was inspected, so there are no findings, evidence labels or producers to report.

## 7. Explanations for the symptom

`Deferred`. No measured decline or symptom has been supplied yet.

**Google guidance [D01]:** the main causes of a drop in organic Search traffic are algorithmic updates, technical issues, security issues, spam issues, seasonality and changing interests, and site moves or migrations. Small position changes can happen at any time.

Once I know the symptom and its date, each of these is weighed using the evidence for and against it. A cause isn't named because of timing alone. A "penalty" is assumed only if Search Console shows a manual action, and isn't concluded from a vendor email, a tool score or a traffic dip.

## 8. Prioritised actions

`Deferred`. No action can be justified without a defined case and evidence.

**Things to avoid until the cause is known.** These are cautions, not approved actions:

- Don't delete pages, noindex pages in bulk or rewrite content because traffic fell.
- Don't install "instant indexing" plugins. The Indexing API isn't for ordinary pages [D29].
- Don't use the disavow tool because a vendor flagged "toxic" links. Most sites don't need it [D24].
- Don't redirect missing pages to the home page [D17].
- Don't switch off consent, security or checkout features to improve a speed score.

## 9. Developer handoffs

`Deferred`. There are no Urgent or High actions yet.

## 10. Open items and routes

**What you can send next.** You only need the three answers in section 1 to start. These would make the first pass faster and more accurate:

| Missing item | Who can supply it | Why it matters |
| --- | --- | --- |
| The 3 to 5 pages that matter most to the business, with one that seems affected and one that seems fine | Site owner | Lets the audit compare a failing page with a healthy one |
| A Search Console Performance export (web search type) for the last 3 months and the same period a year earlier, or the previous 3 months | Site owner or whoever has Search Console access | Shows whether clicks or impressions actually fell, and where |
| Screenshots of the Search Console Page indexing, Manual actions and Security issues reports | Search Console owner | Shows Google's own record. A browser check can't show these |
| Changes made around the time the problem started (redesign, plugin or theme updates, URL changes, a hosting move, tracking changes) | Owner, developer or host | Separates a release regression from other causes |
| The CMS or platform, and who can make changes to the site | Owner | Identifies who would carry out any fix |

Don't send passwords, login codes or customer personal data. Exports and screenshots are enough.

**Routes, if the answers point elsewhere:**

- Content quality or intent questions go to a content workflow.
- Google Business Profile or Maps issues go to a local SEO audit.
- Tracking or enquiry-counting gaps go to a measurement workflow.
- Mentions or citations in AI features go to separate AI visibility work.

**Work state:** no actions have been proposed yet.
