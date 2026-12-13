---
type: Reference
title: "Introducing Search Generative AI performance reports in Search Console"
description: "Google Search Central blog post (3 June 2026) introducing Search Console reports for visibility in generative AI features, the first first-party Google measurement surface for AI-search visibility."
resource: https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
publisher: "External publisher"
published: "2026-07-31"
accessed: 2026-07-31
confidence: medium
scope: "Primary source summary for Introducing Search Generative AI performance reports in Search Console."
tags: [reference, ai-mode, ai-overviews, generative-ai, google, performance-report, primary-source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsc-sge-performance-reports-2026-06-03
    resource: https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports
    title: "Introducing Search Generative AI performance reports in Search Console"
---

# Introducing Search Generative AI performance reports in Search Console

Google Search Central blog post, Wednesday, June 3, 2026. Author: Google Search Central team. URL: https://developers.google.com/search/blog/2026/06/gen-ai-performance-reports

This is the first first-party Google measurement surface for AI-search visibility.

## What was announced

- **New dedicated Search Console reports** for visibility inside generative AI features in Google Search and Discover.
- **Scope**: AI Overviews, AI Mode, and AI features in Discover. **Not** Ask Maps, not Gemini in Maps (different surfaces).
- **Metrics shown**:
  - **Impressions** — how often URLs from the site appeared in generative AI features.
  - **Pages** — which URLs appeared.
  - **Countries** — country-level visibility.
  - **Devices** — device breakdown (Search only).
  - **Dates** — hourly, daily, weekly, monthly granularity.
- This data is also folded into the existing overall Performance report, which continues to track the full Search visibility picture.

## Rollout status (as of 2026-07-05)

- Rolling out to a **subset of websites** for testing and feedback. Not all sites see it yet.
- Google invites feedback via the in-product "Submit feedback" link.
- Help center documentation is linked from the post.

- **Moves AI Search Share of Voice from manual to first-party.** Until now, the only honest way to measure AI visibility was to run a prompt set across ChatGPT, Gemini, Perplexity, AI Overviews, AI Mode, and Ask Maps, and tally the answers (see [phlash-consulting-ai-search-home-services](/references/phlash-consulting-ai-search-home-services.md)). The new Search Console reports give Google Search's own view of AI Overviews + AI Mode impressions — the largest two surfaces — directly inside the console every local SEO already uses.
- **Impressions, not clicks, are the headline metric.** This is consistent with the zero-click reality (SparkToro >65% in 2025, [Ask Maps](/agentic/ask-maps.md)) and reinforces that AI-search measurement is a presence / share-of-voice discipline, not a traffic discipline.
- **Eligibility gate.** Until the report is fully rolled out, sites that don't see it can't benchmark their AI visibility through this surface. Plan for a hybrid: Search Console reports (when available) + prompt-set tracking for non-Google surfaces.

## Durable new facts (for the wiki)

- Search Console has a separate view dedicated to visibility from generative AI features (Search + Discover), distinct from the overall Performance report.
- Reported dimensions: Impressions / Pages / Countries / Devices / Dates (hourly granularity).
- Rollout is subset-only at launch; wide availability pending.
