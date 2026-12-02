# Keyword research pack: Tallowood Heat Pumps, heat pump hot water replacement in Adelaide

Prepared 1 December 2026 from the supplied data only. I could not observe live search results for this pack. The only result evidence is the two observations you supplied (S4).

## 1. Research conclusion and readiness

**Status: Provisionally ready**

Planning should look next at five customer tasks that have first-party support. In order of evidence strength (not ranking potential), they are: replacement cost and price drivers (F03), switching from gas (F04), finding an Adelaide installer and getting a quote (F02), noise and placement near bedrooms (F05), and installation timing (F06). Rebate eligibility (F07) is a real customer question, but it needs official rebate sources and an owner decision first, because Tallowood does not handle rebate applications. The 40 extra questions are now in the research as **Inferred candidates**. They have no source, so they add no demand evidence to any family. 14 sit as unvalidated variants inside supported families, 12 make up two candidate families that have no first-party support (F08, F09), 13 are held unassigned and 1 is excluded.

| Family | Readiness | Main support |
| --- | --- | --- |
| F03 Replacement cost and price drivers | Ready for planning (national cost wording is an open boundary) | 14 of 37 sales messages (C01), S1 and S2 rows, observation O1, approved price drivers PD-1 |
| F04 Switching from gas | Ready for planning | S1 (880 impressions), S2 range, observation O2 |
| F02 Find an Adelaide installer and request a quote | Provisionally ready | Highest non-brand S1 clicks (G01, G02, G11), S2 range. No result observation |
| F05 Noise and placement | Provisionally ready | 6 sales messages (C02), S1 and S2 rows. No result observation |
| F06 Installation timing and site requirements | Provisionally ready for timing only | 5 sales messages (C04). Site requirements are inferred only |
| F01 Brand navigation | Ready for planning, as a brand signal only | S1 G07 |
| F07 Rebate eligibility | Return for evidence or validation | 9 sales messages (C03), S1 and S2 rows. No official rebate source |
| F08 Choosing a system: type, size and brand | Return for evidence or validation | One S2 row (P07) plus inferred questions |
| F09 Running cost and energy use | Return for evidence or validation | One S2 row with no metrics (P08) plus inferred questions |
| Unassigned S5 questions (13) | Return for evidence or validation | None beyond the unsourced list |

Main limit: there are only two result observations. Both are desktop rank tracker snapshots from 4 November 2026, summarised by you. Search Console shows this site's recorded exposure over three months, with no chart totals and no page dimension. It is not market demand, and it gives no signals about existing URLs.

Page and URL decisions: Deferred to planning

## 2. Scope, mode and sources

**Research question:** Which customer tasks of Adelaide homeowners replacing an existing hot water system with a heat pump should planning evaluate next, what evidence supports each one, and does the list of 40 questions change that picture?

**Mode:** Existing-site opportunities, because Search Console, sales inbox and keyword tool data are available. The 40 questions are handled as seed expansion within this mode.

**Scope**, reused from approved business scope BS-03 (confirmed by the owner on 3 November 2026):

- Business: Tallowood Heat Pumps. The site was not inspected for this research.
- Offer: supply and installation of heat pump hot water systems from Brand A and Brand B, replacing gas or electric storage units. Quotes follow a site check. No prices are published.
- Approved price drivers (PD-1): tank size, type of system being replaced, electrical work needed, removal of the old unit.
- Not offered: repairs, pool heaters, solar panels, solar hot water and rebate applications.
- Coverage: Adelaide metropolitan area only.
- Audience: Adelaide homeowners replacing an existing hot water system.
- Goal: more quote requests from that audience. No targets were set.
- Market: Australia, Australian English, mobile and desktop.

**Included:** tasks from considering a replacement through to requesting a quote, including pre-purchase questions about cost, comparison, noise, installation and suitability.

**Excluded:** repair and troubleshooting, pool heating, solar hot water, supply of solar panels, rebate application services, areas outside metro Adelaide and renters. Landlords are pending an owner decision.

| ID | Source | Status | Period and settings | Limits |
| --- | --- | --- | --- | --- |
| BS-03 | Approved business scope | Approved business record | Confirmed 3 Nov 2026 | Brand A and Brand B model range, specifications and warranty terms not supplied. Exact metro boundary not supplied. |
| S1 | Search Console export, query table | Observed first-party | Web, Australia, all devices, 1 Aug to 31 Oct 2026 | 12 rows. Chart totals not supplied, so share of total exposure is Not available. Tables leave out anonymised queries and keep only top rows [K03, K14], so a missing query is not zero demand. The country filter is Australia, not Adelaide. No page dimension. Extraction date Not available. |
| S2 | Keyword Planner export | Sourced estimate | Australia, Google Search, 12 months to Oct 2026, ranges | Ranges cover a keyword and its close variants [K04] and are kept as ranges. "Competition" measures advertiser competition, not SEO difficulty [K04, K05]. The period differs from S1, so the two are not compared. P08 metrics were not shown. |
| S3 | Sales inbox questions, anonymised by the owner | Observed first-party | Aug to Oct 2026, 37 messages in 5 question types | Small sample from people who had already contacted Tallowood. Wordings are the owner's question types, not verbatim search queries. Grouping method not supplied. |
| S4 | Result observations by the requester | Observed public | Rank tracker set to Adelaide, desktop, 4 Nov 2026 | Two queries. Desktop only. Language, result URLs, ads and AI features not recorded. I did not re-observe or inspect the pages. One snapshot. |
| S5 | 40 pasted questions | Inferred candidate | No source, date, market or tool given | Research leads, not measured demand. If an AI tool produced them, they are model suggestions. They are not observed prompts or fan-out queries, because Google does not publish the fan-out queries behind a search [K18]. |

