---
type: Reference
title: "OpenSEO"
description: "OpenSEO (every-app/open-seo, openseo.so) is an open-source, MIT-licensed SEO tool positioned as a pay-as-you-go alternative to Semrush and Ahrefs."
resource: https://github.com/open-seo-project/openseo
publisher: "Open-source project"
published: "2026-09-26"
accessed: 2026-09-27
confidence: medium
scope: "Primary source summary for OpenSEO."
tags: [reference, agent-skills, entitytool, mcp, open-source, seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: openseo
    resource: https://github.com/open-seo-project/openseo
    title: "OpenSEO"
---

# OpenSEO

OpenSEO ([every-app/open-seo](https://github.com/every-app/open-seo),
[openseo.so](https://openseo.so)) is an open-source, MIT-licensed SEO tool
positioned as a pay-as-you-go alternative to Semrush and Ahrefs. It ships an
MCP server and reusable Agent Skills so agents such as Claude Code, OpenClaw,
or Hermes can run SEO workflows directly, and it is self-hostable (Docker or
Cloudflare) with a bring-your-own [DataForSEO](/references/dataforseo.md) API key rather than a bundled
data subscription. **21,130 GitHub stars and 2,704 forks** (repo created 2026-02-27;
last push 2026-09-20; both read 2026-09-26).

## Main Workflows

- Keyword research
- Rank tracking
- Competitor insights
- Backlink analysis
- Site audits
- AI visibility

## Commercial Model

- **Self-hosted:** free software; pay DataForSEO directly for data.
- **Hosted:** free tier plus a $10/month paid tier that adds a 28% surcharge
  over raw DataForSEO cost.
- No subscription is required to use the core tool if self-hosting.

## Growth and Distribution (as of 2026-09-26)

A 30-day research set is filed at
OpenSEO Growth Signals. Headlines:

- **Roughly 1.6k stars by late April 2026, then ~17k more in twelve weeks**, with
  about 6k inside a three-week September window. Star velocity is quoted as the
  marketing claim itself by creators and third-party accounts.
- **Hacker News contributed nothing measurable** - the best OpenSEO submission
  found scored 2 points while unrelated open-source projects the same week scored
  400-600.
- **Creator-led install videos carried visibility**, all framed against an
  incumbent's invoice ("I Cancelled My $455/Month Semrush Subscription"; a
  comparison video at 22,422 views).
- **Agent surfaces are the wedge**: MCP server plus Agent Skills for Claude Code,
  OpenClaw and Hermes, listed in MCP directories and aggregator catalogues that
  published pages for it at no cost to the project.
- **Its local rank grid already ships as an MCP tool, charged per point with a
  3x3 default.**

## Why It Matters

OpenSEO is a general-purpose, agent-native SEO suite built on an MCP server plus
open-source components, but scoped to broad
keyword/rank/backlink/audit workflows (a Semrush/Ahrefs replacement) rather
than Google Business Profile / local-visibility operations. Its
bring-your-own-API-key, self-hostable, low-margin-hosted pricing model is a
useful external reference point for evaluating open-source and commercial
strategy in the same space.

## Contribution Policy

OpenSEO **does not merge outside pull requests** ("AI & Security", per
`docs/CONTRIBUTING.md` at `0ffff93`, read 2026-09-27). Clear issues written
with its `/simple-issue-description` skill are the preferred contribution;
a PR or demo video helps only as proof of concept for an issue. The
maintainer welcomes forks and hopes to revisit the policy in about six
months. Any plan to "contribute upstream" means issues plus demos, not
merged code.
