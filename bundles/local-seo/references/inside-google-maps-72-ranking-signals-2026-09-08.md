---
type: Reference
title: "Inside Google Maps: 72 ranking signals and the architecture behind local search"
description: "Published by Search Engine Land. Written by Olivier de Segonzac, edited by Angel Niñofranco, reviewed by Danny Goodwin. 13-minute read."
resource: https://searchengineland.com/inside-google-maps-72-ranking-signals-and-the-architecture-behind-local-search-486906
publisher: "Olivier de Segonzac"
published: "2026-09-08"
accessed: 2026-09-17
confidence: medium
scope: "Primary source summary for Inside Google Maps: 72 ranking signals and the architecture behind local search."
tags: [reference, geostore, google-maps, local-seo, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: inside-google-maps-72-ranking-signals-2026-09-08
    resource: https://searchengineland.com/inside-google-maps-72-ranking-signals-and-the-architecture-behind-local-search-486906
    title: "Inside Google Maps: 72 ranking signals and the architecture behind local search"
---

# Inside Google Maps: 72 ranking signals and the architecture behind local search

> [!warning] Provenance — archived snapshot
> Recovered from a **Wayback Machine snapshot dated 2026-09-16T16:41:53Z**, not the live page. The live URL is Cloudflare-protected (browser interstitial; Exa livecrawl returned a 504 timeout). Article published **2026-09-08**. Treat claims as current as of the snapshot date.

Published by **Search Engine Land**. Written by **Olivier de Segonzac**, edited by Angel Niñofranco, reviewed by Danny Goodwin. 13-minute read.

## What the source is

A summary article describing a reverse-engineering study. The author's team obtained a **binary exposing a non-public scope of Geostore** — Google's system for representing geographic entities — and crossed it with Maps protocols, network traffic, the web index, mobile services, style tables, on-device components, and Google's March 2024 leak.

The companion archive reportedly publishes **10,936 Geostore declarations** alongside the 2024 documentation, searchable by message name, package, field type, documentation text, tag number, and status.

> [!gap] The underlying study is not public
> This wiki page captures the **article's claims**, not the binary, the archive, or the experimental data. The full study and companion archive are referenced but were not inspected. Every claim below is the author's characterization.

## The article's own thesis

The 72 ranking signals are the attention-grabbing part and the least important part. The article argues repeatedly that treating them as a checklist of 72 ranking factors **misses the architecture**:

> "Turning the 72 Oyster Rank signals into a checklist of 72 Google Maps ranking factors would miss most of the architecture."

The valuable claim is that Maps visibility is the output of a multi-stage pipeline, and that the useful unit of optimisation is the **entity**, not the listing. See [Entity vs Listing](/local-seo/entity-vs-listing.md).

## Recovered scope (as claimed)

| Item | Count |
|---|---|
| Geostore ranking signals | 72 |
| Data source providers | 793 |
| Local search intent types | 446 |
| Mapcore styles | 50,998 |
| Label styles | 12,936 |
| Searchable Geostore declarations | 10,936 |

## Key findings

### 1. A listing isn't the entity

Google represents geographic objects internally as **Features** — a business, building, road, city, station, area, transit element, or 3D object. An establishment Feature can carry identity, geometry, source information, websites, business-chain relationships, Knowledge Graph references, concepts, and ranking information.

The familiar Maps listing is assembled later. What an owner edits in Google Business Profile is **not necessarily what Google maintains internally**. The entity connects to other Google identifiers, including the Knowledge Graph machine ID (MID).

### 2. Google conflates 793 competing sources

A business does not have one source. Its name may come from one provider, its phone from another, its category from another, its geometry from somewhere else. Geostore exposes mechanisms for **provenance, priority, trust, and conflation** — including generic mechanisms to pick one value, merge several, or combine them, plus trust levels from blocked/untrusted through trusted and super-trusted.

The practical consequence: **editing a GBP field does not guarantee the canonical value changes.** The edit becomes one more piece of evidence entering a system that may hold competing evidence. This is offered as an explanation for persistent incorrect attributes, duplicates, and edits that keep reverting.

### 3. Oyster Rank's 72 signals, without weights

**Oyster Rank** is Geostore's internal ranking system. The recovered enumeration includes Google reviews, web query volume, listing impressions, listing opens, direction requests, website clicks, chain membership, Wikipedia signals, popularity, prominence, landmark information, and road usage. **25 of the 72 are explicitly marked deprecated.**

> [!warning] Names, not weights
> The article is explicit: signal names were recovered, **not current weights**. `SIGNAL_GOOGLE_REVIEWS` proves reviews belong to the Oyster Rank vocabulary; it does not prove reviews carry any particular weight in a Maps search. The coefficients sit outside the recovered scope.

### 4. The 72 signals are not the Maps algorithm

Oyster Rank appears to characterise an entity's importance **inside Geostore**. A user query still passes through separate systems. The article's simplified pipeline:

`Geostore entity -> query understanding -> semantic matching -> candidate generation -> geography and quality -> reranking -> results`

A **separate offline scorer runs on the device**, with eight signals across 13 tiers, distinct from both Oyster Rank and server-side Places ranking. The article's conclusion: there is no single Maps ranking formula — different scoring and retrieval systems operate at different stages.

### 5. Geography is query-adaptive, not a radius

Testing the geographic layer directly from the same Paris origin:

- A dense query (`pharmacie`) produced a far smaller search area than a brand query (`Carrefour`).
- The same pharmacy query **expanded dramatically in a sparsely populated rural area**.

Removing geographic weighting from the same engine across **5,083 calls and 86,584 results** moved the median distance from **6.87 km to more than 4,000 km** — while the non-geographic result order stayed extremely stable.

The interpretation: geography isn't just reordering candidates by distance, it **changes what the retrieval system considers in the first place**. The article's framing: distance remains fundamental, but "I'm closer, so I should rank higher" is incomplete.

### 6. Maps and the web are joined through MIDs

Geostore Features connect to the Knowledge Graph via a **MID**; documents in the web index can also carry MIDs. Google operates a layer called **webref** that associates documents with entities and stores topicality, confidence, geographic metadata, and document-level scores.

Structures also describe a **relative ranking signal between documents for the same entity**, with page-type properties (author page, publisher page, reference page).

The reframing for SEO: a store locator or location page is not only a keyword target — it is **evidence about the entity**. The objective becomes making it easy for Google to establish which entity a document describes, how much of it is actually about that entity, how confident that association should be, and whether it is a useful reference for it. Web SEO and local SEO are less separate internally than their interfaces suggest.

### 7. Concepts beat categories

Google uses **GConcepts**, a shared conceptual vocabulary covering businesses, dishes, attributes, cuisines, and service modes. Following a `ramen` query, results spanned ramen restaurants, Japanese restaurants, and Asian restaurants — not one category.

Inside listings, review topics, menu dishes, and attributes can be represented as **entities rather than plain strings**, letting Google work from precomputed structured themes instead of re-reading thousands of reviews per question.

### 8. Part of the geographic model lives on the phone

On-device structures were found for visits, place candidates, frequent places, trips, home and work, mobility patterns, and user location profiles. One notable object is **`ChainAffinity`**, suggesting modelled affinity toward a recurring retail chain.

Evidence strength varies — some structures are explicitly named in the schema, others reconstructed from compiled structures. The architectural claim: the phone participates in building geographic context, so Maps personalisation combines server-side knowledge with a local model of the user's own geography.

### 9. Ranking does not guarantee map visibility

Thousands of relevant entities cannot all carry labels. **Mapcore** handles this, with 50,998 styles and 12,936 label styles recovered; label visibility changes with zoom and rendering conditions.

A business can be eligible or highly ranked and still not appear as a visible name. **Search ranking and map visibility are separate optimisation problems** — which matters directly for anyone measuring "Maps visibility" via screenshots or map grids, since the visual surface includes a rendering decision made *after* retrieval and ranking.

### 10. Gemini is a layer, not a foundation

The article argues the infrastructure for conversational local answers already existed: canonical entities, semantic concepts, reviews and extracted topics, Knowledge Graph relationships, web evidence, geographic retrieval, behavioral signals, personal geographic context, listing composition, and ranking systems. Gemini adds a conversational interface over them.

The bar this raises: "best ramen near me" is easy; "where can six people eat near my hotel tonight, with one vegetarian, little waiting time, and good recent feedback about service" requires a place representation with attributes, concepts, evidence, and reliable relationships. See [Ask Maps](/agentic/ask-maps.md).

### 11. Semantic completeness as the next battleground

The article's forward-looking claim: proximity, relevance, and prominence remain valid, but AI adds a requirement for **enough structured evidence to reason about a place**. A restaurant can have an optimised profile and hundreds of reviews and still be poorly represented for a specific question if Google cannot connect the relevant attributes, concepts, web pages, and review themes to the entity.

For multi-location brands, an additional warning: **stores from the same brand in the same metro were observed carrying different primary concepts**, even though the chain model holds a canonical concept structure. Brand consistency cannot be assumed. See [Semantic Completeness](/local-seo/semantic-completeness.md).

## What the article recommends optimising

Beyond the Business Profile, the author proposes asking:

- What exactly is this place?
- What does it offer?
- Which brand or chain does it belong to?
- Which concepts and attributes describe it?
- Does its website describe the same entity clearly?
- Which web documents provide evidence about it?
- Does Google see real demand for the brand?
- What do reviews consistently say about specific aspects of the experience?
- Which audiences and contexts could make this place relevant?
- When should Google recommend it rather than another candidate?

## Limitations and cautions

- **Single-source, reverse-engineered.** All technical claims rest on one team's binary analysis; the archive was not inspected for this ingest.
- **Snapshot provenance.** Recovered from a 2026-09-16 archive copy; the live article may have been edited since.
- **No weights.** Signal existence ≠ signal weight.
- **No confirmation from Google.** Internal names, structure, and enumerations are as characterised by the author.
- The article states the study is an independent research effort, not affiliated with Google.
