---
type: Reference
title: "Contextual View component"
description: "Official Maps JavaScript documentation for the UI layer behind Contextual View."
resource: https://developers.google.com/maps/documentation/javascript/maps-contextual-view
publisher: "Google Maps Platform"
published: "2026-03-23"
accessed: 2026-04-16
confidence: high
scope: "Primary source summary for Contextual View component."
tags: [reference, google-maps-platform, grounding, source, ui]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-maps-contextual-view
    resource: https://developers.google.com/maps/documentation/javascript/maps-contextual-view
    title: "Contextual View component"
---

# Contextual View component

Official Maps JavaScript documentation for the UI layer behind [Contextual View](/agentic/grounding-google-maps.md).

## Key Facts

- Google describes Contextual View as an experimental Google Maps AI Kit visual container for conversational, LLM-powered Maps experiences (Source: [google-maps-contextual-view](/references/google-maps-contextual-view.md)).
- The component renders from `googleMapsWidgetContextToken`, which is returned by Vertex AI when a response is grounded with Google Maps (Source: [google-maps-contextual-view](/references/google-maps-contextual-view.md)).
- Google says the component can display user-generated content and enrich text responses with map visualizations and other structured data (Source: [google-maps-contextual-view](/references/google-maps-contextual-view.md)).
- Rendering requires the alpha Maps JavaScript API and the `places` library (Source: [google-maps-contextual-view](/references/google-maps-contextual-view.md)).
- Google exposes both custom-element and JavaScript APIs for the component through `gmp-place-contextual` and `PlaceContextualElement` (Source: [google-maps-contextual-view](/references/google-maps-contextual-view.md)).

## What It Contributes

This source clarifies that the Maps-grounding stack is not text-only. Google ships a dedicated visual presentation layer for grounded results, which matters for review snippets, photos, and source visibility.