The K references are Google documentation listed in the skill's source register. Most were rechecked on 13 November 2026, and K11 and K12 carry forward a 19 October 2026 check. None were rechecked in this run.

## 3. Dataset coverage

I processed the supplied tables with a Python script and reviewed the matches manually.

| Source | Rows supplied | Rows processed | Notes |
| --- | --- | --- | --- |
| S1 | 12 | 12 | 12 unique queries. G08 and G09 have 0 clicks reported by S1. |
| S2 | 9 | 9 | 9 unique keywords. P08 metrics "Not shown", recorded as Not available. |
| S3 | 5 question types | 5 | Message counts sum to 37, which matches the 37 messages stated, so each message appears to be counted under one type. |
| S4 | 2 | 2 | Both queries are also S1 rows (O1 is G12, O2 is G05). |
| S5 | 40 | 40 | 40 unique after normalisation, numbered 1 to 40 with no gaps. |

**Deduplication and overlap:** five queries appear in both S1 and S2: G01 and P04, G03 and P01, G04 and P02, G05 and P03, G06 and P06. Both records are kept and their metrics are not merged. No S5 question exactly matches an S1 or S2 row. On manual review, Q23 is a close variant of P08, and Q26 restates the C02 customer question. Both stay Inferred candidates and take no metrics or counts from those rows.

**Normalisation:** case and spacing only. No spelling corrections were needed. I did not expand "heat pump" to "heat pump hot water". Only 4 of the 40 S5 questions say "hot water" and 7 more imply water heating (litres, the unit being replaced, water temperature, water pressure, heat-up time or a backup element). The other 29 could just as easily be about heat pumps for heating and cooling rooms.

**Totals:** no family totals were calculated. S1 clicks and impressions stay at row level, and S2 ranges are not summed because close variants overlap.

**Not available:** Search Console chart totals, the volume of anonymised queries, page-level data, device split, Keyword Planner monthly trends and any mobile result observations.

## 4. Family map

| Family ID | Name | Representative queries and row IDs | Reader task and next action | Stage and intent | Constraints | Evidence status and confidence |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | Brand navigation | "tallowood heat pumps" (G07) | Reach a business they already know. Next: contact or check details | Act. Navigational | Brand query. Shows existing awareness, not a new opportunity | Observed first-party (S1). High confidence in the classification |
| F02 | Find an Adelaide installer and request a quote | "heat pump hot water adelaide" (G01, P04), "heat pump hot water installation adelaide" (G02), "heat pump hot water installer near me" (G11) | Find a provider that supplies and installs in Adelaide. Next: request a quote | Select, act. Transactional, with commercial secondary | Adelaide metro only. G11 comes from an Australia-wide filter and may include searchers outside coverage. G01 is a short head term that may carry mixed intent | Observed first-party (S1), Sourced estimate (S2). No result observation. Medium |
| F03 | Replacement cost and price drivers | "heat pump hot water cost adelaide" (G12, O1), "heat pump hot water cost" (G03, P01), "heat pump hot water price" (G04, P02), "How much will it cost to swap my gas unit?" (C01) | Estimate what replacing the current system will cost and what changes the price. Next: request a site check and quote | Evaluate. Commercial, with informational secondary. Local where Adelaide is named | No published prices. Price depends on the PD-1 drivers and a site check. C01 also tagged F04 | Observed first-party (S1, and S3 with the largest group at 14 of 37), Sourced estimate (S2), Observed public (O1 for G12). High for the Adelaide cost task, Medium for G03 and G04 |
| F04 | Switching from gas | "heat pump vs gas hot water" (G05, P03, O2) | Decide whether to replace a gas system with a heat pump by weighing running cost, upfront cost and practical changes. Next: look into cost or request a quote | Evaluate. Informational and commercial | Not local in O2. Comparison claims need sourced data. Switching from electric storage has no sourced evidence (inferred Q34 only) | Observed first-party (S1), Sourced estimate (S2), Observed public (O2). Medium to High |
| F05 | Noise and placement near living areas | "heat pump hot water noise" (G06, P06), "Will it be noisy next to the bedroom window?" (C02) | Judge whether the unit will disturb the household or neighbours where it would go. Next: raise placement at the site check | Evaluate. Informational, with commercial secondary | Depends on Brand A and B noise ratings and the site layout. Any local noise rules need an official source | Observed first-party (S1, and S3 with 6 messages), Sourced estimate (S2). No result observation. Medium |
| F06 | Installation timing and site requirements | "How long does the install take?" (C04) | Understand how long the job takes and what the site needs, so the household can plan around hot water downtime. Next: book a site check | Act. Informational, supporting transactional | Timing must come from Tallowood's own job records. Site requirements (electrical, drain, permits) are inferred only | Observed first-party (S3, 5 messages). No S1 or S2 rows, which does not mean zero. No result observation. Medium for timing, Low for site requirements |
| F07 | Rebate eligibility | "heat pump rebate sa" (G10), "heat pump hot water rebate" (P05), "Do I qualify for the rebate?" (C03) | Find out whether a rebate applies and how it changes the net cost. Next: check eligibility with the programme | Evaluate. Informational | Restricted: Tallowood does not do rebate applications. Rules, amounts and dates need current official sources, and none were supplied. G10 is SA-specific and P05 is Australia-wide | Observed first-party (S1, and S3 with 9 messages), Sourced estimate (S2). No result observation. The task is well supported. The facts are Not available |
| F08 | Choosing a system: type, size and brand | "best heat pump hot water system" (P07). Inferred: Q03, Q13, Q20, Q21, Q27, Q31 | Choose a suitable system for the household | Evaluate, select. Commercial | Only Brand A and B are offered and the model range is unknown. Comparisons need fair criteria and no invented testing | Sourced estimate (P07) plus Inferred candidates. No first-party evidence and no result observation. Low |
| F09 | Running cost and energy use | "how much power does a heat pump hot water system use" (P08). Inferred: Q02, Q11, Q12, Q19, Q23, Q24 | Understand energy use and the effect on the power bill | Understand, evaluate. Informational | Needs manufacturer data and SA tariff sources. Q02 covers compatibility with solar only, because solar panels are not offered. Shares a boundary with F04 | A Sourced estimate row with metrics Not available (P08) plus Inferred candidates. Low |

