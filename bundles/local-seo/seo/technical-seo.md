---
type: Concept
title: "Technical SEO"
description: "Technical SEO is the work of making a site accessible, renderable, understandable, fast, secure, and maintainable for both crawlers and users."
tags: [seo, structured-data, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: moz-beginners-guide-to-seo
    resource: /references/moz-beginners-guide-to-seo.md
    title: "moz-beginners-guide-to-seo"
  - id: rank-math-technical-seo-audit-google-dorks
    resource: /references/rank-math-technical-seo-audit-google-dorks.md
    title: "rank-math-technical-seo-audit-google-dorks"
  - id: rank-math-multilingual-seo-wordpress
    resource: /references/rank-math-multilingual-seo-wordpress.md
    title: "rank-math-multilingual-seo-wordpress"
---

# Technical SEO

Technical SEO is the work of making a site accessible, renderable, understandable, fast, secure, and maintainable for both crawlers and users.

## Major Areas

- Crawl controls: `robots.txt`, sitemaps, internal links, status codes, redirects
- Index controls: meta robots, X-Robots-Tag, canonicalization
- Rendering: HTML-first critical content, JavaScript rendering checks, server-side vs client-side tradeoffs
- Structured data: Schema.org markup, usually JSON-LD
- Mobile: responsive design, parity between mobile and desktop content
- Speed: critical rendering path, compression, minification, image optimization, lazy loading
- Security: HTTPS
- Internationalization: hreflang and country/language targeting

## Structured Data

Moz's guide treats structured data as a way to help search engines classify page elements and qualify for rich results. For local businesses, the wiki's main implementation page is [LocalBusiness Schema](/local-seo/local-schema.md), with [Restaurant Schema](/local-seo/restaurant-schema.md) for the Restaurant subtype.

## Multilingual SEO

[Multilingual SEO](/seo/multilingual-seo.md) belongs under technical SEO because translated pages need crawlable URL architecture, sitemap inclusion, hreflang annotations, correct canonicals, language-version internal links, schema-field handling, and international performance checks. The Rank Math tutorial [rank-math-multilingual-seo-wordpress](/references/rank-math-multilingual-seo-wordpress.md) is especially useful for WordPress audits: validate analytics demand first, default most small-business builds toward subdirectories, make each translation self-canonical, avoid automatic language redirects, and localize metadata rather than directly translating it.

## Google Dorks Reconnaissance

[Google Dorks](/seo/google-dorks.md) are useful as a fast public-index exposure check before a deeper crawl. The Rank Math tutorial [rank-math-technical-seo-audit-google-dorks](/references/rank-math-technical-seo-audit-google-dorks.md) provides five practical queries: subdomain/staging discovery, parameter URL checks, indexed 404/error pages, exposed non-HTML files, and `intitle:"index of"` directory listings. Treat results as leads: verify with Search Console URL Inspection, status codes, meta robots, canonicals, server configuration, and crawler data before making recommendations.

## Current Tooling Note

Some Moz tool references are older. Current workflows should favor Google Search Console URL Inspection, Rich Results Test, Schema Markup Validator, PageSpeed Insights, Lighthouse, and server logs for advanced crawl analysis.

