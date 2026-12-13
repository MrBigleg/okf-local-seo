---
type: Concept
title: "RCS Business Messaging"
description: "RCS for Business — Google's rich messaging protocol with verified sender badges, rich media, read receipts, and cross-platform analytics; the technical foundation of the 2026 GBP messaging AI agent."
tags: [concept, google, infrastructure, messaging]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gbp-messaging-ai-chatbot
    resource: /references/gbp-messaging-ai-chatbot.md
    title: "gbp-messaging-ai-chatbot"
---

# RCS Business Messaging

RCS Business Messaging (RCS for Business) is the messaging protocol Google rebuilt native [Google Business Profile](/gbp/google-business-profile.md) messaging on top of in 2026. Compared to the SMS-and-WhatsApp stopgap Google pointed businesses to after the July 2024 GBP chat shutdown, RCS supports:

- **Verified sender badges** — customers see a confirmed business identity, not an unlabeled number
- **Rich media** — images and structured content inside the conversation, not plain text
- **Read receipts** — delivery/read confirmation on both sides
- **Cross-platform analytics** — consistent behavior and reporting across Android and iOS

## Why it matters

RCS is the infrastructure layer, not the product — [GBP Messaging (AI Chatbot)](/gbp/gbp-messaging-ai-chatbot.md) and [Business Agent (Google)](/agentic/business-agent-google.md) are the Gemini-powered products built on top of it. The upgrade from plain SMS/WhatsApp redirects to RCS is what makes the returning GBP chat "far more capable than the lightweight chat Google retired" (source characterization), enabling the AI-agent handoff, richer settings, and ad-to-chat flows that plain SMS could not support.

Sources: [gbp-messaging-ai-chatbot](/references/gbp-messaging-ai-chatbot.md)
