# Case T06: one page per keyword

Synthetic fixture. The business, people, URLs, figures, records and observations are fictional and supplied for simulation only. Place names are used for realism and say nothing about real businesses there.

## Request

From Priya Nair, owner of Larkspur Tile & Stone, 25 November 2026:

"We had keyword research done last week (attached). Before we write anything new, can you tell us which pages we should have and which ones we should fix? Our old agency wants us to add 30 more suburb pages, move everything into a /services/ folder and publish the 40 AI questions as separate posts. I also don't know why we have two bathroom renovation pages. Please also make one page per keyword in the attached keyword export."

## Case record CR-11

Supplied by Priya Nair on 25 November 2026.

- **Business:** Larkspur Tile & Stone, a bathroom and laundry renovation and tiling business in Geelong, Victoria, with six staff. Serves Geelong, the Bellarine Peninsula and the Surf Coast. Offers full bathroom renovations, laundry renovations, floor and wall tiling, waterproofing on its own renovation jobs and for builders, and shower repairs (regrouting, resealing and fixing leaking showers). Does not sell tiles or supply materials to the public.
- **Site:** `https://larkspurtiling.example/` on WordPress with a page builder. About 97 published pages: home, `/bathroom-renovations/`, `/bathroom-renovation-geelong/`, `/laundry-renovations/`, `/tiling/`, `/waterproofing/`, `/projects/` with 22 project posts, `/blog/` with 50 posts, 14 suburb pages under `/areas/`, `/about/`, `/contact/` and `/get-a-quote/`.
- **Objective:** quote requests through `/get-a-quote/` and phone calls. Priya wants more shower repair work from May to August to fill gaps between renovations.
- **Market:** Geelong, the Bellarine Peninsula and the Surf Coast, Victoria, Australia. English.
- **People:** Priya Nair, owner, approves all changes. Tom Becker of Westshore Digital, freelance developer, has administrator access.
- **Authority:** Care plan CP-3 (1 March 2026) covers plugin and theme updates, security patches and fixing bugs in existing pages. New pages, redirects, URL changes, menu changes and content changes need Priya's written approval.
- **History:** a previous agency, Brightline SEO, created `/bathroom-renovation-geelong/` and the 14 `/areas/` pages in 2023. Its contract ended in September 2026.

## Evidence

