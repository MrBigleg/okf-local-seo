---
type: Concept
title: "GBP Messaging (AI Chatbot)"
description: "Native Google Business Profile messaging, shut down in July 2024, returning in 2026 as an always-on AI agent built on RCS Business Messaging — answering customers from profile/website data, handing off to a human, and (in pilot) opening chats from Search ads."
tags: [ai, concept, gbp, gemini, geo, local-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gbp-messaging-ai-chatbot
    resource: /references/gbp-messaging-ai-chatbot.md
    title: "gbp-messaging-ai-chatbot"
  - id: gbp-small-business-bulletin-2026-11-05
    resource: /references/gbp-small-business-bulletin-2026-11-05.md
    title: "Google Small Business Bulletin (November 2026)"
  - id: google-gbp-local-business-links
    resource: /references/google-gbp-local-business-links.md
    title: "Google Small Business Bulletin (December 2026)"
  - id: supportgooglecombusinessthread476642299h
    resource: https://support.google.com/business/thread/476642299
    title: "https://support.google.com/business/thread/476642299"
  - id: supportgooglecombusinessanswer15013580hl
    resource: https://support.google.com/business/answer/15013580?hl=en
    title: "https://support.google.com/business/answer/15013580?hl=en"
  - id: supportgooglecombusinessthread480040343h
    resource: https://support.google.com/business/thread/480040343
    title: "https://support.google.com/business/thread/480040343"
  - id: seroundtablecomgoogle-business-profiles-
    resource: https://www.seroundtable.com/google-business-profiles-ai-powered-messaging-42419.html
    title: "https://www.seroundtable.com/google-business-profiles-ai-powered-messaging-42419.html"
  - id: supportgooglecombusinesshomeanswer171906
    resource: https://support.google.com/businesshome/answer/17190673
    title: "https://support.google.com/businesshome/answer/17190673"
---

# GBP Messaging (AI Chatbot)

GBP Messaging is the native **Messages** surface inside Google Business Profile, rebuilt as an AI agent in 2026 after Google shut the original chat feature down in July 2024. It answers customers automatically from the business's own data, hands the conversation to a human when it can't, and — in pilot — can be opened directly from a Google Search ad.

## Timeline: shutdown, then rebuild

- **July 2024:** Google ended GBP chat and call history. New chats stopped July 15; the feature closed July 31. The API behind it, Google Business Messages, was discontinued — a structural removal, not a setting change. Businesses were redirected to WhatsApp and SMS.
- **2026:** Messaging returns, rebuilt on [RCS Business Messaging](/gbp/rcs-business-messaging.md) and [Google Business Agent](/agentic/business-agent-google.md) — the same Gemini engine that powers the customer-facing Business Agent on Search. This is a stronger foundation than the 2024 version: verified sender badges, rich media, read receipts, and analytics across Android and iOS.

## The four Messages tabs

- **Messages** — split into "needs your attention" and "handled by your AI agent"
- **Insights** — marked coming soon; audience, conversions, conversation topics
- **Settings** — welcome message, conversation starters, logo, customer-handoff toggle
- **Promotion** — launch ads that let customers message the business directly from Search results

## The AI-to-human handoff

The handoff is what fixes the 2024 feature's core failure. A Forrester/Google report found only 38% of businesses felt equipped to manage chat inside Google's mandated response-time rules — an always-on agent removes that pressure by answering first and escalating only what it can't handle. See Forrester.

## Data dependency: garbage in, garbage out

The agent answers strictly from what the business gave it — profile fields, services, hours, reviews, and the website (plus Merchant Center product data for retail). Common failure modes: vague service descriptions, stale hours, no website FAQ, and un-reviewed chat logs that let wrong answers repeat for weeks. Treat the agent like a new employee who only knows what's written down.

## Promote tab: ads-to-chat

The Promote tab turns messaging into a conversion surface, not just support. A Search ad click can open a live chat instead of a landing-page form — the agent confirms service area, answers a price question, and books the lead before a competitor calls back. In pilot for select advertisers only.

## Live versus pilot (as of source date)

| Capability | Status | Who it fits |
|---|---|---|
| Retail Business Agent | Rolling out in the US | E-commerce, verified Merchant Center, ≥50 approved offers |
| Local profile messaging (four tabs) | Appears to be in pilot | Limited accounts |
| Messaging from Search ads (Promote) | Pilot | Select advertisers |
| WhatsApp / SMS from the profile | Live since 2025 | Eligible profiles |

## Maps entry point (November 2026)

Google's November 2026 Small Business Bulletin promotes messaging from a buried Maps feature to a **prominent Message button next to Call on both Android and iOS**. Previously reaching chat on Maps "required scrolling deep down into your profile"; the button now appears in the profile view, the expanded header and the bottom action bar, and taps route to wherever the business already handles chat — "including WhatsApp and SMS/Text" ([bulletin, 2026-11-05](https://support.google.com/business/thread/476642299); setup: [answer/15013580](https://support.google.com/business/answer/15013580?hl=en), opened 2026-11-08).

Two things this does not settle, and both were open questions before it:

- **Eligibility.** The bulletin publishes no rule, country list or rollout completion date. The "appears to be in pilot" reading in the table above is **not resolved** by a marketing bulletin — no Help page describes who gets the Maps button.
- **Which product it is.** The bulletin presents this as an expansion of existing profile chat, not as the AI agent. Whether the Maps entry point lands on the AI agent or on a plain chat channel is unstated.

What it does change is placement: chat moves from an afterthought below the fold to the primary action bar, next to Call. For appointment-driven and off-site services, that is a lead-capture surface appearing without the owner doing anything, which makes channel configuration and response ownership a hygiene item rather than an optional extra. Still no documented ranking or visibility effect.

### Facebook Messenger added as a channel (December 2026)

Google's December 2026 bulletin adds **Facebook Messenger** to the chat options alongside WhatsApp and text messaging: *Edit profile > Contact > Edit (next to Chat) > Facebook Messenger*, paste the Messenger link (the bulletin's example is an `m.me` link), save. It can be the primary option or an additional one, and Google's stated limit is that "Chat options are rolling out across select regions and may vary by profile" ([bulletin, 2026-12-03](https://support.google.com/business/thread/480040343)). No Thai availability is established.

