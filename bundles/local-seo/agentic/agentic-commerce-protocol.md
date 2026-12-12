---
type: Concept
title: "Agentic Commerce Protocol (ACP)"
description: "ACP is an open standard for programmatic checkout between buyers, AI agents and businesses. OpenAI was the first AI platform to implement it and Stripe the first compatible payment provider."
tags: [agentic, commerce, protocol]
generated: { by: anthropic/claude-opus-5-5, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Agentic commerce protocols (UCP, AP2, ACP, x402)"
---

# Agentic Commerce Protocol (ACP)

The Agentic Commerce Protocol (ACP) is an open standard for **purchase execution**: programmatic checkout between buyers, their AI agents and businesses. The specification is public at [agenticcommerce.dev](https://www.agenticcommerce.dev/). OpenAI was the first AI platform to implement it and Stripe the first compatible payment provider. See the [protocol reference](/references/agentic-commerce-protocols.md).

## Positioning

- **ACP** is framed around checkout inside chat and agent surfaces, with the merchant remaining the seller of record.
- [Universal Commerce Protocol](/agentic/universal-commerce-protocol.md) is framed around broader merchant capability discovery and commerce operations.
- [Agent Payments Protocol](/agentic/agent-payments-protocol.md) is framed around authorisation, mandates and payment accountability.

## Why it matters

Chat-native checkout compresses discovery, consideration, cart building and payment into one interface. For merchants that raises the importance of clean product data, clear policies and return terms, supported payment methods and accurate fulfilment promises.

## Limitations

ACP is one of several independently governed protocols, and adoption is not universal. Support it when a target channel does, and keep ordinary web checkout as a fallback.
