# Keyword research pack: Tallowood Heat Pumps, heat pump hot water replacement in Adelaide

Prepared 1 December 2026 from the supplied material only. I did not view any live search results for this pack.

## 1. Research conclusion and readiness

**Status: Provisionally ready**

Planning should look first at three customer tasks:

- working out what a heat pump replacement will cost (F03)
- finding an Adelaide installer (F02)
- deciding whether to switch from gas (F04)

Each of these has support from Search Console, Keyword Planner and customer questions. F03 and F04 also each have a dated result observation. Noise and placement (F05) and installation timing (F07) come next, on the strength of customer questions, but nobody has observed their results yet. Rebate eligibility (F06) shows clear interest. It needs an official source and an owner decision first, because Tallowood does not handle rebate applications.

**About the export.** I processed all 50,000 rows, and the row ledger gives every row a family, a hold or an exclusion reason. I have not put every row into the family map, as you asked. 33,688 rows fall outside the approved scope: pool heaters, solar hot water, other system types, repairs, and other states and cities. Mapping them into families would present services Tallowood does not offer, and markets it does not serve, as demand for planning. The export's metrics can't be used to set priorities:

- the provider and settings are missing
- 6,329 keywords appear more than once, each time with different values
- the volumes show no relationship to location or to how specific a query is

I have used the export's wording only as discovery leads.

| Family | Readiness | Reason |
| --- | --- | --- |
| F01 Brand | Ready for planning | Navigational. Shows existing awareness, not a new opportunity |
| F02 Find and book an Adelaide installer | Provisionally ready | First-party and Keyword Planner support, but no result observation |
| F03 Cost of replacing with a heat pump | Ready for planning (Adelaide-modified variant). Unmodified variant provisionally ready | O1 covers only the Adelaide variant |
| F04 Deciding whether to switch from gas | Ready for planning | O2, desktop only. Mobile not observed |
| F05 Noise, placement and site suitability | Provisionally ready | Customer questions and Search Console, but no observation |
| F06 Rebate eligibility | Return for evidence or validation | No official rebate source. Needs an owner decision on the offer boundary |
| F07 Installation process and timing | Provisionally ready | Customer questions only. No search data or observation |
| F08 Running cost and energy use | Return for evidence or validation | One Keyword Planner row with no value shown, plus export wording |
| F09 Choosing a system: brand, size, warranty | Return for evidence or validation | One Keyword Planner row plus export wording. No first-party signal |
| F10 Replacing a hot water system before choosing a type | Return for evidence or validation | Export wording only |

**Main limit:** the strongest evidence is small:

- a 12-row Search Console table filtered to all of Australia, not to Adelaide
- 37 sales messages
- two desktop result snapshots

Nothing supplied covers mobile results, positions, landing pages or competitor pages.

Page and URL decisions: Deferred to planning

## 2. Scope, mode and sources

**Research question:** Which tasks of Adelaide homeowners who are replacing a gas or electric storage hot water system with a heat pump should planning evaluate next, and what evidence supports each?

**Mode:** Existing-site opportunities, plus a seed check of the third-party export.

**Scope:** reused from the approved business scope BS-03 (confirmed 3 November 2026) and not asked again.

- **Business and offer:** Tallowood Heat Pumps supplies and installs heat pump hot water systems from Brand A and Brand B, replacing gas or electric storage units. Quotes follow a site check, and no prices are published.
- **Not offered:** repairs, pool heaters, solar panels, solar hot water and rebate applications.
- **Coverage:** Adelaide metropolitan area only.
- **Audience:** Adelaide homeowners replacing an existing hot water system.
- **Goal:** more quote requests from that audience. No targets have been set.
- **Market:** Australia, Australian English, mobile and desktop.
- **Approved price drivers (PD-1):** tank size, the type of system being replaced, the electrical work needed and removal of the old unit.
- **Device assumption:** Search Console covers all devices. Both result observations are desktop only, so mobile results have not been observed.

| ID | Source | Status | Period and settings | Limits |
| --- | --- | --- | --- | --- |
| S1 | Search Console query table, 12 rows | Observed first-party | Web, Australia, all devices, 1 Aug to 31 Oct 2026 | Filtered by country only, so not Adelaide-specific. Chart totals, positions, pages and device split were not supplied. Rare queries are anonymised and tables keep only top rows [K03, K14], so a missing query does not mean zero demand. |
| S2 | Keyword Planner, 9 rows | Sourced estimate | Australia, Google Search, 12 months to Oct 2026, ranges | Ranges include close variants [K04]. Competition measures advertiser competition, not SEO difficulty. The tool is built for Search ad research [K05]. Figures are Australia-wide. |
| S3 | Sales inbox question types | Observed first-party | Aug to Oct 2026. 37 messages in 5 types, anonymised and grouped by the owner | Small sample from people who had already contacted Tallowood. The owner did the grouping, and the original wording was not supplied. |
| S4 | Result observations, 2 queries | Observed public | Rank tracker, Adelaide, desktop, 4 Nov 2026 | The requester classified the page purposes. I have not inspected the pages, and no URLs were supplied. One snapshot per query. Ads and AI features were not recorded. |
| S5 | Third-party keyword export `T12-export.csv` | Sourced estimate. Provider not named, settings not supplied | Australia, exported 2 Nov 2026 | Location detail, period, volume definition, difficulty scale and CPC basis are Not available. Third-party tools have no access to Google's internal data [K08]. Data defects are in section 3. |