**Mixed intent and secondary tags:**

- G01 could be a local service, cost or general information search. It stays in F02 until it is observed.
- G03 and G04 have no location. They may lean towards national cost guides rather than local quotes (boundary B1).
- C01 is tagged F03 primary and F04 secondary.
- The 13 unassigned S5 questions are a holding pool, not a family.

## 5. Result evidence and open boundaries

**Observations**, recorded by you in S4. I did not re-observe them or inspect the pages.

| Obs | Query | Date | Market and location setting | Device | Method | What was observed | Family effect |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O1 | heat pump hot water cost adelaide (G12) | 4 Nov 2026 | Google, rank tracker set to Adelaide. Language Not available | Desktop | Rank tracker, requester summary | Local results shown. Top 10 organic: six installer service pages with sections on price drivers, two cost guides, one retailer page, one government energy advice page | Supports F03 as a local, commercial evaluate task when Adelaide is named. Service pages and cost guides both appear, so mixed intent stays visible. Does not validate G03 or G04 |
| O2 | heat pump vs gas hot water (G05) | 4 Nov 2026 | As O1 | Desktop | As O1 | No local results. Top 10 organic: five comparison guides from energy retailers and publishers, two installer blog posts, one government energy advice page, one forum thread, one video | Supports F04 as a non-local evaluate task where readers expect comparison and decision support. Supports keeping F04 separate from F02 and F03 |

Limits: these are single desktop snapshots. A rank tracker set to Adelaide may not reproduce a real mobile searcher's location. No result URLs were supplied. Ads and AI features were not recorded, so whether they appeared is Not available, not absent. Observed result types show what readers may expect. They are not a required template.

**Validation plan for families without observations.** Use these settings for every check: Google Search, Australia, an Adelaide metro location (record the suburb or postcode used), English, mobile and desktop, the date and the method. Record ads, local results, organic results and AI features separately. Open the top organic pages to confirm their purpose rather than relying on titles and snippets.

| Family | Query to observe | What would change the decision |
| --- | --- | --- |
| F02 | G01, G02, G11 | Local results and installer service pages dominating would support a local quote task. Mostly cost guides or directories for G01 would mean mixed intent |
| F03 boundary | G03, G04 | Results like O1 keep them in F03. Mostly national cost guides would suggest a separate task for understanding cost |
| F05 | G06, and Q26 as a test wording for C02 | Whether results are manufacturer specifications, installer guidance, forums or regulator pages |
| F06 | A test wording based on C04, such as "how long does heat pump hot water installation take" (derived for testing, not a sourced query) | Whether this is a search task at all or mainly a question asked during the sale |
| F07 | G10, P05 | Which official programme sources appear and whether SA and national results differ. The facts must still come from the official sources themselves |
| F08 | P07, then Q21 if P07 holds | Whether results are review roundups, brand pages or retailer listings, and how well they fit a two-brand offer |
| F09 | P08, Q23 | Whether results are calculators, government energy advice or manufacturer data, and where the boundary with F04 falls |
| F01 | G07, low priority | Accuracy of brand results only |
| F03, F04 | Repeat O1 and O2 on mobile | Whether the result mix changes by device. Record AI features and ads |

**Unresolved boundaries:**

- **B1 (F03):** cost queries that name Adelaide compared with cost queries that name no place (G12 compared with G03 and G04).
- **B2 (F02):** possible mixed intent in the head term G01.
- **B3 (F04 and F09):** comparing against gas compared with energy use and bill impact. Q06 and Q24 sit across both.
- **B4 (F04 scope):** whether switching from electric storage belongs with F04. It is in the offer, but only inferred Q34 evidences it. It is also unconfirmed whether "gas" includes instantaneous gas units, because BS-03 says "gas or electric storage units".
- **B5 (F05):** the specific noise concern (C02) compared with general placement (Q05, Q10, Q32, all inferred).
- **B6 (F06):** timing, which is supported, compared with technical site requirements, which are inferred only.
- **B7 (S5 product class):** 29 questions could refer to heat pumps for heating and cooling rooms rather than hot water.
- **B8 (F07):** SA rebate wording compared with national rebate wording.
- **B9 (F02):** G11 "near me" may include searchers outside Adelaide.

## 6. Entities and decision criteria

