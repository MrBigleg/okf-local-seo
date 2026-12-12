---
type: Reference
title: "Google Maps Platform"
description: "Google Maps Platform is Google's developer product suite for Maps, Places, Routes, and related APIs."
resource: https://mapsplatform.google.com/
publisher: "Google"
published: "2026-04-16"
accessed: 2026-07-26
confidence: medium
scope: "Primary source summary for Google Maps Platform."
tags: [reference, api, entity, google-maps, product]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-maps-platform
    resource: https://mapsplatform.google.com/
    title: "Google Maps Platform"
---

# Google Maps Platform

[Google Maps Platform](/references/google-maps-platform.md) is Google's developer product suite for Maps, Places, Routes, and related APIs.

This research thread expands the wiki's prior consumer-facing [Google Maps](/references/google-maps.md) coverage into the developer stack. Google Maps Platform now includes MCP-native [Grounding Lite](/agentic/grounding-lite.md), the [Contextual View](/agentic/grounding-google-maps.md) UI layer, and Gemini-powered place and review summaries inside Places API (New) (Source: google-maps-grounding-lite, [google-maps-contextual-view](/references/google-maps-contextual-view.md), [google-places-api-new-overview](/references/google-places-api-new-overview.md)).

That makes Google Maps Platform a direct input into grounded AI products and agent workflows, not only a map-rendering or search API bundle.

The 2026 web clips add a second developer-tooling angle. [google-maps-platform-overview](/references/google-maps-platform-overview.md) captures the broader platform surface across Maps, Routes, Places, SDKs, codelabs, Places UI Kit, Navigation SDK, 3D maps, and Places Aggregate API. [google-maps-code-assist-toolkit](/references/google-maps-code-assist-toolkit.md) adds an experimental MCP server that lets LLM clients retrieve official Maps documentation and code samples at prompt time. [google-maps-builder-agent](/references/google-maps-builder-agent.md) is a sparse build-with-AI entry point that belongs in the same Maps AI tooling cluster.

## Places Insights (spatial-intelligence data)

Per the official [Places Insights expansion](/references/google-places-insights-expansion-2026-07-23.md) (2026-07-23), Google Maps Platform's **Places Insights** product now covers **50 countries**, with **brand-presence data** in the **US, UK, Canada, and Australia**. Queried via **BigQuery**, its promoted use cases are spatial analysis of commercial density, competitor and complementary-business location, market saturation, and **site selection / expansion planning**. It is a data-and-analysis product for deciding *where to compete* — not a ranking or visibility lever, and its promoted use cases are not guaranteed outcomes.
