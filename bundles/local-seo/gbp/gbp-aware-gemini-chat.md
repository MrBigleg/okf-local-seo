---
type: Concept
title: "GBP-Aware Gemini Chat"
description: "Conversational interface that lets a small business owner chat with Gemini about their live Google Business Profile — drafting, auditing, and answering in their own voice."
tags: [ai, concept, gbp, gemini, small-business]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: grow-with-google-gemini-small-business-features
    resource: /references/grow-with-google-gemini-small-business-features.md
    title: "grow-with-google-gemini-small-business-features"
  - id: google-business-agent
    resource: /references/google-business-agent.md
    title: "business-agent-google-search"
  - id: google-blog-gemini-features-for-businesses-2026-06-10
    resource: /references/google-blog-gemini-features-for-businesses-2026-06-10.md
    title: "google-blog-gemini-features-for-businesses-2026-06-10"
  - id: gbp-messaging-ai-chatbot
    resource: /references/gbp-messaging-ai-chatbot.md
    title: "gbp-messaging-ai-chatbot"
  - id: gbp-small-business-bulletin-2026-11-05
    resource: /references/gbp-small-business-bulletin-2026-11-05.md
    title: "Google Small Business Bulletin (November 2026)"
  - id: supportgooglecombusinessthread476642299h
    resource: https://support.google.com/business/thread/476642299
    title: "https://support.google.com/business/thread/476642299"
---

# GBP-Aware Gemini Chat

GBP-Aware Gemini Chat is the conversational surface Google launched for single-location businesses in mid-2026. Inside the Gemini app, the owner types `@Google Business profile` and Gemini gains read access to that profile, can answer questions about performance, suggest missing categories or attributes, and draft warm replies to recent reviews.

The defining shift is conversational: instead of logging into a dashboard, navigating to Reviews, copying a review, opening a draft reply box, and clicking publish, the owner can ask "what are customers complaining about this week?" and get a prioritised summary plus three draft replies in the brand voice.

## Capabilities demonstrated

- **Profile auditing:** scan for low-hanging-fruit fields (categories, attributes, services) and apply approved edits without opening the GBP dashboard.
- **Review analysis + drafts:** summarise sentiment across recent reviews, highlight operational issues, and draft bespoke replies. Publishing is deliberately manual to prevent low-effort mass-replies.
- **Performance Q&A:** on-demand search/impression breakdowns and one-line takeaways.
- **Weekly social content:** 7-day content calendars generated from GBP + website context.

## Live field evidence

## Workspace access and media uploads (November 2026)

Two documented changes to the surface itself, from Google's November 2026 Small Business Bulletin ([2026-11-05](https://support.google.com/business/thread/476642299)):

- **Workspace account access — "rolling out now."** A verified profile can be connected using a Workspace business email (`name@yourcompany.com`) rather than a personal Gmail account. Google's stated prerequisites: the Workspace administrator enables Gemini app access in the Admin Console, the user signs in at `gemini.google.com` with that account, then types `@Google Business Profile` and authorises. This is the "Workspace second" half of the launch posture arriving, though Google publishes no completion date.
- **Photo and video uploads via chat — "live."** Media can be attached inside a Gemini conversation from the device or Google Photos to update profile visuals, or to compose and publish a post with that media from the prompt window. That makes media and post publishing the second write path after profile-field edits.

> [!gap] What Google has not documented about the Workspace route
> Nothing published covers **delegate or agency access**, **audit trail / who-changed-what**, or **connection ownership** when a client's Workspace account authorises Gemini. For an agency the obvious question — can I operate a client's profile through *their* tenancy, and who can see that I did — has no documented answer yet. Do not assume a Workspace connection behaves like a manager invite on the profile. See [Agent-Assisted GBP Management](/agentic/hitl-gbp-management.md) for why the audit path matters more than the convenience.

The bulletin also lists sample prompts (add a photo, draft a post, set Black Friday hours, summarise 60 days of reviews into strengths and weaknesses, suggest secondary categories). Those are marketing examples, not documented capabilities; the review-summary and category-suggestion prompts are the two worth testing against the capability baseline above.

## Limits

- **Single-location only** at launch. Franchises, multi-location businesses, and agencies are excluded.
- **Consumer Gmail first; Workspace second.** All data siloed per business. *Status update (2026-11-08): Workspace account access entered rollout in November 2026 — see above. The single-location and per-business siloing limits are unchanged and Google has published nothing on franchise, multi-location or agency use.*
- **Review replies require manual copy/paste** to the GBP dashboard for now.
- **Coming soon: direct publish of review responses from Gemini.** Greg Sterling (Near Media, 2026-07-04) reports Google confirmed "you'll be able to publish review responses directly from Gemini" — a deliberate change from the launch posture of "drafts only." This collapses the dashboard round-trip and raises the floor on what a single-location owner can ship without opening the GBP dashboard. Source: near-media-gemini-for-gbp-2026-07-04 (raw; not promoted to a wiki source page — it's a commentary on the already-captured [google-blog-gemini-features-for-businesses-2026-06-10](/references/google-blog-gemini-features-for-businesses-2026-06-10.md) and [grow-with-google-gemini-small-business-features](/references/grow-with-google-gemini-small-business-features.md) launches).

## Owner side vs customer side vs profile inbox

GBP-Aware Gemini is the **owner-facing** third of Google's conversational push. Its customer-facing mirror is [Business Agent (Google)](/agentic/business-agent-google.md) — a Gemini assistant that lets *shoppers* chat with a brand on Google Search (Merchant Center e-commerce, agentic checkout coming soon). A third surface, [GBP Messaging (AI Chatbot)](/gbp/gbp-messaging-ai-chatbot.md), rebuilds the native **Messages** tab inside the Business Profile itself — the returning 2026 successor to the chat feature Google shut down in July 2024 — answering any customer who messages the profile directly and handing off to a human when needed. Together the three show Google building **every side** of the conversational-commerce loop: the owner manages by chat, the customer buys by chat on Search, and the customer also messages the profile directly.

See also: [Agent-Assisted GBP Management](/agentic/hitl-gbp-management.md) for the broader pattern of conversational tools acting on structured business data.

Sources: [grow-with-google-gemini-small-business-features](/references/grow-with-google-gemini-small-business-features.md), [business-agent-google-search](/references/google-business-agent.md), [google-blog-gemini-features-for-businesses-2026-06-10](/references/google-blog-gemini-features-for-businesses-2026-06-10.md), [gbp-messaging-ai-chatbot](/references/gbp-messaging-ai-chatbot.md)
