---
type: Concept
title: "Geostore"
description: "Google's internal system for representing geographic entities: the layer underneath the Maps listing that holds the canonical representation of the place, where the listing is only an assembled interface."
tags: [concept, geostore, google-maps, local-seo]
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

# Geostore

Google's internal system for representing **geographic entities**. It is the layer that sits underneath the Maps listing. Where the listing is an assembled interface, Geostore holds the canonical representation of the place.

Per the reverse-engineering report summarised in [inside-google-maps-72-ranking-signals-2026-09-08](/references/inside-google-maps-72-ranking-signals-2026-09-08.md), Google represents geographic objects internally as **Features**.

## What a Feature can be

A business, building, road, city, station, area, transit element — or even a 3D object.

For an establishment, a Feature can contain:

- Identity
- Geometry
- Source information
- Websites
- Business-chain relationships
- Knowledge Graph references
- Concepts
- Ranking information

The Feature connects to other Google identifiers, including the **Knowledge Graph machine ID (MID)**.

## Conflation: 793 competing sources

The most consequential structural finding. A business **does not have one data source**. Its name might come from one provider, its phone number from another, its category from another, and its geometry from somewhere else entirely.

The recovered corpus reportedly exposes **793 source providers** plus explicit mechanisms for:

- **Provenance** — where a value came from
- **Priority** — which source wins
- **Trust** — levels ranging from blocked/untrusted through trusted to super-trusted
- **Conflation** — what happens when several sources describe the same object and disagree

Conflation mechanisms can pick one value, merge several values, or combine them.

## Why this matters to GBP work

> [!key-insight] An edit is evidence, not a command
> Changing a field in Google Business Profile does not guarantee the canonical representation becomes that value. The edit becomes **one more piece of evidence entering a system that may already hold competing evidence.**

This offers an architecture-level explanation for a class of problem local SEO practitioners hit constantly:

- Persistent incorrect attributes that "won't stick"
- Duplicate information
- Changes that repeatedly revert

The article's framing: these can be harder than editing a listing because the problem is not the listing. It's the entity's source competition.

## Provenance is per-field, not per-listing

The primary study sharpens the 793-provider finding considerably. Geostore keeps provenance against a **field path**, so for one establishment:

```
Name     -> Source A
Phone    -> Source B
Hours    -> Source C
Category -> Source D
Geometry -> Source E
```

A human correction sits inside the same philosophy — **an observation from a source carrying a priority and a trust level**, not a magical truth standing outside the system. The catalogue includes mapping suppliers, automated Google pipelines, and internal human editing as distinct providers.

> [!key-insight] Why this changes the client conversation
> A GBP edit is not a command that overwrites a record. It is one more observation entering a system that may already hold a conflicting one, with rules for who wins. That is a better explanation of "we changed it three times and it keeps coming back" than "Google ignores us" — and it is a support answer, not an engineering one.

## The identifier is not a location

`FeatureId` is two 64-bit values — `cell_id` + `fprint`. **`cell_id` roughly corresponds to the Feature's position when it was created**, and the schema describes three states: exact cell, randomised cell (entities with no place of their own), and **field absent** — quoted as "As of Mar 2017, the cell ID field of the feature ID might not be set."

The third state is the one that breaks tooling: an identifier may carry **no position information at all**. This separation is what lets an entity move or change geometry without losing its identity.

Practical payoff — four spellings of one identity:

| Identifier | What it stands for |
|---|---|
| `Feature ID` / `ftid` | the Geostore identity |
| `Place ID` | a serialisation of it (`ChIJ…`) |
| `CID` | the Feature's `fprint`, decimal |
| `MID` | the Knowledge Graph entity identity |
| `gcid` | a semantic classification |
| merchant listing identifier | the listing the owner administers |

## Retrieval has no fixed radius

The article's "query-adaptive, not a radius" claim is measurable in the primary study, and the mechanism is identified. In sufficiently populated areas the engine observes a **20-result target** and adapts the footprint needed to fill it.

Median radius of the farthest result, Paris, same query point:

| Query | Median radius |
|---|---|
| `pharmacie` | 0.98 km |
| `boulangerie` | 1.15 km |
| `supermarché` | 5.66 km |
| all three combined | 7.24 km |
| `Carrefour` | 12.44 km |

Same query, different place: `pharmacie` is **0.98 km in Paris and 32.96 km in Lozère** — a factor of 34, for a business density varying by roughly a thousand.

> [!key-insight] Constant-neighbour-count, not constant-radius
> The ratio of the radii tracks roughly the **square root** of the density ratio. That is the signature of a search that does not look inside a circle but keeps expanding until its twenty slots are full. So the radius is partly an **outcome of the process**, not a parameter set before it.

The corollary matters for rank-tracking tools: a fixed-radius geo-grid is a **sampling device**, not a description of the engine. It remains a perfectly good method — it should just not be read as modelling what Google does.

Removing geographic weighting across **5,083 calls and 86,584 results** moved the median distance from 6.87 km to more than 4,000 km, while the non-geographic order barely moved (median Spearman +1.000). Geography changes **which candidates are considered**, not merely their order.

> [!gap] The limit of that measurement
> The order is stable, but the authors cannot show it equals `FeatureProto.rank` or `MIXER_PLACERANK`. It could be a quality prior, an internal document order, or something adjacent. The phenomenon is measured; its nature stays opaque.

## Related layers

- **Ranking inside Geostore** is handled by [Oyster Rank](/local-seo/oyster-rank.md) — note that Oyster Rank characterises an entity's *importance inside Geostore*, which is not the same as ranking in a Maps search.
- **Documents on the web** connect to Geostore Features via MIDs, handled by [Webref](/local-seo/webref.md).
- The vocabulary used to describe what a Feature *is* comes from [GConcepts](/local-seo/gconcepts.md).
