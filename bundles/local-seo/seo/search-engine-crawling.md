---
type: Concept
title: "Search Engine Crawling"
description: "Crawling is the discovery process where search engine bots fetch known URLs, read their code and content, and follow links to find new or updated content."
tags: [crawling, seo, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: moz-beginners-guide-to-seo
    resource: /references/moz-beginners-guide-to-seo.md
    title: "moz-beginners-guide-to-seo"
---

# Search Engine Crawling

Crawling is the discovery process where search engine bots fetch known URLs, read their code and content, and follow links to find new or updated content.

In the Moz model, crawl accessibility is the foundation of [SEO](/seo/seo-fundamentals.md): if crawlers cannot reach a page, the rest of the SEO stack cannot help it appear in search.

## Core Controls

- Internal links and navigation give bots paths through the site.
- XML sitemaps help crawlers discover priority URLs.
- `robots.txt` suggests what crawlers should or should not fetch.
- HTTP status codes tell crawlers whether a URL is valid, moved, missing, or failing.
- Redirects preserve access and link equity when URLs move.

## Common Failure Modes

- Important pages are orphaned or buried behind search forms, login forms, or inaccessible JavaScript navigation.
- `robots.txt` blocks resources or pages that need to be crawled.
- Redirect chains slow or prevent discovery.
- 4xx and 5xx errors block access.
- Text is embedded only in images, videos, or other non-text assets.

## Relationship to Indexing

Crawling is not the same as [Indexing](/seo/indexing.md). A page can be crawled and still not indexed if search engines choose not to store it, if the page carries a `noindex` directive, or if it is considered too low-value or duplicative.
