---
type: Reference
title: "How to create a multi-site indexing monitoring system using the URL Inspection API and Analytics Edge"
description: "Published by Search Engine Land. Author Glenn Gabe, 2022-02-10."
resource: https://searchengineland.com/how-to-create-a-multi-site-indexing-monitoring-system-using-the-url-inspection-api-and-analytics-edge-380212
publisher: "Glenn Gabe"
published: "2022-02-10"
accessed: 2026-09-17
confidence: high
scope: "Primary source summary for How to create a multi-site indexing monitoring system using the URL Inspection API and Analytics Edge."
tags: [reference, api, indexing, seo, source, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: sel-multi-site-indexing-monitoring-system-2022-02-10
    resource: https://searchengineland.com/how-to-create-a-multi-site-indexing-monitoring-system-using-the-url-inspection-api-and-analytics-edge-380212
    title: "How to create a multi-site indexing monitoring system using the URL Inspection API and Analytics Edge"
---

# How to create a multi-site indexing monitoring system using the URL Inspection API and Analytics Edge

Published by **[Search Engine Land](/references/search-engine-land.md)**. Author **Glenn Gabe**, 2022-02-10.

> [!warning] Snapshot provenance
> Recovered from a **Wayback snapshot dated 2025-07-22**, not the live page (live URL is Cloudflare-protected). The article itself dates from **2022-02-10**, so the snapshot is ~3.5 years younger than its subject. Everything time-sensitive should be re-checked against Google's current documentation.

## Why this source matters

This is the **origin document** for the workflow later ingested as [Bulk Indexing Audit](/seo/bulk-indexing-audit.md). It records the API's launch and the quota insight the whole technique depends on.

- **The URL Inspection API launched on 31 January 2022.** Before it, index status was one URL at a time in the GSC UI — this was the first bulk access to index status from Google directly.
- Gabe notes SEO tool providers added API support quickly after launch.

## The quota insight, in his words

> "You can only process 2,000 requests per day via the URL Inspection API (per GSC property). But there's an important distinction between 'website' and 'GSC property.'"

Because **directories and subdomains can be added as GSC properties**, each carries its own 2,000/day allowance. That is how a single large site goes beyond the headline limit — and it works for one site as well as many.

This is the same mechanism recorded on [URL Inspection API](/seo/url-inspection-api.md), and it is the article's central practical contribution.

## The system he builds

| Step | Action |
|---|---|
| 1–2 | Install the Analytics Edge core add-in + GSC connector; connect the Google account |
| 3 | Worksheet of top URLs (up to **2,000 per worksheet**), header column — he uses `page` |
| 4–6 | Build a macro: **Read Worksheet** → **URL Inspection API** → **Write to Worksheet** |
| 7 | Point the URL Inspection step at the URL column by name in brackets, e.g. `[page]` |
| 8–9 | Write results to a named worksheet (`site1 Results`) |
| 10–13 | Repeat as a second macro for a second property or site |
| 14 | Click **Refresh All** — all macros run, **in alphabetical order** |

Cadence: he frames it as **daily or weekly** monitoring of the most important URLs. His stated goal is catching index loss when it happens rather than after rankings and traffic have already fallen.

Cost at time of writing: **$99/year** core add-in + **$50/year** GSC connector, both with free trials.

## What it does not cover

> [!gap] Read alongside the follow-up
> This article stops at index status. [gsqi-extend-indexing-monitoring-canonicals-2022-03-16](/references/gsqi-extend-indexing-monitoring-canonicals-2022-03-16.md) (2022-03-16) extends the same system to compare **Google-selected versus user-selected canonicals**, and contains the accuracy caveat that applies to both.

## Provenance note

Search Engine Land is owned by Semrush; the article carries a standard contributor disclosure stating the contributor was not asked to mention Semrush.