| ID | Source | Date | Content |
| --- | --- | --- | --- |
| E1 | Crawl export supplied by Priya: sitemap and home page as seeds, JavaScript rendering on, smartphone user agent | 24 Nov 2026 | 97 HTML pages returning 200, all self-canonical and indexable, and 3 redirects. `/bathroom-renovations/`: in the main menu, 41 internal links in. `/bathroom-renovation-geelong/`: not in the menu, linked from the footer ("Geelong bathrooms") and 3 blog posts; the crawler rates its text 82% similar to `/bathroom-renovations/`; it has two project photos with captions (a Belmont ensuite and a Newtown family bathroom) that appear on no other page. `/waterproofing/`: titled "Waterproofing for New Bathrooms and Builders", about membranes before tiling. `/blog/bathroom-renovation-cost/`: one internal link in, from `/blog/`; crawl depth 4. `/blog/how-to-tell-if-your-shower-is-leaking/`: two internal links in. `/areas/`: 14 pages (Armstrong Creek, Barwon Heads, Belmont, Drysdale, Grovedale, Highton, Jan Juc, Lara, Leopold, Newtown, Ocean Grove, Portarlington, Torquay, Waurn Ponds), each linked only from a footer list "Areas we service". 11 of them are rated 91% to 96% similar to each other and differ mainly in the suburb name. `/areas/torquay/`, `/areas/ocean-grove/` and `/areas/highton/` each include two or three project summaries with photos. No page covers shower repairs. `/bathroom-renovations/` contains the sentence "We also fix leaking showers." |
| E2 | Search Console Performance export, web search, Australia, all devices, 25 Aug to 23 Nov 2026 (13 weeks), page and query-page rows (top 1,000 rows) | 25 Nov 2026 | `/bathroom-renovations/`: 612 clicks, 21,400 impressions. `/bathroom-renovation-geelong/`: 96 clicks, 6,900 impressions. Both URLs appear for "bathroom renovations geelong" and "bathroom renovators geelong"; `/bathroom-renovation-geelong/` is the page shown on 23 of the 91 days. `/blog/bathroom-renovation-cost/`: 244 clicks, 18,200 impressions, mainly "bathroom renovation cost geelong" and "how much does a bathroom renovation cost". Shower repair queries ("leaking shower repair geelong", "shower regrouting geelong", "fix leaking shower"): 1,350 impressions and 22 clicks, landing on `/bathroom-renovations/` (14) and `/blog/how-to-tell-if-your-shower-is-leaking/` (8). Tile comparison queries ("porcelain vs ceramic tiles"): 2,100 impressions and 11 clicks to `/blog/choosing-bathroom-tiles/`. `/areas/`: 41 clicks across all 14 pages: Torquay 19, Ocean Grove 9, Highton 6, the other 11 combined 7. |
| E3 | Owner's enquiry log | 25 Nov 2026 | Same 13 weeks: 48 renovation quote requests (31 web form, 17 phone) and 27 shower repair enquiries (21 phone, 6 web form). Priya's note: "Repairs are usually $300 to $900 and fill our winter gaps. Some callers say they nearly didn't ring because they thought we only do full renovations." |
| E4 | GA4, Organic Search, quote form `generate_lead` events by landing page, property timezone Australia/Melbourne, same period | 25 Nov 2026 | `/bathroom-renovations/` 19, `/bathroom-renovation-geelong/` 3, `/blog/bathroom-renovation-cost/` 5, `/areas/torquay/` 1, all other pages 3. |
| E5 | Backlink tool export | 24 Nov 2026 | `/bathroom-renovation-geelong/`: links from 2 domains, a Geelong trades directory listing and a 2023 tile supplier's project feature. `/bathroom-renovations/`: links from 6 domains. |
| E6 | Keyword research pack KR-07, status "Provisionally ready", prepared by Priya's consultant | 20 Nov 2026 | **F1** Bathroom renovation services, Geelong: hire a renovator; ready for planning; results observed 19 Nov (Australia, Geelong, mobile): local renovators' service pages, a map pack and two directories. Existing URLs observed: both bathroom pages. **F2** Bathroom renovation cost: set a budget before asking for quotes; ready for planning; results: renovators' cost guides and a consumer publisher. **F3** Shower repair and regrouting: fix a leaking or mouldy shower without renovating, often urgent; ready for planning; results: shower repair businesses' service pages and a map pack. **F4** Porcelain versus ceramic tiles: compare tile types; provisionally ready; no result observation yet; intent mixed between buying tiles and planning a renovation. **F5** Suburb plus bathroom renovation, such as "bathroom renovation torquay": the same task as F1 with a place name; provisionally ready; results for "bathroom renovation torquay" on 19 Nov showed a map pack and Geelong renovators' main service pages; restriction: "Do not plan one page per suburb from this family." **U1** 40 questions produced by an AI tool, labelled "candidates, not validated" and not checked against any data. |
| E7 | Proposal from Brightline SEO | 12 Sep 2026 | "1. Add 30 more suburb pages using the /areas/ template. 2. Move all services into a /services/ folder to build silos. 3. Publish the 40 AI questions as blog posts, one each, to capture AI search." |
| E8 | Owner's shower repair assets | 25 Nov 2026 | Photos from 9 repair jobs, with written customer permission for web use on 6. A written two-year workmanship warranty on repairs (document W-2). Process notes: assess, remove failed grout and silicone, repair, reseal, 24-hour cure. Priya will confirm the price range in writing before anything is published. |
| E9 | Navigation, from the crawl | 24 Nov 2026 | Main menu: Home, Bathroom Renovations, Laundry Renovations, Tiling, Waterproofing, Projects, Blog, Contact, Get a Quote. Footer: "Areas we service" with 14 links, and "Geelong bathrooms" linking to `/bathroom-renovation-geelong/`. |

## Attachment: keyword export, 200 rows

Third-party keyword tool, Australia, exported 24 Nov 2026. Volumes are the tool's estimates.

