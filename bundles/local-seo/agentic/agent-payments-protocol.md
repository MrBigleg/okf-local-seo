---
type: Concept
title: "Agent Payments Protocol (AP2)"
description: "AP2 is Google's open protocol for agent-led payments. It carries signed proof of user intent, cart approval and agent identity so issuers and merchants can tell what a user actually authorised."
tags: [agentic, commerce, payments, protocol]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Agentic commerce protocols (UCP, AP2, ACP, x402)"
---

# Agent Payments Protocol (AP2)

The Agent Payments Protocol (AP2) is the authorisation and accountability layer of [Agentic Commerce](/agentic/agentic-commerce.md). It lets an agent run a payment flow while carrying proof of user intent, cart approval, agent identity and whether the human was present. Google announced it in September 2025 with more than 60 participating organisations, and the specification is public at [ap2-protocol.org](https://ap2-protocol.org/). See the [protocol reference](/references/agentic-commerce-protocols.md).

## Core mechanism

AP2 records authority in tamper-evident, signed digital credentials called [payment mandates](/agentic/payment-mandates.md):

- **Intent mandate**: constraints the user approves up front for a human-not-present task, such as budget, category, merchant scope and expiry.
- **Cart mandate**: the user's approval of exact items and prices when the human is present.
- **Payment mandate**: payment-network context derived from the intent and cart evidence.

Mandates are a mechanism within AP2, not a separate protocol. AP2 also documents an A2A extension for [x402](/agentic/x402.md) crypto settlement.

## Why it matters

Agent payments need stronger evidence than an ordinary click-through checkout. Issuers, merchants and platforms need to know whether the user approved a broad intent or an exact cart, which agent acted for them, and whether they were present at checkout.

## Risks

Replay attacks, faked agent identity, prompt-injected workflow changes and mandate misuse are the main security problems. [MAESTRO Threat Modeling](/agentic/maestro-threat-modeling.md) extends STRIDE to the agentic layers, and [Zero-Trust Runtime Verification](/agentic/zero-trust-runtime-verification.md) is the runtime pattern that closes the gap between AP2's static guarantees and live execution.
