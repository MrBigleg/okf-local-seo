---
type: Reference
title: "How to extend a multi-site indexing monitoring system to compare Google-selected and user-selected canonical urls"
description: "Published by GSQi. Author Glenn Gabe, 2022-03-16. Fetched live."
resource: https://www.gsqi.com/marketing-blog/how-to-extend-indexing-monitoring-system-check-canonical-urls
publisher: "Glenn Gabe"
published: "2022-03-16"
accessed: 2026-09-17
confidence: high
scope: "Primary source summary for How to extend a multi-site indexing monitoring system to compare Google-selected and user-selected canonical urls."
tags: [reference, api, canonicalisation, indexing, seo, source, technical-seo]
generated: { by: google/gemini-4, at: 2026-12-12T00:00:00Z }
status: draft
sources:
  - id: gsqi-extend-indexing-monitoring-canonicals-2022-03-16
    resource: https://www.gsqi.com/marketing-blog/how-to-extend-indexing-monitoring-system-check-canonical-urls
    title: "How to extend a multi-site indexing monitoring system to compare Google-selected and user-selected canonical urls"
---

# How to extend a multi-site indexing monitoring system to compare Google-selected and user-selected canonical urls

Published by **GSQi**. Author **Glenn Gabe**, 2022-03-16. Fetched live.

Companion to [sel-multi-site-indexing-monitoring-system-2022-02-10](/references/sel-multi-site-indexing-monitoring-system-2022-02-10.md) — it assumes that system exists and adds one step to it.

## The API fields this adds

> [!key-insight] Two canonical fields, not one
> The URL Inspection API returns **both**:
> - `indexStatusResult/userCanonical` — the canonical the site declared
> - `indexStatusResult/googleCanonical` — the canonical Google selected
>
> Comparing them detects the case where Google has overridden your canonical.

These are real field paths from the article, not paraphrase — the formula he publishes is:

```
=if([indexStatusResult/googleCanonical]=[indexStatusResult/userCanonical],”No”,”Yes”)
```

## Why a mismatch matters

- `rel canonical` is **a hint, not a directive** — Google can ignore it and choose differently.
- A URL that Google canonicalises to another **will not be indexed and will not rank**.
- So a mismatch is not automatically a defect — but it explains a non-indexed URL, and should be investigated rather than assumed benign.

This links the technique to the [deindexing](/seo/pdf-deindexing-2026.md) question directly: "not indexed" and "canonicalised elsewhere" are different causes with the same symptom.

## The accuracy caveat — read this before trusting any of it

> [!warning] The system is only as accurate as Google's data
> Gabe's own warning, in full:
>
> *"The system is only as good (and accurate) as Google's URL inspection system… I've seen that be off sometimes during my testing. For example, it might say a url is indexed, when it's not (or vice versa). So just keep in mind that the system isn't foolproof… it can be inaccurate sometimes."*

This is a first-hand accuracy claim about the URL Inspection API from the author of the tutorial, and it applies to the [Bulk Indexing Audit](/seo/bulk-indexing-audit.md) template as a whole — not just the canonical step.

**Consequences for how to describe this technique:**

- Index status from this API is **evidence, not ground truth**. Do not present it as authoritative.
- A single surprising result should be spot-checked in the GSC UI before acting on it.
- A tool built on it should not promise accuracy the API does not deliver. This compounds the honesty caveat already recorded about ranking versus map visibility ([Mapcore](/local-seo/mapcore.md)).

## Operational details

- Adding the step to an existing macro: use the **Step** button to run the macro to just after the "Index Inspection" step, add a **Formula** column, then continue.
- The step button runs **only the macro shown in the task pane** — other macros need the same edit applied separately.
- The formula is copy-pasteable between macros, which is how the multi-property system stays manageable.
