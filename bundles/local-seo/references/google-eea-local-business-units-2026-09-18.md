---
type: Reference
title: "Google EEA aggregator and supplier units add local business queries (Search Central changelog, 2026-09-18)"
description: "Google's Search Central changelog entry for 18 September 2026 records that the aggregator unit and supplier unit, the two Search result units built for the European Economic Area (EEA), were updated to include support for local business queries."
resource: https://developers.google.com/search/updates
publisher: "Google (Search Central + Actions Center — Local Vertical Search Service)"
published: "2026-09-18"
accessed: 2026-09-20
confidence: high
scope: "Primary source summary for Google EEA aggregator and supplier units add local business queries (Search Central changelog, 2026-09-18)."
tags: [reference, aggregator-unit, data-feeds, eea, google-search, local-seo, supplier-unit]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-eea-local-business-units-2026-09-18
    resource: https://developers.google.com/search/updates
    title: "Google EEA aggregator and supplier units add local business queries (Search Central changelog, 2026-09-18)"
---

# Google EEA aggregator and supplier units add local business queries (Search Central changelog, 2026-09-18)

Google's Search Central changelog entry for **18 September 2026** records that the **aggregator unit** and **supplier unit** — the two Search result units built for the European Economic Area (EEA) — were updated to include **support for local business queries**. Before this entry, both units were documented only for hotels, flights, long distance trains or buses, and products.

The change matters to local discovery because it opens a documented, feed-based surface for EEA local-business queries where directory/aggregator inventory is populated by a partner **Point of Interest (POI) feed** rather than by [Google Business Profile](/gbp/google-business-profile.md) data.

## Primary sources

| Source | URL | Date |
| --- | --- | --- |
| Search Central changelog entry | [developers.google.com/search/updates](https://developers.google.com/search/updates) | 2026-09-18 (accessed 2026-09-20) |
| Aggregator unit doc | [developers.google.com/search/docs/appearance/aggregator-unit](https://developers.google.com/search/docs/appearance/aggregator-unit) | page footer: last updated 2026-09-08 UTC (accessed 2026-09-20) |
| Supplier unit doc | [developers.google.com/search/docs/appearance/supplier-unit](https://developers.google.com/search/docs/appearance/supplier-unit) | accessed 2026-09-20 |
| Local VSS Point of Interest feed spec | [developers.google.com/actions-center/verticals/local_vss/reference/poi-feed-doc](https://developers.google.com/actions-center/verticals/local_vss/reference/poi-feed-doc) | accessed 2026-09-20 |

Changelog wording, quoted verbatim:

> **Added local business query support to the aggregator and supplier units**
> *What:* Updated the aggregator unit and supplier unit documentation to include support for local business queries.
> *Why:* The aggregator unit and supplier unit now support local business queries.

A related changelog entry dated **8 September 2026** added "documentation about regional differences in Search experience", covering aggregator units, supplier units and carousels in certain countries.

## What the two units are

- **Aggregator unit** — a multi-provider feature for approved Vertical Search Services (VSSs): online travel agencies, comparison shopping services, metasearch engines and directories. The top-ranked provider's results are expanded by default, users can switch providers, and only one aggregator unit shows at a time. Clicks inside the unit lead to the aggregator's own site.
- **Supplier unit** — a companion feature for **direct providers** (Google's own examples: individual hotels or airlines, brick-and-mortar business owners, or providers of services like plumbing). It **only appears if the aggregator unit appears**.

Both pages still open with EEA framing: people in EEA countries searching for things like "hotels near me" see these units, and eligibility requires serving EEA users.

## What changed for local queries

- Aggregator doc, best practices: "For flight and transport queries, the unit is populated by real-time APIs. **For lodging and local business queries, the unit is populated by direct data feed integrations.**"
- Aggregator doc, eligibility: approved VSS status, relevant content, and required data. For local business queries this routes to the Actions Center **Point of Interest (POI) feed** spec rather than the Lodging POI, Transport features API or flight live-API routes.
- POI feed (Local VSS) structure: entities are typed `VssPoi` with a required `category` of `HOTEL` or `LOCAL`; local entities carry `local_data` with `business_hours`, `price_range`, `establishment_category` and `brand_landing_pages`, plus name, location, displayed address, images (max 5), rating and review count.
- Feed operation: upload to the **local POI SFTP server daily as full refreshes**, one aggregated JSON (GZIP recommended) file per upload — the spec explicitly rejects one-file-per-entity and per-country file splitting. `name`, `description` and `display_address` support localized strings via a `default_locale` plus `localizations` list.
- Aggregator data scope note in the spec: `url` is "used just for matching purposes, not for display".

## Limitations and evidence gaps

- **EEA-scoped.** Availability lines on both pages still enumerate hotels, flights, long distance trains or buses, and products; the local-business wording appears in the best-practices/feed text and the 18 September changelog entry. Treat "EEA local business queries are supported" as documented, and treat the exact query set and rollout breadth as **not fully re-specified in the availability sections**.
- **No stated relationship to the local pack or Business Profiles.** Neither Search Central page mentions the local pack or GBP. A secondary report (Search Engine Journal, 2026-09-18) says the Actions Center page states the aggregator unit "replaces existing units" for local searches; that sentence was not found in the POI feed spec text read for this page, so it is recorded here as **unverified secondary reporting**, not as a Google statement.
- **Eligibility is gated.** Aggregators need VSS approval, the required feed, and quality compliance. Direct providers need to serve EEA users; the supplier page does not require an extra feed from them.

## Discovery and corroboration

- Search Engine Roundtable, "[Google Supports Local Business Queries In Aggregator & Supplier Search Units](https://www.seroundtable.com/google-local-business-query-units-42115.html)" (Barry Schwartz, 2026-09-18) — discovery surface; the changelog and docs above are the evidence.
- Search Engine Journal, "[Google Adds Local Businesses To EEA Search Result Units](https://www.searchenginejournal.com/google-adds-local-businesses-to-eea-search-result-units/589955/)" (2026-09-18) — secondary analysis; EEA framing and the "replaces existing units" claim come from here.
