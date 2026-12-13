---
type: Concept
title: "Page Quality Rating"
description: "The Google rater's independent assessment of how well a page achieves its purpose, scored on a sliding scale independent of any specific query, unlike the query-dependent Needs Met Rating."
tags: [concept, google, search-quality, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: searchqualityevaluatorguidelines
    resource: /references/searchqualityevaluatorguidelines.md
    title: "searchqualityevaluatorguidelines"
---

# Page Quality Rating (PQ)

The Google rater's independent assessment of **how well a page achieves its purpose**. Scored on a sliding scale, independent of any specific query. Distinct from [Needs Met Rating](/seo/needs-met-rating.md), which is query-dependent.

## The PQ Scale

Slider with five anchor ratings plus in-between points (Lowest+, Low+, Medium+, High+):

| Rating | Meaning |
|---|---|
| **Lowest** | Harmful, deceptive, untrustworthy, spammy, or fails purpose entirely |
| **Low** | Beneficial purpose but fails to meet standards in one or more dimensions |
| **Medium** | Achieves purpose. Nothing wrong, nothing special. Expected norm. |
| **High** | Achieves purpose well. Effortful, original MC or positive reputation or high E-E-A-T |
| **Highest** | Very satisfying. Very high MC effort, very positive reputation, and/or very high E-E-A-T |

## The Three-Step Rating Process

1. **Assess true purpose.** Harmful or deceptive purpose → **Lowest**.
2. **Assess harm potential.** Harmful, untrustworthy, or spammy → **Lowest**.
3. **Otherwise rate on how well it achieves its purpose**, using the considerations below.

## PQ Considerations (§3.1)

- Purpose of the page
- Potential for harm
- Topic's YMYL classification
- Type of website (hobbyist vs. corporate, transactional vs. informational)
- Information the site provides about itself and its content creators
- Quality of the [Main Content](/seo/main-content.md) (effort, originality, accuracy, talent/skill)
- The page title (part of MC)
- Role of Ads and SC on the page
- Reputation of the website and content creators
- Trustworthiness of the page: [E-E-A-T](/seo/eeat.md)

## Lowest: Three Categories

Per §4.1, Lowest pages fall into three overlapping categories:

1. **Harmful** to self, others, or Specified Groups. Also "Harmfully Misleading Information."
2. **Untrustworthy**: deceptive purpose, deceptive info about the site, or deceptive design.
3. **Spammy** ([Site Reputation Abuse](/seo/site-reputation-abuse.md), [Scaled Content Abuse](/seo/scaled-content-abuse.md), [Expired Domain Abuse](/seo/expired-domain-abuse.md), hacked pages, gibberish MC, obstructed MC).

Specified Groups (§4.3): age, caste, disability, ethnicity, gender identity, immigration status, nationality, race, religion, sex, sexual orientation, veteran status, victims of violent events, and any characteristic associated with systemic marginalization.

## Low: Signals (§5.0)

Any single Low signal is sufficient for a Low rating:

- MC created without adequate effort, originality, talent, or skill
- Slightly misleading, shocking, or exaggerated title
- Ads/SC significantly distract from the MC
- Unsatisfying information about the site or creators
- Mildly negative reputation
- Inadequate E-E-A-T for the page purpose

> [!note] E-E-A-T can force Low regardless of other factors
> "The Low rating should be used if the page lacks appropriate E-E-A-T for its purpose. No other considerations such as positive reputation or the type of website can overcome a lack of E-E-A-T for the topic or purpose of the page." (§5.1)

## Medium vs High: The Real Dividing Line

Two Medium archetypes (§6.1):

- "Nothing wrong but nothing special."
- "Mixed: some High signals, some Low signals."

To rate above Medium, a page must demonstrate at least one of:

- High-effort, original, skillful MC
- Positive reputation of site or creator for the topic
- High E-E-A-T for the page purpose

## Highest: What Makes the Jump

Per §8.0, a Highest rating requires very high marks on at least one of MC quality, reputation, or E-E-A-T. Concrete examples from the guidelines:

- **News**: original, investigative reporting meeting professional journalism standards.
- **Artistic content**: skill and talent visible in the work.
- **Informational**: comprehensive, accurate, clearly-communicated, consistent with expert consensus.

## PQ vs NM: Not the Same

PQ is about the page in isolation. [Needs Met Rating](/seo/needs-met-rating.md) is about a result's fit to a specific query. A High-quality page can earn FailsM for an irrelevant query; a spammy page can still earn FullyM for a navigational Website query targeting exactly that site.
