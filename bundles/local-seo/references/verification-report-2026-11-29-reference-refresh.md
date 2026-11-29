---
type: Report
title: Reference refresh verification report — 2026-11-29
description: Claim-by-claim maintenance review of the four reference pages that were past stale_after — DataForSEO, Whitespark ranking factors, Google Ads business names and LSA lead charging — with the corrections each pass produced.
tags: [governance, verification, references, maintenance]
generated: { by: iris/2026-W48, at: 2026-11-29T00:00:00Z }
status: draft
sources:
  - id: dataforseo-api-docs
    resource: https://docs.dataforseo.com/v3/
    title: DataForSEO API v.3 documentation (accessed 2026-11-29)
  - id: local-search-ranking-factors
    resource: https://whitespark.ca/local-search-ranking-factors/
    title: Whitespark — Local Search Ranking Factors, 2026 edition (published 2025-11-06; accessed 2026-11-29)
  - id: whitespark-study-plain-text
    resource: https://whitespark.ca/llms.txt
    title: Whitespark — plain-text version of the 2026 ranking-factors study, including every factor score (accessed 2026-11-29)
  - id: google-ads-business-name-policy
    resource: https://support.google.com/adspolicy/answer/14847993
    title: Google Ads — Business name requirements (accessed 2026-11-29)
  - id: google-ads-business-name-notice-2026-10
    resource: https://support.google.com/adspolicy/answer/18287059
    title: Google Ads — Update to Editorial Policy (October 2026), posted 1 October 2026 (accessed 2026-11-29)
  - id: google-lsa-how-leads-work
    resource: https://support.google.com/localservices/answer/7195435
    title: Google Local Services Help — How leads work (accessed 2026-11-29)
---

Second batch of the stale-page backlog under the weekly cycle that took effect on 2026-11-16, and the first that is entirely reference pages. Four documents were due: [DataForSEO](/references/dataforseo.md), [Whitespark Local Search Ranking Factors](/references/whitespark-2026.md), [Google Ads business name requirements](/references/google-ads-business-name-requirements.md) and [LSA lead charging](/references/google-lsa-lead-charging.md). Every external source behind each document was reopened live on 2026-11-29 and every listed claim was matched against it.

All four were taken through the full pass. One correction was needed (Whitespark), one factual addition came out of a live re-read (DataForSEO), and two pages were reconfirmed unchanged.

# Results

| Document | Claims reconfirmed | Change made | New `stale_after` | Sources reopened |
|---|---|---|---|---|
| [references/dataforseo.md](/references/dataforseo.md) | endpoint hierarchy, credits-per-usage | Addition: the Reviews endpoint is task-based only | 2027-03-01 | [^dataforseo-api-docs] |
| [references/whitespark-2026.md](/references/whitespark-2026.md) | 2026 edition still current, `Primary GBP Category` still #1 | **Correction** of the "weightings are not public" claim and of the "first-listed signal group" wording; new AI-dimension section | 2027-03-01 | [^local-search-ranking-factors][^whitespark-study-plain-text] |
| [references/google-ads-business-name-requirements.md](/references/google-ads-business-name-requirements.md) | all of them | Reconfirmation note added; `verified` added | 2027-03-01 | [^google-ads-business-name-policy][^google-ads-business-name-notice-2026-10] |
| [references/google-lsa-lead-charging.md](/references/google-lsa-lead-charging.md) | all of them | Reconfirmation note added; `verified` added | 2027-03-01 | [^google-lsa-how-leads-work] |

# What the Whitespark pass changed

Two statements on that page could not be supported by the reopened study.

* **"The precise percentage weightings … are not publicly published."** Whitespark's plain-text version of the study publishes a summed expert score for every factor — `Primary GBP Category (score: 227)`, `Proximity of Address to the Point of Search (score: 225)` and so on. What is not published is a percentage weighting, and the factor scores are summed expert ratings rather than weights. The page now says that, and keeps its existing discipline of citing order rather than percentages.
* **"Google Business Profile signals remain the first-listed and most prominent signal group."** The study publishes a flat ordered list of factors, not labelled signal groups, so "group" was an editorial layer the source does not contain. Replaced with what the list actually shows: Business Profile fields and settings take seven of the top ten positions — first, third, fourth, fifth, seventh, eighth and tenth — with proximity second and review signals sixth and ninth.

The pass also added the study's fourth scoring dimension, AI search visibility, which is new in the 2026 edition and was not described on the page. Its top factor is presence on expert-curated "best of" and similar lists (179), followed by a dedicated page per service (170) and prominence on key industry-relevant domains (167).

The 2026 edition is still the current one. The study's own title and publication date (6 November 2025) are unchanged, and no 2027 edition was found on the page. Given the edition cadence — the previous report was published two years earlier — a new edition should be checked for periodically rather than at the next quarterly due date only.

# What the DataForSEO pass changed

The page names three endpoints. All three still exist under the hierarchy the page describes, and `business_data/google/reviews` now needs one qualifier: it offers `task_post` and `task_get` but no Live method, while `business_data/google/my_business_info` does expose a Live endpoint. `serp/google/maps` is unchanged. No claim on the page was wrong; the addition is operational, because a reader who assumes every Business Data endpoint has a Live method will write a call that returns 404.

# Source access notes

* **Nothing was blocked this run.** All five external URLs returned usable content on the first attempt, including two `support.google.com` policy pages and one `localservices` help page that past passes had reached through the same route.
* **Whitespark scores were read from the study's own plain-text export** (`https://whitespark.ca/llms.txt`, linked from the study page as "Plain-text version of this study"). The HTML page renders the lists in tabs, so the plain-text export is the more reliable read for factor positions and scores.
* **The Google Ads change notice is still in future tense.** On 2026-11-29 it still reads "In October 2026, Google will update its Business name requirements policy…", posted 1 October 2026, while the policy page has carried the resulting provision since at least 25 October. The inconsistency between the notice and the policy page is Google's, not this bundle's, and the page states it plainly.

# What a human still needs to check

* **Actor on the four pages.** `verified` on all four now records an agent pass (`iris/2026-W48`). On DataForSEO and Whitespark that replaces an earlier `anthropic/claude-sonnet-5` entry; on the two ads/LSA pages it is the first `verified` entry they have carried. A human reviewer may prefer to re-read the pages and restore or add a human entry.
* **Whitespark edition cadence.** This pass confirmed the 2026 edition is current, but nothing in the study commits to an annual date. A maintainer may want a manual "is there a new edition?" check around November each year rather than waiting for the quarterly pipeline.
* **LSA message-lead pricing.** The reopened page documents that message leads are "typically priced lower than the corresponding phone lead price" and lists the factors behind that price. It is out of scope for the lead-charging page, which explicitly excludes pricing levels, but it is the kind of claim a future LSA page would need.

# Changes made

* `references/whitespark-2026.md`: two unsupported statements corrected, AI search visibility section added, `accessed`, `verified`, `stale_after` and `scope` updated.
* `references/dataforseo.md`: task-based-only qualifier for the Reviews endpoint added; `accessed`, `verified`, `stale_after` updated.
* `references/google-ads-business-name-requirements.md`: reconfirmation bullet added; `accessed`, `verified`, `stale_after` updated.
* `references/google-lsa-lead-charging.md`: reconfirmation paragraph added; `accessed`, `verified`, `stale_after` updated.
* `references/index.md`: this report listed under Bundle governance; the Whitespark index line no longer says weightings are simply "not public".
