---
type: Report
title: Maps grounding verification report — 2026-12-06
description: Claim-by-claim review of the Maps grounding concept and reference pages after Maps Grounding Lite was renamed Maps Experience agent tools and launched as generally available, against Google's live developer documentation and the 3 December 2026 launch post.
tags: [governance, verification, maps, agentic, maintenance]
generated: { by: iris/2026-W49, at: 2026-12-06T00:00:00Z }
status: draft
sources:
  - id: google-maps-platform-maps-experience-agent-tools
    resource: https://developers.google.com/maps/ai/maps-experience-agent-tools
    title: Google Maps Platform — Maps Experience agent tools (accessed 2026-12-06)
  - id: google-maps-platform-agent-tools-launch
    resource: https://mapsplatform.google.com/resources/blog/introducing-maps-experience-agent-tools-build-ai-experiences-with-real-world-context
    title: Google Maps Platform Blog — Introducing Maps Experience agent tools, 3 December 2026 (accessed 2026-12-06)
  - id: google-cloud-grounding-with-google-maps
    resource: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/grounding/grounding-with-google-maps
    title: Google Cloud — Grounding with Google Maps (accessed 2026-12-06)
---

[Grounding with Google Maps](/agentic/grounding-google-maps.md) and its reference page described a product called Maps Grounding Lite, verified on 2026-11-16. Google renamed the product and announced general availability on 2026-12-03, so the pages were reopened rather than rolled forward. Every source behind both pages was fetched live on 2026-12-06 and each claim was matched against it. The Places API AI summaries section was not re-verified this pass and is carried unchanged.

# Results

| Claim on the page | Source says | Outcome |
|---|---|---|
| The Maps Platform MCP service is now named Maps Experience agent tools | "Maps Experience agent tools (formerly Maps Grounding Lite) is a Google Maps Platform service with Model Context Protocol (MCP) and REST support"[^google-maps-platform-maps-experience-agent-tools] | **Renamed** — the old name was live on 2026-11-16 and is now only the former name |
| Google announced it as generally available on 3 December 2026 | "Now generally available, Maps Experience agent tools lets your agents draw on information from 300M+ places, insights from user reviews, ETAs based on live traffic, environmental conditions like weather, air quality, and pollen"[^google-maps-platform-agent-tools-launch]; post dated December 3, 2026 | **Added**; the page previously carried no launch status and the earlier notes called the product experimental |
| The service exposes place search, weather, routes and a resolution API | Now five documented tools: search places, search along route, lookup weather (weather, air quality, pollen), compute routes, and resolve_names / resolve_maps_urls[^google-maps-platform-maps-experience-agent-tools] | **Corrected** — the earlier tool list was incomplete after the rename |
| The service does not provide real-time traffic or step-by-step routing | Live traffic now informs Pro-tier `compute_routes` durations ("accounts for live traffic … with `ROUTING_PREFERENCE_TRAFFIC_AWARE_OPTIMAL`")[^google-maps-platform-maps-experience-agent-tools]; no directions or navigation tool is documented at either SKU | **Corrected for live traffic only** — the step-by-step and navigation exclusion is retained in both pages |
| Two SKUs, Essentials and Pro | "Every request is billed under Essentials unless it uses a Pro option"; Pro adds route search, extended place details, 10 places per search, traffic-aware routing, pollen and air-quality history[^google-maps-platform-maps-experience-agent-tools] | **Added** |
| `search_along_route` is always billed under Pro, and its agentic data visualisation token is the Preview-labelled piece | "Every `search_along_route` request is billed under the Pro SKU"; the "(Preview)" annotation in the tool description attaches to the agentic data visualization token, and the comparison table carries it on the Places UI Kit visualisation row[^google-maps-platform-maps-experience-agent-tools] | **Added, after a reviewer challenge** — the first draft labelled the whole tool Preview; the qualifier belongs to the token |
| Resolution API requests are free | "All requests are billed under the Places API Text Search (Essentials) (IDs Only) SKU at no charge"[^google-maps-platform-maps-experience-agent-tools] | **Added** |
| Full grounding draws on more than 250 million places | Unchanged on the Google Cloud page[^google-cloud-grounding-with-google-maps], while the launch post claims 300M+ places[^google-maps-platform-agent-tools-launch] | **Kept, with the discrepancy stated** on both pages rather than silently resolved |

No claim was wrong at the time it was verified; the product changed. The corrections are name, launch status, tool inventory, the live-traffic limit and the billing split.

# Notes

* **Freshness tier.** Product names, rollout status and billing options are volatile under [the maintenance policy](/maintenance.md), so `stale_after` moved to 2027-01-06 (monthly) on both pages rather than the six months a durable page would take.
* **Consumer surfaces.** Neither page claims that Ask Maps or any other consumer surface uses these API paths. The launch post describes developer agents only, and that distinction is preserved on both pages.
* **Places API AI summaries** was not part of this pass. Its 16 November 2026 availability statement stands as last verified.

# What a human still needs to check

* **Actor.** `verified` records an agent pass (`iris/2026-W49`). A human reviewer may prefer to re-read the two pages and add a human entry.
* **The 250M versus 300M+ place counts.** Google publishes both figures on different pages. The pages now state the discrepancy rather than choosing one; a reviewer should confirm that framing is acceptable rather than asking for one number.
* **Whether the agentic data visualisation token is still Preview at merge time.** It was Preview on 2026-12-06; the tools themselves carried no Preview label.

# Changes made

* `agentic/grounding-google-maps.md`: Maps Grounding Lite section replaced with Maps Experience agent tools (rename, GA, five tools, Essentials/Pro, the retained no-navigation limit, the token-only Preview label and Pro billing); `verified` added, `stale_after` set to 2027-01-06.
* `references/google-maps-grounding.md`: same rename and capability detail with the quoted launch language; `accessed` moved to 2026-12-06; `verified` added, `stale_after` set to 2027-01-06.
* `references/index.md`: this report listed under Bundle governance.
