---
type: Reference
title: "Google Search Console"
description: "Google Search Console (GSC) is a free Google web service that lets webmasters monitor indexing status, search analytics, and Core Web Vitals and optimize the visibility of their websites."
resource: https://search.google.com/search-console/about
publisher: "Google"
published: "2026-07-09"
accessed: 2026-09-17
confidence: medium
scope: "Primary source summary for Google Search Console."
tags: [reference, entity, google, product, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-search-console
    resource: https://search.google.com/search-console/about
    title: "Google Search Console"
---

# Google Search Console

Google Search Console (GSC) is a free web service provided by Google that allows webmasters to monitor indexing status, search analytics, core web vitals, and optimize visibility of their websites.

## Overview

## API Integration

Google Search Console exposes a developer API (Search Console API) that supports:
- Programmatic site addition and removal.
- Retrieving search performance analytics (up to 25,000 rows).
- Managing XML sitemaps.
- URL-level inspections (Index Inspection API).

Two of those endpoints are documented in this bundle as reusable workflows rather than one-off calls:

- **[Search Analytics API](/seo/search-analytics-api.md)** — bulk URL export. The GSC *UI* caps at 1,000 rows; the API reaches 25,000 per request, which is the threshold that decides whether a workflow needs code at all.
- **[URL Inspection API](/seo/url-inspection-api.md)** — per-URL index status, with `coverageState` naming Google's stated reason for exclusion. Quota is **2,000 URLs per property per day**; because the cap is per property, domain + directory + URL-prefix properties multiply the daily allowance.

Combined, they produce an [indexing audit at scale](/seo/bulk-indexing-audit.md) for any URL pattern or file type — see [gsqi-deindexed-pdfs-url-inspection-api-2026-09-16](/references/gsqi-deindexed-pdfs-url-inspection-api-2026-09-16.md).

Note that adding a site via the Search Console API does not verify ownership. Ownership verification must be separately executed through the [Google Site Verification API](/seo/google-site-verification-api.md) or manually.
