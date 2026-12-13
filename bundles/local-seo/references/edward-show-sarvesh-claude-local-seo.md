---
type: Reference
title: "The Edward Show — Sarvesh on Claude Co-work for Local SEO (22-Prompt Stack)"
description: "Sarvesh (Alentra Marketing) shares his 22-prompt Claude Co-work stack for local SEO on The Edward Show, demonstrating how Claude's computer-use capability automates GBP audits, competitor analysis, backlink research, and content strategy."
resource: https://youtu.be/TM0BNUD5uh4
publisher: "External publisher"
published: "2026-05-19"
accessed: 2026-05-19
confidence: medium
scope: "Primary source summary for The Edward Show — Sarvesh on Claude Co-work for Local SEO (22-Prompt Stack)."
tags: [reference, agency, ai-ops, automation, claude, gbp, local-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: edward-show-sarvesh-claude-local-seo
    resource: https://youtu.be/TM0BNUD5uh4
    title: "The Edward Show — Sarvesh on Claude Co-work for Local SEO (22-Prompt Stack)"
---

# The Edward Show — Sarvesh on Claude Co-work for Local SEO (22-Prompt Stack)

Sarvesh (Alentra Marketing, 40-person agency) returns to The Edward Show to share his refined 22-prompt Claude Co-work stack for local SEO. He demonstrates how Claude's computer-use capability automates GBP audits, competitor analysis, backlink research, and content strategy — then gives the entire prompt stack away for free.

## Core Architecture

### Brain-Building (Project Context)

The foundational step. Create a Claude project with a single chat containing full business context: name, address, GBP URL, website, team size, services, locations, competitors, target keywords, USP, and competitor weaknesses. Takes 15-20 minutes to fill once. After this, Claude shifts from giving generic SEO advice to acting as a business-specific SEO strategist.

> "Just doing this exercise right at the start makes the output that comes out of Claude so much better every time."

### GBP Category Audit

Claude opens Google Maps in Chrome, searches target keywords, identifies competitors in the map pack, cross-references primary/secondary categories, and produces a PDF report with recommendations. What would take an experienced SEO 1-2 hours is done in minutes.

### GBP Attributes Audit

Claude visits competitor GBP about pages, extracts every visible attribute (wheelchair accessible, LGBTQ friendly, online estimates, veteran-owned, etc.), highlights gaps vs the client's profile, and provides implementation recommendations. Claude can mark attributes directly if logged into the GBP — though Sarvesh advises against this due to Google anti-spam algorithm concerns.

### Backlink Gap Analysis (via Ahrefs MCP)

Claude connects to Ahrefs via MCP (or Chrome automation), pulls DR tier breakdowns for top-10 ranking competitors, identifies link gaps, flags PBN/spam links, and prioritizes quality link targets. What would take 3-5 hours manually is done in minutes.

### GBP Posting Strategy

Claude analyzes competitor posting frequency, content types, image usage, CTAs — then generates an 8-week posting plan.

### Services Section Optimization

Competitor service keyword analysis → gap identification → description recommendations with target keywords.

### Photo Audit

Claude analyzes competitor photo count, upload frequency, photo types (team shots, job site photos).

## Agency Implementation

- **10+ client accounts** actively using this system at Alentra Marketing
- **Dedicated Mac Mini** running Claude 24/7 — Sarvesh watches it work on a separate monitor like a "24/7 employee"
- **Human-in-the-loop**: Claude does research and generates output; human team implements changes. Sarvesh explicitly avoids giving Claude direct GBP write access due to Google anti-spam algorithm concerns.
- **Also used for**: YouTube titles/video ideas, X/Twitter content — Sarvesh credits Claude for 80% of his social media performance

## Relationship to Existing Wiki

This is a real-world implementation of the [Agent-Assisted GBP Management](/agentic/hitl-gbp-management.md) pattern — using Claude (not a custom-built platform) to execute the human-in-the-loop research/audit workflow at agency scale.

## Key Quotes

- "I could take any local service business to $100,000 a month in 90 days using just Claude Co-work — and that was an understatement."
- "Claude is like a Ferrari but you need to still drive it."
- "I have a separate Mac Mini I bought just for Claude Co-work — it's almost to the point of a 24/7 employee."
