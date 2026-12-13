---
type: Concept
title: "AI Assistant Business Profiles"
description: "A claimable business profile inside an AI assistant is a distinct surface from a Google Business Profile: the assistant presents the business, the business can correct what it presents, and the assistant keeps its own qualified reporting on how it was presented."
tags: [agentic, ai-search, business-profile, concept, local-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: openai-businesses-in-chatgpt-2026-11-10
    resource: /references/openai-businesses-in-chatgpt-2026-11-10.md
    title: "OpenAI — Businesses in ChatGPT"
---

# AI Assistant Business Profiles

A **claimable business profile inside an AI assistant** is a distinct surface from a Google Business Profile: the assistant presents the business, the business can correct what it presents, and the assistant keeps its own qualified reporting on how it was presented. Google's own surface for this is [Ask Maps](/agentic/ask-maps.md); the first documented non-Google example is OpenAI's **Businesses in ChatGPT**, announced 10 November 2026.

The reason this deserves its own concept rather than a footnote on [Google Business Profile](/gbp/index.md) is that the profile is not a copy of any listing. OpenAI says plainly that it may create and display a listing whether or not the business claims it, may supplement, edit or replace information "using other sources", and does not guarantee verification. That is the same structural asymmetry seen on other 2026 local surfaces: appearance is near-automatic, correction is a request.

## What the first documented case actually offers

From [OpenAI's announcement, Help Center, policy and Terms](/references/openai-businesses-in-chatgpt-2026-11-10.md):

- **Claiming**, verified by business phone, business email, a website DNS TXT record or a Shopify connection.
- **A separate identity check** (Persona) before anything can be published, and only then a blue check.
- **Self-service details** — website, description, category, logo, delivery and return policy, cover photo — plus a product feed for sellers.
- **28-day aggregate insights** — mentions, website clicks and "discovery topics", above undisclosed thresholds, with no access to individual conversations.
- **An optional agent** that answers questions about the business but **cannot** complete purchases, make bookings or check an order.

## Why the local case is thinner than the retail case

The broad claim is that any eligible business where ChatGPT is available can claim. The Help Center narrows it: eligible online businesses may be able to *add* a listing, while **"local stores and restaurants can currently claim only an existing U.S. listing"**. A local business outside the United States therefore has no documented route at all, and no expansion date is published.

Two measurement consequences follow, and they are the practical reason to read the surface carefully rather than treating it as a fourth listing directory:

1. **A local "mention" is an impression, not a visit.** OpenAI counts a local mention "when ChatGPT shows a result for that location, even if the customer doesn't open the listing or visit its website". An online business's mention requires a reference to its website. The two numbers are not the same measurement.
2. **Blank is not zero.** Below-threshold activity, collection in progress and unavailable reporting all render the same way.

## How to treat it in client work

- **Do not promise lift.** Neither OpenAI nor Google claims that claiming affects placement, and the Help Center states that a connected feed does not guarantee a recommendation.
- **Treat the profile as a consistency surface.** The durable work is unchanged: accurate name, category, hours, service area, services and links, kept identical to the [Google Business Profile](/gbp/index.md) and the website.
- **Track it as a separate line in reporting**, labelled with its own definition of "mention", rather than folding it into GBP or Maps metrics.
- **For non-US local clients, record it as not available.** A business in Thailand has no documented claiming route; an agency that cannot claim cannot correct.
