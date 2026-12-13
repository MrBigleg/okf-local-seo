---
type: Concept
title: "Bulk Indexing Audit"
description: "The reusable template behind the GSQi PDF workflow: export what was ranking, inspect what is still indexed, diff the two."
tags: [api, indexing, seo, technical-seo, workflow]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsqi-deindexed-pdfs-url-inspection-api-2026-09-16
    resource: /references/gsqi-deindexed-pdfs-url-inspection-api-2026-09-16.md
    title: "gsqi-deindexed-pdfs-url-inspection-api-2026-09-16"
  - id: sel-multi-site-indexing-monitoring-system-2022-02-10
    resource: /references/sel-multi-site-indexing-monitoring-system-2022-02-10.md
    title: "sel-multi-site-indexing-monitoring-system-2022-02-10"
  - id: gsqi-extend-indexing-monitoring-canonicals-2022-03-16
    resource: /references/gsqi-extend-indexing-monitoring-canonicals-2022-03-16.md
    title: "gsqi-extend-indexing-monitoring-canonicals-2022-03-16"
  - id: google-search-console
    resource: /references/google-search-console.md
    title: "Google Search Console"
---

# Bulk Indexing Audit

The reusable template behind the GSQi PDF workflow: **export what was ranking, inspect what is still indexed, diff the two.**

It is captured as its own page because the technique is file-type agnostic. The source article says so directly — it works for "any type of file that [has] been deindexed at scale", regardless of URL structure or section.

## The template

| Step | API | Question answered | Output |
|---|---|---|---|
| 1 | [Search Analytics API](/seo/search-analytics-api.md) | What was ranking and driving traffic in this window? | Table of URLs + clicks, impressions, CTR, avg position |
| 2 | [URL Inspection API](/seo/url-inspection-api.md) | Which of those are still indexed, and why not? | Table of URLs + `coverageState` and exclusion reason |
| 3 | — | What is the delta, and what do we do about it? | Prioritised remediation list |

Step 3 is where the value is: the **intersection of "had traffic" and "no longer indexed"** is a concrete, evidence-backed defect list. It is the difference between "traffic is down" and "these 340 URLs lost their index entry, and Google says 'Crawled, not indexed' for 280 of them."

## Design notes worth keeping

- **The threshold is ~1,000 URLs.** Below it, the GSC UI with a regex filter does the job and no code is needed. Above it, the API is the practical route, though it has its own limits (next point). Do not build a pipeline for a site that doesn't need one.
- **Aim for a complete URL export, and know where the API stops.** A partial input list leaves the "how many of ours are gone?" question only partly answered. The Search Analytics API returns at most 25,000 rows a request (page with `startRow`) and Google documents a cap of 50,000 rows a day for each search type in a property, so on large sites the export can be incomplete even when paged. Treat it as "URLs Search Console reports" and fill the gaps from sitemaps, a crawl, and URL Inspection checks. See [Completeness limits](/seo/search-analytics-api.md#completeness-limits).
- **Quota is per property, not per site.** The daily URL Inspection cap multiplies across domain / directory / URL-prefix properties. See [URL Inspection API](/seo/url-inspection-api.md).
- **The same template runs in reverse for recovery.** The source notes it identifies URLs that dropped *and came back* — so re-running it after a while is a recovery tracker, not only a loss report.
- **Output is a table, so it filters.** Group by `coverageState` and the shape of the problem appears immediately: one dominant reason usually implies one cause.

## Operating notes (from the source tutorials)

The original system is documented in [sel-multi-site-indexing-monitoring-system-2022-02-10](/references/sel-multi-site-indexing-monitoring-system-2022-02-10.md) (2022-02-10) and extended in [gsqi-extend-indexing-monitoring-canonicals-2022-03-16](/references/gsqi-extend-indexing-monitoring-canonicals-2022-03-16.md) (2022-03-16). Operating detail worth keeping:

- **One list per property, one runnable unit per list.** Cap each URL worksheet at **2,000** (the property/day allowance), then trigger everything with a single run.
- **Process the most specific property first.** Community implementations of this pattern sort properties by URL-string length, longest first, so a directory property consumes its own quota before the domain property is asked for the same URLs. This avoids burning the broad property's allowance on URLs a narrower property already covers.
- **Track what has already been queried** and exclude it from the next pass — otherwise a recurring run re-spends quota re-answering the same questions.
- **Cadence: daily or weekly** for the most important URLs. Weekly is the reasonable default given how slowly index state changes relative to quota cost.
- **Store one row per URL per run.** A longitudinal table is what turns this from an audit into a monitoring surface.
- **The canonical comparison is a cheap add-on** once the list exists — same API call, one extra field comparison.

> [!warning] The accuracy caveat applies to the whole template
> The API is reported to return incorrect index states sometimes, in both directions. See [URL Inspection API](/seo/url-inspection-api.md) → *Accuracy: evidence, not ground truth*. A diff between two runs can therefore show movement that did not happen. Spot-check before escalating.

## Adapting it beyond files

Because the pattern is "ranking URL list → index status → diff", it generalises to:

- Entire site sections or directories (lost indexing after a migration or CMS change)
- Product, location, or service pages
- Staging-to-production launches
- Recurring monitoring (run on a schedule, store the deltas)

The migration case is the most valuable analogue: a site rebuild that silently drops index entries looks identical to this PDF event from the inside.
