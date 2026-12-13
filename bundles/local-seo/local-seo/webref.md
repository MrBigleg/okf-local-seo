---
type: Concept
title: "Webref"
description: "Google's layer that associates web documents with entities. It stores topicality, confidence, geographic metadata, and document-level scores."
tags: [concept, knowledge-graph, local-seo, web-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: inside-google-maps-72-ranking-signals-2026-09-08
    resource: /references/inside-google-maps-72-ranking-signals-2026-09-08.md
    title: "inside-google-maps-72-ranking-signals-2026-09-08"
  - id: resoneo-google-map-dissected-2026-08
    resource: /references/resoneo-google-map-dissected-2026-08.md
    title: "resoneo-google-map-dissected-2026-08"
---

# Webref

Google's layer that **associates web documents with entities**. It stores topicality, confidence, geographic metadata, and document-level scores.

Described in the source article as possibly the most consequential finding for practitioners, because it is the mechanism that connects classic web SEO to Maps — **through entities rather than through keywords**.

## How the connection works

- Geostore Features connect to the Knowledge Graph via a **MID** (machine ID).
- Documents in the web index **can also carry MIDs**.
- Webref sits between them, scoring and qualifying the association.

The recovered structures also describe a **relative ranking signal between different documents for the same entity**, plus page-type properties: whether a page is an **author page**, a **publisher page**, or a **reference page**.

## The reframing it forces

> [!key-insight] A location page is evidence about an entity
> The conventional view: a store locator or location page exists to rank for queries like "shoe shop Paris."
>
> The entity view: the document is **evidence about the underlying entity** — and can be evaluated as such regardless of which commercial query it targets.

The optimisation objective becomes making it easy for Google to establish:

1. **Which entity** the document describes.
2. **How much** of the document is actually about that entity.
3. **How confident** that association should be.
4. Whether the document is a **useful reference** for it.

Note the second and third points — they aren't about keywords at all. A page that mentions an entity without being *about* it may carry a weak confidence score, which is a different failure mode from poor keyword targeting.

## What the attachment carries, per document

From the primary study's recovered schema:

| Field | Meaning |
|---|---|
| `encodedMid[]` | "sorted by topicality score" — the order carries information |
| `topicalityE2` | fixed point /100 |
| `confidenceE2` | fixed point /100 |
| `oysterId` | the geographic entity identifier |
| `latE7` / `lngE7` | "same format as geostore.PointProto" |

`normalizedTopicality` is documented as the **share of the document about the entity**, and it **sums to 1 across all entities** — so a document's entity relevance is relative, not absolute.

> [!warning] Confidence scores are not probabilities
> `RepositoryWebrefMention.confidenceScore` publishes its own calibration:
>
> | Score | Stated confidence |
> |---|---|
> | 0.3 | 75% |
> | 0.5 | 87% |
> | 0.7 | 89% |
> | 0.9 | 94% |
> | 1.0 | 98% |
>
> These are **monotonic ranks heavily compressed toward the top** — between 0.5 and 0.9, precision gains only seven points. Any tooling reading them as likelihoods will misread them. The authors call this out because "it lights up every confidence in the corpus" — it is one field's behaviour, extrapolated.

## The direction of travel is asymmetric

Geostore does **not** store each web page identifier. It receives aggregated signals instead — `SIGNAL_WEBSCORE` and `SIGNAL_GOOGLE_WEB_QUERYVOL`. The authors put it plainly: *"the Web knows how to talk about entities; Geostore knows how much the Web seems to talk about them, without becoming a page index itself."*

## Where representations meet

`RepositoryWebrefDomainSpecificRepresentation.entityData` can hold a Freebase topic, a Wikipedia join, Google's `ocean` corpus of digitised books and academic papers, **or** a `geostore.Feature`. One entity can be described simultaneously by all four. Webref is the layer where representations of the same entity, arriving from different sources, meet.

This is architecturally adjacent to [Evidence Optimisation](/local-seo/evidence-optimisation.md) — the profile → evidence shift — but locates the mechanism in the web index rather than in the GBP surface. Where Evidence Optimisation asks "is the business's real-world proof legible?", Webref asks "does Google connect that proof *to the entity*, and with what confidence?"
