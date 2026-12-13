---
type: Concept
title: "Restaurant Schema"
description: "The Restaurant Schema.org type: the LocalBusiness subtype Google rewards with the most generous rich-result surface, inheriting the full LocalBusiness property set plus four restaurant-specific properties from FoodEstablishment."
tags: [local-seo, on-page-seo, restaurants, schema, structured-data]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: sterling-sky
    resource: /references/sterling-sky.md
    title: "Sterling Sky"
  - id: schemaorg
    resource: https://schema.org
    title: "https://schema.org"
  - id: validatorschemaorg
    resource: https://validator.schema.org
    title: "https://validator.schema.org"
  - id: searchgooglecomtestrich-results
    resource: https://search.google.com/test/rich-results
    title: "https://search.google.com/test/rich-results"
---

# Restaurant Schema

The `Restaurant` Schema.org type: the LocalBusiness subtype Google rewards with the most generous rich-result surface (review stars, hours, price range, menu link, reservations). Inherits the full LocalBusiness property set plus four restaurant-specific properties from `FoodEstablishment`.

Type chain: `Thing` → `Place` / `Organization` → `LocalBusiness` → `FoodEstablishment` → `Restaurant`.

## Restaurant-Only Properties

- `acceptsReservations` (Boolean / URL): `true`, `false`, or a reservations URL. URL form is preferred when paired with Reserve with Google.
- `hasMenu` (`Menu` / URL / Text): structured `Menu` object > URL > free text, in descending order of signal strength. Mirrors the [Structured Menu](/gbp/structured-menu.md) hierarchy on GBP.
- `servesCuisine` (Text, multi-valued): cuisine strings. Must match GBP category and on-page copy.

## Minimum Viable Restaurant Markup

```json
{
  "@context": "https://schema.org",
  "@type": "Restaurant",
  "name": "...",
  "url": "...",
  "telephone": "...",
  "address": { "@type": "PostalAddress", "...": "..." },
  "openingHours": ["..."],
  "servesCuisine": ["..."],
  "priceRange": "$$",
  "hasMenu": "..."
}
```

Plus `geo`, `image`/`logo`, `aggregateRating` + `review` for full rich-result coverage.

## Sibling Subtypes (use the more specific one when applicable)

- `FastFoodRestaurant` (drive-thru chains, counter-service)
- `BarOrPub`
- `CafeOrCoffeeShop`
- `Bakery`
- `IceCreamShop`
- `Brewery` / `Winery` / `Distillery`

A coffee shop marked `@type: Restaurant` is under-specified the same way a generic `LocalBusiness` is for a plumber. Same rule from [LocalBusiness Schema](/local-seo/local-schema.md) applies.

## Cross-Channel Consistency

The strings used in `servesCuisine`, on-page menu items, GBP categories, and the GBP [Structured Menu](/gbp/structured-menu.md) item names should align. [Sterling Sky](/references/sterling-sky.md)'s Caesar-salad case (see gbp-ranking-guide-2025) demonstrates that exact-string menu naming is a confirmed GBP ranking factor; the same exact-string discipline applies to schema cuisine and menu data.

## hasMenu Signal Hierarchy

| Form | Signal |
|---|---|
| Plain URL to menu page | Lowest |
| Free-text menu | Low (rarely useful) |
| Structured `Menu` object with `MenuSection` and `MenuItem` children | Highest |

Structured `Menu` markup parallels what the GBP Structured Menu provides on the maps side. Use both; they reinforce each other.

## Agentic Commerce Readiness

For [Agentic Commerce](/agentic/agentic-commerce.md), restaurant schema should support action, not only display. The most important fields are `hasMenu`, `acceptsReservations`, `servesCuisine`, hours, location, and stable booking or ordering URLs.

Schema should match the GBP [Structured Menu](/gbp/structured-menu.md) and live menu source. Any mismatch in price, availability, cuisine, or reservation path creates risk when an AI assistant recommends or initiates a booking.

## Validation

- [Schema.org validator](https://validator.schema.org/) for syntactic correctness
- [Google Rich Results Test](https://search.google.com/test/rich-results) for rich-result eligibility (Restaurant is a supported rich-result type)

## Where It Fits

- Source reference: schema-org-restaurant
- Parent type rules: [LocalBusiness Schema](/local-seo/local-schema.md)
- GBP-side menu strategy: [Structured Menu](/gbp/structured-menu.md)
- 2026 vertical playbook: restaurant-gbp-playbook-2026
- Page surface where this lives: [Local Landing Page](/local-seo/local-onpage.md)