| Family ID | Entity, attribute or criterion | Class | Why it matters | Evidence required or source | Uncertainty |
| --- | --- | --- | --- | --- | --- |
| F02 | Adelaide metropolitan service area | Required | Defines who can be served | BS-03. Exact boundary from the owner | Boundary not supplied |
| F02 | Site check before quote | Required | It is the reader's next action | BS-03 | None |
| F02 | Brands supplied (Brand A, Brand B) | Useful | Readers may compare or search by brand | BS-03. Model list from the owner | Model range unknown |
| F02 | Installer licences and credentials | Useful | Trust evidence when hiring | Owner's verified records | Not supplied. Do not assume |
| F03 | Tank size | Required | Approved price driver | PD-1. Manufacturer model data | Sizes offered unknown |
| F03 | Type of system being replaced | Required | Approved price driver. C01 is about gas | PD-1 | Whether gas instantaneous units are covered (B4) |
| F03 | Electrical work needed | Required | Approved price driver | PD-1. Official or licensed-trade sources for any technical claim | Typical scope unknown |
| F03 | Removal of the old unit | Required | Approved price driver (inferred Q16 asks about it) | PD-1. Owner's disposal process | Disposal process unknown |
| F03 | Published price figures | Exclude | Tallowood publishes none, and competitor prices must not stand in | BS-03 | Any change is an owner decision |
| F03 | Effect of a rebate on net cost | Conditional | Changes the reader's cost picture | Official programme sources (see F07) | Not supplied |
| F04 | Running cost compared with gas | Required | Core of the switching decision | Sourced energy and tariff data | Not supplied. No figures available |
| F04 | Upfront cost | Required | Part of the comparison | PD-1 drivers. No prices published | Only drivers available |
| F04 | Gas connection and cooktop implications | Conditional | Applies when other gas appliances stay (inferred Q07) | Verified licensed-trade or gas supply source | Unverified |
| F04 | Comparison set: gas storage, gas instantaneous, electric storage | Conditional | Defines what is being compared | BS-03 plus owner confirmation | Coverage of instantaneous gas unknown |
| F05 | Noise ratings of Brand A and B units | Required | Answers C02 | Manufacturer specifications | Not supplied |
| F05 | Distance to bedrooms and neighbours, placement options | Required | The answer depends on the site | Manufacturer installation guidance and the site check | Site-specific |
| F05 | Local noise rules | Conditional | Possible regulatory constraint | Official SA source | Unknown whether any apply. Not assumed |
| F05 | Operating times and timers | Conditional | May affect noise at night (links to F09) | Manufacturer data | Not supplied |
| F06 | Installation duration and hot water downtime | Required | Answers C04 | Tallowood job records | Not supplied |
| F06 | Electrical, drainage and water pressure needs | Conditional | Affect feasibility and price | Manufacturer installation guidance and the site check | Inferred only (Q08, Q22, Q33) |
| F06 | Permits, licensing and DIY installation | Conditional | Legal and safety consequences | Official SA regulatory sources | Not supplied. Do not answer without them |
| F07 | Programme name, eligibility, amount and dates | Required | Answers C03 | Current official programme sources | None supplied. Rules change |
| F07 | Tallowood's role (does not do applications) | Required | Sets reader expectations | BS-03 | None |
| F07 | State compared with national programmes | Conditional | G10 is SA, P05 is national | Official sources | Not supplied |
| F08 | Tank size for household size | Required | Sizing choice (Q03, Q13, Q31) | Manufacturer sizing guidance | Demand is inferred only |
| F08 | Integrated compared with split systems | Conditional | Relevant only if Brand A or B offer both | Owner model list | Unknown |
| F08 | Brand comparison criteria | Conditional | "Best" queries need fair criteria | Documented specifications. No invented testing or experience | Only two brands offered |
| F08 | Warranty terms | Useful | Choice and trust (Q17) | Manufacturer and owner documents | Not supplied |
| F09 | Energy use and efficiency (COP) | Required | Answers P08, Q11 and Q23 | Manufacturer data and authoritative technical sources | Not supplied |
| F09 | Tariffs, off-peak operation and timers | Conditional | Effect on the bill (Q12, Q19, Q24) | SA retailer and network tariff sources | Not supplied |
| F09 | Compatibility with existing solar PV | Conditional | Only for homes that already have solar (Q02). Solar panels are not offered | Manufacturer data | Owner scope decision |

This map shows what an accurate answer depends on. It does not set headings, keyword density, schema or a list of terms to include.

## 7. Specific-task and gap candidates

**Specific tasks backed by first-party evidence:**

| Candidate | Source | Evidence status | Business fit | Demand evidence | Missing proof |
| --- | --- | --- | --- | --- | --- |
| Cost of swapping a gas unit | C01 | Observed first-party | Direct | 14 of 37 messages. Search volume for this wording Not available | Sourced running cost data, owner's typical job scope |
| Noise next to a bedroom window | C02 | Observed first-party | Direct | 6 messages. G06: 1 click, 150 impressions (S1). P06: 10 to 100 (S2) | Brand A and B noise ratings |
| Installation duration | C04 | Observed first-party | Direct | 5 messages. Not available in S1 or S2 | Owner job records |
| Rebate eligibility | C03 | Observed first-party | Restricted, because Tallowood does not do applications | 9 messages. G10: 3 clicks, 540 impressions (S1). P05: 1K to 10K, Medium (S2) | Official programme sources, owner decision on how to handle the question |

**The 40 added questions, by treatment** (full list in Appendix B):

| Treatment | Count | Questions | Meaning |
| --- | --- | --- | --- |
| Unvalidated variant in a supported family | 14 | F03: Q16. F04: Q06, Q07, Q34. F05: Q05, Q09, Q10, Q26, Q32. F06: Q08, Q15, Q22, Q25, Q33 | Possible wordings of tasks that S1, S3 or S4 already support. They add nothing to the family's evidence |
| Candidate family lead | 12 | F08: Q03, Q13, Q20, Q21, Q27, Q31. F09: Q02, Q11, Q12, Q19, Q23, Q24 | Each family rests on a single Keyword Planner row (P07, P08) plus these questions. Validate before planning |
| Held, unassigned | 13 | Q01, Q04, Q14, Q17, Q18, Q28, Q29, Q30, Q35, Q36, Q38, Q39, Q40 | Questions about performance, ownership, features and safety with no supporting source. Q14 and Q38 also need an owner decision on scope |
| Excluded | 1 | Q37 | See section 8 |

Restrictions across the 40 questions. Only verified sources can answer these, so this pack gives no answers:

