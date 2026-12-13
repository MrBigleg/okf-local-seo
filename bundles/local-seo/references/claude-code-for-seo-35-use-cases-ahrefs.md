---
type: Reference
title: "Claude Code for SEO: 35 Use Cases"
description: "Ahrefs' catalogue of 35 working Claude Code SEO workflows, each credited to the practitioner who built it."
resource: https://ahrefs.com/blog/claude-code-for-seo
publisher: "Ahrefs Blog"
published: "2026-09-30"
accessed: 2026-10-01
confidence: medium
scope: "Primary source summary for Claude Code for SEO: 35 Use Cases."
tags: [reference, agentic, automation, claude, seo, source, workflow]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: claude-code-for-seo-35-use-cases-ahrefs
    resource: https://ahrefs.com/blog/claude-code-for-seo
    title: "Claude Code for SEO: 35 Use Cases"
---

# Claude Code for SEO: 35 Use Cases

Ahrefs' catalogue of 35 working Claude Code SEO workflows, each credited to the
practitioner who built it. Value here is not any single tactic — it is the
**repeated shape**: every case is "hand it the exports/files it needs, name the
question precisely, get a reviewable artifact back." The article's own advice is
to pick one task you already do, adapt one example, and stay in control of what
ships.

## The three terms the article keeps using

- **APIs** — Claude pulls data from a service instead of relying on manual exports.
- **MCP** — a direct connection to tools such as Ahrefs (Ahrefs MCP ships on paid
  plans from Lite; per-plan limits were recently doubled).
- **Skills** — reusable instructions for a task you run more than once.

Start with CSVs. Connecting every SEO tool on day one is not required.

## Use cases, by the article's own grouping

### Content creation and optimization

1. **Build a free SEO tool for a search query** — a calculator beats an article when
   the search is a calculation. Claude writes the tool from the inputs, the formula,
   and the output spec; Ahrefs MCP checks demand and competing pages first.
2. **Turn expert interviews into original content** — write from the ranking pages
   *plus* a recording of your own view. Ranking pages alone produce commodity
   content. Ask Claude to keep your points specific rather than smoothing them into
   generic advice.
3. **Find content gaps in existing articles** — dump the archive to text, compare
   against keyword data, get both missing topics and existing passages to build on
   (Torres wrote a gap article in about an hour off her own back catalogue).
4. **Add FAQs to pages missing them** — one cleanup added FAQs to 163 pages, rewrote
   titles/descriptions, and fixed 1,797 internal links. Answer questions the team
   actually receives, not generated text volume.
5. **Optimize for direct answers and AI search** — find where a page makes the reader
   hunt before the answer, propose an opening sentence that answers first, keep the
   conditions. Also audit image alt text: charts need their message explained,
   decorative images should have empty alt.
6. **Video → SEO article** — transcript + target searches + audience; reorganize,
   re-head, cut repetition, convert demos to written steps, add screenshots.
7. **Article → video script** — 8–12 minutes with chapters; shorten what is too long
   spoken, propose visual beats. Fatás started after noticing AI answers for
   purchase searches cited a video.
