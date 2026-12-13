---
type: Reference
title: "Google enabling Local Inventory Ads by default (effective Aug 2026)"
description: "Google Ads Developer Blog post (20 July 2026, effective 31 August 2026) announcing that Local Inventory Ads will be enabled by default in Shopping campaigns to align them with Performance Max Retail."
resource: https://ads-developers.googleblog.com/2026/07/enabling-local-inventory-ads-by-default.html
publisher: "External publisher"
published: "2026-07-20"
accessed: 2026-07-31
confidence: medium
scope: "Primary source summary for Google enabling Local Inventory Ads by default (effective Aug 2026)."
tags: [reference, google, google-ads, local-inventory-ads, performance-max, primary-source, source]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-local-inventory-ads-default-on-2026-07-20
    resource: https://ads-developers.googleblog.com/2026/07/enabling-local-inventory-ads-by-default.html
    title: "Google enabling Local Inventory Ads by default (effective Aug 2026)"
---

# Google enabling Local Inventory Ads by default (effective Aug 2026)

Google Ads Developer Blog, published 2026-07-20, effective 2026-08-31: https://ads-developers.googleblog.com/2026/07/enabling-local-inventory-ads-by-default.html

## Announced change

To align Shopping campaigns with **Performance Max Retail**, Google is **enabling Local Inventory Ads (LIA) by default** in Shopping campaigns.

- `Campaign.ShoppingSetting.enable_local` is **overridden to `true`** by default.
- In **Ads API v25.1+**, attempting to set that field to `false` returns `ContextError.OPERATION_NOT_PERMITTED_FOR_CONTEXT` — the API rejects opting out at the campaign flag level.
- For API-managed Shopping campaigns that previously used this flag to stay **online-only**, use a listing scope with `product_channel=ONLINE` instead.

## Practical implication

This is a **Shopping-campaign governance change, not an organic-ranking change**. It affects what the Ads API accepts for Shopping campaigns; the announcement is limited to Shopping campaigns and does not announce a change to Performance Max or Demand Gen. Retail advertisers should audit local-feed accuracy in Google Merchant Center. API integrations that previously used the Shopping-campaign flag to stay online-only must move that control to listing scope; this source does not say the Google Ads UI has only one control route.

## Source

- Google Ads Developer Blog, 2026-07-20 (effective 2026-08-31): https://ads-developers.googleblog.com/2026/07/enabling-local-inventory-ads-by-default.html