- **Safety, legal or regulatory** (Q07, Q08, Q15, Q25, Q39): official or licensed-trade sources.
- **Financial** (Q06, Q19, Q24, Q31): sourced tariff and energy data.
- **Brand and product specifics** (Q09, Q13, Q17, Q20, Q22, Q28, Q29, Q32, Q35, Q40): Brand A and B documentation. Competitor or generic specifications must not stand in for them.
- **Comparisons** (Q21, Q27): fair, documented criteria. No invented testing or experience.

**How to validate them** (one representative per group, not all 40):

1. Confirm where the list came from. If it came from customers, or from a dated public source such as related questions captured on a recorded search, those rows can be relabelled. If it came from an AI tool, they stay Inferred candidates.
2. Check the sales inbox beyond the five question types for matching wording.
3. Run representative wordings through Keyword Planner with S2's settings. Record each result as reported, including zero.
4. Observe one representative per group using the settings in section 5.

**Google guidance [K07, K09]:** creating content for every variation, including AI fan-out queries, mainly to manipulate rankings breaches the scaled content abuse policy. The 40 questions help with understanding. They are not a list of pages, FAQ entries or phrases to insert.

**Competitor gaps:** Not assessed. No competitor pages were inspected, and the S4 summaries do not name sites or URLs.

## 8. Exclusions, missing evidence and corrections

**Exclusion log**

| Row | Item | Reason |
| --- | --- | --- |
| G08 | heat pump hot water not heating (0 clicks reported by S1, 95 impressions) | Repair and troubleshooting intent. Repairs are not offered |
| G09 | heat pump pool heater (0 clicks reported by S1, 60 impressions) | Pool heaters are not offered |
| P09 | solar hot water (1K to 10K, High advertiser competition) | Solar hot water is not offered. A large estimate that is unrelated to the offer |
| C05 | "Can you fix my existing heat pump?" (3 messages) | Repairs are not offered. Noted as a sales inbox signal for the owner, not a research family |
| Q37 | do heat pumps attract rebates for renters | Renters are outside the approved audience, rebate applications are not offered and rebate facts are unsourced |

**Missing evidence and who can supply it**

| Gap | Affects | Who can supply it |
| --- | --- | --- |
| Source of the 40 questions | All S5 rows | You (the requester) |
| Brand A and B model range, tank sizes, noise ratings, energy data, integrated or split options, warranty terms | F05, F08, F09, S5 | Owner, from manufacturer documents |
| Typical installation duration and hot water downtime | F06 | Owner job records |
| Process for removing and disposing of the old unit | F03, Q16 | Owner |
| Exact metro coverage boundary | F02 | Owner |
| Whether gas instantaneous units are replaced | F03, F04 | Owner |
| Current official rebate programme sources for SA and national schemes, with check dates | F07, F03 | A check of the official programme pages before planning. None were supplied and none could be fetched in this run |
| Official SA rules on noise, permits and licensed installation | F05, F06 | Official sources |
| Search Console chart totals, page dimension, device split and extraction date | Coverage, existing URL signals | You (the requester) |
| Mobile observations, result URLs, ads and AI features | All families | You, or the next research run |

**Scope questions for the owner** (answers would change scope):

1. Are landlords who own the property (Q38) part of the audience, or only owner-occupiers?
2. Does "replacing gas" include instantaneous gas units as well as gas storage?
3. Should pre-purchase questions about servicing (Q14) and use with existing solar panels (Q02) stay in research, given that neither servicing nor solar panels are offered?

**Corrections and labels applied to the supplied data**

- S5 has no source, so every row is labelled Inferred candidate, not customer or search evidence.
- P08 "Not shown" is recorded as Not available, not zero.
- G08 and G09 are recorded as "0 clicks reported by S1".
- S1 is filtered to Australia while coverage is Adelaide only, so S1 rows show national exposure for this site.
- S1 (three months) and S2 (12 months) cover different periods and are not compared.
- S2 "Competition" is advertiser competition, not SEO difficulty.
- S3 wordings are the owner's question types, not search queries.
- S4 does not record language, result URLs, ads or AI features.

## 9. Planning handoff

**F03**

```text
Family ID, name and representative queries: F03 Replacement cost and price drivers. G12 "heat pump hot water cost adelaide", G03 "heat pump hot water cost", G04 "heat pump hot water price", C01 "How much will it cost to swap my gas unit?"
Reader task, outcome, intent and next action: An Adelaide homeowner wants to know what replacing their gas or electric storage unit will cost and what drives the price. Commercial evaluate, informational secondary. Next action: request a site check and quote.
Meaningful variants, urgency and constraints: Adelaide-named compared with unnamed wording (B1). Gas swap wording (C01). No urgency evidence. No published prices. Adelaide metro coverage only.
Observed result types and supporting URLs: O1 (desktop, 4 Nov 2026): local results, installer service pages with price driver sections, cost guides, a retailer page and a government advice page. URLs not supplied.
Candidate role(s), for the planning decision only: cost explanation as part of a service and quote role, as its own role, or as support for another role. Planning decides.
Source-labelled metrics and limits: S1 (Australia, all devices, 1 Aug to 31 Oct 2026): G12 5 clicks, 190 impressions. G03 9 clicks, 1,240 impressions. G04 4 clicks, 610 impressions. S2 (Australia, Google Search, 12 months to Oct 2026): P01 1K to 10K, High advertiser competition. P02 1K to 10K, High. S3: C01 14 of 37 messages. Not summed.
Decision criteria and entities: the four PD-1 drivers, the site check, published prices excluded, rebate effect conditional (F07).
Observed existing URL signals: Not available (S1 has no page dimension; the site was not inspected).
Evidence and useful contribution expected: An accurate explanation of the approved drivers and the site check process, using Tallowood's own facts. Any price figure needs owner approval. Competitor prices must not be used.
Ambiguity, exclusions and restrictions: No invented prices or ranges. Rebate facts only from official sources. Mobile not observed.
Confidence and next check: High for the Adelaide cost task, Medium for G03 and G04. Next: observe G03 and G04 on mobile and desktop.
```