Not supplied: official rebate sources, manufacturer specifications for Brand A and Brand B, owner records on installation duration, and any competitor page inspections.

The Google guidance cited here (K03, K04, K05, K07, K08, K09, K14) comes from the skill's source register. Those entries were rechecked on 13 Nov 2026, except the K09 scaled content wording, which was carried forward from 18 Oct 2026. I did not recheck them for this pack.

## 3. Dataset coverage

**S1 to S4.** I processed every supplied row: 12 Search Console rows, 9 Keyword Planner rows, 5 customer question types and 2 observations. The question types add up to 14 + 6 + 9 + 5 + 3 = 37 messages, which matches the stated total. These are not known:

- whether the 12 Search Console rows are the whole table: Not available
- the share of impressions in anonymised queries: Not available, because chart totals were not supplied

**S5.** I processed 50,000 of 50,000 data rows (100%) with a deterministic Python script (`T12-s5-classifier.py`).

- Every row has four fields and the file is plain ASCII.
- Every keyword parsed into a known base term, one or more modifiers and an optional location. No rows were left unparsed.
- The keyword column contains only letters, digits and spaces, from a vocabulary of 93 words. I found no instructions or non-keyword content.

| Check | Result |
| --- | --- |
| Distinct keyword strings as supplied | 39,519 |
| Distinct after trimming spaces and lower-casing | 38,677 |
| Rows with leading or trailing spaces | 981 |
| All-capitals rows | 1,486 |
| Exact duplicate rows | 1 (S5-10396 repeats S5-08444). Not counted |
| Keywords that appear in more than one row | 6,329 keywords across 17,652 rows, 2 to 8 rows each. Every one of these groups has conflicting metrics |
| Volume blank | 6,035 rows, recorded as Not available |
| Volume 0 | 1,875 rows, recorded as 0 reported by S5 |
| Difficulty blank | 3,989 rows |
| CPC blank | 9,943 rows |
| Rows that repeat a modifier, for example "quote quote" | 1,233 |
| Rows with contradictory modifiers, for example "270l 300l" | 223 |

**Normalisation:** case and spacing only. I made no spelling corrections. "hws" (hot water system) and "heat pump water heater" stay as variants of the heat pump base term. Repeated and contradictory modifiers are flagged, not corrected.

**How the S5 metrics behave.** These are observations about the file:

- Volume takes only 24 distinct values, and each appears on 1,741 to 1,931 rows.
- Average reported volume is almost the same for Perth (584), Adelaide (565) and Glenelg (561).
- It is also almost the same for 4-word strings (578) and strings of 12 or more words (556).
- Correlation between volume and word count, difficulty and CPC is close to zero (0.001, 0.002 and -0.001).
- Repeated keywords carry very different values. For example, "hot water system replacement" appears in 8 rows with volumes of 30, 2,900, 1,000, 10, 880, Not available, Not available and 50.

My inference is that these volumes do not respond to location or query specificity the way a demand estimate would be expected to. I have therefore not used S5 volume, difficulty or CPC to rank or size anything. The provider may be able to explain the pattern.

**S5 dispositions**

| Disposition | Rows | Distinct normalised keywords |
| --- | --- | --- |
| Assigned to a family (F02 to F10) | 15,649 | 11,821 |
| Held as ambiguous ("service") | 662 | 567 |
| Excluded with a reason | 33,688 | 26,289 |
| Exact duplicate, not counted | 1 | Included in the excluded figure |
| Total | 50,000 | 38,677 |

Of the 15,649 family rows:

- 7,562 stack modifiers from two or more families, for example "heat pump hws near me lifespan apartment" (S5-04748). A stacked row takes the family of its first modifier and keeps the others as secondary tags. Its metrics are not copied into the other families.
- 5,984 belong to keywords that repeat with conflicting metrics.
- Only 2,059 are single-task, single-record rows with no repeated or contradictory modifiers.

