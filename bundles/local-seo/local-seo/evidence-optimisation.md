---
type: Concept
title: "Evidence Optimisation"
description: "Evidence Optimisation is the process of making sure Google can clearly see, verify, and connect the real-world proof around a business, so it can confidently include that business in Maps lists, recommendations, and AI-powered local answers."
tags: [agentic-commerce, evidence-optimisation, gbp, local-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: near-media-google-maps-ai-shift-local-seo
    resource: /references/near-media-google-maps-ai-shift-local-seo.md
    title: "near-media-google-maps-ai-shift-local-seo"
  - id: whitespark-23-local-developments-q2-2026
    resource: /references/whitespark-23-local-developments-q2-2026.md
    title: "whitespark-23-local-developments-q2-2026"
  - id: near-media-ep266-local-brand-google-ai-2026-07-22
    resource: /references/near-media-ep266-local-brand-google-ai-2026-07-22.md
    title: "near-media-ep266-local-brand-google-ai-2026-07-22"
  - id: near-media-ep264-trust-artifacts-2026-07-10
    resource: /references/near-media-ep264-trust-artifacts-2026-07-10.md
    title: "near-media-ep264-trust-artifacts-2026-07-10"
---

# Evidence Optimisation

## One-Line Definition

Evidence Optimisation is the process of making sure Google can clearly see, verify, and connect the real-world proof around a business — so it can confidently include that business in Maps lists, recommendations, and AI-powered local answers.

## Origin

The framing was published on **2026-05-27** in CTB Digital Marketing's public post *"Google Maps Lists Are Changing Local Discovery (And Most Businesses Don't Know It)"* (`https://www.ctbmarketing.com/blog/google-maps-lists`), which describes "a clear shift from profile optimisation to evidence optimisation." The post is also the origin of the [Evidence Loop](#the-evidence-loop) model and the [Jerry's Tavern](#worked-example-jerrys-tavern-evidence-loop-going-wrong) example below. Darren Shaw (Whitespark) later cited the framing publicly.

## The Core Metaphor

**Join-the-dots → Colouring In.**

Traditional local SEO was join-the-dots work: name, address, phone, website, a handful of citations. Connect the dots and you get an outline. Google could see the shape of a business — it knew you existed.

An outline was enough when humans were doing the searching. People fill in blanks themselves. They guess that a groomer handles nervous dogs, or ask on the phone.

AI agents don't guess. They need proof.

Evidence Optimisation is the process of colouring in the picture. It moves a business from a flat outline Google can see, to a fully rendered picture Google can trust and act on — recommending, routing, booking, transacting on the business's behalf.

## Why It Matters Now

The shift that makes Evidence Optimisation critical is [Agentic Commerce](/agentic/agentic-commerce.md): AI agents acting as intermediaries between intent and transaction. When the agent is making the recommendation (or placing the order, or building the route), it can only work with what it can verify. Gaps in evidence aren't a ranking footnote — they're reasons to skip the business entirely.

[Ask Maps](/agentic/ask-maps.md) is the live, consumer-facing example of this: a conversational layer on Google Maps that matches natural-language requests ("somewhere quiet, vegetarian-friendly, open tonight") to specific business signals. It can only resolve matches it can see.

## The Evidence Loop

Evidence Optimisation is not only profile work. Observational Maps-lists research describes an **evidence loop** in which evidence beyond the profile feeds Google's local recommendations:

1. A blog post, creator list, or public article describes a business in a certain way.
2. Customers review the business using similar wording.
3. Customers upload photos and videos that support that theme.
4. Google Maps organises the business into a list (Top List, Local Gems, Trending) or recommendation.
5. Ask Maps draws on that accumulated evidence to answer conversational queries.

This is the supply-side reframing in full: the business is judged not only by its own profile, but by **what the wider web and the Maps ecosystem say about it** — which publications mention it, which lists include it, and what the surrounding reviews and media actually say. It remains a working theory (not confirmed by Google), but it's well-evidenced enough to act on. See the source page for the Google Maps lists detail.

## Worked Example: Jerry's Tavern (evidence loop going wrong)

Evidence cuts both ways — the AI acts on whatever evidence it can find, even when that evidence is stale.

A Droid Life writer asked [Ask Maps](/agentic/ask-maps.md) for new pizza restaurants serving party-cut pizza. Ask Maps recommended **Jerry's Tavern** in Portland — a business that **doesn't sell pizza**. The owner made tavern-style pizza once, years earlier during the pandemic, and several **old reviews still mention it**. Ask Maps appears to have matched that review wording to the query and surfaced the business on the strength of evidence that was no longer true.

The lesson: evidence must be **specific, current, and true**. Outdated review content that matches a future query is a new kind of local-search risk — star count alone says nothing about what your reviews actually claim. (Citing the Droid Life query.)

## The Framework: Outline vs Colour

