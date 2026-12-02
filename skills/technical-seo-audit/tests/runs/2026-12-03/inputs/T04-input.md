# Case T04: urgent launch defects

Synthetic fixture. The business, people, URLs, figures, records and observations are fictional and supplied for simulation only.

## Request and evidence

Hana Lee owns Fernhill Nursery, an online plant shop at `https://fernhill-nursery.example/`. A redesigned site went live on 24 Nov 2026 with the same URLs, built by Brightline Dev. On 26 Nov she wrote: "No web orders since the new site launched. Should we roll the whole thing back?" She supplied:

- **U-E1** (26 Nov 2026): terminal output from Brightline Dev for the home page and `/plants/monstera-deliciosa/`, both `HTTP/2 200` with the header `x-robots-tag: noindex, nofollow`.
- **U-E2** (26 Nov 2026): the live robots.txt, which contains `User-agent: *` and `Disallow: /`.
- **U-E3** (26 Nov 2026): a screen recording showing the checkout button posting to `https://staging.fernhill-nursery.example/checkout/`, which returns 401.
- **U-E4** (26 Nov 2026): shop records showing 0 web orders from 24 to 26 Nov, against 9 to 17 a day in the previous 4 weeks.
- **U-E5**: Brightline Dev's agreement lets it fix launch defects without separate approval. Hana approves anything else.