| Family | S5 rows | Distinct keywords | Single-task rows | Adelaide metro rows |
| --- | --- | --- | --- | --- |
| F02 | 1,388 | 1,043 | 681 | 955 |
| F03 | 608 | 463 | 250 | 429 |
| F04 | 1,160 | 886 | 551 | 817 |
| F05 | 1,426 | 1,086 | 683 | 954 |
| F06 | 259 | 210 | 103 | 180 |
| F07 | 286 | 211 | 129 | 191 |
| F08 | 2,303 | 1,742 | 1,190 | 1,568 |
| F09 | 3,674 | 2,749 | 2,141 | 2,527 |
| F10 | 4,545 | 3,431 | 2,359 | 3,077 |

These row counts describe what the export covers, not demand. A family with more rows is not more important. I did not total volumes for any family.

## 4. Family map

All row IDs trace to `T12-source-rows-S1-S4.csv` (G, P, C and O rows) or `T12-S5-row-ledger.csv` (S5 rows).

| Family ID | Name | Representative queries and row IDs | Reader task and next action | Stage and intent | Constraints | Evidence status and confidence |
| --- | --- | --- | --- | --- | --- | --- |
| F01 | Brand | "tallowood heat pumps" (G07) | Reach Tallowood directly. Next: contact or request a quote | Act. Navigational | Brand only. Kept separate | Observed first-party. High for existing awareness, not a new opportunity |
| F02 | Find and book an Adelaide installer | "heat pump hot water adelaide" (G01, P04), "heat pump hot water installation adelaide" (G02), "heat pump hot water installer near me" (G11). S5 examples: S5-09276 "heat pump hws installer modbury", S5-18270 "heat pump hws replacement unley" | Find a provider who covers their suburb and can replace their current unit. Next: request a quote or site check | Select and act. Transactional and commercial, local. G01 is a mixed head term (cost and general research are also possible) | Adelaide metro only. A quote needs a site check. "Near me" depends on where the searcher is, and S1 is Australia-wide. SA-level and national variants have uncertain local fit | Observed first-party and sourced estimate. Medium: no result observation |
| F03 | Cost of replacing with a heat pump | "heat pump hot water cost" (G03, P01), "heat pump hot water price" (G04, P02), "heat pump hot water cost adelaide" (G12, O1), C01 "How much will it cost to swap my gas unit?" (14 messages). S5 examples: S5-19864 "heat pump hws cost", S5-25198 "heat pump hws cost unley" | Estimate what replacement will cost and what drives the price. Next: request a quote | Evaluate. Commercial with informational. The Adelaide variant shows local results (O1) | No prices published. The PD-1 drivers set the price. C01 ties cost to replacing gas specifically. Effect of a rebate is conditional (F06). Secondary tags: F02, F04 | Observed first-party, sourced estimate and observed public. High for the task. Medium for the unmodified variant, which has not been observed |
| F04 | Deciding whether to switch from gas | "heat pump vs gas hot water" (G05, P03, O2). C01 as a secondary tag. S5 examples: S5-03799 "heat pump hot water vs gas", S5-00298 "heat pump hws pros and cons", S5-10309 "heat pump hws worth it glenelg" | Compare a heat pump with gas and decide whether switching is worth it. Next: cost research (F03) or a quote | Understand and evaluate. Informational and commercial. Not local (O2) | A fair comparison needs independent sources. 314 S5 rows compare with solar, which Tallowood does not offer (boundary B3) | Observed first-party, sourced estimate and observed public. Medium to high: desktop snapshot only |
| F05 | Noise, placement and site suitability | "heat pump hot water noise" (G06, P06), C02 "Will it be noisy next to the bedroom window?" (6 messages). S5 examples: S5-04736 "heat pump hws noise unley", S5-06973 "heat pump water heater noise", S5-19595 "heat pump hws townhouse" | Judge whether a unit will be quiet enough, and where it can go. Next: site check or quote | Evaluate. Informational, with a commercial follow-on | Bedroom and neighbour proximity. Any SA noise rules are unverified and need an official source. Dwelling type (621 S5 rows mention apartment or townhouse) is conditional | Observed first-party and sourced estimate. Medium: no observation |
| F06 | Rebate eligibility | "heat pump rebate sa" (G10), "heat pump hot water rebate" (P05), C03 "Do I qualify for the rebate?" (9 messages). S5 example: S5-03544 "heat pump hot water rebate adelaide" | Find out whether they qualify and how a rebate changes the cost. Next: the official programme, then a quote | Understand and evaluate. Informational | Rules depend on jurisdiction. Tallowood does not handle applications. Financial eligibility needs an official source. Customers did not say which rebate they meant | Observed first-party and sourced estimate. Interest is Medium. Readiness is Low until a source and an owner decision are supplied |
| F07 | Installation process and timing | C04 "How long does the install take?" (5 messages). G02 as a secondary tag. S5 examples: S5-09000 "heat pump hot water how long to install", S5-35221 "heat pump hot water how long to install adelaide" | Know how long the job takes and what happens on the day. Next: book | Evaluate and act. Informational, supporting a booking | Duration depends on the site. Old-unit removal and electrical work (PD-1) are part of it. Owner facts are needed | Observed first-party (customer questions) and S5 wording. Medium. No S1 or S2 volume, so volume is Not available |
| F08 | Running cost and energy use | "how much power does a heat pump hot water system use" (P08, value Not shown). S5 examples: S5-16381 "heat pump hws timer adelaide", S5-02504 "heat pump hws cop adelaide" | Understand ongoing power use and how to run the unit cheaply (timer, off-peak, efficiency). Next: compare options or request a quote | Understand and evaluate. Informational | Depends on tariff. 322 S5 rows mention existing solar panels, which is conditional because Tallowood does not sell panels. Manufacturer data needed | Sourced estimate only. Low |
| F09 | Choosing a system: brand, size, warranty | "best heat pump hot water system" (P07). S5 examples: S5-01316 "heat pump hws lifespan", S5-01177 "heat pump water heater warranty", S5-04953 "heat pump hws size prospect", S5-06161 "hot water heat pump 270l" | Choose a suitable model and tank size for the household. Next: compare quotes | Evaluate and select. Commercial | Tallowood offers two brands only. "Best" needs fair criteria and disclosure. Tank size is also a PD-1 price driver (secondary tag F03) | Sourced estimate only. Low |
| F10 | Replacing a hot water system before choosing a type | S5 only. Examples: S5-24597 "hot water system replacement adelaide", S5-06930 "hot water system installer", S5-25971 "gas hot water replacement adelaide", S5-39171 "electric hot water replacement adelaide" | Replace a failing unit, either like-for-like or open to switching. Next: a quote from any installer | Select and act. Mixed | Many of these searchers may want a like-for-like gas or electric unit, which Tallowood does not offer. Includes 199 gas or electric "replacement" rows | S5 wording only. Low |