| Dimension | The Outline (Traditional SEO) | The Colour (Evidence Optimisation) |
|-----------|-------------------------------|-------------------------------------|
| Profile | Basic GBP with core fields | Fully completed profile with all attributes |
| Photos | Stock or generic shots | Unfiltered real-work photos: actual dishes, actual dogs, actual staff |
| Services | Broad category list | Detailed service menu with pricing bounds, dietary flags, breed/size notes |
| Reviews | Generic positive sentiment | Reviews naming the specific problem solved, the staff member, the detail |
| Q&A | Empty or sparse | Pre-answered questions targeting the doubts customers have before booking |
| Hours | Set and rarely touched | Accurate, current, holiday exceptions populated |
| Schema | Absent or minimal | LocalBusiness schema + service-specific types (Restaurant, Veterinary, etc.) |
| Menu/Products | PDF or not present | Structured, named items with descriptions and prices |

## Practical Starting Point

Find one common customer doubt. Turn it into evidence.

1. What do people always ask before booking?
2. Post the answer in GBP Q&A.
3. Add a photo that proves it.
4. Ask the next satisfied customer to mention that specific thing in their review.

The businesses that provide the best evidence will be selected first in the AI search era.

## Relationship to Adjacent Concepts

- **[Maintenance vs Optimisation](/local-seo/maintenance-vs-optimisation.md)** — Evidence Optimisation reframes what "optimisation" means: not chasing signals, but maintaining accurate, specific, verifiable business data.
- **[Agentic Commerce](/agentic/agentic-commerce.md)** — The demand-side shift that makes evidence critical. Agents act on evidence; they can't act on ambiguity.
- **[Ask Maps](/agentic/ask-maps.md)** — The current live test environment for Evidence Optimisation signals. Ask Maps resolves situational queries (timing, diet, route, party size) against GBP evidence.
- **[Structured Menu](/gbp/structured-menu.md)** — One of the highest-leverage single evidence signals for food & beverage businesses.
- **[LocalBusiness Schema](/local-seo/local-schema.md)** — Structured data as machine-readable evidence on the website layer.
- **[GBP Reviews](/gbp/reviews.md)** — Specific, named, detailed reviews are evidence. Generic five-star reviews are not.

Do not conflate with [Answer Engine Optimization](/agentic/answer-engine-optimization.md) or [Generative Engine Optimization](/agentic/generative-engine-optimization.md) — those are distribution-layer concepts. Evidence Optimisation is a supply-layer concept: what goes into the business profile and surrounding web proof, not how that profile gets surfaced.

## External Validation: Whitespark Q2 2026 Roundup

The [Whitespark Q2 2026 roundup](/references/whitespark-23-local-developments-q2-2026.md) reinforces Evidence Optimisation as the supply-side answer to AI local discovery: reviews, UGC, social posts, publisher lists, customer media, schema, and profile data all become evidence that can help or hurt how Google classifies a business.

## External Validation: Near Media EP 264 (2026-07-10, Raj Singh / Mozilla)

[Near Media EP 264](/references/near-media-ep264-trust-artifacts-2026-07-10.md) has three implications for Evidence Optimisation:

- **The local-business website is now the off-platform confirmation signal.** When a shopper (or an agent) wants to verify a GBP listing, the live domain is the off-Google authentication layer. [local landing pages](/local-seo/local-onpage.md) are no longer a growth tactic — they are a credibility signal.
- **`llms.txt` + MCP integration are the silent technical floor.** The same machine-legible knowledge pattern Open Knowledge Format proposes for agent consumption is what Singh's team at Mozilla treats as table stakes. Local businesses that ship clean schema + MCP-mediated evidence will be the ones agents can answer for.
- **Click fraud + LLM scraper pressure is now an infrastructure concern, not a marketing concern.** Hosting choices (Cloudflare, Cloudflare-style crypto human tokens, Apple/Google walled gardens) become part of the evidence picture. A local business whose domain is being scraped to exhaustion cannot serve as a trust artifact.

The framing complements, rather than replaces, the existing [Agentic Commerce](/agentic/agentic-commerce.md) + [Ask Maps](/agentic/ask-maps.md) evidence work. The Evidence Loop (profile → reviews → Q&A → photos → schema → evidence) is the *content* implementation of what Singh calls for at the *infrastructure* layer.

## External Validation: Near Media Episode 261

[Near Media's Google Maps AI episode](/references/near-media-google-maps-ai-shift-local-seo.md) keeps the framework practical. It warns against shiny-object chasing around every new Maps interface; most businesses still need to claim and complete the profile, collect specific reviews, add current proof, and keep the profile alive before advanced list analysis or digital PR tactics matter.

## External Validation: Near Media Episode 266

[near-media-ep266-local-brand-google-ai-2026-07-22](/references/near-media-ep266-local-brand-google-ai-2026-07-22.md) gives the evidence layer a four-part brand model from Cyrus Shepard: **distinctiveness, relevance, reputation and demand**. It supports the core Evidence Optimisation thesis that first-party content alone is not enough; AI recommendations also depend on identity clarity, independent corroboration and real-world demand.

The episode adds practical evidence lanes: connected entity references, explicit pricing or ranges, genuine cross-business recommendations, branded products visible in real photos, and review/footfall/branded-search flywheels. Several mechanism claims remain speaker interpretations rather than confirmed Google documentation, so the source page preserves the evidence cautions.

> [!contradiction] `llms.txt` priority differs from EP 264
> EP 264 treats `llms.txt` and MCP integration as a technical floor; in EP 266 Cyrus Shepard calls `llms.txt` low priority and puts reliably served, crawlable HTML first. Renderable HTML first; experimental agent surfaces only after the primary site works.
