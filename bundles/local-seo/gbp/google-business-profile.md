---
type: Concept
title: Google Business Profile
description: The free Google listing that controls how a business appears on Search and Maps, ranked by relevance, distance and prominence.
tags: [local-seo, gbp, ranking-factors]
generated: { by: iris/2026-W47, at: 2026-11-16T00:00:00Z }
verified:  { by: anthropic/claude-fable-5-2, at: 2026-11-16T00:00:00Z }
status: stable
stale_after: 2027-05-16
sources:
  - id: google-local-ranking
    resource: /references/google-local-ranking.md
    title: Google — Tips to improve your local ranking on Google
  - id: google-get-started-with-google-business
    resource: https://support.google.com/business/answer/7039811
    title: Google — Get started with Google Business Profile
  - id: google-gbp-rename-2021
    resource: /references/google-gbp-rename-2021.md
    title: Google — Connect with local holiday shoppers (4 November 2021 rename announcement)
  - id: google-introducing-google-places-20-april
    resource: https://googleblog.blogspot.com/2010/04/introducing-google-places.html
    title: Google — Introducing Google Places (20 April 2010)
  - id: google-local-now-with-a-dash
    resource: https://blog.google/products/google-plus/localnow-with-dash-of-zagat-and/
    title: "Google — Local, now with a dash of Zagat and a sprinkle of Google+ (30 May 2012)"
  - id: google-help-your-business-shine-with
    resource: https://smallbusiness.googleblog.com/2014/06/help-your-business-shine-with-google-my.html
    title: "Google — Help your business shine with Google My Business (11 June 2014)"
  - id: google-gbp-name-guidelines
    resource: /references/google-gbp-business-name-guidelines.md
    title: Google — Guidelines for representing your business on Google (Name section)
  - id: whitespark-business-name-keywords-2026
    resource: /references/whitespark-business-name-keywords-2026.md
    title: Whitespark — Keywords in business names (September 2026 study)
  - id: google-december-2026-bulletin
    resource: https://support.google.com/business/thread/480040343
    title: Google Small Business Bulletin — 3 December 2026 profile updates
---

A Google Business Profile (GBP) is the free listing through which a business manages how it appears on Google Search and Google Maps. Google's own framing: "With a Business Profile on Google, you can manage how your business shows up on Maps and Search at no charge." Eligibility requires in-person contact with customers — a storefront customers visit, or a service-area business that travels to them; online-only businesses are not eligible.

The profile is the single biggest lever on local pack visibility — that ranking-dimension view, including why the primary category is the most important single setting, lives in [GBP signals](/local-seo/gbp-signals.md). The field-by-field audit method is in [GBP profile audit](/maps/gbp-profile-audit.md), and the hands-on first pass is the [GBP optimisation checklist](/playbooks/gbp-optimisation-checklist.md).

# From Google My Business to Google Business Profile

The product has been renamed several times. Every date below is taken from Google's own announcement of that change:

| Date | Change | Google's wording |
|------|--------|------------------|
| 20 April 2010 | Google Local Business Center becomes **Google Places**. | "Today the Local Business Center is becoming Google Places." |
| 30 May 2012 | **Google+ Local** launches as the consumer-facing local surface; owners "continue to manage your local listing information via Google Places for Business". | "We're rolling out Google+ Local, a simple way to discover and share local information." |
| 11 June 2014 | **Google My Business (GMB)** launches, "upgrading current users of Places for Business and the Google+ Dashboard to this new experience". | "Help your business shine with Google My Business." |
| 4 November 2021 | GMB becomes **Google Business Profile**. | "To keep things simple, 'Google My Business' is being renamed 'Google Business Profile.'" |

The 2021 announcement also changed how profiles are managed: businesses can claim, verify and manage the profile directly in Google Search and the Google Maps app; Google said it would retire the standalone GMB mobile app in 2022; and it said the old web console would be renamed **Business Profile Manager** and would primarily support larger businesses with multiple locations. "GMB" and "GBP" refer to the same product — management now happens in Search and Maps themselves.