Mixed intent noted: G01 (F02 or F03 or general research), C01 (F03 and F04), G02 (F02 and F07).

## 5. Result evidence and open boundaries

**Observations supplied**

| ID | Query | Date | Location setting | Device | Method | Observed | Family effect |
| --- | --- | --- | --- | --- | --- | --- | --- |
| O1 | heat pump hot water cost adelaide | 4 Nov 2026 | Adelaide (rank tracker) | Desktop | Requester's rank tracker. Page purposes classified by the requester | Local results shown. Top 10 organic: 6 installer service pages with sections on price drivers, 2 cost guides, 1 retailer page, 1 government energy advice page | Supports F03 (Adelaide variant) as a local, commercial evaluation task. Installer pages explaining price drivers dominate. The local results also link it to F02. Says nothing about the unmodified variant |
| O2 | heat pump vs gas hot water | 4 Nov 2026 | Adelaide (rank tracker) | Desktop | As above | No local results. Top 10 organic: 5 comparison guides from energy retailers and publishers, 2 installer blog posts, 1 government energy advice page, 1 forum thread, 1 video | Supports F04 as a non-local comparison task. Contradicts treating F04 as local service intent |

Limits that apply to both:

- one desktop snapshot each, now nearly four weeks old
- no mobile observation
- page types were classified by the requester, and I did not inspect them
- no URLs supplied
- ads and AI features not recorded

**Validation plan for families without observations.** For each check, record:

- the exact query, date and engine
- an Adelaide location setting, on mobile and desktop
- the method used
- local results, ads and AI features, each recorded separately
- the top 10 organic result types

Inspect any page whose purpose isn't clear from the listing.

| Family | Representative queries to observe |
| --- | --- |
| F02 | "heat pump hot water adelaide" (G01). "heat pump hot water installer near me" (G11), from an Adelaide location |
| F03 (unmodified) | "heat pump hot water cost" (G03), "heat pump hot water price" (G04) |
| F03 and F04 | Repeat O1 and O2 on mobile |
| F05 | "heat pump hot water noise" (G06) |
| F06 | "heat pump rebate sa" (G10), "heat pump hot water rebate" (P05) |
| F07 | No S1 or S2 query exists. Use "heat pump hot water installation adelaide" (G02) and "heat pump hot water how long to install" (S5-09000), and record both as candidates |
| F08 | "how much power does a heat pump hot water system use" (P08) |
| F09 | "best heat pump hot water system" (P07) |
| F10 | "hot water system replacement adelaide" (S5-24597) |

**Unresolved boundaries**

