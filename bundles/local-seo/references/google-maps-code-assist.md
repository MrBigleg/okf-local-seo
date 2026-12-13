---
type: Reference
title: "Google Maps Code Assist"
description: "Google Maps Code Assist is an experimental Model Context Protocol server for LLM clients building with Google Maps Platform that retrieves current official documentation, terms, trust material, code samples, and official GitHub context at prompt time."
resource: https://developers.google.com/maps/documentation/code-assist
publisher: "Google Maps Platform"
published: "2026-05-20"
accessed: 2026-05-20
confidence: medium
scope: "Primary source summary for Google Maps Code Assist."
tags: [reference, entity, google-maps, mcp, tool]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-maps-code-assist
    resource: https://developers.google.com/maps/documentation/code-assist
    title: "Google Maps Code Assist"
---

# Google Maps Code Assist

Google Maps Code Assist is an experimental Model Context Protocol server for LLM clients building with [Google Maps Platform](/references/google-maps-platform.md). It retrieves current official documentation, terms, trust material, code samples, and official GitHub context at prompt time.

## Key Facts

- MCP endpoint: `https://mapscodeassist.googleapis.com/mcp`.
- Primary tool retrieves Google Maps Platform documentation from a hosted RAG engine.
- Experimental-stage usage is free.
- Outputs that use Maps sources need appropriate attribution.
- Users are responsible for using compatible LLMs under Google Maps Platform terms.
