---
type: Reference
title: Google — Manage Google Updates
description: Operator and API guidance for suggested edits, pre-publication notices and Google-initiated profile changes.
resource: https://developers.google.com/my-business/content/accept-or-reject-updates
publisher: Google (Business Profile Help and Business Profile APIs)
published: living document
accessed: 2026-12-05
confidence: high
scope: Notified user suggestions in Business Profile Help, plus the separate API mechanics for Google updates.
tags: [reference, gbp, api, monitoring]
generated: { by: openai/gpt-6, at: 2026-12-05T02:50:00Z }
verified:  { by: openai/gpt-6, at: 2026-12-05T02:50:00Z }
status: stable
stale_after: 2027-01-05
sources:
  - id: manage-google-updates
    resource: https://developers.google.com/my-business/content/accept-or-reject-updates
    title: Manage Google Updates
  - id: google-suggested-edit-notices
    resource: https://support.google.com/business/answer/3480441
    title: Google Business Profile Help — Understand notifications about suggested edits
  - id: google-april-alert-announcement
    resource: https://blog.google/products-and-platforms/products/maps/new-ways-were-protecting-businesses-on-maps/
    title: Google — 16 April 2026 announcement of proactive edit alerts
  - id: sept-23-help-wording-report
    resource: https://www.seroundtable.com/google-business-profiles-4-days-42139.html
    title: Search Engine Roundtable — 23 September 2026 report and screenshot of the added Help section
  - id: google-gbp-api-policy
    resource: https://developers.google.com/my-business/content/policies
    title: Google Business Profile APIs policies
---

Google's Help and developer documentation underpin the [profile shielding](/gbp/profile-shielding.md) workflow.

# Four days for certain notified suggestions

When a suggested edit requires review and Google notifies the profile team by email or in-product, the team has **four days from notification** to accept or reject it. Without a response, Google may publish a change backed by public evidence such as the business website. Google says some policy-related edits can be applied without prior review. Help gives no country list for the four-day rule.[^google-suggested-edit-notices]

On 16 April 2026 Google announced email alerts for verified, active owners to review important edits before publication. Its announcement described the opportunity to review and gave no response period. On 23 September 2026 Search Engine Roundtable reported and showed Google's new Help section specifying four days. The live Help text was checked on 5 December. Google gives no separate effective date for the four-day instruction.[^google-april-alert-announcement][^sept-23-help-wording-report][^google-suggested-edit-notices]

# API workflow for Google updates

* `metadata.hasGoogleUpdated` is `true` when a location has pending Google updates requiring review, and clears after they are processed.
* `locations.getGoogleUpdated` returns the Google-updated view with a **`diffMask`** (fields where Google's serving data differs from your submitted values — action needed) and a `pendingMask` (fields you submitted that are still in review — no action needed).
* Accepting and rejecting both use `locations.patch` with an `updateMask`: accept by patching in Google's value, reject by re-asserting your original value. Google's API policy prohibits automatically reverting Google-made changes.[^google-gbp-api-policy]
