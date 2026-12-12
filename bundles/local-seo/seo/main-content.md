---
type: Concept
title: "Main Content (MC, SC, Ads)"
description: "Google raters decompose every webpage into three parts. This vocabulary underpins the entire Page Quality Rating framework."
tags: [concept, google, search-quality, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: searchqualityevaluatorguidelines
    resource: /references/searchqualityevaluatorguidelines.md
    title: "searchqualityevaluatorguidelines"
---

# Main Content, Supplementary Content, and Ads

Google raters decompose every webpage into three parts. This vocabulary underpins the entire [Page Quality Rating](/seo/page-quality-rating.md) framework.

## The Three Parts

| Part | Definition | Examples |
|---|---|---|
| **Main Content (MC)** | Any part of the page that directly helps the page achieve its purpose | Article body, product listing, video, calculator, recipe, game. **The title is also MC.** |
| **Supplementary Content (SC)** | Contributes to user experience but does not directly achieve the page's purpose | Navigation, related links, comments sections (sometimes), sidebars |
| **Ads / Monetization** | Content displayed for monetization purposes | Banner ads, sponsored links, affiliate links, promoted listings |

The definition is SQRG §2.4.1 (p. 13, September 11, 2025 revision). MC can also be created by users, such as reviews, comments and posted videos.

User comments and reviews may be MC or SC depending on the page's purpose. On a forum or Q&A page, user posts are MC. On a news article, comments are typically SC.

## Quality of the MC (§3.2)

Four dimensions for assessing MC quality:

- **Effort**: how much human work went into creating satisfying content. Depth of participation, original contribution, manual curation.
- **Originality**: unique content not available elsewhere. If similar content exists, is this the original source?
- **Talent or Skill**: creative or technical ability visible in the output.
- **Accuracy**: factual correctness. For [YMYL](/seo/ymyl.md) pages, consistency with expert consensus.

> [!key-insight] Effort + Originality + Talent + Accuracy
> These four dimensions are the underlying model for "helpful content." Much of what SEOs discuss as "content quality" traces back to this rater-facing framework. ([SQRG §3.2](/references/searchqualityevaluatorguidelines.md))

## Tabs and Expandable Content

Verified against the primary sources (checked 2026-10-09):

- **Raters must look behind tabs.** SQRG §2.4 (p. 13, September 11, 2025 revision): "See what kind of content is behind the tabs... Content behind the tabs may be considered part of the MC, SC, or Ads, depending on what the content is."
- **Tabs can be MC.** SQRG §2.4.1 (p. 13): "Tabs on some pages lead to even more information (e.g., customer reviews) and can sometimes be considered part of the MC."
- **Tabs can be SC.** SQRG §2.4.2 (p. 14): "In some cases, content behind tabs may be considered part of the SC."
- **Worked example.** SQRG §2.4.1 shopping page: "Content behind the Reviews, Shipping, and Safety Information tabs are considered to be part of the MC."
- **Spam policy.** Google Search Central, Spam Policies, "Hidden text or link abuse" (last updated 2026-08-28): accordion or tabbed content that toggles between hiding and showing additional content "doesn't violate our policies." The same list says text accessible only to screen readers is also acceptable. The same page lists hidden text that exists only to manipulate search engines (white text, off-screen CSS, font size 0) as abuse.
- **Mobile.** Google Search Central, Mobile-first Indexing Best Practices (last updated 2025-12-10): "You can have a different design on mobile to maximize user experience (for example, moving content into accordions or tabs); just make sure that the content is equivalent to the desktop site."

> [!gap] Not confirmed at primary source
> A secondhand summary says tabs are acceptable only when the content is accessible. None of the three primary sources above states that condition. The condition the primary sources do set is **equivalence**: mobile content behind accordions or tabs must match the desktop content, and it must not be hidden to manipulate search engines. Do not cite "accessible" as a Google requirement until a primary source says so.

## Generative AI and MC

The January 2025 and September 11, 2025 guidelines are both explicit (September 2025: §3.2, p. 21, and §4.6.6, pp. 42–43):

> The use of Generative AI tools alone does not determine the level of effort or Page Quality rating. Generative AI tools may be used for high quality and low quality content creation.

But if AI output shows:
- Little to no effort
- Little to no originality
- Little to no added value for visitors

the page should be rated **Lowest**. See [Scaled Content Abuse](/seo/scaled-content-abuse.md).

## Titles Are Part of MC

The page title (element visible in SERPs and at top of page) is considered MC. Consequences:

- Extremely misleading, shocking, or exaggerated titles → **Lowest**.
- Slightly misleading or exaggerated titles → **Low**.
- Titles must summarize the MC accurately.

## Distracting or Obstructed MC

Pages where Ads/SC significantly distract from or interrupt the MC → **Low**.

Pages where MC is **deliberately obstructed or obscured** (ads that follow scroll, pop-ups that cannot close, interstitials that coerce downloads, MC in white-on-white text) → **Lowest** (§4.5.4).

Important: legitimate paywalls and login-gated content are not obstructed MC. Many high-quality sites (newspapers, banks, social networks) require login or subscription.

## Filler (§5.2.2)

"Low-effort content that adds little value and doesn't directly support the purpose of the page." Common pattern: a recipe site burying the recipe under paragraphs of backstory, with the MC pushed far down. Filler in prominent positions → **Low**.
