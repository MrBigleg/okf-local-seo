---
type: Playbook
title: GBP Verification
description: The verification methods, how Google auto-assigns them, review timing, claiming an existing profile, service-area edge cases and the API video hand-off.
tags: [local-seo, gbp, verification]
generated: { by: openai/gpt-6, at: 2026-12-02T02:13:43Z }
verified:  { by: anthropic/claude-opus-5-5, at: 2026-12-03T00:00:00Z }
status: stable
stale_after: 2027-01-03
sources:
  - id: google-gbp-verification
    resource: /references/google-gbp-verification.md
    title: Google — Verify your business on Google
  - id: google-verify-your-business-with-a
    resource: /references/google-gbp-verification.md
    title: Google — Verify your business with a video recording
  - id: google-request-ownership-of-a-business
    resource: https://support.google.com/business/answer/4566671
    title: Google — Request ownership of a Business Profile
  - id: google-manage-your-service-areas-for
    resource: /references/google-gbp-service-areas.md
    title: Google — Manage your service areas for service-area and hybrid businesses
---

Verification proves to Google that you legitimately represent the business, and it gates almost everything else on a [Google Business Profile](/gbp/google-business-profile.md): responding to [reviews](/gbp/reviews.md), publishing [posts](/gbp/google-posts.md), and editing core fields. It is also the front line of Google's defence against [fake listings](/gbp/spam-and-fake-listings.md).

# The methods

Google's verification help (accessed 2026-11-16) describes five methods and one instant route. It does not give a count:

| Method | Mechanics |
|--------|-----------|
| **Video recording** | Record the business location, equipment and proof of management (details below). |
| **Phone or text** | A code delivered by call or SMS to the listed number. |
| **Email** | Follow the steps in an email sent to the business email address shown on screen. |
| **Live video call** | A real-time walkthrough with a Google representative. |
| **Postcard** | A code posted to the business address; most codes arrive within 14 days. |
| **Search Console (instant)** | Not a method you select: Google says it sometimes verifies a profile instantly, for example when the business website is verified in Google Search Console. |

Two operational rules matter more than the list:

* **Google assigns the methods; you can't change them.** Which options appear is determined automatically from business type, public information, region and business hours. Plan for the method offered, not the one you'd prefer.
* **Codes expire after 30 days**, and once you submit, review can take **up to five business days**.

# Video verification in practice

Video has become the workhorse method, and most rejections are avoidable. The recording must be a single continuous take, at least 30 seconds, captured live from a mobile device (pre-recorded uploads are not accepted), and must show three things:

1. **Location** — the surroundings and the business name on permanent signage (signboard, wall or window — not a paper sign).
2. **Business evidence** — for service-area businesses: tools, equipment, stock, branded vehicle or apparel.
3. **Proof of management** — something only a representative can do or access: unlocking a van that carries the business branding, opening the till or point-of-sale, or a business permit, invoice or utility bill matching the profile name.

# Recorded-video verification in agency and chain portals

Google added an [API hand-off for recorded video](/references/google-gbp-verification.md#api-hand-off-for-recorded-video) on 1 December 2026. It applies to partner onboarding or re-verification flows using `locations.fetchVerificationOptions`. Use the response for each location to determine which methods Google offers.[^google-gbp-verification]

* **Audit:** Check how each portal reads `options[]`. Test a response containing `OFFLINE_VIDEO` and `offlineVideoData.videoCaptureUrl`, one without the method and one with unusable link data. Confirm that the parser preserves other eligible options and that the hand-off link opens Google's flow for the correct branch. Record the location ID, offered method and status in the branch tracker.
* **Training and SOP:** Add a recorded-video option that passes Google's returned link to the authorised branch representative. Have them follow Google's mobile capture prompts at their location. Keep hand-off, submission and Google's final status distinct in the tracker. If the link is unusable, re-fetch that branch's options and direct the representative to the live Business Profile verification prompts as needed.
* **Client advice:** Branches should use the Google link when it is offered and prepare their location, business and authorisation evidence before recording. Google determines the available methods per branch and reviews the result before verification is confirmed.

# Claiming and ownership

* **Profile already exists, unclaimed** — claim it through the profile itself ("Own this business?") and verify as above.
* **Profile claimed by someone else** (a former agency, ex-employee, previous owner) — use Google's request-ownership flow: the current owner is notified by email and has **3 days** to respond; if they don't, you may have the option to claim the profile yourself.
* **Transferring ownership** — profiles carry primary-owner, owner and manager roles; primary ownership is transferred from the profile's people-management settings rather than by re-verifying. Never let an agency hold primary ownership of a client profile.

# Service-area and hybrid businesses

* A **service-area business (SAB)** — one that visits or delivers to customers but doesn't serve them at its own address — must remove the address from the profile and define service areas instead: up to **20 areas**, set by city or postal code, with Google advising boundaries within about **2 hours' driving time** of the base.
* A **hybrid business** (storefront plus delivery/callouts, e.g. a restaurant that also delivers) keeps its address and hours and adds service areas.
* Service-area edits can take up to 48 hours to appear. Settle the address/SAB question before verifying rather than after — the address is part of what verification attests to.
