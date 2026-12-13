---
type: Concept
title: "Universal Commerce Protocol (UCP)"
description: "UCP is an open standard, co-developed by Google with retailers and platforms, that lets AI agents discover what a merchant supports and then handle catalogue, cart and checkout."
tags: [agentic, commerce, protocol, local-seo]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Agentic commerce protocols (UCP, AP2, ACP, x402)"
  - id: google-universal-commerce-protocol-guide
    resource: /references/google-universal-commerce-protocol-guide.md
    title: "Google Universal Commerce Protocol Guide"
  - id: google-universal-cart-2026
    resource: /references/google-universal-cart-2026.md
    title: "Google Universal Cart 2026"
  - id: google-ask-maps-food-ordering-2026-08-06
    resource: /references/google-ask-maps-food-ordering-2026-08-06.md
    title: "Google Ask Maps food ordering and agentic actions"
---

# Universal Commerce Protocol (UCP)

The Universal Commerce Protocol (UCP) is the merchant-facing layer of [Agentic Commerce](/agentic/agentic-commerce.md). It standardises how AI agents discover a merchant's capabilities, inspect products or services, build carts, calculate prices and start checkout. It launched in January 2026, co-developed by Google with retailers and platforms; the specification is at [ucp.dev](https://ucp.dev/). Google's [Merchant guide](/references/google-universal-commerce-protocol-guide.md) frames it as the open standard behind agentic actions in AI Mode and Gemini, starting with direct buying.

## Problem it solves

Without a shared protocol, every agent platform would need a custom integration with every merchant platform. UCP replaces that N-by-N problem with one capability language.

## Architecture

- **Shopping service**: shared primitives such as checkout sessions, totals and statuses.
- **Capabilities**: independent, versioned functions such as checkout or pricing.
- **Extensions**: domain-specific fields, for example fulfilment windows, discounts or hospitality options.

A merchant publishes a capability profile at a well-known endpoint such as `/.well-known/ucp`, so an agent can see what the merchant supports before it attempts a transaction.

## Local relevance

UCP-style capability discovery turns the [Google Business Profile](/gbp/google-business-profile.md), menus, services, booking links and inventory feeds into a transaction surface. Structured, current data becomes a prerequisite for AI-mediated conversion, not only for visibility.

[Google Universal Cart](/references/google-universal-cart-2026.md) moves UCP into Google product surfaces (Search, Gemini, Google Pay), and Google says UCP will extend to hotel booking and local food delivery.

## UCP for food

Google's [August 2026 Ask Maps announcement](/references/google-ask-maps-food-ordering-2026-08-06.md) names a Universal Commerce Protocol for Food that Google is co-developing with partners, with ordering rolling out in the U.S. through Square and Toast. Food needs a vertical layer beyond generic cart primitives: menu items and modifiers, dietary attributes, live price and availability, pickup and delivery timing, and POS handoff. The announcement links to a GitHub discussion rather than a finished specification, so treat these as implied requirements. See [Structured Menu](/gbp/structured-menu.md).

## Limitations

Adoption is not universal. Adopt UCP when a target channel supports it, and keep ordinary web and API fallbacks.
