---
type: Concept
title: "Search Quality Rater"
description: "A contracted human evaluator who assesses search results against Google's quality criteria. Raters work on many types of rating projects; the two most common are Page Quality (PQ) ."
tags: [concept, google, role, search-quality, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: searchqualityevaluatorguidelines
    resource: /references/searchqualityevaluatorguidelines.md
    title: "searchqualityevaluatorguidelines"
---

# Search Quality Rater

A contracted human evaluator who assesses search results against Google's quality criteria. Raters work on many types of rating projects; the two most common are **Page Quality (PQ)** rating and **Needs Met (NM)** rating.

## What Raters Do

- Receive tasks from an evaluation platform (see [SQRG Appendix 1](/references/searchqualityevaluatorguidelines.md)).
- Examine webpages and/or search result blocks in their assigned locale and user location.
- Assign ratings using sliders for [Page Quality Rating](/seo/page-quality-rating.md) and [Needs Met Rating](/seo/needs-met-rating.md).
- Apply flags (Porn, Foreign Language, Did Not Load) and report issues (duplicates, illegal images).

## What Raters Do NOT Do

From §0.1:

> No single rating can directly impact how a particular webpage, website, or result appears in Google Search, nor can it cause specific results to move up or down on the search results page.

Ratings train and calibrate Google's algorithms at aggregate scale. They are ground-truth signals for evaluating ranking system changes.

## Rater Requirements

- Deep familiarity with the rating locale (language, culture, conventions).
- Ability to represent real users in that locale, not personal preferences.
- Must be comfortable exploring websites and being a "website detective."
- Must have antivirus / antispyware software installed.
- Must turn off ad-blocking extensions (unless specifically instructed).
- Must not rely on personal political, religious, or cultural opinions; must use cultural standards of the rating locale.

## The Three-Part Skillset

Rating a page well requires:

1. **Understanding webpages and websites**: MC/SC/Ads anatomy, finding the homepage, identifying who is responsible ([Main Content](/seo/main-content.md)).
2. **Understanding search users**: query interpretation, user intent, locale, freshness.
3. **Judgment under the frameworks**: [E-E-A-T](/seo/eeat.md), [YMYL](/seo/ymyl.md) topic classification, reputation research, spam detection.

## Reputation Research

A required step for PQ ratings. Raters use Google search patterns like:

- `[site:ibm.com]` to find pages on the site itself.
- `[ibm.com -site:ibm.com]` to find external discussion of the site.
- `[ibm.com reviews -site:ibm.com]` to find external reviews.
- Wikipedia, news articles, watchdog sites for independent verification.

Small websites and ordinary people often have little reputation information. This is not a negative signal; raters are instructed to weight other considerations in that case.

## Why SEOs Study This Role

The rater's mental model is the closest available proxy for Google's definition of "quality." Anything a rater would flag (thin MC, undisclosed AI-generated spam, deceptive titles, inadequate E-E-A-T for a YMYL topic) is something the algorithms are being trained to detect and demote.
