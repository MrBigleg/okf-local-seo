---
type: Concept
title: "Zero-Trust Runtime Verification"
description: "Zero-Trust Runtime Verification (ZTRV) is the source's security gateway pattern for agentic payment flows, checking whether a mandate is being used once, in the correct context, by the expected agent, for the expected task and merchant."
tags: [ai-agents, payments, security]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: agentic-commerce-protocols
    resource: /references/agentic-commerce-protocols.md
    title: "Agent Payments Protocol"
  - id: arxivorgabs251217363
    resource: https://arxiv.org/abs/2512.17363
    title: "https://arxiv.org/abs/2512.17363"
---

# Zero-Trust Runtime Verification

Zero-Trust Runtime Verification (ZTRV) is the source's security gateway pattern for agentic payment flows. It checks whether a mandate is being used once, in the correct context, by the expected agent, for the expected task and merchant.

## Threat Addressed

ZTRV exists because AP2's static cryptographic guarantees do not cover *asynchronous* agent execution — automated retries, race conditions, and complex orchestration. It targets two replay classes:

- **Same-Context Replay (temporal violation):** a valid mandate resubmitted multiple times within its validity window — caused by aggressive agent retry loops, race conditions, or an attacker harvesting observability logs.
- **Cross-Context Replay (spatial / context-binding failure):** a valid mandate intended for one task or merchant maliciously redirected and consumed in a different context.

ZTRV acts as a mediation gateway enforcing consume-once, context-aware semantics:

- **Context-aware binding** — the verifier reconstructs `H_ctx = SHA256(task.id ‖ agent.id ‖ merchant.id ‖ scope)` on each request and rejects it if `H_ctx` does not match the `H_signed` embedded in the mandate signature. This defeats cross-context replay.
- **Dynamic consume-once nonce registry** — a sliding-window structure; each mandate carries a unique nonce checked via an **atomic check-and-set**, accepted exactly once within its TTL. This defeats same-context replay.
- **Sliding expiration windows** keep credentials short-lived; **gateway enforcement** rejects failures before payment or merchant execution.

### Measured results

In simulated high-concurrency tests, baseline AP2 verification caught **0%** of these runtime attacks; ZTRV achieved a **100% interception rate** against both replay classes with a **0% false-positive rate**, holding ~**3.8 ms** verification latency at **10,000 transactions/sec**. Source: *"Zero-Trust Runtime Verification for Agentic Payment Protocols"* — [arxiv.org/abs/2512.17363](https://arxiv.org/abs/2512.17363).

## Wiki Significance

This adds the security counterpart to [Agentic Commerce](/agentic/agentic-commerce.md). It is not enough for a local business to expose inventory and ordering endpoints. The transaction path must prove that the agent is authorized, the user intent is intact, and the current execution matches the mandate.