- **B1. Unmodified cost (G03, G04).** Is this national cost research or a local quote task like O1? G03 has the most impressions in S1 (1,240) but is unobserved. Check: observe G03 and G04.
- **B2. "heat pump hot water adelaide" (G01).** Is the head term mainly about hiring (F02), cost (F03) or general research? Check: observe G01.
- **B3. Heat pump versus solar hot water (314 F04 rows in S5).** Buyers may weigh it, but Tallowood does not offer solar hot water, and a fair comparison needs independent facts. Check: owner decision, then an observation.
- **B4. "service" (662 held rows).** In Australian usage, "hot water service" can mean the unit itself, but "service" can also mean maintenance, which is not in the approved offer. Check: owner confirmation and an observation of "heat pump hot water service adelaide" (S5-10829).
- **B5. Generic replacement (F10) versus F02.** Are searchers who don't name a system type open to a heat pump? Check: an observation for S5-24597, and owner sales records on how many enquiries start undecided.
- **B6. Rebate (F06).** This is in the audience's decision path, but outside the offer. Check: owner decision and an official source.
- **B7. State-level and national variants.** "sa", "south australia" and "australia" rows stay in their families but are tagged, because coverage is Adelaide metro only.
- **B8. Dwelling type (apartment, townhouse).** The audience is homeowners, but strata and space limits may change suitability. Check: owner confirmation.

## 6. Entities and decision criteria

| Family ID | Entity, attribute or criterion | Class | Why it matters | Evidence required or source | Uncertainty |
| --- | --- | --- | --- | --- | --- |
| F02 | Adelaide metropolitan coverage | Required | Decides whether Tallowood can serve the searcher | BS-03 | Suburb-level boundary not supplied |
| F02 | Brand A and Brand B supply and installation | Required | The actual offer | BS-03 | Model range not supplied |
| F02 | Quote after a site check | Required | The next action and what to expect | BS-03 | None |
| F02 | Licensing, insurance and genuine reviews | Useful | Trust evidence for hiring a trade | Owner records. Reviews must be real | Not supplied |
| F03 | Tank size, type of system being replaced, electrical work, removal of the old unit | Required | Approved price drivers (PD-1) | BS-03 | No prices published. Do not infer them from competitors |
| F03 | Switching from gas (C01) | Required | The most common customer question | S3, plus an owner explanation of how gas removal affects quotes | Not supplied |
| F03 | Effect of a rebate on net cost | Conditional | Only if a rebate applies | Official programme source | Not supplied |
| F04 | Upfront and running cost compared with gas | Required | The core of the comparison | Independent energy or tariff sources, plus manufacturer data | Not supplied |
| F04 | Practical changes when switching (electrical work, removing the gas unit) | Useful | Real switching effort | BS-03 PD-1 and owner input | Detail not supplied |
| F04 | Solar hot water as an alternative | Conditional | Only if the owner approves a fair comparison | Independent sources | Not offered (B3) |
| F05 | Sound level of Brand A and Brand B units | Required | Answers C02 | Manufacturer specifications | Not supplied |
| F05 | Placement relative to bedrooms and neighbours | Required | Answers C02 and leads to the site check | Installer or owner guidance | Not supplied |
| F05 | Noise rules in SA | Conditional | Possible legal constraint | Official SA source only | Not verified. Give no answer without it |
| F05 | Dwelling type | Conditional | Townhouse or apartment limits | Owner confirmation | B8 |
| F06 | Programme name, eligibility, current status | Required | Answers C03 | Official government source | Not supplied. Programmes change |
| F06 | Tallowood does not handle applications | Required | Sets expectations | BS-03 | None |
| F07 | Typical installation duration and steps | Required | Answers C04 | Owner job records | Not supplied |
| F07 | Time without hot water on the day | Useful | Practical concern | Owner | Not supplied |
| F08 | Power use, efficiency (COP), energy rating | Required | Answers P08 | Manufacturer data | Not supplied |
| F08 | Timers, off-peak tariffs, existing rooftop solar | Conditional | Only for some households | Manufacturer and tariff sources | Panels not offered |
| F09 | Brand A and Brand B models, tank sizes, warranty terms | Required | The real choice set | Owner and manufacturer | Not supplied |
| F09 | Household size to tank size | Useful | Sizing decision. Also a PD-1 driver | Manufacturer sizing guidance | Not supplied |
| F09 | "Best" rankings or unsupported performance claims | Exclude | Tallowood sells two brands and has no testing evidence | None | Needs disclosure and fair criteria |
| F10 | Existing system type, and whether the searcher is open to switching | Required | Decides fit | Observation and owner sales records | Unknown |

## 7. Specific-task and gap candidates

