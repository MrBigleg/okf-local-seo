---
type: Concept
title: "Business Agent (Google)"
description: "Google's Gemini-powered, customer-facing conversational shopping assistant on Google Search — a virtual sales associate tied to Merchant Center brand profiles, with agentic checkout coming soon. The customer-side counterpart to owner-facing GBP-aware Gemini."
tags: [agentic-commerce, business-agent, concept, gemini, google, merchant-center]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-business-agent
    resource: /references/google-business-agent.md
    title: "business-agent-google-search"
  - id: gbp-messaging-ai-chatbot
    resource: /references/gbp-messaging-ai-chatbot.md
    title: "gbp-messaging-ai-chatbot"
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Universal Commerce Protocol"
---

# Business Agent (Google)

Business Agent is Google's Gemini-powered **customer-facing** conversational assistant. When a shopper searches a brand on Google Search, they can click "Chat" and ask a virtual associate product questions in the brand's own voice. It is the demand-side mirror of [GBP-Aware Gemini Chat](/gbp/gbp-aware-gemini-chat.md): one surface helps the owner *manage*, the other helps the customer *buy*.

## The two-sided Gemini pincer

Google is now assembling both ends of the conversational-commerce loop, both on Gemini models:

| | Owner side | Customer side |
|---|---|---|
| Surface | [GBP-Aware Gemini Chat](/gbp/gbp-aware-gemini-chat.md) + [Business Notebooks (Google)](/gbp/business-notebooks-google.md) | **Business Agent** on Google Search |
| Job | Audit, draft, analyse, plan the profile | Answer shopper questions, drive the sale |
| Data | GBP + website + prior instructions | Merchant Center offers + website + brand data |
| Write action | Publish posts; **draft-only** review replies | Conversational answers; **agentic checkout (coming soon)** |
| Reach at launch | Single-location, consumer Gmail, ex-EEA/UK | US e-commerce, Merchant Center, ≥50 offers |

## Capabilities

- Conversational product answers grounded in Merchant Center + the brand website ("do these run true to size?").
- Brand customisation: tone of voice (auto-mirrored from the website), welcome message, conversation starters, colours, and a support handoff.
- **Coming soon:** train on brand guidelines / services / size guides; performance insights; and **agentic checkout** — the transaction happening inside the Search conversation.

## Limits (at launch)

- **E-commerce only, US only.** Requires a US e-commerce store, a verified Merchant Center account, ≥50 approved offers, and a claimed brand profile.
- **Not for local-services GBP — as a Search-chat product.** Restaurants, trades, and clinics without a qualifying Merchant Center catalogue are out of scope for the Business Agent-on-Search surface described here.
- Evolves a narrower 2025 feature that ran in the US, Canada, Australia, and India.

## Update: the same engine is also powering local GBP messaging (pilot)

The "Not for local-services GBP" limit above applies specifically to the retail Business Agent product on Search. A separate but related surface is emerging: [GBP Messaging (AI Chatbot)](/gbp/gbp-messaging-ai-chatbot.md) rebuilds the native **Messages** tab inside the Business Profile itself — for local businesses as well as retail — on top of the same underlying Google Business Agent engine plus [RCS Business Messaging](/gbp/rcs-business-messaging.md). As of the source article, the local four-tab messaging view "appears to be in pilot," distinct from and narrower than the retail rollout. Track both pages together; they are the same technology stack aimed at two different surfaces (Search chat vs. profile inbox).
