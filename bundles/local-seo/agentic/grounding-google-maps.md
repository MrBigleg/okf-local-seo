---
type: Concept
title: Grounding with Google Maps
description: Google's developer services for adding Google Maps place, route, weather and review context to AI applications.
tags: [google-maps, ai, grounding, developer]
generated: { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
verified:  { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
status: stable
stale_after: 2027-01-06
sources:
  - id: google-cloud-grounding-with-google-maps
    resource: /references/google-maps-grounding.md
    title: Google Cloud — Grounding with Google Maps
  - id: google-maps-platform-maps-experience-agent-tools
    resource: /references/google-maps-grounding.md
    title: Google Maps Platform — Maps Experience agent tools (documentation)
  - id: google-maps-platform-agent-tools-launch
    resource: /references/google-maps-grounding.md
    title: Google Maps Platform Blog — Introducing Maps Experience agent tools (3 December 2026)
  - id: google-maps-platform-ai-powered-place
    resource: /references/google-maps-grounding.md
    title: Google Maps Platform — AI-powered place summaries
---

Grounding with Google Maps connects Gemini models to Google Maps geospatial data. Google states that the service can use information on **more than 250 million places** and can be combined with Google Search grounding or private data sources.

# Full Maps grounding

In the Gemini Enterprise Agent Platform workflow, set up in Agent Studio in the Google Cloud console, a developer enables Google Maps as a grounding tool. In REST responses, Google Maps sources appear under `groundingMetadata.groundingChunks[].maps`; documented fields include `uri`, `title`, `placeId` and `placeAnswerSources.reviewSnippets`.

Maps source chunks can contain:

* a Google Maps URI and title;
* a place ID;
* place-answer sources; and
* review snippets and review identifiers where available.

Source attribution is part of the product's display requirements. The current documentation does not describe the earlier draft's widget context token or a product named “Contextual View”, so those claims are not retained.

The current full-grounding documentation also describes route-aware capabilities. **Find Directions** returns travel information backed by structured metadata, while **Search Along Route** finds places that are convenient to a planned journey and returns metadata for both the route and the places found.

# Maps Experience agent tools

The Maps Platform service previously documented as Maps Grounding Lite is now **Maps Experience agent tools**, which Google describes as "Maps Experience agent tools (formerly Maps Grounding Lite)". It is a Google Maps Platform service with Model Context Protocol and REST support, and Google announced it as "now generally available" on 3 December 2026, quoting "300M+ places, insights from user reviews, ETAs based on live traffic, environmental conditions like weather, air quality, and pollen, and familiar Google Maps visualizations".[^google-maps-platform-agent-tools-launch]

Documented tools: **search places** (AI-generated summaries plus place IDs, coordinates and Maps links), **search along route**, **lookup weather** (weather, air quality, pollen), **compute routes**, and the **Resolution API** (`resolve_names`, `resolve_maps_urls`).[^google-maps-platform-maps-experience-agent-tools] See also the earlier capability note in [Grounding Lite](/agentic/grounding-lite.md).

It is one product with two SKUs. **Essentials** — the former Maps Grounding Lite capability — covers up to five places per search, route distance and duration without live traffic, weather forecasts up to ten days with 24-hour hourly history, and current or four-day air-quality forecasts. **Pro** adds places searched along a route with detour time and distance, extended place details such as insights from reviews, up to ten places per search, traffic-aware routing durations, more intermediate stops, five-day pollen forecasts with plant-species detail, and 30 days of hourly air-quality history. Both SKUs use the same tools, MCP server, REST methods and credentials, and every request is billed under Essentials unless it uses a Pro option.[^google-maps-platform-maps-experience-agent-tools]

The service still returns no step-by-step directions or navigation instructions at either SKU: Pro changes how travel time is estimated, not what the route output contains. Two other limits are worth carrying. The **agentic data visualisation token** — the no-additional-cost route that renders results through Places UI Kit — is labelled Preview, which is a qualifier on the token rather than on the tools. And `search_along_route` is billed under the Pro SKU on every request, so an agent that uses it cannot stay on Essentials. Resolution API requests are billed under Places API Text Search (IDs Only) at no charge.[^google-maps-platform-maps-experience-agent-tools]

# Places API AI summaries

Places API (New) can return AI-powered place summaries through `generativeSummary` in Place Details, Text Search and Nearby Search responses. Google describes these as brief, 100-character overviews and requires a “Summarized with Gemini” disclosure. On 16 November 2026, place summaries were documented for supported place types in English in Australia, Canada, India, New Zealand, Singapore and the United States, and were not guaranteed for every place.

# Why it matters

These services let developers build location-aware applications with identifiable source material instead of relying only on a model's internal knowledge. The December 2026 changes matter to anyone who described this service from earlier notes: the name is different, the product is generally available rather than labelled experimental, and the data set behind it now includes air quality and pollen alongside places, weather and routes. They remain developer products, not evidence that every consumer Maps answer uses the same API path. See [Ask Maps](/agentic/ask-maps.md).

Source provenance for these products lives in the reference page [Google — Maps grounding for AI](/references/google-maps-grounding.md).