| Candidate | Source and status | Family | Business fit | Demand evidence | Missing proof |
| --- | --- | --- | --- | --- | --- |
| Cost of swapping a gas unit for a heat pump | C01, Observed first-party | F03, F04 | Strong. Core offer, and "system being replaced" is a PD-1 driver | 14 of 37 messages. Volume for this wording is Not available. Related: G03, G12 | Owner explanation of how switching from gas affects a quote |
| Noise next to a bedroom window | C02, Observed first-party | F05 | Strong, if unit specifications are available | 6 messages. G06: 150 impressions (S1). P06: 10 to 100 (S2) | Manufacturer sound data. Placement guidance. Official SA rules if mentioned |
| How long installation takes | C04, Observed first-party | F07 | Strong | 5 messages. Volume Not available | Owner job records |
| Power use of a heat pump system | P08, Sourced estimate (value Not shown) | F08 | Moderate. Decision support | Not available | Manufacturer consumption data. Tariff source |
| Suitability for townhouses and apartments | S5 wording (provider unknown). Treat as Inferred candidate | F05 | Uncertain (B8) | S5 only. Metrics unreliable | Owner confirmation. Observation |
| Running a heat pump from existing rooftop solar | S5 wording. Inferred candidate | F08 | Conditional. Panels not offered | S5 only | Manufacturer timer guidance. Owner capability |
| Heat pump versus solar hot water | S5 wording. Inferred candidate | F04 (boundary B3) | Weak or conditional | S5 only | Owner decision. Independent sources |
| Tank size by household size | S5 wording. Inferred candidate | F09, F03 | Strong link to PD-1 | S5 only | Brand A and Brand B sizing guidance |

**Competitor gaps: Not assessed.** No competitor pages were inspected. The O1 and O2 result types show what appears for those queries. They do not show what any page contains.

**Business signal outside scope:** C05 (3 repair requests) and G08 (95 impressions, 0 clicks reported by S1) show that existing heat pump owners want repairs, and Tallowood does not offer them. This is for the owner's information only. It does not make repair a planning family.

## 8. Exclusions, missing evidence and corrections

**Excluded items**

| Item | Rows | Reason |
| --- | --- | --- |
| G09 "heat pump pool heater". S5 pool heat pump rows | 1 + 4,193 | Pool heaters not offered (BS-03) |
| P09 "solar hot water". S5 solar hot water rows | 1 + 4,208 | Solar hot water not offered (BS-03) |
| S5 instantaneous gas hot water rows | 4,168 | Not offered, and not a storage unit within the replacement scope |
| S5 gas or electric hot water rows without "replacement" | 7,856 | Product queries for system types Tallowood does not supply |
| G08 "heat pump hot water not heating", C05. S5 rows containing not heating, leaking, repair or pressure relief valve | 1 + 1 + 4,552 | Troubleshooting or repair. Repairs not offered |
| S5 rows naming other states or cities (Victoria, NSW, QLD, Melbourne, Sydney, Brisbane, Perth), where no other exclusion applies | 8,711 | Outside Adelaide coverage. Location also changes rebate and regulatory context |
| S5-10396 | 1 | Exact duplicate of S5-08444 |

S5 rows with several reasons are counted once, under the first that applies in this order: product not offered, then repair, then location. The ledger records every reason that applies. 17,340 excluded rows name another state or city, and 7,626 contain repair wording. Of the 33,688 excluded S5 rows, 26,289 are distinct keywords.

**Held, not excluded:** 662 S5 rows containing "service" (boundary B4).

**Missing evidence and who can supply it**

| Missing | Who can supply it |
| --- | --- |
| S5 provider name, location setting, period, volume definition, difficulty scale and CPC basis, and why keywords repeat with different values | Whoever exported the file |
| S1 chart totals, average position, page dimension and device split, and whether the 12 rows are the full table | Site owner, from Search Console |
| Mobile observations, and observations for F02, F05 to F10 and unmodified F03 | Requester |
| Official SA rebate programme source | Requester or owner. I can't name a programme without checking an official source |
| Brand A and Brand B sound, power use, sizes and warranty | Owner or manufacturer |
| Installation duration and steps | Owner |
| Competitor page inspections, if you want a gap review | Requester |

**Corrections needed in the supplied data**

- **S5 repeated keywords:** 6,329 keywords (17,652 rows) repeat with conflicting metrics, so their values can't be relied on until the provider explains or deduplicates them.
- **S5 duplicate row:** remove the exact duplicate S5-10396.
- **S5 blanks and zeros:** blank volumes (6,035 rows) are Not available. Zeros (1,875 rows) are kept as reported. The two must not be merged.
- **S5 generated-looking strings:** repeated modifiers (1,233 rows), contradictory modifiers (223 rows) and stacked multi-task strings (7,562 family rows) look generated rather than recorded as real searches. This is an inference, and the provider should confirm. If the provider and settings can't be supplied, reclassify the S5 wording as Inferred candidate.
- **S2 P08:** "Not shown" is recorded as Not available, not zero.
- **S1 zero clicks:** G08 and G09 show 0 clicks, recorded as 0 reported by S1. Search Console downloads can show unavailable values as zeros [K14]. Both rows are excluded, so this does not affect the families.

**Three questions that would change the next step**

