---
type: Reference
title: Google — Maps grounding for AI (full grounding, Maps Experience agent tools, place summaries)
description: Google's developer documentation for grounding AI models with Google Maps data, including Maps Experience agent tools (formerly Maps Grounding Lite) and Places API AI summaries.
resource: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps
publisher: Google (Google Cloud / Google Maps Platform)
published: living document
accessed: 2026-12-06
confidence: high
scope: Developer-product capabilities for Maps grounding. Does NOT establish that every consumer Maps answer uses these API paths.
tags: [reference, google-maps, ai, grounding, developer]
generated: { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
verified:  { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
status: stable
stale_after: 2027-01-06
sources:
  - id: google-cloud-grounding-with-google-maps
    resource: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps
    title: Google Cloud — Grounding with Google Maps
  - id: google-maps-platform-maps-experience-agent-tools
    resource: https://developers.google.com/maps/ai/maps-experience-agent-tools
    title: Google Maps Platform — Maps Experience agent tools
  - id: google-maps-platform-agent-tools-launch
    resource: https://mapsplatform.google.com/resources/blog/introducing-maps-experience-agent-tools-build-ai-experiences-with-real-world-context
    title: Google Maps Platform Blog — Introducing Maps Experience agent tools (3 December 2026)
  - id: google-maps-platform-ai-powered-place
    resource: https://developers.google.com/maps/documentation/places/web-service/place-summaries
    title: Google Maps Platform — AI-powered place summaries
---

The Google developer documentation underpinning the [Grounding with Google Maps](/agentic/grounding-google-maps.md) concept doc. Three related products:

# Full Maps grounding

Enabled as a grounding tool in the Gemini Enterprise Agent Platform, through Agent Studio in the Google Cloud console. Documented to draw on **more than 250 million places**. In REST responses, Maps sources appear under `groundingMetadata.groundingChunks[].maps`; documented fields include `uri`, `title`, `placeId` and `placeAnswerSources.reviewSnippets`. Source attribution is a display requirement. The current documentation contains no "widget context token" or "Contextual View"; those earlier-draft claims are not retained.

The documentation now also describes **Find Directions**, which returns structured travel metadata, and **Search Along Route**, which finds places convenient to a planned journey and returns metadata for both the route and the places found.

# Maps Experience agent tools (formerly Maps Grounding Lite)

The Maps Platform service previously documented here as Maps Grounding Lite carries a new name. The current page opens: "Maps Experience agent tools (formerly Maps Grounding Lite) is a Google Maps Platform service with Model Context Protocol (MCP) and REST support to ground your AI applications with trusted geospatial data from Google Maps."[^google-maps-platform-maps-experience-agent-tools]

Google announced the general-availability launch on 3 December 2026: "Now generally available, Maps Experience agent tools lets your agents draw on information from 300M+ places, insights from user reviews, ETAs based on live traffic, environmental conditions like weather, air quality, and pollen, and familiar Google Maps visualizations to handle complex questions in one go." The post is attributed to James Harrison (Group Product Manager) and Dantong Xue (Software Engineer), Google Maps Platform.[^google-maps-platform-agent-tools-launch]

Documented tools:[^google-maps-platform-maps-experience-agent-tools]

* **Search places** — places with AI-generated summaries, plus place IDs, coordinates and Google Maps links.
* **Search along route** — places along a route given as a `retrieval_token` from `compute_routes`, `route_endpoints` or an `encoded_polyline`, returning an AI-generated summary, place details, detour distance and travel time, and an agentic data visualisation token. The token is the Preview-labelled piece; the tool itself is not marked Preview on this page. Every `search_along_route` request is billed under the Pro SKU.
* **Lookup weather** — current conditions, 24-hour hourly history, up to 10-day hourly and daily forecasts, and current or up-to-four-day air-quality forecasts.
* **Compute routes** — distance, duration and a `retrievalToken` for `DRIVE` routes.
* **Resolution API** — `resolve_names` and `resolve_maps_urls` on the MCP server, also available as REST methods, resolving names, addresses and Maps URLs to place IDs. Billed under Places API Text Search (IDs Only) at no charge.

## Essentials and Pro

One product, two SKUs. "Every request is billed under Essentials unless it uses a Pro option." Pro adds: places searched along a route, extended place details "such as insights from reviews", up to 10 places per search, traffic-aware routing durations, more intermediate stops, up to 5-day daily pollen forecasts with plant-species details, and up to 30 days of hourly air-quality history. Both SKUs share tools, MCP server, REST methods and credentials.[^google-maps-platform-maps-experience-agent-tools]

Pro changes travel-time estimation, not the output's scope: the service returns no step-by-step directions or navigation instructions at either SKU. Pro is a set of request options rather than a separate integration, so an agent can use Pro capabilities without changing its endpoint — and Google documents controls for keeping an agent on Essentials, by instructing the model not to request Pro options or call `search_along_route`.[^google-maps-platform-maps-experience-agent-tools]

## Limits on the documentation

The full-grounding product ("Grounding with Google Maps") and the agent-tools product are documented separately: the first is scoped to Gemini models in the Gemini API, Google AI Studio and the Gemini Enterprise Agent Platform, the second to any model or framework that supports MCP or REST. Neither page claims that consumer surfaces such as Ask Maps use these paths. The launch post's "300M+ places" is Google's own figure; the full-grounding page separately cites "more than 250 million places", and the two numbers are not reconciled in either document.

# Places API (New) AI summaries

`generativeSummary` returns brief (~100-character) place overviews in Place Details, Text Search and Nearby Search, requiring a "Summarized with Gemini" disclosure. As of 16 November 2026, documented for supported place types in English in Australia, Canada, India, New Zealand, Singapore and the United States; not guaranteed for every place.
