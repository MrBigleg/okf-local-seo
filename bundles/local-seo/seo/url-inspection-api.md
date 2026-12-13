---
type: Concept
title: "URL Inspection API"
description: "A Google-provided API that returns the index status for a URL, the same information shown when inspecting a URL in the Search Console UI, but callable programmatically and therefore in bulk."
tags: [api, google-search-console, indexing, seo, technical-seo]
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
  - id: examplecomblog
    resource: https://example.com/blog/`
    title: "https://example.com/blog/`"
---

# URL Inspection API

A Google-provided API that returns the **index status for a URL** — the same information shown when inspecting a URL in the Search Console UI, but callable programmatically and therefore in bulk.

Its value here is that it converts "which of these N URLs are actually indexed?" from a manual, one-at-a-time UI task into a loop.

## The field that matters: `coverageState`

Per the source, `coverageState` carries the indexing state for the URL: whether it is indexed, not indexed, and **the reason** for exclusion.

Reasons the source names explicitly:

- `Crawled, not indexed`
- `Alt page with proper canonical`
- *(other exclusion reasons, uncited by the source)*

The article's framing is that this is where you read Google's own stated reason rather than inferring one.

> [!gap] Verify the field contract against Google's docs
> The source describes `coverageState` in prose and does not enumerate the full value set, nor the complete response shape. Before building against this, check Google's official URL Inspection API reference for the current field list, enum values, and the exact quota definition. This page records what the article asserts, not a verified API contract.

## Accuracy: evidence, not ground truth

> [!warning] The API is known to return incorrect index states
> Glenn Gabe — who wrote the canonical tutorials for this API — states in [the follow-up article](/references/gsqi-extend-indexing-monitoring-canonicals-2022-03-16.md):
>
> *"I've seen that be off sometimes during my testing. For example, it might say a url is indexed, when it's not (or vice versa). So just keep in mind that the system isn't foolproof… it can be inaccurate sometimes."*

That is a first-hand accuracy claim from the person who popularised the technique, and it constrains how anything built on this can be described:

- Index status from this API is **evidence, not ground truth**.
- A surprising result should be spot-checked in the GSC UI before anyone acts on it.
- No product surface built on it should promise accuracy the API does not deliver.

This is the second honesty constraint on this technique, alongside [Mapcore](/local-seo/mapcore.md)'s point that ranking and visible map presence are already different things.

## Two canonical fields

The API returns **both** the declared and the Google-selected canonical:

- `indexStatusResult/userCanonical` — what the site declared via `rel canonical`
- `indexStatusResult/googleCanonical` — what Google actually selected

Comparing them detects the case where Google has overridden your canonical. It matters because a URL canonicalised to another **will not be indexed and will not rank** — so a mismatch explains a non-indexed URL rather than merely flagging it.

`rel canonical` is a **hint, not a directive**; Google can ignore it. See [gsqi-extend-indexing-monitoring-canonicals-2022-03-16](/references/gsqi-extend-indexing-monitoring-canonicals-2022-03-16.md) for the comparison formula and method.

## What else the API returns

Per the Search Engine Land survey of tools built on the API at launch (*"8 SEO tools to get Google Search Console URL Inspection API insights"*, 2022-02-08, **referenced but not reviewed here**):

- Crawlability and indexability status
- Last crawl time
- Sitemaps inclusion
- Google-selected canonical URL
- Structured data identified for rich-result eligibility
- Mobile usability status

That list is broader than the indexing question alone — the API is a per-URL technical-SEO inspection, not just an indexed/not-indexed flag. Verify against Google's current reference before relying on any individual field.

## The quota, and the workaround

> [!key-insight] 2,000 URLs per property per day
> The URL Inspection API is capped at **2,000 URLs per property per day**. The workaround: the cap is **per property**, so multiple properties on the same site multiply the daily allowance.

A **per-minute rate limit** is also reported — **600 queries per minute** per property, per the Search Engine Land survey of API tooling (2022-02-08, referenced but not reviewed here). Treat the per-minute figure as reported rather than verified against Google's current quota documentation.

The property-versus-website distinction is stated most clearly in [the original tutorial](/references/sel-multi-site-indexing-monitoring-system-2022-02-10.md) (2022-02-10), which documents the API from launch:

> "You can only process 2,000 requests per day via the URL Inspection API (per GSC property). But there's an important distinction between 'website' and 'GSC property.'"

The API itself **launched on 31 January 2022** — it was the first time index status for URLs was available in bulk from Google, replacing one-URL-at-a-time inspection in the GSC UI.

Property types the source names as usable for this:

- A **domain property** (`example.com`)
- **Directory properties** (per folder)
- **URL-prefix properties** (`https://example.com/blog/`)

Because a single site can legitimately have a domain property plus several directory and URL-prefix properties, the effective daily ceiling rises well above 2,000 without any quota violation — each property has its own allowance.

This is the single most reusable idea on this page: **quota is per property, not per site.**

## Call pattern (as described)

The source drives it through Analytics Edge, but the shape is tool-independent:

1. Read a list of URLs from a worksheet/table (produced by the [Search Analytics API](/seo/search-analytics-api.md) export).
2. Select the target GSC property.
3. Point the call at the column holding the URLs; the tool loops the list.
4. Write results to a new worksheet/table — one row per URL with its index status.
5. Filter by reason (`Indexed`, `Crawled, not indexed`, …).

The loop-and-export pattern is what makes it useful; a single call is just one audit.

## Why it is worth having in the toolbox

- **Not PDF-specific.** The source is explicit that the approach works for *any* file type, URL structure, or section of a site. PDFs were the occasion, not the limit.
- **It answers a question rankings data cannot.** A URL can receive impressions historically and be excluded from the index now. Ranking/impression data will not tell you that on its own.
- **It is a monitoring primitive.** Once a URL list exists, the same loop becomes a recurring check rather than a one-off audit.
