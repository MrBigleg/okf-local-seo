---
type: Concept
title: "PDF Deindexing 2026"
description: "Starting around 25 August 2026, Google began deindexing PDFs at scale. Reported by Glenn Gabe (GSQi, 2026-09-16), who credits the initial spotting to Savanna Gray on LinkedIn."
tags: [google-search-console, indexing, pdf, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsqi-deindexed-pdfs-url-inspection-api-2026-09-16
    resource: /references/gsqi-deindexed-pdfs-url-inspection-api-2026-09-16.md
    title: "gsqi-deindexed-pdfs-url-inspection-api-2026-09-16"
---

# PDF Deindexing 2026

Starting around **25 August 2026**, Google began **deindexing PDFs at scale**. Reported by Glenn Gabe (GSQi, 2026-09-16), who credits the initial spotting to **Savanna Gray on LinkedIn**.

## What happened

- Many sites saw PDFs move to **"Crawled, not indexed"** in GSC's indexing report.
- Impressions and clicks from PDFs fell sharply, with the drop clustering around **8/25**.
- Gabe reads the breadth of impact as **a change to Google's systems rather than something site-specific**.
- **Partial recovery followed.** Gabe reports a number of PDFs being reindexed with clicks and impressions "surging back". So this is not (only) a permanent removal.

> [!gap] Not an official announcement
> No Google documentation or announcement is cited. This is practitioner observation of a broad pattern, dated by the reporting rather than by a Google statement. Treat the start date as approximate and the cause as inferred.

## The practitioner guidance

Gabe's long-standing advice, restated here: **if content is ranking in a PDF, repurpose it as HTML.**

Stated reasons:

- PDFs are **clunky, especially on mobile**
- PDFs can be **very large by file size**

He concedes repurposing is not always practical — some sites have many PDFs ranking — and that those sites are the ones exposed to impression/click loss when deindexing happens.

## Why this matters beyond PDFs

Two transferable points:

1. **The event exposed a monitoring gap.** Most sites could not answer "which of our ranking URLs are no longer indexed?" before it happened. See [Bulk Indexing Audit](/seo/bulk-indexing-audit.md).
2. **Format is a durable-risk choice.** An asset whose value depends on ranking in a format Google deprioritises carries non-obvious platform risk. Any format-dependent organic asset — PDF, image, video — is exposed to the same class of change.
