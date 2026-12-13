---
type: Concept
title: "Search Analytics API"
description: "The Google-provided API behind Search Console's Performance report. Used here for one job: exporting URLs at scale, past the limit of the UI."
tags: [api, google-search-console, seo, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsqi-deindexed-pdfs-url-inspection-api-2026-09-16
    resource: /references/gsqi-deindexed-pdfs-url-inspection-api-2026-09-16.md
    title: "gsqi-deindexed-pdfs-url-inspection-api-2026-09-16"
  - id: google-search-console
    resource: /references/google-search-console.md
    title: "Google Search Console"
  - id: searchanalytics-query
    resource: https://developers.google.com/webmaster-tools/v1/searchanalytics/query
    title: "Search Console API — Search Analytics: query"
  - id: gsc-all-your-data
    resource: https://developers.google.com/webmaster-tools/v1/how-tos/all-your-data
    title: "Search Console API — Getting all your data"
---

# Search Analytics API

The Google-provided API behind Search Console's Performance report. Used here for one job: **exporting URLs at scale**, past the limit of the UI.

## The 1,000-row wall

> [!key-insight] The UI caps at 1,000 rows
> Search Console's Performance UI returns **up to 1,000 rows**. Below that, no API is needed — filter the Pages report in the UI and you're done. Above it, the API is the route to a much fuller list, though not a guaranteed complete one (see the limits below).

This is the dividing line the source draws, and it is worth internalising: **~1,000 records is the threshold where a UI workflow stops being viable.**

## UI route (under 1,000 URLs)

Filter the Pages report with a regex on the URL:

- `\.pdf$` — every URL ending in `.pdf`
- `\.pdf` — drop the `$` when URLs carry query-string parameters *after* `.pdf`, otherwise the end-of-string anchor excludes them

The `$` anchor is the detail people get wrong: `\.pdf$` silently misses `.pdf?utm_source=…`.

## API route (over 1,000 URLs)

Export every URL that received impressions or clicks in the target window, then filter to the subset you care about.

Settings the source specifies:

- **Dimension:** `Page` as the primary dimension
- **Metrics:** all four — clicks, impressions, CTR, and average position
- **Timeframe:** the window you want to analyse (the source's use case was a period spanning a known deindexing event)

Export takes seconds; the result is the working list of URLs that were ranking.

## Completeness limits

The API returns the top rows for a query, not a guaranteed full inventory. Each request returns at most 25,000 rows, so larger exports page through results with `startRow`, and Google documents a cap of 50,000 rows a day for each search type in a property. On large sites, query one day at a time and split by page filters such as directories to get more of the long tail, and treat the result as "URLs Search Console reports", not every URL that ranked. Cross-check against sitemaps or a crawl when completeness matters.

## Tooling

The source uses **Analytics Edge** to call the API from a spreadsheet. The API itself is tool-agnostic — any GSC API client works, including the GSC MCP servers noted in this bundle (ahonn, AminForou) or a direct HTTP client.

## Why the export matters more than the numbers

The export is the **input list** for the indexing check. Its value is coverage: the fuller it is, the better, because a partial list of URLs produces a partial picture of what was lost, and a sample makes a "how many of ours are gone?" question unanswerable.

That makes the two APIs a pair, not alternatives:

- **Search Analytics API** answers *what was ranking*
- **[URL Inspection API](/seo/url-inspection-api.md)** answers *what is still indexed*

See [Bulk Indexing Audit](/seo/bulk-indexing-audit.md) for the combined template.
