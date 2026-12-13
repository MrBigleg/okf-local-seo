---
type: Reference
title: "Google Ask Maps food ordering and agentic actions"
description: "Google's 6 August 2026 announcement moves Ask Maps beyond conversational recommendations into multi-step local action, led by restaurant ordering in which Ask Maps finds suitable open restaurants and adds the requested dish to a cart for the user to review and complete."
resource: https://blog.google/products-and-platforms/products/maps/order-food-in-ask-maps
publisher: "Google"
published: "2026-08-06"
accessed: 2026-08-08
confidence: medium
scope: "Primary source summary for Google Ask Maps food ordering and agentic actions."
tags: [reference, agentic-commerce, ask-maps, google-maps, personalization, restaurants, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-ask-maps-food-ordering-2026-08-06
    resource: https://blog.google/products-and-platforms/products/maps/order-food-in-ask-maps
    title: "Google Ask Maps food ordering and agentic actions"
---

# Google Ask Maps food ordering and agentic actions

Google's 6 August 2026 announcement moves [Ask Maps](/agentic/ask-maps.md) beyond conversational recommendations into **multi-step local action**. The clearest example is restaurant ordering: a user can specify a dish, dietary needs, route context, and pickup intent; Ask Maps finds suitable open restaurants and, after the user selects one, adds the requested dish to a cart for review and completion.

## Source claims

### Agentic food ordering

- Ask Maps can resolve a compound request such as a specific spicy seafood dish for pickup on the route home.
- It can consider open status, route, saved places, and dietary needs.
- It can add the selected dish directly to a cart; the user still reviews and completes the order.
- Food ordering is rolling out in the United States with [Square](/references/square.md) and [Toast](/references/toast.md), with [Uber Eats](/references/uber-eats.md) announced as coming soon.
- Google says it is co-developing a **Universal Commerce Protocol for Food** with partners. The linked artifact is a GitHub discussion, so this should be treated as an active vertical-extension effort rather than a finalized standard.

### More actionable local discovery

- Hotel search can compare real-time prices and availability against compound constraints such as rating, price, ambience, walking distance, restaurants, and gyms.
- Local-event results can expose ticket links.
- A live transit widget adds minute-by-minute delay information for buses, trains, subways, and ferries.

### Personal context and memory

- Optional Personal Intelligence can connect Ask Maps to Gmail, with Calendar announced as coming later.
- Gmail context can supply flight, hotel, and dinner-reservation details without the user restating them.
- The Gmail connection is off by default.
- If Maps history is enabled, Ask Maps can remember and resume past conversations.

### Conversational contributions

- Users can suggest edits through natural language in Ask Maps or the Contribute tab.
- A storefront-sign photo can be read for changed opening hours; the user confirms before submission.
- Users can submit practical local tips such as rear parking availability.
- Google says its existing protection systems still review suggested edits for accuracy and policy compliance.

## Rollout boundaries

- Ask Maps itself is expanding to Australia, Brazil, Canada, Indonesia, Japan, and Mexico, and is available in English in more than 150 countries and territories.
- Live transit, personalization, and conversation memory are rolling out wherever Ask Maps is available.
- Food ordering, hotel/event discovery, and conversational contributions are initially rolling out in the United States; Google gives no Thailand launch date.

> [!caution] Do not overstate rollout or protocol maturity
> The source does not establish Thai availability for food ordering, define merchant onboarding requirements, publish UCP-for-Food schemas, or say that every GBP menu can be transacted. It also does not claim that Ask Maps autonomously completes payment: the user reviews and completes the order.

## Strategic questions

- Which source of truth supplies Ask Maps with item-level menus, modifiers, dietary attributes, live prices, and out-of-stock state: GBP, POS partners, restaurant websites, UCP, or a combination?
- Will independent restaurants without Square, Toast, or Uber Eats integrations be discoverable but not transactable?
- Does UCP for Food preserve the restaurant as merchant of record, and what are the economics versus marketplace delivery apps?
- How will attribution appear when Ask Maps chooses a restaurant, constructs the cart, and hands off checkout?
- When and how will this reach Thailand, and which Thai POS/delivery ecosystems could participate?

## Evidence quality

The product and rollout claims above come from a first-party Google announcement by Miriam Daniel. The article links to the UCP-for-Food workstream, but the article alone does not establish a finished specification or general merchant availability.

## Source

- [Google: Ask Maps gets more helpful with food ordering and more](https://blog.google/products-and-platforms/products/maps/order-food-in-ask-maps/)
- [Universal Commerce Protocol for Food discussion](https://github.com/Universal-Commerce-Protocol/ucp/discussions/593)