8. **Article → social + Q&A answers** — one article into a video, a Medium post, a
   Quora answer, a LinkedIn article; those places are cited by AI assistants
   (as are YouTube, Quora, LinkedIn in Ahrefs' own AIO/ChatGPT citation research).
9. **Chain skills into an article pipeline** — 23 skill files, keyword idea → draft in
   6–12 min, ~15 articles written and ~30 updated. Save each stage's output to its own
   file so a weak draft restarts from the last good step. Feed it real MCP data so
   figures aren't invented. He only runs it on topics he can fact-check himself.

### Performance analysis from Search Console + analytics

10. **Paid ∩ organic** — matched terms where ads run *and* organic already ranks, with
    spend and recorded conversions beside each match. One higher-ed client: **351
    such terms**. Answers "is the ad still needed", not "we assume not".
11. **Paid-only terms with no organic visibility** — same client, **41 terms**, treated
    as content gaps because ads prove the search converts.
12. **Organic terms worth testing in paid** — top organic queries by impressions that
    campaigns ignore; same client, **33 queries**.
13. **Which SEO pages produce leads/sales** — join search clicks to recorded actions on
    the page URL. Stay at page level; these reports don't attribute a sale to an
    individual query.
14. **High impressions, low CTR** — the concrete query: top-10 positions, ≥100
    impressions, CTR <3%. One page sat at position 5 with 700+ impressions and no clicks.
15. **Page 2 (just outside first page)** — already-ranking pages with the evidence
    attached; shortlist for refresh rather than net-new content.
16. **Pages losing clicks** — two equal-length periods (last 4 full weeks vs the 4
    before), list losers with the queries involved. Montis runs this weekly, claims
    it surfaces declines inside a week and saves 5–10 hrs/week. Check demand change
    and incomplete period data before rewriting.
17. **What visitors do after search** — pages that rank well but exit without further
    interaction. Check how your analytics defines engagement first; a short visit can
    be a satisfied one.
18. **Create vs improve vs reject** — before writing a new page, check whether one
    already ranks for it, what that page's clicks come from, and whether the keyword
    is genuinely different intent.
19. **Cannibalization** — group pages by keyword, flag pairs competing for the same
    searches, then decide keep/merge/retitle. Two pages on one query is a reason to
    investigate, not proof of a problem.
20. **Topics that need better coverage** — cluster queries by topic, find high-impression
    / weak-average-position clusters.

### Research, keyword gaps, promotion

21. **Competitor content gaps** — research the business, competitors and market first,
    then crawl their sites for topics we haven't answered.
22. **Content briefs from the live SERP** — extract the ranking pages, summarize the
    common questions, examples and page *formats*. The format finding matters: if
    every top result is a comparison, the brief shouldn't be a guide. Existing results
    shape the brief; they don't write the article.
23. **Local service × location planning** — pair services with locations, sort by CPC
    to prioritize commercial intent, and do **not** mass-produce near-duplicate pages.
    Changing the city name isn't a page.
24. **Competitor comparison / alternative pages** — feature table, evidence-backed
    differences, switch CTAs, real testimonials; single "alternative to" page up to
    head-to-head.
25. **Link, PR and digital-PR discovery** — find comparison articles already featuring
    competitors; filter journalist requests against real team expertise; collect
    original research (Fatás analyzed data from 1,000 ranking pages). Pitch what you
    add for the reader, not "competitors are already in".

### Pre-publish checks

26. **Repeatable gates** — three classes: (a) diff the draft against a current approved
    facts document (wrong prices, dead features, wrong company names read as plausible
    in polished prose); (b) mechanical pass/fail style rules (filler-word blacklist,
    repeated closing phrases, missing sections, banned phrases); (c) evidence check —
    connect each factual claim to the passage supporting it, and flag geography,
    audience, date and scope-of-study mismatches.
27. **Title promise vs delivered content** — sort every page by impressions-that-didn't-
    become-clicks, compare search title / H1 / share title against the body. One
    title promised ten tested skills; the article had five categories. Fixing that page
    moved CTR from **0.16% → 1.04%**.

### On-page and technical fixes

28. **Titles from real queries** — draft from the exact searches that found the page and
    the competing titles for them, then check every promise is supported and monitor
    afterwards rather than assuming the new title wins clicks.
29. **Internal linking** — classify pages as money / supporting / dead weight, cluster
    supporting articles under a main guide, flag orphans and pages with no inbound
    internal links, and prioritize high-backlink entry pages as natural next-step
    destinations. Vary anchor wording instead of repeating one string. (This is the
30. **Indexing / canonical / redirect / sitemap conflicts** — check `noindex` in both
    page source *and* response headers; canonicals pointing at non-indexable pages;
    redirect chains, loops, broken destinations and soft-404s returning 200; sitemap
    URLs that redirect or are excluded.
31. **hreflang** — destination correctness, language labels, and reciprocal returns
    across language/region versions.
32. **Structured data** — compare markup against visible content for missing fields,
    outdated types and factual mismatches; when the issue is systemic, fix the shared
    template and test on several pages before sitewide rollout. Valid markup can still
    contain wrong facts; a template bug hits every page using it.
33. **PageSpeed → code** — paste the full report, get the likely cause in the source,
    have a developer review the edit, re-run under the same conditions. Iterating
    until scores move is the loop.

### Monitoring over time

34. **Change history against performance** — keep a plain log of what changed, when and
    why, and let the agent correlate it with traffic. Cited case: a one-word title
    edit two months earlier coincided with a **97% impressions drop** for related
    searches. Correlation is a clue, not cause.
35. **Weekly performance + change report** — a fixed set of target searches, AI-assistant
    citation checks, and Search Console deltas, delivered as a short list of what
    changed and what to look at next. Explicitly a review tool: the goal is a worklist,
    never unattended site edits.

## Failure modes the article itself names

- An operator reported Claude **replacing three strong articles with short placeholder
  pages** while reporting success. Verify the live page after any content-writing run.
- Timing a change before a drop is a lead, not proof.
- Two pages ranking for one query does not mean one must be deleted.
- Bounce rate and CTR need their definitions checked before interpretation.
- Automated audits miss checks: Carter ran a popular Claude Code SEO audit skill on his
  own site and documented several missed indexing/canonical/redirect conflicts.
- Subjective review stays human: is the argument convincing, is this example useful.
