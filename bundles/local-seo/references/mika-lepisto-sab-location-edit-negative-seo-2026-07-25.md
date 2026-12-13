---
type: Reference
title: "Mika Lepisto — Reported SAB Location-Edit Attack Route"
description: "Mika Lepisto reports a potential negative-SEO route against Google Maps service-area businesses, where a URL parameter can expose the normally hidden Wrong Pin Location or Address editor and let a user submit an address and pin change for review."
resource: https://www.linkedin.com/posts/mikalepisto_i-found-a-local-seo-negative-attack-for-service-activity-7483534609775804417-4Je8
publisher: "Mika Lepisto"
published: "2026-07-25"
accessed: 2026-07-25
confidence: medium
scope: "Primary source summary for Mika Lepisto — Reported SAB Location-Edit Attack Route."
tags: [reference, black-hat, gbp-security, local-seo, negative-seo, service-area-business]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: mika-lepisto-sab-location-edit-negative-seo-2026-07-25
    resource: https://www.linkedin.com/posts/mikalepisto_i-found-a-local-seo-negative-attack-for-service-activity-7483534609775804417-4Je8
    title: "Mika Lepisto — Reported SAB Location-Edit Attack Route"
---

# Mika Lepisto — Reported SAB Location-Edit Attack Route

Mika Lepisto reports a potential negative-SEO route against Google Maps [service-area businesses (SABs)](/gbp/service-area-business.md). A URL parameter can expose the normally hidden **Wrong Pin Location or Address** editor, allowing a user to submit an address and pin change for review.

## Reported risk

If Google accepts a malicious submission, the business could appear to move outside its target area, lose local visibility, face reverification, or suffer listing disruption while the owner corrects the change. Mika says Google's bug-bounty team classified the behavior as **“intended functionality.”**

> [!warning] Evidence status: plausible, not confirmed effective
> The post does not demonstrate an accepted malicious edit or prove that this route succeeds more often than an ordinary suggested edit. One visible commenter specifically questioned whether it differs materially from existing edit functionality, which they said normally has no effect for SABs.

## Defensive relevance

This belongs in [Local SEO Negative Attacks](/gbp/negative-attacks-defense.md) as an **awareness-only black-hat tactic** when used maliciously. The defensive response is to monitor GBP address/pin changes, owner alerts, verification prompts, visibility shifts, and Google-update diffs; preserve canonical business evidence; and use [Profile Shielding](/gbp/profile-shielding.md) or manual recovery workflows when unauthorised changes appear.

## Source

- [LinkedIn post by Mika Lepisto](https://www.linkedin.com/posts/mikalepisto_i-found-a-local-seo-negative-attack-for-service-activity-7483534609775804417-4Je8)