The operational point is the channel inventory, not the new channel: the Message button routes to whatever the owner has configured, so a stale or dead Messenger link is now a live customer contact point that will be found by anyone tapping Message on Maps. See [the December bulletin](/references/google-gbp-local-business-links.md) for the three new items in that edition.

### Expansion reported October 2026

On 2026-10-29 Search Engine Roundtable reported that Google is widening access to AI-powered messaging, with businesses receiving an early-access email describing the "AI-powered messaging pilot on your Business Profile on Search and Maps at no cost." Practitioner screenshots show the feature switching on from the **Messages** tab (a red dot on Messages marks it), with the agent answering routine questions — specials, availability, reservations — and handing the conversation to the owner when it cannot.

Reported attributes, as stated by the practitioner relaying the Google email:

- the agent runs over **RCS**; customers on networks or phones without RCS fall back to ordinary SMS, where standard text rates may apply;
- it is **free**, and Google's own email calls it a pilot;
- menus, hours and services need to be current first, because the agent can only answer from what the profile contains.

> [!gap] Evidence level
> **Practitioner first-hand observation plus a quoted Google email — no Google documentation page found.** Two independent observers (Claudia Tomina, Mike Blumenthal) and Roundtable corroborate the rollout, but Google has published no dated help page for the Business Profile messaging agent, no country list, and no pricing or eligibility terms. Related, and separately documented: Google's Business Home beta help page (support.google.com/businesshome/answer/17190673) lists "set up AI-powered messaging with RCS for Business" as a feature of the US/UK Business Home beta. Treat the "pilot" label as Google's own wording and do not present general availability.

**Practical consequence for client work:** the profile-completeness argument now has a live consumer surface attached. If a client's Messages tab shows the feature, the six-step prep checklist below should be finished before the agent is switched on — and the owner needs a weekly chat-log reviewer, because a wrong answer is now sent to a customer rather than merely ranking badly.

## Connection to zero-click search and Ask Maps

SparkToro found over 65% of Google searches in 2025 ended without a website click, with local searches skewing higher. As decisions increasingly happen inside Google's own surfaces, the profile becomes the point of conversion. The same profile fields — services, hours, reviews, photos — that let [Ask Maps](/agentic/ask-maps.md) answer a multi-constraint local query are what the messaging agent draws on to answer customers directly.

## Prep checklist

1. Claim and verify the Business Profile
2. Fill every field with specific service/product detail, not generic phrases
3. Build a website FAQ the agent can cite
4. Keep hours, service areas, and attributes current
5. Plan brand voice, welcome message, and conversation starters before enabling
6. Assign an owner to review chat logs weekly and correct wrong answers
