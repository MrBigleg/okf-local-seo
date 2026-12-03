---
type: Report
title: GBP verification video hand-off verification report — 2026-12-03
description: Claim-by-claim review of the recorded-video API hand-off section added to the GBP verification playbook on 2026-12-02, against Google's live developer reference and help pages.
tags: [governance, verification, gbp, maintenance]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-03T00:00:00Z }
status: draft
sources:
  - id: google-gbp-api-latest-updates
    resource: https://developers.google.com/my-business/content/latest-updates#2026-12-01
    title: Google Business Profile APIs — Latest updates, 2026-12-01 entry (accessed 2026-12-03)
  - id: google-gbp-api-fetch-verification-options
    resource: https://developers.google.com/my-business/reference/verifications/rest/v1/locations/fetchVerificationOptions
    title: My Business Verifications API v1 — locations.fetchVerificationOptions (accessed 2026-12-03)
  - id: google-verify-with-video
    resource: https://support.google.com/business/answer/14271705
    title: Google Business Profile Help — Verify your business with a video recording (accessed 2026-12-03)
---

The [GBP verification playbook](/gbp/verification.md) lost its `verified` entry on 2026-12-02, when the section "Recorded-video verification in agency and chain portals" was added after the 2026-11-16 pass ([GBP core report](/references/verification-report-2026-11-16-gbp-core.md)). The rest of the page is unchanged since that pass. This pass covers the new section only: every external source behind it was reopened live on 2026-12-03 and each claim was matched against it.

# Results

| Claim on the page | Source says | Outcome |
|---|---|---|
| Google added an API hand-off for recorded video on 1 December 2026 | Latest updates, 2026-12-01: "The VerificationMethod enum now supports `OFFLINE_VIDEO`, and VerificationOption includes OfflineVideoVerificationData (`videoCaptureUrl`) to direct merchants to the first-party video verification flow"[^google-gbp-api-latest-updates] | Confirmed |
| It is reached through `locations.fetchVerificationOptions` | The same entry names `locations.fetchVerificationOptions` as the method[^google-gbp-api-latest-updates] | Confirmed |
| Methods are decided per location from the response | The response body is `options[]`, "The available verification options", fetched per location[^google-gbp-api-fetch-verification-options] | Confirmed |
| Field names `OFFLINE_VIDEO`, `options[]`, `offlineVideoData.videoCaptureUrl` | `offlineVideoData` is "Set only if the method is `OFFLINE_VIDEO`"; `videoCaptureUrl` is "Output only. Actionable URL directing the user to the first-party video capture flow"[^google-gbp-api-fetch-verification-options] | Confirmed |
| The representative follows Google's mobile capture prompts at the location | The video must be "Recorded and uploaded from a mobile device through your Business Profile" and captured live[^google-verify-with-video] | Confirmed |
| Location, business and authorisation evidence | Location, proof the business exists and proof of management are the three required elements[^google-verify-with-video] | Confirmed |
| Google reviews the result before verification is confirmed | Consistent with the review step already verified on 2026-11-16 and with the [reference page](/references/google-gbp-verification.md) | Confirmed |

No correction was needed. The audit, SOP and client-advice bullets are operating advice built on the confirmed fields; they make no further factual claim about Google.

# Notes

* **"Partner onboarding or re-verification flows"** is the page's framing, not Google's wording. Google says the update is "available to all partners through the Google Business Profile APIs" and does not name flows. The framing is an accurate description of where `fetchVerificationOptions` is used, so it was left as is.
* **The help page and the API name differ.** The help page says a video "can't [be recorded] offline and upload[ed] later", while the API method is called `OFFLINE_VIDEO`. The page does not claim the method allows offline recording, so nothing changes, but a future edit should not infer that from the enum name.
* **Freshness tier.** The section names API field names, which [the maintenance policy](/maintenance.md) treats as volatile, so `stale_after` moved to 2027-01-03 (monthly), matching the [reference page](/references/google-gbp-verification.md)'s cadence.

# What a human still needs to check

* **Actor.** `verified` records an agent pass (`anthropic/claude-opus-5-5`). A human reviewer may prefer to re-read the section and add a human entry.
* **[Google Posts](/gbp/google-posts.md)** also lost `verified` when its merchant-promotion and view-reporting sections were added (2026-11-28 and 2026-11-29). This pass did not cover it.

# Changes made

* `gbp/verification.md`: `verified` added; `stale_after` set to 2027-01-03.
* `references/index.md`: this report listed under Bundle governance.
