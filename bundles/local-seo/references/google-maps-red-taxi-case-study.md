---
type: Reference
title: "Red Taxi: Scaling regional ride-hailing with Google Maps Platform"
description: "Google Maps Platform customer story describing how Red Taxi, a 13-year-old regional ride-hailing company in Tamil Nadu, India, migrated from raw Google Maps Platform APIs to the Mobility services bundle."
resource: https://mapsplatform.google.com/resources/blog/red-taxi-scaling-regional-ride-hailing-with-google-maps-platform/?linkId=62572437
publisher: "Google Maps Platform blog"
published: "2026-07-01"
accessed: 2026-09-17
confidence: medium
scope: "Primary source summary for Red Taxi: Scaling regional ride-hailing with Google Maps Platform."
tags: [reference, case-study, google-maps-platform, mobility, regional-business, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-maps-red-taxi-case-study
    resource: https://mapsplatform.google.com/resources/blog/red-taxi-scaling-regional-ride-hailing-with-google-maps-platform/?linkId=62572437
    title: "Red Taxi: Scaling regional ride-hailing with Google Maps Platform"
---

# Red Taxi: Scaling regional ride-hailing with Google Maps Platform

## What this is

Customer story on the Google Maps Platform blog. Deepak U Subramaniam (Director, Red Taxi) describes how a 13-year-old regional ride-hailing company in Tamil Nadu, India migrated from raw Google Maps Platform APIs to the Mobility services bundle (Routes API, Distance Matrix API, Navigation SDK, Maps SDK, Geocoding, Places API).

Source: https://mapsplatform.google.com/resources/blog/red-taxi-scaling-regional-ride-hailing-with-google-maps-platform/?linkId=62572437

Published 2026-07-01. Light-touch summary only — not a full ingestion. Useful as a quotable example of how a regional operator uses Google Maps Platform infrastructure to compete against larger national players.

## Headline facts

- Company: Red Taxi, Coimbatore-headquartered, Tamil Nadu, India.
- Scale: 15,000 vehicles, ~50,000 rides/day, 17 cities, 13 years operating.
- Migration: 8 weeks from raw Maps Platform APIs to the Mobility services bundle, zero service disruption (activated one week before billing cycle so old + new keys stayed live together).
- Stack: Routes API + Distance Matrix API (discovery, fare, booking, ETA), Navigation SDK + Maps SDK (driver nav, trip visualisation), Geocoding + Places API (search, favourites, analytics). Driver location updates every 10s via socket into Redis cache.
- Reported results: 34.4% trip-volume growth (711k → 956k/month), 30–40% drop in pickup ops issues, 20–25% drop in fare disputes, 30% drop in driver-customer coordination calls.
- Implementation partner: Lepton Software. Google's team visited Coimbatore, observed live trips, and flagged landmark/pickup-point problems onsite.
- Roadmap: launched two-wheeler service 6 months ago, three-wheelers the month before publication; targeting 25M committed riders by 2028; expanding into Karnataka and Kerala.

## Talking point — Thailand angle

> "For regional players like us, having access to world-class mapping technology levels the playing field and allows us to focus on what we do best — providing reliable, high-quality rides to our customers across Tamil Nadu and beyond."

Thailand's regional ride-hailing and delivery operators (Bolt, Grab, local motorcycle taxi apps, food-delivery fleets) face the same structural problem Red Taxi describes: competing against deeper-pocketed national/international platforms where trust, ETA reliability, and pickup accuracy are the differentiators — exactly the kinds of evidence-based signals that show up in Maps, Ask Maps, and now AI Overviews.

The other reusable idea is the Navigation SDK story: drivers previously bounced out to the external Google Maps app, which caused route/fare mismatches and disputes. Embedding nav into the operator's own app eliminated the gap.
