---
type: Reference
title: "Google Search Quality Rater Guidelines (January 2025)"
description: "The official manual Google gives its human Search Quality Raters: not a ranking algorithm, but the evaluative framework Google uses to measure whether its algorithms are producing helpful results."
resource: https://developers.google.com/search/docs/essentials/spam-policies
publisher: "Google"
published: "2025-01-23"
accessed: 2026-04-13
confidence: medium
scope: "Primary source summary for Google Search Quality Rater Guidelines (January 2025)."
tags: [reference, eeat, google, search-quality, seo, source, ymyl]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: searchqualityevaluatorguidelines
    resource: https://developers.google.com/search/docs/essentials/spam-policies
    title: "Google Search Quality Rater Guidelines (January 2025)"
---

# Google Search Quality Rater Guidelines (January 2025)

The official manual Google gives its global army of human "Search Quality Raters." Not a ranking algorithm, but the evaluative framework Google itself uses to measure whether its algorithms are producing helpful results. This document is the closest public view into how Google defines "quality" on the open web.

> [!key-insight] Why SEOs read this document
> Raters cannot directly influence a specific page's ranking. Their judgments, in aggregate, train and calibrate Google's ranking systems. The criteria described here therefore represent what Google aspires to reward: trustworthy, helpful, original content created by identifiable people with demonstrable experience.

## Document Structure

The 181-page document has three parts plus appendices.

- **Part 1: Page Quality (PQ) Rating Guideline** (pages 9-93). Sections 1.0 through 11.0. Covers webpage anatomy (MC, SC, Ads), [YMYL](/seo/ymyl.md) topic classification, [E-E-A-T](/seo/eeat.md), and the sliding Lowest-to-Highest quality scale.
- **Part 2: Understanding Search User Needs** (pages 94-112). Sections 12.0. Query interpretation, user intent (Know, Do, Website, Visit-in-Person), locale, and result blocks.
- **Part 3: Needs Met (NM) Rating Guideline** (pages 113-173). Sections 13.0 through 24.0. How to score whether a result actually satisfies a query on the FailsM to FullyM scale.
- **Appendix 1**: Using the evaluation platform (task workflow).
- **Appendix 2**: Change log.

## Key Frameworks Introduced

The January 2025 guidelines formalize the core evaluation frameworks below.

### E-E-A-T (Experience, Expertise, Authoritativeness, Trust)

Added the second **E** (Experience) in December 2022; this January 2025 revision keeps it at the center of quality assessment. See [E-E-A-T](/seo/eeat.md).

> Trust is the most important member of the E-E-A-T family because untrustworthy pages have low E-E-A-T no matter how Experienced, Expert, or Authoritative they may seem. For example, a financial scam is untrustworthy, even if the content creator is a highly experienced and expert scammer.

### YMYL (Your Money or Your Life)

Topics that could significantly impact health, financial stability, safety, or societal welfare. Four sub-categories: Health or Safety, Financial Security, Society, Other. Clear YMYL pages face the strictest quality bar. See [YMYL](/seo/ymyl.md).

### Page Quality Scale

Five-point sliding scale: Lowest, Low, Medium, High, Highest (with intermediate Lowest+, Low+, Medium+, High+). Medium is the expected norm. See [Page Quality Rating](/seo/page-quality-rating.md).

### Needs Met Scale

Query-dependent rating of how well a result satisfies user intent: FailsM, SM (Slightly Meets), MM (Moderately Meets), HM (Highly Meets), FullyM (Fully Meets). FullyM is reserved for queries with a single unambiguous target (e.g. navigational URL queries). See [Needs Met Rating](/seo/needs-met-rating.md).

### Main Content / Supplementary Content / Ads

Every webpage decomposes into three parts for rating purposes. The title is part of MC. See [Main Content](/seo/main-content.md).

## What Changed in January 2025

From Appendix 2 (Change Log, page 181):

- Updated **Lowest** and **Low** Page Quality sections to better align with the [Google Search Web Spam Policies](https://developers.google.com/search/docs/essentials/spam-policies) and added illustrative examples.
- Expanded guidance on assessing minor interpretations and intents for Needs Met ratings.
- Minor changes throughout: rating range updates, outdated examples removed, typos fixed, browser requirements refreshed.

The 2024 February update had previously expanded untrustworthy page characteristics. The November 2023 update simplified the NM scale and added forum page guidance. The December 2022 update (not listed in this appendix) added the second **E** for Experience.

## Notable New Spam Categories (alignment with Search Essentials)

Section 4.6 now explicitly enumerates these spam techniques as Lowest-rated behavior:

- **[Expired Domain Abuse](/seo/expired-domain-abuse.md)**: buying expired trusted domains (government, charity, school) and repurposing them for affiliate or commercial content to inherit ranking signals.
- **[Site Reputation Abuse](/seo/site-reputation-abuse.md)**: "parasite SEO." Third-party content hosted on an established site primarily to exploit that site's ranking signals (e.g. coupon pages on a news site produced by a white-label service).
- **[Scaled Content Abuse](/seo/scaled-content-abuse.md)**: mass-producing low-value pages (generative AI or otherwise) to rank for many queries. Generative AI is not itself disqualifying; lack of effort, originality, and added value is.

## Notable Quotes

> The quality of the MC is one of the most important considerations for PQ rating. The unifying theme for evaluating the quality of the MC is the extent to which the MC allows the page to achieve its purpose and offers a satisfying user experience. For most pages, the quality of the MC can be determined by the amount of **effort, originality, and talent or skill** that went into the creation of the content.

> Pages that share first-hand life experience on clear YMYL topics may be considered to have high E-E-A-T as long as the content is trustworthy, safe, and consistent with well-established expert consensus.

> The use of Generative AI tools alone does not determine the level of effort or Page Quality rating. Generative AI tools may be used for high quality and low quality content creation.

> You should expect to find some reputation information for large websites and well-known content creators. However, small websites may have little or no reputation information. This is not indicative of high or low quality.

## Implications for This Wiki's Local SEO Content

The [Google Business Profile](/gbp/google-business-profile.md) and [Local SEO](/local-seo/gbp-signals.md) concept pages already captured ranking factors (Relevance, Distance, Prominence, reviews, citations). This document adds the underlying trust framework: a local business's GBP and website sit in the E-E-A-T assessment lens, and any advice page on a YMYL-adjacent topic (finance, health, legal, home services with safety implications) is subject to the strictest rating bar. See [E-E-A-T](/seo/eeat.md) cross-reference notes.