# Business name guidelines

Google's business name guideline requires a name that reflects how the business is represented in the real world, in a single consistent form. Repeating the same name in multiple scripts or languages is not permitted — Google lists it as **"Repeated Bilingual Names / Script Transliterations"** — even when the dual-script name appears on the physical storefront signage. Examples: `Kafiex` and `Burger King` are acceptable; `Kafiex / カフィエクス` and `Burger King バーガーキング` are not. This directly affects bilingual and multi-script markets (Thailand, Japan, the Middle East, Europe). It is a content guideline, not a documented ranking factor. See [Google — business name guidelines](/references/google-gbp-business-name-guidelines.md).

# Business-name keywords: what the correlative evidence shows

Whitespark's September 2026 study of 1.4+ million listings found that having keywords in the business title correlates with a higher share of top-3 local pack visibility in most industries: the largest lift was travel & tourism (29.54% exact-match titles earning top-3 visibility against 6.05% for zero-match titles), the weakest was real estate (3.92% against 2.31%), and most industries sat around a doubling. Titles beginning with a keyword correlated with more top-3 results in 15 of 16 industries analysed, and zero-match titles still vastly outnumbered optimised ones. See [Whitespark business-name keywords study](/references/whitespark-business-name-keywords-2026.md).

Two limits keep this in proportion. The study is correlative, not causal, and it had no AI-ranking dataset, so nothing here should be read as an AI-visibility effect. And the ranking-adjacent advantage sits inside the guideline above: the compliant routes to a keyword-bearing name are a genuine re-brand or a DBA, not an expanded title. A keyword-stuffed name can be reported or corrected by Google, which removes the advantage along with the words.

# Google's three local ranking factors

Google states that local results are "mainly based on relevance, distance, and popularity" (the page's own section heading for the third factor is still "Prominence"), and that "there's no way to request or pay for a better local ranking on Google."

| Factor | Google's definition | What feeds it |
|--------|--------------------|---------------|
| **Relevance** | How well a Business Profile matches what someone is searching for. | Complete, accurate profile information — above all the primary category, plus services, attributes and description. |
| **Distance** | How far each business is from the customer who's searching. | The searcher's location. Not directly controllable; service-area settings define where you claim to serve. |
| **Prominence** | How well-known a business is. | Google names inbound links and review count explicitly; offline reputation and web presence feed it too. |

# Ranking-factor impact overview

Distance is fixed per search, so the controllable levers are relevance and prominence:

* **Relevance** — primary category first, then completeness: services, attributes, hours, [business description](/gbp/business-description.md) and regular [posts](/gbp/google-posts.md). See [GBP signals](/local-seo/gbp-signals.md) for the relative weighting evidence.
* **Prominence** — [reviews](/gbp/reviews.md) (count, rating, recency — see [reviews & reputation](/local-seo/reviews-reputation.md)), links, and consistent citations ([NAP & citations](/local-seo/nap-citations.md)).
* **Trust** — a [verified](/gbp/verification.md) profile that is actively monitored ([profile shielding](/gbp/profile-shielding.md)) and clean of policy violations ([spam & fake listings](/gbp/spam-and-fake-listings.md)).

# Chat channels and direct ordering favicons (December 2026)

Google's 3 December 2026 Small Business Bulletin documented two profile-surface updates alongside branch-level booking provider switches ([manage local business links](/references/google-gbp-local-business-links.md)):[^google-december-2026-bulletin]

* **Facebook Messenger chat channel:** Profiles in rolling-out select regions can configure a Facebook Messenger (`m.me`) link under *Contact → Chat → Facebook Messenger*, alongside WhatsApp and SMS/text. See [GBP Messaging (AI Chatbot)](/gbp/gbp-messaging-ai-chatbot.md).
* **Restaurant ordering-link favicons:** Restaurants displaying a direct ordering link on their profile can show their own site favicon rather than a generic globe icon, provided the ordering link uses the profile's own domain and serves a square, crawlable favicon of at least 48×48 px.[^google-december-2026-bulletin]
