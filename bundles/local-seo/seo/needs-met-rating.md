---
type: Concept
title: "Needs Met Rating"
description: "Query-dependent rating: how well a specific result satisfies a specific user's needs for a specific query. Complementary to Page Quality Rating, which is query-independent."
tags: [concept, google, query-intent, search-quality, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: searchqualityevaluatorguidelines
    resource: /references/searchqualityevaluatorguidelines.md
    title: "searchqualityevaluatorguidelines"
---

# Needs Met Rating (NM)

Query-dependent rating: how well a specific result satisfies a specific user's needs for a specific query. Complementary to [Page Quality Rating](/seo/page-quality-rating.md), which is query-independent.

## The NM Scale

| Rating | Abbrev | Meaning |
|---|---|---|
| **Fully Meets** | FullyM | Special: only for queries with a single unambiguous target (navigational, URL queries, specific known entity) and the result is that target |
| **Highly Meets** | HM | Very helpful for the dominant, common, or reasonable minor query interpretation |
| **Moderately Meets** | MM | Helpful for any reasonable interpretation |
| **Slightly Meets** | SM | Less helpful for a main interpretation OR helpful for an unlikely minor interpretation |
| **Fails to Meet** | FailsM | Off-topic, unhelpful, or addresses a no-chance interpretation |

Plus flags: **Porn**, **Foreign Language**, **Did Not Load**.

## Query Vocabulary (§12.5, §12.7)

- **Dominant Interpretation**: what most users mean (e.g. [apple] → Apple Inc.).
- **Common Interpretations**: what many users mean (e.g. [apple] → the fruit).
- **Reasonable Minor Interpretations**: less common but plausible (e.g. [apple] → a person's name).
- **Unlikely Minor Interpretations**: theoretically possible, almost nobody means this.
- **No Chance Interpretations**: word match only; nobody means this.

Four user intents:
- **Know** (including **Know Simple** for short factual answers)
- **Do** (accomplish a task, download, buy, play)
- **Website** (reach a specific site or URL)
- **Visit-in-Person** (find a nearby business or place)

A single query can have multiple reasonable intents. Example: [walmart] could be Visit-in-Person (nearest store) or Website (walmart.com) or Know (company info).

## When FullyM Applies

Reserved for queries with clear intent to find one specific result. Typical patterns:
- URL queries: [walmart.com], [ibm.com]
- Navigational: [reddit login], [yahoo mail], [tiktok]
- Specific known entity: [feathermobility.com feather 13.5 lbs wheelchair]
- Non-English locale sites for queries in that language

FullyM does NOT apply to broad informational queries ([iphone], [cancer treatment]) where no single page can satisfy all reasonable needs.

## Key Rules from §14.0 (PQ × NM Relationship)

- **Useless results always get FailsM**, even if landing page has a high PQ rating.
- **HM is not appropriate** if a page is untrustworthy, outdated, or inaccurate. HM has very high standards.
- **Lowest PQ pages get FailsM** (gibberish, scams) except for clear Website queries targeting that exact site (honor user intent).

## Freshness (§18)

Assume users want current information unless query specifies otherwise. Old content on rapidly-changing topics (news, products, prices, events) should be downgraded on NM. Outdated information on [YMYL](/seo/ymyl.md) topics especially risks harm.

## Locale and User Location (§12.3)

- **Locale** = task language and region (e.g. English (US)).
- **User Location** = more specific city or state.
- For queries like [football], locale changes meaning (UK → soccer, US → American football).
- For queries like [coffee shops near me], user location is critical.
- For queries like [how does gravity work], neither matters.

## Visit-in-Person Queries (§12.7.4, §22)

Queries implying nearby intent (e.g. [pizza], [gas stations], [dentists], [library near me]) need local results. Some queries go either way (e.g. [walmart] can be navigational or visit-in-person). The rater must assign NM for the most likely user intents.
