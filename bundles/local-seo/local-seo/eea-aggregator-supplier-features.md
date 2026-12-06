---
type: Concept
title: EEA and South Africa aggregator and supplier features
description: Google's multi-provider aggregator feature and the direct-provider supplier feature — what they are, who can appear in them, and why the AI Mode extension changes the local picture in the EEA.
tags: [local-seo, eea, regional, google-search, aggregator, supplier, ai-mode]
generated: { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
status: draft
sources:
  - id: google-aggregator-supplier-features
    resource: /references/google-aggregator-supplier-features.md
    title: Google — Aggregator and supplier features in Search
---

Two Search features sit beside the local pack for users in the European Economic Area, and since 2 December 2026 for a narrower set of queries in South Africa. They matter to local SEO because a **direct provider** — Google's own examples include "brick-and-mortar business owners, or providers of services like plumbing" — can appear in one of them without a Business Profile strategy, and because as of 3 December 2026 they can also appear inside AI Mode and AI Overviews.[^google-aggregator-supplier-features]

# The two halves

The **aggregator feature** is a multi-provider block for Vertical Search Services: OTAs, Comparison Shopping Services, metasearch engines and directories. The top-ranked provider's results are expanded by default, users can switch providers, and only one aggregator feature shows at a time; clicks go to the aggregator's page.[^google-aggregator-supplier-features]

The **supplier feature** is the direct-provider counterpart, and Google is explicit that it "only appears if the aggregator feature appears". That dependency is the single most useful operational fact on the page: a direct provider cannot conjure the supplier slot on its own.[^google-aggregator-supplier-features]

# Availability

| Market | Query types | In AI Mode / AI Overviews |
|---|---|---|
| EEA | hotels, flights, long-distance trains or buses, products, local businesses, things to do | Yes, "for users in the EEA where those generative AI features are available" |
| South Africa | hotels and flights only | The AI Mode paragraph is stated for the EEA only |

Google gives no effective date per market and no list of participating providers.[^google-aggregator-supplier-features]

# The Search Console dependency

The AI Mode extension carries a condition that owners can act on: to be eligible in AI Mode and AI Overviews, the site must be "included in Search generative AI features in Search Console". The documentation does not describe what happens to an aggregator or supplier block for a site excluded from those features.[^google-aggregator-supplier-features]

# What this changes for local work

* **Two different data routes.** Aggregator participation runs through VSS approval and a data feed or real-time API — for local business and things-to-do queries, the Local and things to do Point of Interest Feed. Business Profile is not mentioned anywhere in either document.[^google-aggregator-supplier-features]
* **A direct provider's slot is inherited, not claimed.** Advising an EEA client to "get into the supplier feature" is not actionable; the actionable question is whether an aggregator appears for that query at all.
* **Directory work has a second payoff.** Presence on the aggregators that can occupy the block matters for the local query types Google lists, which is the same directory-presence argument made for [NAP and citations](/local-seo/nap-citations.md) — but here the reward is a place inside a rival layout rather than a citation.
* **Do not generalise it.** Outside the EEA and South Africa, Google documents no equivalent feature. Nothing in the documentation states a ranking effect inside ordinary organic results, and nothing establishes availability in Thailand.

Source detail, quotations and the documentation history are on [Google — Aggregator and supplier features in Search](/references/google-aggregator-supplier-features.md).
