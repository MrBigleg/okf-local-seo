---
type: Concept
title: "Oyster Rank"
description: "Geostore's internal ranking system, surfaced in the 2026 Geostore binary analysis. It carries a recovered enumeration of 72 signals."
tags: [concept, google-maps, local-seo, ranking-signals]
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

# Oyster Rank

Geostore's internal ranking system, surfaced in the 2026 Geostore binary analysis. It carries a recovered enumeration of **72 signals**.

> [!warning] Signals are not a checklist
> This page exists to explain the architecture. It must **not** be turned into a "72 Google Maps ranking factors" asset. The source article explicitly warns that doing so "would miss most of the architecture."

## The recovered signals (partial, as reported)

Google reviews · Web query volume · Listing impressions · Listing opens · Direction requests · Website clicks · Chain membership · Wikipedia signals · Popularity · Prominence · Landmark information · Road usage

**25 of the 72 are explicitly marked deprecated.** The article lists only these twelve as examples.

## The critical limitation: no weights

> [!warning] Names recovered, weights not
> The schema reportedly shows a pipeline where raw observations are extracted, normalised, and mixed into the Feature's rank — but **the coefficients are outside the recovered scope**.

The article's own worked example of why this matters:

> `SIGNAL_GOOGLE_REVIEWS` proves that reviews belong to the Oyster Rank vocabulary. It doesn't prove that reviews currently carry a particular weight in a Maps search.

Any claim that reviews, or any other single signal, "carry weight X" is unsupported by this source.

## Where the weights went — the primary study

[resoneo-google-map-dissected-2026-08](/references/resoneo-google-map-dissected-2026-08.md) inspected the binary itself and can say *why* the coefficients are missing rather than only that they are. They were **stripped from the compiled scope**, leaving their protobuf tag numbers behind as numbered holes:

| Structure | Stripped fields |
|---|---|
| `RankDetailsProto` | 15 |
| `FeatureProto` | 25 |
| `TrustSignalsProto` | 4 |

`RankDetailsProto` is documented as holding the signals **and their weights**, so the fifteen holes are where the coefficients sit. Google's build isolates a small fraction of code (~0.1%) for confidentiality, called HIP; client-compiled descriptors carry only their own scope, and what leaves it leaves a trace.

> [!warning] A hypothesis, not a result
> The authors suggest — and explicitly label as unprovable — that the most sensitive behavioural signals are probably on the closed side of that boundary. Their supporting observation: both Navboost signals appear in the geographic vocabulary but are **deprecated**, so whatever replaced them is no longer named publicly.

Known unknown, stated as such by the authors: coefficients, normalisation functions, thresholds, transformations, per-market calibrations, signal interactions, model versions.

## The pipeline, per the primary study

```
RAW OBSERVATION -> SignalExtractor -> NORMALISATION [0,1]
  -> RankSignalProto.rank -> SignalMixer -> FeatureProto.rank
```

Each signal carries `type`, `rank` (a value in [0,1] estimating Oyster Rank for that signal), `raw_scalar`, `raw_string` and `metadata`. **Raw value and normalised contribution are separate** — a review count is a measurement; its contribution is a value between 0 and 1.

## PlaceRank is a mixer, not a factor

A vocabulary trap worth recording: `RankSignalProto.SignalMixerType` enumerates **35 mixers**, and `MIXER_PLACERANK = 18` is the regime used to combine signals for places. So PlaceRank is **a mode of combining factors**, not "the PlaceRank factor" — a distinction that matters if the name ever appears in client-facing material.

## What Oyster Rank does *not* describe

A common misreading is that Oyster Rank *is* the Google Maps algorithm. The article is explicit that it appears to characterise **the importance of an entity inside Geostore**. A user query still passes through further systems:

`Geostore entity -> query understanding -> semantic matching -> candidate generation -> geography and quality -> reranking -> results`

There is also a **separate offline scorer running on the device** — eight signals across 13 tiers — distinct from both Oyster Rank and server-side Places ranking.

The source's conclusion: **there is no single Maps ranking formula.** Different scoring and retrieval systems operate at different stages of the pipeline.

## Signals the article highlights as notable

Several are recognisable from practitioner work (reviews, prominence). Others point somewhere less obvious:

- **Chain membership** — brand/chain affiliation as a rankable property, consistent with the separate `ChainAffinity` on-device model.
- **Wikipedia signals** — external entity authority feeding local rank.
- **Road usage** — inferred traffic/route data as an input.
- **Landmark information** — proximity to known places as a semantic rather than purely geometric factor.
