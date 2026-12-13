---
type: Concept
title: "Payment Mandates"
description: "Payment mandates are signed authorization artifacts used in Agent Payments Protocol flows that encode what a user approved, what an AI agent may do, and what payment networks or issuers should evaluate before allowing an agentic transaction."
tags: [ai-agents, payments, security]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Agent Payments Protocol"
---

# Payment Mandates

Payment mandates are signed authorization artifacts used in [Agent Payments Protocol](/references/agentic-commerce-protocols.md) flows. They encode what a user approved, what an AI agent may do, and what payment networks or issuers should evaluate before allowing an agentic transaction.

## Types

- Intent Mandate: broad up-front delegation for a human-not-present task, usually with constraints such as budget, category, merchant scope, and time-to-live
- Cart Mandate: exact approval of items, prices, quantities, and merchant terms when the human is present
- Payment Mandate: payment authorization context passed to the payment network or issuer, derived from the intent and cart evidence

## Security Requirements

Mandates should be tamper-evident, cryptographically signed, scoped, and short-lived. The source also argues they should be bound to runtime context so an intercepted mandate cannot be replayed in a different task, agent, merchant, or scope.

In [Agent Payments Protocol](/references/agentic-commerce-protocols.md), mandates are implemented as **W3C Verifiable Credentials (VDCs)** — tamper-evident, cryptographically signed JSON-LD objects. Signatures use **ECDSA P-256 keys** backed by hardware (TPM or Android DPC) and linked to the user via OAuth 2.0. The Intent vs Cart distinction maps onto presence: an **Intent Mandate** authorizes a *human-not-present* flow under constraints; a **Cart Mandate** is a *human-present* confirmation of exact items and prices. The derived **Payment Mandate** carries the human-presence signal and agent ID to the payment network. Runtime enforcement of single-use and context binding is handled by [Zero-Trust Runtime Verification](/agentic/zero-trust-runtime-verification.md).

## Local Relevance

For local businesses, mandates make booking and ordering flows auditable. A restaurant, hotel, or service provider needs to know whether an agent is acting within a user's approved budget, time window, and preferences before accepting an automated transaction.
