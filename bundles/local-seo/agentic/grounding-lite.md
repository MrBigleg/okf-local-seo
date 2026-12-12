---
type: Concept
title: "Grounding Lite"
description: "Grounding Lite was Google's experimental MCP-native Maps grounding product for tool-using AI apps and agents (Source: google-maps-grounding-lite)."
tags: [ai, google-maps-platform, grounding, mcp]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-maps-grounding-lite-attribution
    resource: /references/google-maps-grounding-lite-attribution.md
    title: "google-maps-grounding-lite-attribution"
  - id: google-maps-platform
    resource: /references/google-maps-platform.md
    title: "Google Maps Platform"
  - id: developersgooglecommapsaimaps-experience
    resource: https://developers.google.com/maps/ai/maps-experience-agent-tools
    title: "https://developers.google.com/maps/ai/maps-experience-agent-tools"
---

# Grounding Lite

[Grounding Lite](/agentic/grounding-lite.md) was Google's experimental MCP-native Maps grounding product for tool-using AI apps and agents (Source: google-maps-grounding-lite).

> [!note] Renamed: Maps Experience agent tools (2026-12-03)
> Google's developer documentation now opens "Maps Experience agent tools (formerly Maps Grounding Lite)", and Google's Maps Platform blog announced the product as "now generally available" on 3 December 2026. The name, the tool inventory and the billing split below have all changed since this page was written; the current-state detail lives in [Grounding with Google Maps](/agentic/grounding-google-maps.md) and the primary-source summary at https://developers.google.com/maps/ai/maps-experience-agent-tools (read 2026-12-06). The historical page is kept because the original capability description is what the earlier sources documented.

## Capabilities (as originally documented)

Google exposes three tools:

- `search_places` for place lookup with AI-generated summaries, Place IDs, coordinates, and Google Maps links (Source: google-maps-grounding-lite)
- `lookup_weather` for current, hourly, and daily weather data (Source: google-maps-grounding-lite)
- `compute_routes` for route distance and duration (Source: google-maps-grounding-lite)

Google explicitly excludes turn-by-turn directions, real-time traffic, and navigation from this surface (Source: google-maps-grounding-lite).

## Position in the Stack

[Grounding Lite](/agentic/grounding-lite.md) is not the same as the full [Grounding with Google Maps](/agentic/grounding-google-maps.md) response-generation workflow in Vertex AI. It is a lighter MCP server that exposes Maps tools directly to an LLM host (Source: google-maps-grounding-lite).

Because `search_places` returns Place IDs and coordinates, the output can be chained into other [Google Maps Platform](/references/google-maps-platform.md) APIs and UI components (Source: google-maps-grounding-lite).

## Constraints

Google requires compatible LLM terms that do not permit Maps content to be cached, stored for training, or used to improve the model (Source: google-maps-grounding-lite).

Google also requires explicit source attribution and defines detailed logo and text rules for display (Source: [google-maps-grounding-lite-attribution](/references/google-maps-grounding-lite-attribution.md)).