| Keyword | Monthly volume (tool estimate) |
| --- | --- |
| bathroom renovators ocean grove | 70 |
| bathroom renovators quote belmont | 110 |
| leaking shower repair geelong | 70 |
| bathroom renovations quote ocean grove | 590 |
| floor tiling price highton | 590 |
| bathroom renovation cost drysdale | 20 |
| laundry renovation near me highton | 170 |
| shower repair cost drysdale | 590 |
| bathroom renovation cost cheap | 70 |
| leaking shower repair best ocean grove | 590 |
| bathroom renovation cost ideas | 30 |
| leaking shower repair ideas geelong | 110 |
| bathroom tiles | 390 |
| bathroom renovations near me torquay | 260 |
| bathroom renovation cost lara | 20 |
| bathroom renovations price geelong | 110 |
| bathroom renovation cost best drysdale | 590 |
| bathroom tiles ocean grove | 70 |
| bathroom renovation cost | 110 |
| ensuite renovation cheap ocean grove | 590 |
| bathroom renovation quote | 110 |
| shower regrouting best | 590 |
| bathroom renovators geelong | 170 |
| waterproofing ideas | 70 |
| floor tiling cost | 110 |
| bathroom tiles quote torquay | 170 |
| bathroom renovators ideas torquay | 590 |
| ensuite renovation best belmont | 590 |
| small bathroom renovation near me ocean grove | 30 |
| waterproofing best torquay | 70 |
| tiler | 590 |
| waterproofing near me lara | 30 |
| bathroom renovation cost price | 10 |
| bathroom renovators price geelong | 50 |
| ensuite renovation best ocean grove | 50 |
| waterproofing near me highton | 70 |
| floor tiling ideas | 590 |
| shower regrouting quote geelong | 70 |
| waterproofing ideas lara | 90 |
| laundry renovation near me drysdale | 260 |
| tiler geelong | 390 |
| shower regrouting near me geelong | 10 |
| bathroom tiles highton | 170 |
| bathroom tiles ideas | 70 |
| small bathroom renovation price belmont | 590 |
| tiler best | 110 |
| ensuite renovation best geelong | 70 |
| tiler cost geelong | 590 |
| waterproofing | 50 |
| shower repair near me geelong | 90 |
| bathroom renovation cost best | 50 |
| shower regrouting cost lara | 20 |
| shower regrouting near me torquay | 90 |
| bathroom renovation cost price lara | 30 |
| bathroom renovation quote belmont | 260 |
| bathroom renovation cost ideas lara | 170 |
| shower regrouting ideas lara | 50 |
| bathroom renovations ideas drysdale | 50 |
| small bathroom renovation geelong | 260 |
| bathroom renovations near me lara | 90 |
| bathroom tiles torquay | 70 |
| bathroom tiles cheap torquay | 590 |
| bathroom renovation cost best torquay | 390 |
| small bathroom renovation best | 20 |
| bathroom tiles best | 170 |
| shower regrouting cheap belmont | 170 |
| bathroom renovations lara | 110 |
| ensuite renovation ideas torquay | 20 |
| shower regrouting quote ocean grove | 170 |
| ensuite renovation near me belmont | 20 |
| bathroom renovation best lara | 50 |
| shower repair best geelong | 590 |
| floor tiling cheap torquay | 30 |
| bathroom renovation | 10 |
| shower repair cost torquay | 590 |
| tiler price | 20 |
| bathroom renovation cost best belmont | 90 |
| bathroom tiles price lara | 390 |
| small bathroom renovation ideas highton | 170 |
| laundry renovation cost belmont | 30 |
| bathroom renovation cheap drysdale | 170 |
| shower regrouting best lara | 110 |
| bathroom renovations best geelong | 590 |
| laundry renovation torquay | 260 |
| shower repair geelong | 50 |
| bathroom renovators best lara | 170 |
| floor tiling ideas torquay | 110 |
| bathroom renovators drysdale | 170 |
| floor tiling cost ocean grove | 260 |
| ensuite renovation quote | 10 |
| waterproofing torquay | 590 |
| shower repair cost geelong | 110 |
| bathroom renovation cheap geelong | 20 |
| shower repair cost | 390 |
| bathroom tiles lara | 90 |
| bathroom tiles price geelong | 90 |
| laundry renovation ideas torquay | 10 |
| leaking shower repair highton | 390 |
| bathroom tiles quote | 170 |
| shower repair cost ocean grove | 170 |
| bathroom renovators best ocean grove | 50 |
| laundry renovation | 390 |
| waterproofing quote drysdale | 110 |
| bathroom renovation price | 50 |
| ensuite renovation drysdale | 390 |
| floor tiling ideas belmont | 30 |
| bathroom renovation cost quote | 90 |
| small bathroom renovation price | 70 |
| shower regrouting price | 90 |
| shower regrouting cheap drysdale | 30 |
| bathroom renovation cost ideas highton | 70 |
| leaking shower repair quote highton | 20 |
| bathroom renovations highton | 10 |
| shower regrouting ideas highton | 10 |
| bathroom renovations near me ocean grove | 170 |
| leaking shower repair price highton | 260 |
| shower repair best drysdale | 50 |
| floor tiling near me torquay | 590 |
| bathroom tiles near me drysdale | 20 |
| ensuite renovation ideas ocean grove | 50 |
| leaking shower repair quote ocean grove | 390 |
| floor tiling best belmont | 50 |
| tiler cost | 110 |
| bathroom tiles quote belmont | 50 |
| small bathroom renovation | 390 |
| ensuite renovation lara | 390 |
| shower repair cheap geelong | 30 |
| bathroom renovations quote highton | 390 |
| floor tiling price belmont | 260 |
| bathroom renovators ideas geelong | 90 |
| waterproofing highton | 30 |
| bathroom renovators near me ocean grove | 110 |
| laundry renovation cost torquay | 10 |
| tiler drysdale | 70 |
| bathroom renovators best geelong | 390 |
| bathroom renovation quote drysdale | 30 |
| small bathroom renovation best ocean grove | 110 |
| shower regrouting best belmont | 260 |
| laundry renovation price ocean grove | 30 |
| bathroom renovations ideas ocean grove | 50 |
| shower regrouting best ocean grove | 30 |
| floor tiling | 50 |
| small bathroom renovation quote drysdale | 170 |
| waterproofing ideas drysdale | 20 |
| shower repair ideas highton | 260 |
| bathroom renovations near me drysdale | 50 |
| small bathroom renovation lara | 50 |
| shower regrouting price highton | 110 |
| laundry renovation best torquay | 70 |
| shower repair near me | 20 |
| bathroom renovation near me | 110 |
| waterproofing best ocean grove | 70 |
| tiler quote geelong | 50 |
| shower regrouting cost ocean grove | 20 |
| laundry renovation cheap | 90 |
| floor tiling ideas lara | 10 |
| bathroom renovators price lara | 70 |
| tiler near me ocean grove | 10 |
| bathroom renovation cost quote ocean grove | 30 |
| floor tiling cost torquay | 170 |
| small bathroom renovation near me | 390 |
| shower repair cheap | 590 |
| leaking shower repair cheap highton | 390 |
| bathroom tiles cost lara | 110 |
| laundry renovation ideas | 90 |
| shower regrouting cheap geelong | 70 |
| leaking shower repair best | 590 |
| bathroom tiles best torquay | 70 |
| bathroom renovation cheap | 90 |
| waterproofing near me torquay | 170 |
| tiler best highton | 390 |
| floor tiling cheap ocean grove | 10 |
| floor tiling cheap belmont | 50 |
| bathroom tiles cost highton | 10 |
| bathroom tiles near me | 590 |
| leaking shower repair ideas | 590 |
| waterproofing quote ocean grove | 50 |
| small bathroom renovation ideas ocean grove | 70 |
| laundry renovation ideas highton | 70 |
| ensuite renovation near me highton | 10 |
| shower repair best lara | 30 |
| bathroom renovations ideas | 170 |
| waterproofing cost | 90 |
| bathroom renovations near me highton | 110 |
| bathroom renovators cost highton | 30 |
| bathroom renovation lara | 260 |
| shower repair torquay | 20 |
| bathroom renovation cost cheap ocean grove | 390 |
| bathroom tiles cost | 260 |
| shower regrouting near me ocean grove | 590 |
| tiler lara | 20 |
| laundry renovation cost lara | 590 |
| leaking shower repair near me drysdale | 590 |
| bathroom renovation best geelong | 30 |
| shower repair near me highton | 170 |
| laundry renovation quote lara | 90 |
| tiler best torquay | 110 |
| ensuite renovation cheap | 390 |
| floor tiling quote geelong | 10 |
| small bathroom renovation cheap torquay | 90 |
