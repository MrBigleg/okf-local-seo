---
type: Reference
title: Google — Influencing title links in Google Search
description: Google's primary guidance on how it builds the clickable title of a search result, and how to write <title> elements it keeps.
resource: https://developers.google.com/search/docs/appearance/title-link
publisher: Google (Search Central)
published: living document (last updated 2025-12-10)
accessed: 2026-12-03
confidence: high
scope: How Google chooses and rewrites title links, and its best practices for <title> elements. It is not a ranking-factor disclosure and gives no click-through figures.
tags: [reference, on-page, title-tags, google-search]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-03T00:00:00Z }
status: draft
stale_after: 2027-03-03
sources:
  - id: google-title-links
    resource: https://developers.google.com/search/docs/appearance/title-link
    title: Influencing title links in Google Search
---

Google's Search Central page on title links: the clickable headline of a search result. Used as the primary source for [Title tag formulas](/local-seo/title-tag-formulas.md).

# What the source establishes

* Every page should have a `<title>` element, written to be "descriptive and concise". Google names vague titles such as "Home" for a home page as something to avoid, along with unnecessarily long or verbose text.
* Avoid keyword stuffing: a few descriptive terms are fine, repeating the same words or phrases is not.
* Avoid repeated or boilerplate titles. Each page needs distinct title text, and long titles that differ by only one piece of information count as boilerplate.
* Brand titles concisely: full branding on the home page is reasonable; elsewhere put the site name at the start or end, separated by a delimiter such as a hyphen, colon or pipe.
* Write the title in the same language and writing system as the page's main content.
* There is no length limit on a `<title>` element. Google truncates the title link "as needed, typically to fit the device width". The page gives no character count.
* Title links are generated automatically from several sources: the `<title>` element, the main visual title, headings such as `<h1>`, `og:title`, other prominent text, anchor text on and pointing to the page, and WebSite structured data.
* Google rewrites a title when it detects a problem with it, including half-empty titles (for example "| Site Name"), obsolete dates, titles that don't match the page, duplicate titles across a group of pages, and a language mismatch.
* Changes are picked up only after Google recrawls and reprocesses the page, which "may take a few days to a few weeks".

# Limits

The page describes how Google displays titles. It makes no claim about how a title's wording affects ranking or click-through rate.
