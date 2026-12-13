---
type: Concept
title: "Second-Hand Evidence"
description: "The companion idea to Evidence Optimisation: where Evidence Optimisation asks whether Google can see the proof that you're good, Second-Hand Evidence asks whether Google is being fed duff information about you by someone else."
tags: [aeo, ai-search, concept, evidence, reputation]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: arxivorgabs260920519
    resource: https://arxiv.org/abs/2609.20519
    title: "https://arxiv.org/abs/2609.20519"
---

# Second-Hand Evidence

**Second-hand evidence is what other people say about a business, as opposed to what the business says about itself. AI answer engines read both. When the second-hand version is wrong, the AI repeats it anyway.**

This is the companion idea to [Evidence Optimisation](/local-seo/evidence-optimisation.md). Evidence Optimisation asks *can Google see the proof that you're good?* Second-Hand Evidence asks *is Google being fed duff information about you by someone else?*

## The problem in one story

On 16 September 2026 NVIDIA published a paper about making AI agents cheaper to run. The paper says two things clearly: the method cuts running costs by about a third while making the agent very slightly worse at the job, and — this is the important bit — **if you tune this sort of thing yourself against a small set of tests, you will fool yourself into thinking it worked.**

Within three days:

- A widely-followed LinkedIn account summarised it as **"Build your own harness, folks."** That is close to the opposite of the paper's warning.
- Another account reshared that with **"Incredible read!"** and no checking.
- A blog post ranking on Google for the paper's name was titled **"10x better."** No such number appears anywhere in the paper.

Nobody lied. Each step just compressed the last one a bit further in the direction of a better headline. Chinese whispers — except the whispers are what machines read.

> [!note] What the evidence actually showed
> At the time of writing, primary sources still dominated search results for the paper (the project page, GitHub, arXiv, HuggingFace). The distorted versions existed but had not displaced the real ones. **The distortion is demonstrably forming; whether it wins is an open question.** Measuring that gap is the opportunity, not assuming the outcome.

## Why this matters for a normal business

Swap "paper" for "plumber."

When someone asks ChatGPT or Google's AI about a business, the AI does not only read that business's website. It reads everything else too — reviews, forum threads, directory listings, comparison articles, old blog posts, competitor pages.

Any of that can be wrong. Out-of-date opening hours. A service the business dropped two years ago. A price from an old promotion. A complaint about something that has since been fixed. A comparison article written by a competitor.

The business does not control that layer. It usually does not even read it.

Right now businesses check their rankings and they check their reviews. **Almost nobody checks whether the things being said about them — and repeated back by AI — are actually true.**

## How it differs from neighbouring ideas

| Idea | Question it asks |
|---|---|
| [Evidence Optimisation](/local-seo/evidence-optimisation.md) | Can Google see and verify the proof that we're good? |
| [AI Search Share of Voice](/local-seo/ai-search-local.md) | Do we show up when AI answers customer questions? |
| Review Evidence Audit | Do our own customers' reviews back up the claims we make? |
| **Second-Hand Evidence** | **Is what the wider internet says about us accurate — and is AI repeating the wrong version?** |

The gap is accuracy. [AI Search Share of Voice](/local-seo/ai-search-local.md) measures whether a business appears and how often it is mentioned. It has no component for whether the *content* of the mention is true.

## The practical check

A repeatable, low-tech audit:

1. Write ten real customer questions — the ones that actually come in by phone, form, or review.
2. Ask them to ChatGPT, Google's AI answers, and Perplexity.
3. Record exactly what each says about the business.
4. Mark every statement as **true**, **out of date**, or **wrong**.
5. For each wrong one, find where it came from.
6. Fix it at the source: update the listing, correct the directory, publish the accurate version on a page that outranks the bad one, reply to the review.

The deliverable is not a score. It is a short list of specific false statements, where each came from, and what to do about it. That is Digital PR with a target rather than a spray.

## Why it is a credible pitch

Google Search Central's 2026-05-15 guidance (via John Mueller) publicly dismisses most vendor "AEO/GEO" toolkits and insists the real discipline is closer to classical [Local SEO](/local-seo/index.md). Any pitch framed as an AI ranking trick lands in the bucket Google has already rubbished.

This one survives that test, because it is not a trick. It argues that accurate, well-evidenced primary sources should outrank distorted second-hand commentary — which is exactly what Google says it wants. Framed as *making sure the AI has its facts straight about you*, it pushes with Google's stated position rather than against it.

It also generates its own [E-E-A-T](/seo/eeat.md) signal: publicly checking a primary source demonstrates the competence being sold.

## Practical note

Both Reddit and LinkedIn refuse Firecrawl. Use `last30days` and direct fetches with a browser user-agent for those sources.