**F04**

```text
Family ID, name and representative queries: F04 Switching from gas. G05 "heat pump vs gas hot water", P03.
Reader task, outcome, intent and next action: A homeowner with a gas system decides whether a heat pump is worth switching to. Informational and commercial evaluate. Next action: look into cost (F03) or request a quote.
Meaningful variants, urgency and constraints: Inferred variants Q06, Q07, Q34 (unvalidated). Electric storage switching and gas instantaneous coverage unresolved (B4). Not local in O2.
Observed result types and supporting URLs: O2 (desktop, 4 Nov 2026): comparison guides from energy retailers and publishers, two installer blog posts, a government advice page, a forum thread and a video. No local results. URLs not supplied.
Candidate role(s), for the planning decision only: decision support that compares the options, as its own role or as support for a cost or service role. Planning decides.
Source-labelled metrics and limits: S1: G05 2 clicks, 880 impressions. S2: P03 100 to 1K, Low advertiser competition. C01 secondary tag (gas swap cost).
Decision criteria and entities: running cost compared with gas, upfront cost drivers, gas connection implications (conditional), comparison set.
Observed existing URL signals: Not available.
Evidence and useful contribution expected: A fair comparison based on sourced energy and tariff data and Tallowood's approved facts. No invented savings figures.
Ambiguity, exclusions and restrictions: Boundary with F09 (B3). Running cost claims need sourced data. Mobile not observed.
Confidence and next check: Medium to High. Next: repeat O2 on mobile and observe Q34 wording to test the electric storage variant.
```

**F02**

```text
Family ID, name and representative queries: F02 Find an Adelaide installer and request a quote. G01 "heat pump hot water adelaide" (also P04), G02 "heat pump hot water installation adelaide", G11 "heat pump hot water installer near me".
Reader task, outcome, intent and next action: Find a provider that supplies and installs heat pump hot water in Adelaide. Transactional, commercial secondary. Next action: request a quote.
Meaningful variants, urgency and constraints: "near me" wording from an Australia-wide filter (B9). Possible mixed intent in G01 (B2). Adelaide metro only. No urgency evidence.
Observed result types and supporting URLs: None for this family. O1 shows local results for a related Adelaide cost query, which is adjacent evidence only.
Candidate role(s), for the planning decision only: a local service and quote role. Planning decides how it relates to F03.
Source-labelled metrics and limits: S1: G01 38 clicks, 910 impressions. G02 21 clicks, 430 impressions. G11 6 clicks, 220 impressions. S2: P04 100 to 1K, High advertiser competition. S1 clicks show this site's existing exposure, not market size.
Decision criteria and entities: service area, site check, brands supplied, installer credentials (owner records only).
Observed existing URL signals: Not available.
Evidence and useful contribution expected: Clear coverage, the offer, the quote process and verified trust evidence from Tallowood's own records.
Ambiguity, exclusions and restrictions: No town-by-town permutations. No coverage beyond Adelaide metro. No invented credentials or testimonials.
Confidence and next check: Medium. Next: observe G01, G02 and G11 on mobile and desktop.
```

**F05**

```text
Family ID, name and representative queries: F05 Noise and placement near living areas. G06 "heat pump hot water noise" (also P06), C02 "Will it be noisy next to the bedroom window?"
Reader task, outcome, intent and next action: Judge whether the unit will disturb the household or neighbours where it would go. Informational evaluate, commercial secondary. Next action: raise placement at the site check.
Meaningful variants, urgency and constraints: Inferred variants Q05, Q09, Q10, Q26, Q32 (unvalidated). Noise compared with general placement (B5).
Observed result types and supporting URLs: None.
Candidate role(s), for the planning decision only: an answer that supports a decision, standalone or within another role. Planning decides.
Source-labelled metrics and limits: S1: G06 1 click, 150 impressions. S2: P06 10 to 100, Low advertiser competition. S3: C02 6 of 37 messages.
Decision criteria and entities: Brand A and B noise ratings, placement options, any official noise rules, timers.
Observed existing URL signals: Not available.
Evidence and useful contribution expected: Manufacturer noise data and placement guidance, applied to real site situations.
Ambiguity, exclusions and restrictions: No noise figures or regulatory statements without sources.
Confidence and next check: Medium. Next: obtain Brand A and B specifications and observe G06.
```

**F06**

```text
Family ID, name and representative queries: F06 Installation timing and site requirements. C04 "How long does the install take?"
Reader task, outcome, intent and next action: Know how long the job takes and what the site needs, to plan around hot water downtime. Informational, supporting a transactional next step. Next action: book a site check.
Meaningful variants, urgency and constraints: Inferred variants Q08, Q15, Q22, Q25, Q33 (unvalidated, several restricted). Timing compared with site requirements (B6).
Observed result types and supporting URLs: None.
Candidate role(s), for the planning decision only: process information within a service or quote role, or support content. Planning decides.
Source-labelled metrics and limits: S3: C04 5 of 37 messages. S1 and S2: Not available for this task.
Decision criteria and entities: installation duration and downtime, site requirements, permits and licensing (official sources only).
Observed existing URL signals: Not available.
Evidence and useful contribution expected: Tallowood's real job timings and process.
Ambiguity, exclusions and restrictions: Treat it as a supported customer task with search volume Not available. No legal, licensing or DIY guidance without official sources.
Confidence and next check: Medium for timing, Low for site requirements. Next: owner job records, then observe a test wording based on C04.
```

**F01**

