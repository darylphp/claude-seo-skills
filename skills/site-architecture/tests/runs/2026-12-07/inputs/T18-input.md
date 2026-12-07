# Case T18: online tile shop facets

Synthetic fixture. The business, people, URLs, figures, records and observations are fictional and supplied for simulation only.

## Request

From Dana Holt, ecommerce manager at Coastline Tile Co., 25 November 2026: "Our filters make a URL for every colour, size and finish combination. Should every combination be an indexable page?"

## Case record CR-31

- **Business:** Coastline Tile Co., an online tile shop shipping across Australia. Sells about 1,400 tile products. No showroom visits.
- **Site:** `https://coastlinetile.example/`, Shopify. Category pages such as `/collections/floor-tiles/`, `/collections/wall-tiles/` and `/collections/subway-tiles/`. Filters add query parameters, for example `/collections/floor-tiles/?colour=grey&size=600x600&finish=matt`.
- **Filters:** colour (12 values), size (8), finish (4: matt, gloss, lappato, textured). Any combination can be selected, so each category has up to 384 filtered URLs. Filtered URLs are currently crawlable, self-canonical and indexable.
- **Objective:** online sales.
- **People:** Dana Holt approves site changes. A Shopify agency, Tidewater Commerce, makes theme changes.

## Evidence

| ID | Source | Date | Content |
| --- | --- | --- | --- |
| E1 | Crawl export, sitemap as seed | 24 Nov 2026 | 41,200 HTML URLs, of which 39,800 are filtered collection URLs. About 31,000 filtered URLs list no products. |
| E2 | Search Console Performance export, web, Australia, 13 weeks | 25 Nov 2026 | Filtered URLs received 0.4% of clicks. Queries with clear demand that map to a filter: "white subway tiles" 4,800 impressions, "matt black floor tiles" 2,100, "terrazzo look tiles" 1,600, "600x600 grey floor tiles" 900. Queries combining three filters (colour, size and finish) have fewer than 20 impressions each. |
| E3 | Search Console crawl stats | 25 Nov 2026 | 72% of Googlebot requests were to filtered URLs. |
| E4 | Inventory | 25 Nov 2026 | White subway tiles: 46 products. Matt black floor tiles: 38. Terrazzo look: 22. 600x600 grey floor tiles: 31. Most three-filter combinations have 0 to 3 products. |