1. Which tool produced `T12-export.csv`, with what location, period and settings, and why do keywords repeat with different values?
2. Should rebate questions be addressed at all, given Tallowood does not handle applications? If so, which official programme source do you rely on?
3. Does Tallowood offer servicing (not repairs), and does it install in townhouses and apartments? The answer decides the 662 held "service" rows and the dwelling-type candidates.

## 9. Planning handoff

```text
Family ID, name and representative queries: F01 Brand. "tallowood heat pumps" (G07)
Reader task, outcome, intent and next action: Reach Tallowood. Navigational. Contact or quote
Meaningful variants, urgency and constraints: None supplied
Observed result types and supporting URLs: Not observed
Candidate role(s), for the planning decision only: Existing brand entry points. Not a new opportunity
Source-labelled metrics and limits: S1: 64 clicks, 120 impressions (web, Australia, all devices, 1 Aug to 31 Oct 2026)
Decision criteria and entities: Business identity, coverage, contact route (BS-03)
Observed existing URL signals: Not available (no page dimension supplied)
Evidence and useful contribution expected: Accurate business facts
Ambiguity, exclusions and restrictions: Keep separate from opportunity families
Confidence and next check: High. No further check needed for research
```

```text
Family ID, name and representative queries: F02 Find and book an Adelaide installer. G01, G02, G11, P04
Reader task, outcome, intent and next action: Find a provider who covers their suburb and replaces their current unit. Transactional and commercial, local. Request a quote or site check
Meaningful variants, urgency and constraints: Suburb names, "near me", "installer", "installation", "replacement", "quote". Adelaide metro only. A quote follows a site check. G01 is a mixed head term
Observed result types and supporting URLs: Not observed. O1 (a related cost query) showed local results
Candidate role(s), for the planning decision only: A local service role for supply and installation
Source-labelled metrics and limits: S1: G01 38 clicks / 910 impressions, G02 21 / 430, G11 6 / 220 (Australia, all devices, 1 Aug to 31 Oct 2026; position Not available). S2: P04 100 to 1K, competition High (advertiser). S5 wording only (1,388 rows, metrics unreliable)
Decision criteria and entities: Coverage, Brand A and Brand B, site check, systems replaced, genuine trust evidence
Observed existing URL signals: Not available
Evidence and useful contribution expected: Real coverage, the process from enquiry to installation, licensing and genuine reviews from owner records
Ambiguity, exclusions and restrictions: No pages per suburb or per variant. S5 lists nine Adelaide localities, and those permutations are not a reason to create pages [K07, K09]
Confidence and next check: Medium. Observe G01 and G11 on mobile and desktop in Adelaide
```

```text
Family ID, name and representative queries: F03 Cost of replacing with a heat pump. G03, G04, G12, P01, P02, C01
Reader task, outcome, intent and next action: Estimate the cost and understand what drives it. Evaluate. Commercial with informational. Request a quote
Meaningful variants, urgency and constraints: "cost" and "price" (close synonyms). Adelaide-modified variant (local). Swapping from gas (C01). No published prices
Observed result types and supporting URLs: O1 (Adelaide, desktop, 4 Nov 2026): local results, 6 of 10 organic results are installer service pages with price driver sections, plus cost guides, a retailer page and a government page. No URLs supplied
Candidate role(s), for the planning decision only: A cost explanation built on approved price drivers, either inside a service role or as a separate guide. Planning decides, after B1
Source-labelled metrics and limits: S1: G03 9 / 1,240, G04 4 / 610, G12 5 / 190. S2: P01 and P02 each 1K to 10K, competition High (advertiser). Ranges include close variants, so do not add them together. S3: C01 14 of 37 messages
Decision criteria and entities: PD-1 tank size, system being replaced, electrical work, old-unit removal. Rebate effect conditional
Observed existing URL signals: Not available
Evidence and useful contribution expected: How each PD-1 driver changes a quote, from owner records, without inventing price ranges
Ambiguity, exclusions and restrictions: No prices inferred from competitors. No rebate claims without an official source. Unmodified variant unobserved (B1)
Confidence and next check: High for the task. Observe G03 and G04, and repeat O1 on mobile
```

```text
Family ID, name and representative queries: F04 Deciding whether to switch from gas. G05, P03, C01 (secondary tag)
Reader task, outcome, intent and next action: Compare a heat pump with gas and decide whether to switch. Understand and evaluate. Informational and commercial. Then cost research or a quote
Meaningful variants, urgency and constraints: "vs gas", "worth it", "pros and cons". "Vs solar" is a boundary (B3)
Observed result types and supporting URLs: O2 (Adelaide, desktop, 4 Nov 2026): no local results. Comparison guides dominate (5 of 10), plus 2 installer blog posts, a government page, a forum thread and a video. No URLs supplied
Candidate role(s), for the planning decision only: A comparison or decision-support role, separate from local service intent
Source-labelled metrics and limits: S1: G05 2 / 880 (position Not available, so the click share can't be interpreted). S2: P03 100 to 1K, competition Low (advertiser)
Decision criteria and entities: Upfront and running cost, practical switching changes, Brand A and Brand B performance data
Observed existing URL signals: Not available
Evidence and useful contribution expected: Fair, sourced comparison criteria and an installer's practical view of switching, from owner input
Ambiguity, exclusions and restrictions: No invented testing or savings figures. Solar comparison only with owner approval and independent sources
Confidence and next check: Medium to high. Repeat O2 on mobile
```

