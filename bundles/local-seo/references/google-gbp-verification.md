---
type: Reference
title: Google — Verify your business on Google
description: Google's primary documentation of the verification methods, automatic method assignment, review timing and the API hand-off for recorded video.
resource: https://support.google.com/business/answer/7107242
publisher: Google (Business Profile Help)
published: living document
accessed: 2026-12-02
confidence: high
scope: Available verification methods, how they are assigned, and stated timelines. Method availability varies by business and changes over time — re-check before citing counts. The hand-off applies to eligible locations using the Verifications API v1.
tags: [reference, gbp, verification]
generated: { by: openai/gpt-6, at: 2026-12-02T02:13:43Z }
verified: { by: openai/gpt-6, at: 2026-12-02T02:13:43Z }
status: stable
stale_after: 2027-01-02
sources:
  - id: verify-your-business-on-google
    resource: https://support.google.com/business/answer/7107242
    title: Verify your business on Google
  - id: verify-your-business-with-a-video
    resource: https://support.google.com/business/answer/14271705
    title: Verify your business with a video recording
  - id: google-gbp-api-offline-video-release
    resource: https://developers.google.com/my-business/content/latest-updates#2026-12-01
    title: Google Business Profile APIs — 1 December 2026 offline video verification release
  - id: google-gbp-api-fetch-verification-options
    resource: https://developers.google.com/my-business/reference/verifications/rest/v1/locations/fetchVerificationOptions
    title: My Business Verifications API v1 — locations.fetchVerificationOptions
  - id: google-gbp-api-voice-of-merchant-state
    resource: https://developers.google.com/my-business/reference/verifications/rest/v1/locations/getVoiceOfMerchantState
    title: My Business Verifications API v1 — locations.getVoiceOfMerchantState
---

Google's help-centre documentation of Business Profile verification. Primary source for [GBP verification](/gbp/verification.md).

# What the source establishes

* Five methods are described: video recording, phone or text, email, live video call and postcard. Separately, Google says it sometimes verifies a profile instantly, for example when the website is verified in Google Search Console or through bulk verification. The page states no count.
* "Verification methods are automatically determined by Google and can't be changed"; the options offered depend on business type, public info, region or business hours.
* Post-submission review takes **up to 5 business days**; verification codes expire after 30 days; most postcards arrive within 14 days.

# API hand-off for recorded video

On 1 December 2026 Google added `OFFLINE_VIDEO` to the Verifications API. For a location where Google offers the method, `locations.fetchVerificationOptions` returns a verification option with `offlineVideoData.videoCaptureUrl`. This output-only URL opens Google's own video capture flow. “Offline” is the API label for the recorded-video method. Google requires footage to be captured live in its flow and prohibits recording separately for later upload.[^google-gbp-api-offline-video-release][^google-gbp-api-fetch-verification-options][^verify-your-business-with-a-video]

The release is available to API partners. Google lists no country restriction for the API change. The response still lists only methods Google offers for that specific location. Opening the URL establishes no verification outcome. Use Google's status to check whether verification or other action is still needed. `locations.getVoiceOfMerchantState` reports the location's standing and can indicate pending verification or suggested next actions.[^google-gbp-api-fetch-verification-options][^google-gbp-api-voice-of-merchant-state]

# Clarification carried into the bundle

Earlier versions of this bundle said "six methods". The help page gives no count and presents Search Console as a case of instant verification, not a selectable method, so the bundle no longer states a number.
