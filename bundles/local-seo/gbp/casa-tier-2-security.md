---
type: Concept
title: "CASA Tier 2 Security Assessment"
description: "How sensitive-scope OAuth verification and restricted-data security assessments apply to Business Profile integrations."
tags: [ai-ops, compliance, gbp, security]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: google-gbp-oauth
    resource: https://developers.google.com/my-business/content/implement-oauth
    title: "Google Business Profile APIs — Implement OAuth"
  - id: google-sensitive-scope-verification
    resource: https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification
    title: "Google — Sensitive scope verification"
  - id: google-restricted-scope-verification
    resource: https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification
    title: "Google — Restricted scope verification"
  - id: ada-casa-assurance-levels
    resource: https://appdefensealliance.dev/casa/casa-tiering
    title: "App Defense Alliance — CASA assurance levels"
---

# CASA Tier 2 Security Assessment

Google documents `https://www.googleapis.com/auth/business.manage` as the current OAuth scope for managing a [Google Business Profile](/gbp/google-business-profile.md) through its APIs. Google classifies scopes in the Cloud Console under **Google Auth Platform → Data Access**. Sensitive scopes go through Google's OAuth verification unless an exception applies. Requesting a sensitive scope alone does not trigger CASA.

Google uses the Cloud Application Security Assessment (CASA) framework for apps that access restricted-scope data from or through a third-party server. When that requirement applies, use a Google-approved assessor and plan for reassessment at least every 12 months from approval. Follow Google's assessment notice for the assigned level and due date. At Tier 2, an authorised lab tests and validates the application, its deployment infrastructure and applicable data storage. Costs and timelines depend on the assessor and the scope of work.

For an agency or chain integration, record the OAuth project's requested scopes, their Cloud Console classifications and how the app handles the data. Allow time for the applicable OAuth verification. Budget for a lab assessment only when the integration's restricted-data access or Google's instructions require one.

## Sources

- [Google Business Profile OAuth implementation](https://developers.google.com/my-business/content/implement-oauth)
- [Google's sensitive scope verification process](https://developers.google.com/identity/protocols/oauth2/production-readiness/sensitive-scope-verification)
- [Google's restricted scope and security assessment requirements](https://developers.google.com/identity/protocols/oauth2/production-readiness/restricted-scope-verification)
- [App Defense Alliance CASA assurance levels](https://appdefensealliance.dev/casa/casa-tiering)