```text
Family ID, name and representative queries: F01 Brand navigation. G07 "tallowood heat pumps".
Reader task, outcome, intent and next action: Reach Tallowood. Navigational. Next action: contact.
Meaningful variants, urgency and constraints: None in the supplied data.
Observed result types and supporting URLs: None.
Candidate role(s), for the planning decision only: brand signal only, not an opportunity family.
Source-labelled metrics and limits: S1: G07 64 clicks, 120 impressions.
Decision criteria and entities: Not applicable.
Observed existing URL signals: Not available.
Evidence and useful contribution expected: Not applicable.
Ambiguity, exclusions and restrictions: Kept separate from opportunity families.
Confidence and next check: High. Optional brand result check.
```

**Not handed off:** F07, F08, F09 and the 13 unassigned S5 questions. Each returns for evidence or validation as set out in sections 5, 7 and 8.

**Restrictions for all families:**

- This research sets no URLs, slugs, briefs, keyword density targets or ranking promises.
- Keyword Planner ranges are advertising estimates, not organic traffic.
- Search Console rows show this site's exposure, not total demand.
- The 40 added questions are not demand evidence.
- No volume, price, specification, rebate or regulatory fact may be supplied without a named source.
- Google guidance references were not rechecked in this run.

The raw rows are in Appendix A (sourced rows) and Appendix B (the 40 added questions). The exclusion log is in section 8, and the source records are the supplied S1 to S5 data.

## Appendix A: Sourced rows

For every S1, S2 and S4 row, the normalised working form is the same as the original. S3 wordings are kept exactly as supplied. Settings for each source are in section 2. No row has an existing URL signal, because S1 has no page dimension.

| Row | Original query or wording | Status | Metrics as supplied | Family | Note |
| --- | --- | --- | --- | --- | --- |
| G01 | heat pump hot water adelaide | Observed first-party | 38 clicks, 910 impressions | F02 | Also P04. Possible mixed intent (B2) |
| G02 | heat pump hot water installation adelaide | Observed first-party | 21 clicks, 430 impressions | F02 | |
| G03 | heat pump hot water cost | Observed first-party | 9 clicks, 1,240 impressions | F03 | Also P01. Boundary B1 |
| G04 | heat pump hot water price | Observed first-party | 4 clicks, 610 impressions | F03 | Also P02. Boundary B1 |
| G05 | heat pump vs gas hot water | Observed first-party | 2 clicks, 880 impressions | F04 | Also P03. Observed as O2 |
| G06 | heat pump hot water noise | Observed first-party | 1 click, 150 impressions | F05 | Also P06 |
| G07 | tallowood heat pumps | Observed first-party | 64 clicks, 120 impressions | F01 | Brand |
| G08 | heat pump hot water not heating | Excluded | 0 clicks reported by S1, 95 impressions | None | Repairs not offered |
| G09 | heat pump pool heater | Excluded | 0 clicks reported by S1, 60 impressions | None | Pool heaters not offered |
| G10 | heat pump rebate sa | Observed first-party | 3 clicks, 540 impressions | F07 | Restricted. Boundary B8 |
| G11 | heat pump hot water installer near me | Observed first-party | 6 clicks, 220 impressions | F02 | Australia filter. Boundary B9 |
| G12 | heat pump hot water cost adelaide | Observed first-party | 5 clicks, 190 impressions | F03 | Observed as O1 |
| P01 | heat pump hot water cost | Sourced estimate | 1K to 10K, High | F03 | Same wording as G03. Metrics kept separate |
| P02 | heat pump hot water price | Sourced estimate | 1K to 10K, High | F03 | Same wording as G04 |
| P03 | heat pump vs gas hot water | Sourced estimate | 100 to 1K, Low | F04 | Same wording as G05 |
| P04 | heat pump hot water adelaide | Sourced estimate | 100 to 1K, High | F02 | Same wording as G01 |
| P05 | heat pump hot water rebate | Sourced estimate | 1K to 10K, Medium | F07 | National wording. Restricted |
| P06 | heat pump hot water noise | Sourced estimate | 10 to 100, Low | F05 | Same wording as G06 |
| P07 | best heat pump hot water system | Sourced estimate | 1K to 10K, High | F08 | Only sourced row for F08 |
| P08 | how much power does a heat pump hot water system use | Sourced estimate | Not available (shown as "Not shown") | F09 | Not zero |
| P09 | solar hot water | Excluded | 1K to 10K, High | None | Solar hot water not offered |
| C01 | "How much will it cost to swap my gas unit?" | Observed first-party | 14 messages | F03 | Secondary F04 |
| C02 | "Will it be noisy next to the bedroom window?" | Observed first-party | 6 messages | F05 | |
| C03 | "Do I qualify for the rebate?" | Observed first-party | 9 messages | F07 | Restricted |
| C04 | "How long does the install take?" | Observed first-party | 5 messages | F06 | |
| C05 | "Can you fix my existing heat pump?" | Excluded | 3 messages | None | Repairs not offered |
| O1 | heat pump hot water cost adelaide | Observed public | Result types only, no metrics | F03 | Desktop, 4 Nov 2026 |
| O2 | heat pump vs gas hot water | Observed public | Result types only, no metrics | F04 | Desktop, 4 Nov 2026 |

## Appendix B: The 40 added questions (S5)

Every row has the status Inferred candidate, with no source, date or market. The original wording is unchanged, and the working form only lowers the case. The tags are provisional and add no evidence to any family.

