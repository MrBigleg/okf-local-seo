---
type: Reference
title: "How To Find All PDFs That Have Been Recently Deindexed Using The Search Console API, URL Inspection API, And Analytics Edge"
description: "Published by GSQi. Author Glenn Gabe, 2026-09-16."
resource: https://www.gsqi.com/marketing-blog/how-to-find-all-pdfs-deindexed-url-inspection-api
publisher: "Glenn Gabe"
published: "2026-09-16"
accessed: 2026-09-17
confidence: high
scope: "Primary source summary for How To Find All PDFs That Have Been Recently Deindexed Using The Search Console API, URL Inspection API, And Analytics Edge."
tags: [reference, api, indexing, seo, source, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsqi-deindexed-pdfs-url-inspection-api-2026-09-16
    resource: https://www.gsqi.com/marketing-blog/how-to-find-all-pdfs-deindexed-url-inspection-api
    title: "How To Find All PDFs That Have Been Recently Deindexed Using The Search Console API, URL Inspection API, And Analytics Edge"
---

# How To Find All PDFs That Have Been Recently Deindexed Using The Search Console API, URL Inspection API, And Analytics Edge

Published by **GSQi**. Author **Glenn Gabe**, 2026-09-16.

> [!info] Retrieval
> Fetched live, cleanly. The article's three supporting screenshots (a PDF traffic drop around 8/25, a drop-then-recovery example, and an Analytics Edge worksheet) were not captured.

## How this source is organised here

The article is a **two-API workflow**, and that workflow is the durable part. The PDF deindexing event is the trigger, not the subject matter — Gabe says so explicitly:

> "you can use this approach to find any type of file that as been deindexed at scale"

This knowledge base files it in three layers, in order of long-term value:

1. **[Bulk Indexing Audit](/seo/bulk-indexing-audit.md)** — the reusable template: export what was ranking, inspect what is still indexed, diff the two.
2. **[URL Inspection API](/seo/url-inspection-api.md)** and **[Search Analytics API](/seo/search-analytics-api.md)** — the API-level reference, including quota behaviour.
3. **[PDF Deindexing 2026](/seo/pdf-deindexing-2026.md)** — the triggering event, kept because it dates the technique and is a cautionary case about format-dependent organic assets.

## The workflow in brief

| Step | API | Output |
|---|---|---|
| 1 | [Search Analytics API](/seo/search-analytics-api.md) | Every URL with impressions/clicks in the window, with clicks, impressions, CTR, and average position |
| 2 | [URL Inspection API](/seo/url-inspection-api.md) | Per-URL `coverageState` — indexed, or the stated reason for exclusion |
| 3 | — | Filter by reason and build a remediation plan |

Necessary only above ~1,000 URLs; below that the GSC UI with a `\.pdf$` regex filter suffices.

## The four details worth remembering

- **`coverageState` is the field that matters.** It gives Google's own reason for exclusion rather than an inferred one.
- **Quota is per property, not per site.** 2,000 URLs/property/day, multiplied by the number of domain, directory, and URL-prefix properties on the same site. This is the article's most transferable insight.
- **The `$` in `\.pdf$` breaks on query strings.** URLs with parameters after `.pdf` are silently missed unless the anchor is dropped.
- **Tooling is incidental.** Gabe uses Analytics Edge; the pattern is API-agnostic and works with any Search Console client.

## The triggering event

Google began deindexing PDFs at scale around **25 August 2026** (spotted by Savanna Gray on LinkedIn), moving many to "Crawled, not indexed", with a substantial drop in PDF clicks and impressions and **partial recovery afterwards**. Gabe treats it as a systems-level change rather than a site-specific issue, and repeats his standing advice that PDF content which ranks should be repurposed as HTML.

No Google announcement is cited — this is practitioner observation. See [PDF Deindexing 2026](/seo/pdf-deindexing-2026.md).

## Limitations

- **Single source, and a tutorial rather than a specification.** Field names, quotas, and behaviour are described in prose; verify against Google's official API reference before implementing.
- **`coverageState` values are not enumerated.** Only two example reasons are given.
- **No Google confirmation** of the PDF deindexing change or its cause.
- The article's prior tutorials on the URL Inspection API and a multi-site monitoring system are referenced but **not ingested**; the multi-property workaround is described in one paragraph here and may have caveats covered there.
- **API accuracy.** The API is reported by its own tutorial author to return incorrect index states in both directions — see [URL Inspection API](/seo/url-inspection-api.md). Nothing in this article acknowledges that limitation.
