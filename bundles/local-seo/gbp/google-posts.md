---
type: Playbook
title: Google Posts
description: Update, Offer and Event posts on a Business Profile — mechanics, cadence, post view reporting, advanced tactics, and the visibility evidence.
tags: [local-seo, gbp, posts, content]
generated: { by: iris/2026-W48, at: 2026-11-29T00:00:00Z }
verified:  { by: anthropic/claude-opus-5-5, at: 2026-12-03T00:00:00Z }
status: stable
stale_after: 2027-01-03
sources:
  - id: google-create-and-manage-posts-on
    resource: https://support.google.com/business/answer/7342169
    title: Google — Create and manage posts on your Business Profile (accessed 2026-11-28)
  - id: google-maps-merchant-advertising
    resource: /references/google-review-policy.md
    title: Google Maps — Advertising and solicitation
  - id: google-posts-content-policy
    resource: https://support.google.com/business/answer/7213077
    title: Google — Business Profile photos, videos & posts content policy (Posts including contact information; accessed 2026-11-28)
  - id: google-posts-content-policy-archive-2026-08-31
    resource: https://web.archive.org/web/20260831185738/https://support.google.com/business/answer/7213077
    title: Internet Archive — capture of Google's posts content policy on 31 August 2026 (accessed 2026-11-16)
  - id: uberall-crate-barrel-case-study-accessed
    resource: https://uberall.com/en-us/customers/how-crate-barrel-grew-google-visibility-by-31-while-saving-time
    title: Uberall — Crate & Barrel case study (accessed 2026-11-16)
    last_modified: 2026-04-19
  - id: google-gbp-playbook-2026-official
    resource: https://services.google.com/fh/files/helpcenter/1_official_gbp_best_practices_playbook_2026.pdf
    title: Google — How Businesses Can Make the Most of Google, GBP best practices playbook, 2026 edition (PDF; accessed 2026-11-16)
  - id: google-gbp-bulletin-2026-09-10
    resource: https://support.google.com/business/thread/466498475?hl=en
    title: Google Small Business Bulletin — Track your Google Post views (Google Business Profile Community announcement by a named Google employee, posted 10 September 2026; accessed 2026-11-29)
---

Posts are the publishing surface of a [Google Business Profile](/gbp/google-business-profile.md): short, dated announcements that appear on the profile itself. On mobile Search and Maps they show in the **Updates** (or Overview) tab; on desktop they show in the **"From the owner"** section. Posts without a date range are archived after six months.[^google-create-and-manage-posts-on]

# The three post types

| Type | Required | Optional | Notes |
|------|----------|----------|-------|
| **Update** | None stated by Google | Description, photo, video, action button with a link (book, order, learn more) | The general-purpose type. |
| **Offer** | Title, dates and time | Description, photo/video, coupon code, link, terms | Gets a "View Offer" button automatically. |
| **Event** | Title, start/end dates and times | Description, photo/video, action button | Without times, the event shows as lasting 24 hours on the event dates. |

Content rules worth knowing before drafting: contact details in post text are subject to Google's verification rule (see below), and the usual content policies apply (no misspellings-as-style, explicit material, or product-level content for regulated goods such as alcohol or tobacco).

# Publishing promotions across a network

Google's [merchant advertising policy](/references/google-review-policy.md#merchant-advertising-and-solicitation) explicitly prohibits promotional or commercial copy containing time-bound promotions, pricing or direct calls to action in the listing. Promotional Offers and Updates are permitted in Posts where eligible. The listing rule applies to promotional copy. Keep legitimate prices in supported structured fields such as menus and services where those fields allow them. Google specifies no market limitation for this wording.[^google-maps-merchant-advertising]

* **Audit:** Compare the headquarters template and branch or franchise overrides with the live listings. Flag sale prices, expiry dates and commands such as “book today” in permanent copy. Check recent Posts for business relevance, verifiable contact details and the correct destination for each branch.
* **Training and SOP:** Keep permanent listing templates factual. Route eligible campaigns through Posts. Before a bulk publish, confirm which locations are taking part, the local dates and whether the landing page serves that branch. Use the post's action button with the relevant business destination, or **Call now** with the verified profile number. The dedicated Posts policy bars hotel Offers and Posts that mention or link to deals, promotions, special offers or discounts.[^google-posts-content-policy]
* **Client advice:** Remove seasonal sales copy from permanent fields. Publish eligible campaign copy as dated Posts for participating locations and give customers the correct local landing page.

# Contact information in posts