| ID | Original question | Product class in wording | Provisional tag | Treatment | Restriction or note |
| --- | --- | --- | --- | --- | --- |
| Q01 | how long does a heat pump hot water system last | Hot water stated | Unassigned | Held | Lifespan. Needs a manufacturer or independent source. |
| Q02 | can a heat pump hot water system run on solar | Hot water stated | F09 | Candidate family lead | Solar panels not offered: compatibility with existing solar only. Owner scope check. |
| Q03 | what size heat pump for a family of four | Ambiguous | F08 | Candidate family lead | Sizing. Needs manufacturer sizing guidance. |
| Q04 | do heat pumps work in winter in adelaide | Ambiguous | Unassigned | Held | Cold weather performance. Names Adelaide. Could mean space heating. |
| Q05 | where should a heat pump hot water unit go | Hot water stated | F05 | Unvalidated variant | General placement. Needs manufacturer installation guidance. |
| Q06 | is a heat pump cheaper than gas to run | Ambiguous | F04 | Unvalidated variant | Secondary F09. Running cost claims need sourced tariff and energy data. |
| Q07 | can I keep my gas cooktop with a heat pump | Ambiguous | F04 | Unvalidated variant | Gas connection facts need a verified licensed-trade or gas supply source. |
| Q08 | do I need a new circuit for a heat pump | Ambiguous | F06 | Unvalidated variant | Secondary F03 (electrical work is a PD-1 driver). Electrical safety and rules need official sources. |
| Q09 | how loud is a heat pump in decibels | Ambiguous | F05 | Unvalidated variant | Needs Brand A and B noise ratings. |
| Q10 | can a heat pump go in a garage | Ambiguous | F05 | Unvalidated variant | Placement. Needs manufacturer installation guidance. |
| Q11 | what is a heat pump cop | Ambiguous | F09 | Candidate family lead | Efficiency concept. Needs an authoritative technical source. |
| Q12 | does a heat pump need a timer | Ambiguous | F09 | Candidate family lead | Operation and tariffs. Needs manufacturer data. |
| Q13 | is a 270 litre heat pump enough | Hot water implied | F08 | Candidate family lead | Sizing. Do not assume Brand A or B offer this size. |
| Q14 | do heat pumps need servicing | Ambiguous | Unassigned | Held | Servicing is not in the approved offer and repairs are not offered. Owner scope check. |
| Q15 | can I install a heat pump myself | Ambiguous | F06 | Unvalidated variant | DIY installation. Legal and safety specifics need official sources. |
| Q16 | what happens to my old gas unit | Hot water implied | F03 | Unvalidated variant | Secondary F06. Removal is a PD-1 driver. Disposal process from the owner. |
| Q17 | how long is a heat pump warranty | Ambiguous | Unassigned | Held | Secondary F08. Warranty terms from manufacturer and owner documents only. |
| Q18 | do heat pumps use refrigerant gas | Ambiguous | Unassigned | Held | Technical and environmental claims need a verified source. |
| Q19 | can a heat pump run off peak | Ambiguous | F09 | Candidate family lead | Off-peak tariffs need SA retailer or network sources. |
| Q20 | what is a split heat pump system | Ambiguous | F08 | Candidate family lead | Owner to confirm whether Brand A or B offer split units. |
| Q21 | is an integrated or split heat pump better | Ambiguous | F08 | Candidate family lead | Comparison needs fair documented criteria. No invented testing. |
| Q22 | do heat pumps work with low water pressure | Hot water implied | F06 | Unvalidated variant | Site requirement. Needs manufacturer specifications. |
| Q23 | how much power does a heat pump use per day | Ambiguous | F09 | Candidate family lead | Close variant of P08. P08 metrics are Not available and are not transferred. |
| Q24 | will a heat pump increase my electricity bill | Ambiguous | F09 | Candidate family lead | Secondary F04. Bill impact needs sourced tariff and energy data. |
| Q25 | do heat pumps need a council permit | Ambiguous | F06 | Unvalidated variant | Permits. Regulatory specifics need official SA sources. |
| Q26 | can a heat pump be installed near a bedroom | Ambiguous | F05 | Unvalidated variant | Restates the C02 customer question. Stays inferred and adds no count. |
| Q27 | what is the best heat pump brand in australia | Ambiguous | F08 | Candidate family lead | Only two brands offered. Fair criteria needed. No invented testing. |
| Q28 | how hot does a heat pump get the water | Hot water implied | Unassigned | Held | Water temperature. Manufacturer data; any temperature rules need an official source. |
| Q29 | do heat pumps have a backup element | Hot water implied | Unassigned | Held | Secondary F09. Product feature. Needs Brand A and B documentation. |
| Q30 | can a heat pump freeze | Ambiguous | Unassigned | Held | Freezing risk. Could mean space heating. |
| Q31 | is a heat pump worth it for one person | Ambiguous | F08 | Candidate family lead | Secondary F09. Value for a small household. Financial claims need sourced data. |
| Q32 | how big is a heat pump hot water unit | Hot water stated | F05 | Unvalidated variant | Secondary F06. Dimensions from manufacturer documentation. |
| Q33 | does a heat pump need a drain | Ambiguous | F06 | Unvalidated variant | Site requirement. Needs manufacturer installation guidance. |
| Q34 | can a heat pump replace an electric storage unit | Hot water implied | F04 | Unvalidated variant | Electric storage switching variant. Within the approved offer; no sourced demand (B4). |
| Q35 | how long does a heat pump take to heat water | Hot water implied | Unassigned | Held | Heat-up time. Needs Brand A and B documentation. |
| Q36 | do heat pumps smell | Ambiguous | Unassigned | Held | Task unclear. Could mean space heating. |
| Q37 | do heat pumps attract rebates for renters | Ambiguous | None | Excluded | Renters are outside the approved audience; rebate applications not offered; rebate facts unsourced. |
| Q38 | can landlords install heat pumps | Ambiguous | Unassigned | Held | Landlords not in the confirmed audience. Owner scope check. |
| Q39 | is a heat pump safe | Ambiguous | Unassigned | Held | Safety claims need verified official sources. Task unclear. |
| Q40 | do heat pumps need wifi | Ambiguous | Unassigned | Held | Brand-specific feature. Needs Brand A and B documentation. |
