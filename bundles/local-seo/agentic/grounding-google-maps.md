---
type: Concept
title: Grounding with Google Maps
description: Google's developer services for adding Google Maps place, route, weather and review context to AI applications.
tags: [google-maps, ai, grounding, developer]
generated: { by: iris/2026-W47, at: 2026-11-16T00:00:00Z }
verified:  { by: anthropic/claude-fable-5-2, at: 2026-11-16T00:00:00Z }
status: stable
stale_after: 2026-12-16
sources:
  - id: google-cloud-grounding-with-google-maps
    resource: /references/google-maps-grounding.md
    title: Google Cloud — Grounding with Google Maps
  - id: google-maps-platform-maps-grounding-lite
    resource: /references/google-maps-grounding.md
    title: Google Maps Platform — Maps Grounding Lite
  - id: google-maps-platform-ai-powered-place
    resource: /references/google-maps-grounding.md
    title: Google Maps Platform — AI-powered place summaries
  - id: maps-experience-agent-tools
    resource: https://developers.google.com/maps/ai/maps-experience-agent-tools
    title: Google Maps Platform — Maps Experience agent tools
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

# Maps Grounding Lite (renamed Maps Experience agent tools)

Maps Grounding Lite is a Google Maps Platform service with Model Context Protocol support. On 3 December 2026, Google's developer documentation and Maps Platform blog announced it as **Maps Experience agent tools** (generally available, split into Essentials and Pro tiers, adding review-derived place insights and live-traffic routing at Pro).[^maps-experience-agent-tools] See also the earlier capability note in [Grounding Lite](/agentic/grounding-lite.md). Its MCP server originally exposed tools to:

* search for places;
* look up current and forecast weather; and
* compute driving or walking route distance and duration.

It does not provide step-by-step routing, directions, real-time traffic or navigation information.

Maps Grounding Lite also provides a Resolution API, with `ResolveNames` and `ResolveMapsUrls` requests, that resolves free-form location text and Google Maps URLs to structured place identifiers.

# Places API AI summaries

Places API (New) can return AI-powered place summaries through `generativeSummary` in Place Details, Text Search and Nearby Search responses. Google describes these as brief, 100-character overviews and requires a “Summarized with Gemini” disclosure. On 16 November 2026, place summaries were documented for supported place types in English in Australia, Canada, India, New Zealand, Singapore and the United States, and were not guaranteed for every place.

# Why it matters

These services let developers build location-aware applications with identifiable source material instead of relying only on a model's internal knowledge. They are developer products, not evidence that every consumer Maps answer uses the same API path. See [Ask Maps](/agentic/ask-maps.md).

Source provenance for these products lives in the reference page [Google — Maps grounding for AI](/references/google-maps-grounding.md).