Google's posts content policy treats contact details in post text as a verification question rather than a flat prohibition. As accessed on 27 September 2026 and reconfirmed on 16 November 2026, the policy section headed "Posts including contact information" reads:

> "To avoid fraud or abuse, we may remove posts with unverified contact information. This includes phone numbers, email addresses, and social media handles. Alternatively, attach a Call now button to your post. This uses your verified Business Profile phone number so customers can contact you."

The companion page adds the rejection framing: "**Important:** Posts that include a phone number in the post description might get rejected if they cannot be verified as being connected to the business on which they are posted."

An archived copy of the same policy page captured on 31 August 2026 carried a differently titled section and a categorical rule:[^google-posts-content-policy-archive-2026-08-31]

> "**Avoid \"phone stuffing\"**
> To avoid the risk of abuse, we do not allow your post content to include a phone number. Instead, you can attach a \"Call now\" button to your post that uses your verified Business Profile phone number."

Two things changed. The rule became conditional on verification rather than absolute — Google now says it *may* remove posts with unverified contact information — and the named scope widened from phone numbers to phone numbers, email addresses **and** social media handles. The documented route for a phone-based call to action is unchanged: the **Call now** button, which uses the verified profile number.

Practically: keep phone numbers, email addresses and social handles out of post descriptions, and route contact through the post's action button and the profile's own verified fields. Google published no effective date or changelog entry for this edit, and states no visibility effect either way.

# Cadence

Google's posts help page and posts content policy set no required frequency.[^google-create-and-manage-posts-on][^google-posts-content-policy] Google's 2026 Business Profile best-practices playbook does make a recommendation: its Google Posts best practices list "Post at least once a week".[^google-gbp-playbook-2026-official] Read the two together as **weekly is Google's recommended cadence, not a rule**: nothing in either document penalises posting less often, and neither states a ranking effect for posting more. The multi-location case study below runs a weekly planning cycle,[^uberall-crate-barrel-case-study-accessed] and the post editor can repeat a post weekly, monthly or on a custom schedule.[^google-create-and-manage-posts-on] Tie the calendar to real events: offers to actual promotions, events to actual dates, updates to genuine news.

# Advanced tactics

* **Tag every action-button link with UTM parameters** so post traffic and conversions are attributable in analytics — otherwise post clicks blend into direct/organic and the programme can't defend its cost.
* **Use Offer and Event types when they apply** rather than defaulting to Updates: the automatic "View Offer" button and the date-scoped display are free structure.
* **Plan from the promotions calendar, not ad hoc.** The published case study team reviews the week's planned events every Monday and drafts the week's posts in one sitting.
* **Multi-location: centralise drafting, localise details.** Posts can be drafted centrally and varied per location; AI-assisted drafting under human approval is covered in [HITL GBP management](/agentic/hitl-gbp-management.md).

# Post view reporting

Google added post-level view reporting to the Business Profile dashboard, announced in the September 2026 Small Business Bulletin. Google describes it as "Google Posts Reporting directly inside your Google Business Profile dashboard", where an owner can "see exactly how many times local customers viewed your posts".[^google-gbp-bulletin-2026-09-10]

The bulletin lists three things that are tracked:[^google-gbp-bulletin-2026-09-10]

* **A rolling 18-month window** — performance metrics for posts published over the past 18 months.
* **All post types** — views counted across regular updates, special offers and events.
* **Aggregated across surfaces** — views from customers discovering the business on both Google Search and Google Maps are combined into one figure.

The dashboard route is **Posts → the view count on each post card**. Google's own note records both limits that matter for planning: the feature is "currently rolling out globally" and is "not yet available in the API".[^google-gbp-bulletin-2026-09-10]

Read the number as a reach signal and nothing more. Google calls it "views"; the bulletin reports no separate click, action-button or unique-viewer figures, so a view cannot be attributed to a call, a booking or a sale. It is also, at present, a single Google-authored statement: no Help Center page independently states the 18-month window or the Search-plus-Maps aggregation, so both should be treated as Google's announcement rather than as documented help-centre behaviour. No ranking or visibility effect is claimed in either direction, and none is implied here.

# What posts do for visibility

Google does not document any direct ranking boost from posting. The honest case for posts is: they occupy profile real estate with fresh, owner-controlled content; and they carry action buttons that link to a booking, order or information page. The strongest public quantified result is a vendor-published case study of a 161-location home-retail brand (US/Canada) that layered weekly posts into centralised profile management and reported **+31% Google Maps views and +6% Google Search views, 2024 versus 2023**, alongside a 95% profile-completeness rate — a correlation from one programme, not a controlled experiment, so treat it as directional.
