---
type: Concept
title: "Entity vs Listing"
description: "The central thesis of the 2026 Geostore analysis: the listing is the interface and the entity sits underneath it, so the better objective is improving the representation Google can build of the entity itself."
tags: [concept, google-maps, local-seo, strategy]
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

# Entity vs Listing

The central thesis of the 2026 Geostore analysis, and the claim with the longest shelf life in it:

> The listing is the interface. The entity sits underneath it.

## The two objects

**The entity** is Google's canonical representation of a place — held in [Geostore](/local-seo/geostore.md) as a Feature, assembled from competing sources, connected to the Knowledge Graph by a MID, described by [GConcepts](/local-seo/gconcepts.md), and used by ranking and retrieval systems.

**The listing** is what a business owner sees and edits: the Maps/Google Business Profile surface. It is *assembled later*, and what an owner edits is **not necessarily what Google maintains internally**.

## Why the distinction has teeth

If the listing were the source of truth, an edit would be a command. Under the entity model it is a **piece of evidence** entering a system that may already hold competing evidence from other of the 793 providers, each with its own trust level.

Consequences that practitioners already see but may not explain correctly:

- Attributes that revert
- Persistent duplicates
- Changes that "don't stick"

These become structural rather than anomalous. See [Geostore](/local-seo/geostore.md) for the conflation mechanism.

## What changes if you accept it

Traditional local SEO concentrates on the GBP surface: categories, reviews, photos, attributes, hours, listing fields. The article argues those **remain important**, but that the better objective is **improving the representation Google can build of the entity itself**.

The article's own question list for a business:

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

Note how many of these are **not** GBP fields. And note the last one — it is a question about being *chosen*, not about being *ranked*.

> [!key-insight] Convergent with Evidence Optimisation
> This arrives at the same direction as [Evidence Optimisation](/local-seo/evidence-optimisation.md) — the profile → evidence shift — from a different route. Evidence Optimisation starts from the business's real-world substance; the Geostore analysis starts from Google's internal architecture. Both conclude that the visible profile surface is not the unit of work.

[Webref](/local-seo/webref.md) supplies the missing mechanism: how web documents become evidence *about* an entity rather than keyword targets.

## What the primary study added — and what it did not resolve

[resoneo-google-map-dissected-2026-08](/references/resoneo-google-map-dissected-2026-08.md) (2026-08, ingested 2026-10-04) tested the framework's own stated ambition — *"The most important finding in this study is not any single signal. It is… the whole architecture"* — and its verdict is worth holding onto:

**It confirmed the architecture and declined to convert it into levers.** Of the eleven numbered conclusions in the study, the last one is the operative one: the competitive question is no longer only *"How do I rank my listing better?"* but *"What representation does Google actually hold of my business, my brand, and what they can bring to this particular user?"*

That is the same reframing, now with a mechanism behind it — and still without a single testable intervention. The gap recorded below is therefore **confirmed as real by the primary source**, not merely unresolved by it.

What did sharpen:

- **The edit-is-evidence problem is now explained, not just asserted.** Provenance is per-field across 793 providers with conflation, priority and trust — so a reverted attribute is a predictable outcome of source arbitration, not an unexplained failure. See [Geostore](/local-seo/geostore.md).
- **Two entities that are not the same object are now separated in practice.** `gcid` is a property of the *search response*, not the listing (absent from five of seven `GetPlace` responses). That is a concrete reason category work and entity work are not interchangeable.
- **Chain and location are separately modelled.** `BusinessChainProto` carries `canonical_gconcepts` — an ideal state — while 21 real stores in one metro split 11 pharmacy / 10 drugstore. A brand entity and its local entities are separate objects with separate work.

## The honest limits of this claim

- **No Google confirmation.** This is reverse-engineered inference, not documentation.
- **No weights — and now we know why.** The fifteen stripped fields in `RankDetailsProto` are where the coefficients are. The authors label their own guess about which signals sit there a hypothesis, not a result.
- **The listing still works.** Nothing here suggests abandoning GBP optimisation; the study is explicit that listing work remains important.
- **Practical testability is the gap — and the primary study agrees.** It spends its own length refusing to produce a factor list, and its closing sections return to the same question this page asks: what small, measurable change improves the *representation* rather than the listing's completeness? [Semantic Completeness](/local-seo/semantic-completeness.md) remains a question framing, not a method.
