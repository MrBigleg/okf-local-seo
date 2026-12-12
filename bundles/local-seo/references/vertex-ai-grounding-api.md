---
type: Reference
title: "API Grounding"
description: "Google Cloud reference documentation for the generic Vertex AI grounding API."
resource: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/grounding
publisher: "Google Cloud"
published: "2026-04-15"
accessed: 2026-04-16
confidence: high
scope: "Primary source summary for API Grounding."
tags: [reference, api, grounding, source, vertex-ai]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: vertex-ai-grounding-api
    resource: https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-reference/grounding
    title: "API Grounding"
---

# API Grounding

Google Cloud reference documentation for the generic Vertex AI grounding API.

## Key Facts

- Vertex AI groups Google Search grounding, Google Maps grounding, and grounding to private data under one API reference (Source: [vertex-ai-grounding-api](/references/vertex-ai-grounding-api.md)).
- The `googleMaps` tool is the Maps-specific grounding parameter within the API surface (Source: [vertex-ai-grounding-api](/references/vertex-ai-grounding-api.md)).
- Setting `enable_widget` to `true` returns a token that can be used with the Google Maps widget UI (Source: [vertex-ai-grounding-api](/references/vertex-ai-grounding-api.md)).
- `grounding_metadata` contains `grounding_chunks.maps`, including place sources and review snippets used to support the generated answer (Source: [vertex-ai-grounding-api](/references/vertex-ai-grounding-api.md)).
- Maps source records expose `title`, `uri`, `place_id`, and `review_id`, which makes the answer auditable at the source level (Source: [vertex-ai-grounding-api](/references/vertex-ai-grounding-api.md)).

## What It Contributes

This source is the most implementation-specific reference for how Google maps grounding is represented in Vertex AI requests and responses. It is the bridge between the higher-level product overview and actual request/response behavior.
