---
type: Concept
title: "Structured Menu"
description: "The item-by-item, machine-readable menu format on a restaurant's Google Business Profile, distinct from a menu link or a menu photo/PDF and described as the highest-signal menu format for GBP ranking and consumer conversion."
tags: [gbp, local-seo, menu, restaurants]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-ask-maps-food-ordering-2026-08-06
    resource: /references/google-ask-maps-food-ordering-2026-08-06.md
    title: "Google Ask Maps food ordering and agentic actions"
  - id: gbp-small-business-bulletin-2026-11-05
    resource: /references/gbp-small-business-bulletin-2026-11-05.md
    title: "Google Small Business Bulletin (November 2026)"
  - id: sterling-sky
    resource: /references/sterling-sky.md
    title: "Sterling Sky"
  - id: google-gbp-manage-offers-help-2026-11
    resource: /references/google-gbp-manage-offers-help-2026-11.md
    title: "Manage offers on your Business Profile"
  - id: supportgooglecombusinessthread476642299h
    resource: https://support.google.com/business/thread/476642299
    title: "https://support.google.com/business/thread/476642299"
  - id: supportgooglecombusinessanswer9455840hle
    resource: https://support.google.com/business/answer/9455840?hl=en
    title: "https://support.google.com/business/answer/9455840?hl=en"
  - id: supportgooglecombusinessanswer10842217hl
    resource: https://support.google.com/business/answer/10842217
    title: "https://support.google.com/business/answer/10842217"
---

# Structured Menu

The item-by-item, machine-readable menu format on a restaurant's Google Business Profile. Distinct from a menu link (URL to the site) or a menu photo/PDF. Structured menus are the highest-signal menu format for GBP ranking and consumer conversion, per Google's Restaurant 2026 playbook and independent research in gbp-ranking-guide-2025.

## Three Menu Options (Least to Most Effective)

| Option | Format | Relative Signal |
|--------|--------|-----------------|
| **Menu Link** | URL to menu on the business website | Lowest |
| **Menu Photo or PDF** | Uploaded image/PDF of physical menu | Medium |
| **Structured Menu** | Item-by-item with fields: section, name, description, price, photo, dietary attributes | Highest |

## Key Elements of a Structured Menu

- Section names (Starters, Mains, Desserts)
- Dish names (must match common search terms exactly; see below)
- Dish descriptions
- Dish prices
- Dish photos
- Dietary attributes (vegetarian, vegan, gluten-free, etc.)

## Why Structured Menus Win

From the 2026 Restaurants playbook:

- **84% of users** look up the menu before deciding on a new restaurant
- **43% of final restaurant decisions** are made after viewing the menu
- **40% of people** already have a dish in mind when searching for food
- **32% more likely** to click a menu item when it has a photo
- **82% of people** buy a dish because of how it looks in a picture

*Sources: 2023 TouchBistro State of Restaurants Report; Google Internal Data; FeedMeContent.*

## Ranking Factor: Exact Item Naming

Per gbp-ranking-guide-2025 ([Sterling Sky](/references/sterling-sky.md) research, 2024): exact menu item names are a confirmed GBP ranking factor for food businesses. Changing a branded dish name to a common search term can produce dramatic movement within 48 hours.

**Case study**: A Caesar-salad dish labeled "Caesar Kitchen" on the menu was ranking #71 for "Caesar salad near me". After relabeling to "Caesar salad", the business moved to **rank #1 within 48 hours**.

Implication: structured menus give Google explicit string-level signal rather than requiring OCR or website scraping.

## Three Ways to Add a Structured Menu

1. **GBP Menu Editor** (manual item-by-item entry)
2. **AI menu creation** (Google generates a menu from profile + website info, then you edit)
3. **Preferred menu provider** (3P data source, e.g., via a POS or reservation partner)

## Case Study: Condado Tacos + Yext

By adding dish images and dietary attributes to their structured menu via Yext, Condado Tacos saw:

- **+10% MoM** menu interactions
- **+15% YoY** organic Search impressions for "Mexican Restaurants"
- **+134% YoY** organic Search impressions for "Vegetarian & Vegan Menu Options"

## Menu attributes and ordering controls (November 2026)

Two product changes to the restaurant side of the profile, from Google's November 2026 Small Business Bulletin ([2026-11-05](https://support.google.com/business/thread/476642299)), each corroborated by a Help Center page:

