---
type: Concept
title: "CASA Tier 2 Security Assessment"
description: "CASA (Cloud Application Security Assessment) is Google's mandatory security review for apps that request sensitive or restricted OAuth scopes. Tier 2 is the assisted-assessment lev."
tags: [ai-ops, compliance, gbp, security]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: googleapiscomauthbusinessmanage
    resource: https://www.googleapis.com/auth/business.manage`
    title: "https://www.googleapis.com/auth/business.manage`"
  - id: developersgooglecomidentityprotocolsoaut
    resource: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
    title: "https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification"
  - id: deepstrikeiobloggoogle-casa-security-ass
    resource: https://deepstrike.io/blog/google-casa-security-assessment-2025
    title: "https://deepstrike.io/blog/google-casa-security-assessment-2025"
  - id: switchlabsdevpostcasa-tier-2-tier-3-secu
    resource: https://www.switchlabs.dev/post/casa-tier-2-tier-3-security-review-providers-pricing-and-the-cheapest-option
    title: "https://www.switchlabs.dev/post/casa-tier-2-tier-3-security-review-providers-pricing-and-the-cheapest-option"
---

# CASA Tier 2 Security Assessment

CASA (Cloud Application Security Assessment) is Google's mandatory security review for apps that request **sensitive or restricted OAuth scopes**. **Tier 2** is the assisted-assessment level required for sensitive scopes — including the `https://www.googleapis.com/auth/business.manage` scope needed for programmatic **write** access to a [Google Business Profile](/gbp/google-business-profile.md).

## What it requires

CASA Tier 2 is based on the **OWASP ASVS** (Application Security Verification Standard). The assessment typically involves:

- **DAST scanning** (dynamic application security testing)
- A **Security Assessment Questionnaire (SAQ)**
- A **video demonstration** of the end-to-end OAuth consent flow
- Conducted by an **authorized lab** — e.g. TAC Security, Leviathan, Bishop Fox

## Cost, timeline, cadence

| Factor | Detail |
| --- | --- |
| Cost | ~**$540 – $1,500+** (lab-dependent) |
| Timeline | **3 – 8 weeks** |
| Re-verification | **Annual** — required to keep the scope |

The `business.manage` scope is what lets a third-party tool publish review replies, posts, and profile reverts on the owner's behalf. CASA Tier 2 is therefore a non-trivial **cost and timeline line item** for any tool that offers a [human-in-the-loop GBP write path](/agentic/hitl-gbp-management.md): it must be budgeted before write features ship, and again every year. It sits alongside the runtime-side controls in the agentic-commerce security stack: [Zero-Trust Runtime Verification](/agentic/zero-trust-runtime-verification.md) and [MAESTRO Threat Modeling](/agentic/maestro-threat-modeling.md) govern *how an agent transacts safely*; CASA governs *whether the app is allowed the credentials in the first place*.

## Sources & Citations

- Sensitive scope verification: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
- CASA assessment overview: https://deepstrike.io/blog/google-casa-security-assessment-2025
- CASA Tier 2/3 providers & pricing: https://www.switchlabs.dev/post/casa-tier-2-tier-3-security-review-providers-pricing-and-the-cheapest-option
