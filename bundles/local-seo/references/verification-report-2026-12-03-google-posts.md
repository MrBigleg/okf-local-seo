---
type: Report
title: Google Posts verification report — 2026-12-03
description: Claim-by-claim review of the two sections added to the Google Posts playbook on 2026-11-28 and 2026-11-29 (network promotions and post view reporting), against Google's live policy pages and the September 2026 Small Business Bulletin.
tags: [governance, verification, gbp, posts, maintenance]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-03T00:00:00Z }
status: draft
sources:
  - id: google-maps-contribution-policy
    resource: https://support.google.com/contributionpolicy/answer/7400114
    title: Google Maps — Maps user contributed content policy, "Advertising & solicitation" (accessed 2026-12-03)
  - id: google-posts-content-policy
    resource: https://support.google.com/business/answer/7213077
    title: Google — Business Profile photos, videos & posts content policy (accessed 2026-12-03)
  - id: google-gbp-bulletin-2026-09-10
    resource: https://support.google.com/business/thread/466498475?hl=en
    title: Google Small Business Bulletin — Track your Google Post views (posted 10 September 2026 by a Google employee; accessed 2026-12-03)
---

The [Google Posts playbook](/gbp/google-posts.md) lost its `verified` entry when two sections were added after the [2026-11-16 pass](/references/verification-report-2026-11-16-google-posts.md): "Publishing promotions across a network" (2026-11-28) and "Post view reporting" (2026-11-29). The rest of the page is unchanged since that pass. This pass covers the two new sections. Every source behind them was reopened live on 2026-12-03 and each claim was matched against it.

# Results

| Claim on the page | Source says | Outcome |
|---|---|---|
| The merchant rule prohibits promotional or commercial copy in the listing with limited-time offers, pricing or direct calls to action | "In the listing: Promotional or commercial content that contains any of the following: Time-bound promotions, pricing, or direct calls-to-action."[^google-maps-contribution-policy] | **Wording aligned** to "time-bound promotions" |
| Promotional Offers and Updates are permitted in Posts where eligible | "Offers and updates that may be seen as promotional or commercial content are otherwise permitted in posts."[^google-maps-contribution-policy] The hotel exception below is why "where eligible" stays | Confirmed |
| Google specifies no market limitation for this wording | The section names no country or market[^google-maps-contribution-policy] | Confirmed |
| Check Posts for business relevance and verifiable contact details | In posts, merchants must not post contact details or links "that are not related to your business"[^google-maps-contribution-policy]; posts with unverified contact information may be removed[^google-posts-content-policy] | Confirmed |
| **Call now** uses the verified profile number | "attach a Call now button to your post. This uses your verified Business Profile phone number"[^google-posts-content-policy] | Confirmed |
| Hotels cannot create Offers, or Posts that mention or link to deals, promotions, special offers or discounts | "Hotels can't create 'offer' posts, or any post that mentions or includes links to deals, promotions, special offers, or discounts."[^google-posts-content-policy] | Confirmed |
| Post view reporting was announced in the September 2026 bulletin, with the two quotes on the page | Both quotes appear verbatim in the bulletin[^google-gbp-bulletin-2026-09-10] | Confirmed |
| Rolling 18-month window; all post types; views aggregated across Search and Maps | "Rolling 18-Month Insights", "All Post Types Included: … regular updates, special offers and events", "Cross-Platform Reach: … both Google Search and Google Maps"[^google-gbp-bulletin-2026-09-10] | Confirmed |
| Route: Posts → the view count on each post card | "Select Posts from your dashboard menu. Look for the view count on each post card"[^google-gbp-bulletin-2026-09-10] | Confirmed |
| "Currently rolling out globally" and "not yet available in the API" | "Note: Currently rolling out globally, not yet available in the API"[^google-gbp-bulletin-2026-09-10] | Confirmed |

One wording correction; no claim was wrong in substance. The advice to keep legitimate prices in structured fields such as menus and services is operating guidance, not a statement of Google policy, and the page does not present it as one.

# Notes

* **Freshness tier.** Post view reporting is still described as rolling out and absent from the API, and rollout status is volatile under [the maintenance policy](/maintenance.md). `stale_after` moved to 2027-01-03 (monthly) so the next pass checks whether the API gap has closed.
* **The bulletin is still the only source** for the 18-month window and the Search-plus-Maps aggregation. The page already says so; nothing changed.

# What a human still needs to check

* **Actor.** `verified` records an agent pass (`anthropic/claude-opus-5-5`). A human reviewer may prefer to re-read the two sections and add a human entry.

# Changes made

* `gbp/google-posts.md`: "limited-time offers" replaced with Google's "time-bound promotions"; `verified` added; `stale_after` set to 2027-01-03.
* `references/index.md`: this report listed under Bundle governance.