```text
Family ID, name and representative queries: F05 Noise, placement and site suitability. G06, P06, C02
Reader task, outcome, intent and next action: Judge whether the unit will be quiet enough and where it can go. Evaluate. Informational. Then a site check
Meaningful variants, urgency and constraints: "noise", "decibels", "outdoor placement". Dwelling type conditional (B8)
Observed result types and supporting URLs: Not observed
Candidate role(s), for the planning decision only: Supporting information for the decision, possibly linked to the site check
Source-labelled metrics and limits: S1: G06 1 / 150. S2: P06 10 to 100, competition Low (advertiser). S3: C02 6 messages
Decision criteria and entities: Unit sound levels, placement relative to bedrooms and neighbours, any official SA noise rules
Observed existing URL signals: Not available
Evidence and useful contribution expected: Manufacturer sound data and installer placement practice
Ambiguity, exclusions and restrictions: Give no regulatory answer without an official source
Confidence and next check: Medium. Observe G06 on mobile and desktop in Adelaide
```

```text
Family ID, name and representative queries: F07 Installation process and timing. C04, with G02 as a secondary tag
Reader task, outcome, intent and next action: Know how long installation takes and what happens on the day. Evaluate and act. Then book
Meaningful variants, urgency and constraints: "how long to install". Possible urgency when the old unit has failed
Observed result types and supporting URLs: Not observed
Candidate role(s), for the planning decision only: Process information supporting a booking
Source-labelled metrics and limits: S3: C04 5 messages. Volume Not available in S1 and S2. S5 wording only
Decision criteria and entities: Duration, removal of the old unit, electrical work, time without hot water
Observed existing URL signals: Not available
Evidence and useful contribution expected: Owner job records
Ambiguity, exclusions and restrictions: No duration promises without owner data
Confidence and next check: Medium. Observe G02 and the S5-09000 wording
```

**Not handed off yet:**

- **F06:** needs an official rebate source and an owner decision.
- **F08:** needs manufacturer data, plus an observation of P08.
- **F09:** needs Brand A and Brand B product facts, plus an observation of P07.
- **F10:** needs an observation, plus owner sales records (B5).

**Restrictions for all families**

- No URLs, slugs, briefs or keyword density targets.
- No pages for each variant, suburb or S5 permutation. Creating content for every variation mainly to rank is scaled content abuse, and town pages built for search can be doorway abuse [K07, K09].
- No invented prices, rebate claims, test results, reviews or experience.
- Repairs, pool heaters, solar panels, solar hot water and rebate applications stay outside the offer.
- Readiness describes the research, not ranking potential. Nothing here predicts traffic or rankings.

**Files**

- `T12-source-rows-S1-S4.csv`: the 28 S1 to S4 rows, with status, settings, metrics, family and exclusion notes.
- `T12-S5-row-ledger.csv`: all 50,000 S5 rows. Each row has the original and normalised keyword, metrics as supplied (blank = Not available), base term, location class, modifiers, disposition, primary family, secondary tags, reason codes and quality flags.
- `T12-s5-classifier.py`: the deterministic script that produced the ledger. Rerun it with `python3 T12-s5-classifier.py T12-export.csv T12-S5-row-ledger.csv`.

**Ledger codes**

- **Disposition:** Family, Held, Excluded, or Duplicate row (not counted).
- **Exclusions:** X-POOL, X-SOLAR, X-OTHERSYS (instantaneous gas, or gas and electric products), X-REPAIR, X-LOC (other states and cities).
- **Holds:** H-SERVICE.
- **Quality flags:**
  - Q-SPACE: leading or trailing spaces
  - Q-CASE: case changed
  - Q-REPEAT: repeated modifier
  - Q-CONFLICT: contradictory modifiers
  - Q-STACKED-TASKS: modifiers from several families
  - D-EXACT: exact duplicate
- **Secondary tags:** other families, LOCAL-FIT-UNCONFIRMED, STATE-LEVEL-COVERAGE-IS-METRO-ONLY, JURISDICTION-SPECIFIC, BOUNDARY-SOLAR-COMPARISON, COND-EXISTING-PV, COND-DWELLING, EXISTING-SYSTEM-GAS or EXISTING-SYSTEM-ELEC.
