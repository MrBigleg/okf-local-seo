---
type: Reference
title: "Google Map dissected: 72 ranking signals and the architecture linking the Web, places and AI"
description: "Fetched 2026-10-04 via reader proxy. The site is not bot-walled; the SEL article is the harder fetch."
resource: https://think.resoneo.com/google-map-dissected
publisher: "RESONEO"
published: "2026-08"
accessed: 2026-10-04
confidence: medium
scope: "Primary source summary for Google Map dissected: 72 ranking signals and the architecture linking the Web, places and AI."
tags: [reference, geostore, google-maps, local-seo, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: resoneo-google-map-dissected-2026-08
    resource: https://think.resoneo.com/google-map-dissected
    title: "Google Map dissected: 72 ranking signals and the architecture linking the Web, places and AI"
---

# Google Map dissected — the primary study

> [!key-insight] Why this page exists
> [Inside Google Maps (SEL)](/references/inside-google-maps-72-ranking-signals-2026-09-08.md) recorded an explicit gap: *"The underlying study is not public… The full study and companion archive are referenced but were not inspected. Every claim below is the author's characterization."*
>
> This page closes that gap. It is the **study itself**, not the article about it — roughly seven times the substance, with the authors' own evidence grading preserved.

Fetched 2026-10-04 via reader proxy. The site is not bot-walled; the SEL article is the harder fetch.

## Why this source is shaped the way it is

The study grades every claim into three levels, and that grading is the most useful thing about it:

| Level | What it licenses you to say |
|---|---|
| **Declared in the schemas** | The system *provides for* that information. `SIGNAL_GOOGLE_REVIEWS` existing means reviews are in the rank vocabulary — nothing more. |
| **Observed in the field** | They queried services and measured. This is where the radius figures, the 20-result ceiling and the alphabetical gcid ordering come from. |
| **Unknown boundary** | What the data cannot reach. The authors are explicit that **ranking weights live here**. |

> [!warning] The single most important sentence in the study
> "The point of this study is not to turn internal names into SEO mythology. It is to separate what the data demonstrates from what it cannot tell us."

## What is new beyond the SEL article

The SEL write-up covered the same architecture at summary resolution. These are the findings it did not carry, or carried without detail:

### The stripped-field boundary — *why* there are no weights

Not simply "coefficients weren't recovered." The schema shows where they went:

| Structure | Stripped fields |
|---|---|
| `RankDetailsProto` | 15 |
| `FeatureProto` | 25 |
| `TrustSignalsProto` | 4 |

A stripped protobuf field **leaves its tag number behind** — these are numbered holes, not guesses. The parent documentation for `RankDetailsProto` states it holds the signals *and their weights*. The authors' hypothesis — flagged as a hypothesis, not a result — is that the sensitive behavioural signals sit on the closed side, noting that both Navboost signals are present in the geography vocabulary but **deprecated**: whatever replaced them is shielded.

### `MIXER_PLACERANK` is a mode, not a factor

`RankSignalProto.SignalMixerType` enumerates **35 mixers**; `MIXER_PLACERANK = 18` for places. PlaceRank is the *regime used to combine signals*, not "the PlaceRank factor." See [Oyster Rank](/local-seo/oyster-rank.md).

### Category semantics are binary, and secondaries are unordered

`raw_gconcept_instance_container` is a container of **concept instances**, not a list of categories. GConcept prominence is two values, not a scale. Across 6 of 6 entities the served gcid list put the primary first and the 8–16 secondaries **in strict alphabetical order** — the authors read this as proof no semantic order travels with the list. The Louvre carries 16 values; `museum` sits behind `feature` because m follows f. See [GConcepts](/local-seo/gconcepts.md).

### Chain divergence, measured

**21 stores, one brand, one metro: 11 `gcid:pharmacy`, 10 `gcid:drugstore`** as primary — against `BusinessChainProto.canonical_gconcepts`, which declares "the ideal state" with an `isRequired` rule for a primary gconcept. The ideal state is declared; the real state diverges inside the same brand.

### The radius is an outcome, and they explain the mechanism

Not just "adaptive." In sufficiently dense areas the engine observes a **20-result target** and expands to fill it; the ratio of radii tracks roughly the *square root* of the density ratio — the signature of a **constant-neighbour-count search**. Paris: `pharmacie` 0.98 km, `boulangerie` 1.15, `supermarché` 5.66, all-points 7.24, `Carrefour` 12.44. Lozère: `pharmacie` 32.96 km. Removing geographic weighting across **5,083 calls / 86,584 results** moved median distance from 6.87 km to >4,000 km while order held (median Spearman +1.000).

### Retrieval is conceptual, not lexical

Multilingual tests: synonymous terms retrieve overlapping entity sets, but terms with *different meanings* retrieve **exactly zero** overlap — mean Jaccard 0.0000 across 5,193 pairs, 0% with non-zero overlap. The term is resolved to a conceptual representation first, and that steers candidate access. A `ramen` query returned 20 results spread across **five different concepts**, the most frequent accounting for only 6 of 20 — so the concept matching the typed word exactly is a minority in its own response.

### Webref's confidence scores are not probabilities

| Score | Stated confidence |
|---|---|
| 0.3 | 75% |
| 0.5 | 87% |
| 0.7 | 89% |
| 0.9 | 94% |
| 1.0 | 98% |

Monotonic ranks **heavily compressed toward the top** — between 0.5 and 0.9, precision gains seven points. Any tooling reading these as likelihoods will misread them. See [Webref](/local-seo/webref.md).

### Mapcore's switch is a font size

Style 7557 "Restaurant & Bar": `zoom 0 → font.size = 0px`, `zoom 11 → font.size = 11px`, every other field identical. **The switch is the appearance** — no hidden score threshold at this stage. Across 1,386 styles starting at zero size, **593 never became text** at any zoom studied. Server order maps straight to label priority (result #1 → 16383 … #20 → 16364). See [Mapcore](/local-seo/mapcore.md).

### Reviews were already structured before any AI layer

On one chain listing: theme `"wait time"`, **87 mentions, 2 positive, 85 negative** — tallied already, with no generative model involved at read time. Menu dishes carry MIDs; reviews anchor to identified topics **with character offsets**. A single listing in the capture corpus carried **221 distinct MIDs** (one per dish, review topic, attribute, plus brand and meal types).

### Ask Maps was in the catalogue before it shipped

`SUBTYPE_MAPS_ASK_MAPS` and four related subtypes were present in the recovered suggest catalogue pre-announcement. Of the six strands in the 6 August 2026 announcement, **five have no new code counterpart**; the only genuinely new code is the consent service. `PERSONAL_INTELLIGENCE = 45` of 138 listing content types.

## Limitations and cautions

- **Reverse-engineering from a leaked binary.** No Google confirmation. Internal names and enumerations are the authors' characterisation.
- **Vendor-published.** RESONEO sells local SEO services. The corpus is published and checkable, which is the main mitigation.
- **The 2024 documentation layer is prose, the binary layer is vocabulary.** The authors' framing: *"as if we had obtained the wiring diagrams of a building whose rooms we already knew."* Of 3,585 enumeration values compared, **3,471 were absent from the 2024 archive**, including **70 of the 72 rank signals** — so this is not a new architecture replacing the documented one.
- **Not a Maps ranking formula.** Oyster Rank is entity importance *inside Geostore*; query understanding, candidate generation, geography and reranking sit outside it, and an on-device scorer (8 signals × 13 tiers) is separate again.
- **On-device evidence is uneven.** The CSL/segmenter stage is named (102 messages); the PULP/HULK stage is WebAssembly with 85 located parsing tables **none of which can be tied to a named type**. The authors flag this distinction themselves.
- **Some links are demonstrative, not universal.** `RepositoryWebrefMention.confidenceScore` publishes its own calibration table — the authors call this out precisely because "it lights up every confidence in the corpus," i.e. it is one field's behaviour extrapolated.

> [!gap] What still resists resolution
> The 593 never-rendered styles and the stripped `RankDetailsProto` fields are both measured facts whose *effect on a real business* is unestablished. Nothing here yet yields a testable intervention — which is the same gap [Entity vs Listing](/local-seo/entity-vs-listing.md) already records.