**1. Four new dietary badges in the menu editor.** Previously **Vegetarian** and **Vegan**; now also **Gluten-Free**, **Dairy-Free**, **Halal** and **Kosher**. Route: *Edit menu > select a dish > check the applicable badges* ([manage your menu](https://support.google.com/business/answer/9455840?hl=en), opened 2026-11-08). Google attaches a condition to two of the four — *"For halal and kosher, please make sure they are only applied where certified."*

This is the first time the editor has carried a **certification-conditioned** attribute. Prior dietary tags were preference claims the operator could self-declare; halal and kosher are compliance claims with an external certifier behind them. For Thai restaurant clients, halal is the material case: tag only what the certifier covers, and keep the certificate referenced in internal notes so a badge cannot outlive the certification.

**2. Provider-level control of third-party ordering links.** Operators can now manage and opt out of specific third-party delivery providers from the Business Profile dashboard, instead of asking each delivery platform to disconnect a feed. The Help page ([Manage online ordering options](https://support.google.com/business/answer/10842217), opened 2026-11-08) adds the mechanics and two caveats the bulletin omits:

- Preferred provider and visibility are set **per fulfilment type** — "Show provider to customers" toggles pickup and delivery separately; turning off both hides the provider entirely.
- **"Third-party providers who state they have authorized relationships with your business are automatically listed"** — listing is assertion-based, so the dashboard control is a **removal** tool, not an approval gate. Updates "typically publish on Google Search and Maps within a few hours", so a same-day takedown is not instant.

> [!important] Why the ordering control matters beyond tidiness
> The link stack on a restaurant profile is now partly populated by parties the operator did not approve. Combined with the same assertion-based listing model documented for third-party offers ([Manage offers on your Business Profile](/references/google-gbp-manage-offers-help-2026-11.md)), "audit who is claiming you on Google" is a recurring restaurant task, not a one-time setup step. A removed provider can also re-appear if it re-asserts the relationship.

**No ranking effect is claimed or implied** for either change. The bulletin's query examples ("gluten-free dinner near me", "halal takeout") describe consumer demand Google is targeting, not a documented visibility mechanism.

## Menu Freshness Rules

Google emphasizes three qualities for menus:

- **Comprehensive**: every item including lunch/dinner/brunch, sides, drinks, specials
- **Rich**: prices, descriptions, photos, dietary info
- **Fresh**: up to date with seasonal items and specials

Stale menus trigger customer distrust, undercutting the 96% hours-trust stat that applies analogously to menus.

## AI and Agentic Commerce

Agentic commerce reframes structured menus as transaction infrastructure for [Agentic Commerce](/agentic/agentic-commerce.md). If an AI agent can recommend, build, or submit an order, menu data must be current enough for action:

- Item names should match search language and on-plate reality
- Prices and dietary tags must stay synchronized with POS data
- Out-of-stock items need rapid propagation
- Dish photos should reflect real plates rather than overly staged marketing

The source also highlights visual menu intelligence: AI can extract text from physical menu photos and cross-reference user-uploaded food photos. That makes readable menu photos useful, but they should reinforce rather than replace structured item data.

### Ask Maps food ordering (August 2026)

[Google's August 2026 announcement](/references/google-ask-maps-food-ordering-2026-08-06.md) turns this from a readiness thesis into a shipping consumer flow. Ask Maps can interpret a specific dish, dietary needs, route context, and pickup intent, then add the chosen dish to a cart through initial partners Square and Toast.

The practical data standard is therefore broader than a static GBP menu. A restaurant needs consistent item identity across GBP, website, POS, and ordering partner; modifiers and dietary attributes that match the request; current prices and availability; and a working fulfillment/cart handoff. The source does not clarify which system is canonical or whether a structured GBP menu alone can become transactable.

## Schema.org Counterpart

The on-website analog of a structured GBP menu is the `hasMenu` property on Schema.org `Restaurant` (and other `FoodEstablishment` subtypes). Same signal hierarchy applies: structured `Menu` object with `MenuSection` + `MenuItem` children > URL to menu page > free text. Deploy both; they reinforce each other. See [Restaurant Schema](/local-seo/restaurant-schema.md) and schema-org-restaurant.
