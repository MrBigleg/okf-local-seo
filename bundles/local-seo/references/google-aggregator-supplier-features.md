---
type: Reference
title: Google — Aggregator and supplier features in Search
description: Google's documentation for the multi-provider aggregator feature and the direct-provider supplier feature, including availability, AI Mode and AI Overviews eligibility, and the data-feed routes.
resource: https://developers.google.com/search/docs/appearance/aggregator-feature
publisher: Google (Search Central)
published: living document
accessed: 2026-12-06
confidence: high
scope: Google Search features for users in the EEA and South Africa. Google publishes no availability date per market, no participant list and no ranking effect. Read alongside /local-seo/eea-aggregator-supplier-features.md.
tags: [reference, google-search, eea, aggregator, supplier, vertical-search]
generated: { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
status: draft
sources:
  - id: google-search-aggregator-feature
    resource: https://developers.google.com/search/docs/appearance/aggregator-feature
    title: Google Search Central — Aggregator feature in Google Search
  - id: google-search-supplier-feature
    resource: https://developers.google.com/search/docs/appearance/supplier-feature
    title: Google Search Central — Supplier feature in Google Search
  - id: google-search-updates-2026-12
    resource: https://developers.google.com/search/updates
    title: Google Search Central — Documentation updates, December 2026 and September 2026 entries
---

Google manages two adjacent Search features for vertical and local results in the European Economic Area and South Africa. The documentation title still says "units" in parts, while the pages themselves now use "feature".

# Aggregator feature

A multi-provider feature "designed for Vertical Search Services (VSSs), including Online Travel Agencies (OTAs), Comparison Shopping Services, metasearch engines, and directories", for queries about "hotels, flights, long-distance trains, products, local businesses, and things to do". Eligible aggregators populate it; the top-ranked provider's results are expanded by default; users can switch to another provider from a list; only one aggregator feature shows at a time; clicks lead to the aggregator's own page.[^google-search-aggregator-feature]

Availability, as stated on the page: the EEA gets the aggregator feature "for queries related to hotels, flights, long distance trains or buses, products, local businesses, and things to do", while South Africa gets it "for queries related to hotels and flights" only. The page adds that the feature "can also appear in AI Mode and AI Overviews for users in the EEA where those generative AI features are available", and that eligibility there requires the site to be "included in Search generative AI features in Search Console".[^google-search-aggregator-feature]

Eligibility routes named: express interest through the Google Search Aggregator Features form for ground transportation, flights, hotels, local businesses and things to do (product queries follow the existing CSS product-page requirements instead); hold relevant content for the query type; supply data by direct feed or real-time API — Lodging Point of Interest Feed, Transport features API, Partner standard Live API, the CSS route, or the Local and things to do Point of Interest Feed; and comply with Search content policies.[^google-search-aggregator-feature]

# Supplier feature

A feature for direct providers — "for example, individual hotels or airlines, brick-and-mortar business owners, or providers of services like plumbing" — that "appears alongside the aggregator feature" and "only appears if the aggregator feature appears". Availability mirrors the aggregator feature: the EEA for the same query types, South Africa for hotels and flights, and it "can also appear in AI Mode and AI Overviews for users in the EEA" subject to the same Search Console generative-AI inclusion requirement. The page's own participation requirement is that the site serves users in the EEA or South Africa and the business is a direct provider.[^google-search-supplier-feature]

# Documentation history

Search Central's updates page records the sequence: local business query support was added to the aggregator and supplier units in September 2026; "things to do" query support followed in November 2026; on 2 December 2026 the units were "expanded … to include South Africa"; and on 3 December 2026 the aggregator and supplier documentation was updated "to reflect that these features can also appear in AI Mode and AI Overviews".[^google-search-updates-2026-12]

# Limits of the documentation

The pages publish no effective dates, no list of approved participants, no ranking or visibility effect, and no statement about how results are ordered beyond "what is most helpful to users". Local business and things-to-do data arrive through a POI feed integration rather than through Google Business Profile, and the pages do not mention Business Profile at all.
