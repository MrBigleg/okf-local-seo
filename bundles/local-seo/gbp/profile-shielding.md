---
type: Playbook
title: Profile Shielding
description: Review notified suggestions within four days and monitor Google-applied updates across Business Profiles.
tags: [local-seo, gbp, monitoring, api]
generated: { by: openai/gpt-6, at: 2026-12-08T02:34:53Z }
status: stable
stale_after: 2027-01-05
sources:
  - id: google-manage-google-updates
    resource: /references/google-manage-google-updates.md
    title: Google — Manage Google Updates and suggested-edit notices
  - id: google-understand-what-happens-to-your
    resource: https://support.google.com/business/answer/3038311
    title: Google — Understand what happens to your Business Profile edits
  - id: google-business-profile-apis-locations-patch
    resource: /references/google-locations-patch.md
    title: Google Business Profile APIs — locations.patch
  - id: google-gbp-api-edit-status
    resource: /references/google-gbp-api-edit-status.md
    title: Google Business Profile APIs — Check edit status
  - id: google-gbp-api-notifications
    resource: /references/google-gbp-api-notifications.md
    title: Google Business Profile APIs — Notification topic ownership
---

A [Google Business Profile](/gbp/google-business-profile.md) is not solely owner-authored. Google updates profiles from other sources — user suggestions and reports among them — to keep customer-facing information current. Google may notify the profile team while some suggestions are still awaiting publication. Other Google updates may already be live when the team sees them. "Profile shielding" is the generic operational pattern for catching these changes quickly and re-asserting the canonical data. It is written here product-neutrally: any scheduler, any alerting channel, any data store.

The risk being managed: a category, hours or address change you didn't make silently degrades [relevance](/local-seo/gbp-signals.md), misdirects customers, or (address changes) undermines [NAP consistency](/local-seo/nap-citations.md).

# Review notified suggestions across locations

Google gives teams **four days from notification** to accept or reject a suggested edit that requires review. Google may publish a suggestion after the window if public information supports it. Some policy-related edits can go live without prior review. See [Google's Help and dated source notes](/references/google-manage-google-updates.md#four-days-for-certain-notified-suggestions).[^google-manage-google-updates]

* **Audit:** For each branch, record the profile ID, monitored Google account or inbox, and the person responsible for decisions. Sample both email and in-product alerts. Compare the suggested value with branch-approved records, the website and the current public listing.
* **Training and SOP:** Check the monitored inbox and profile notifications daily, with weekend and holiday cover. Log the notification time and assign the case to the person who can confirm the correct name, category, address or hours. Accept or reject the suggestion in its live review prompt where offered. Keep the decision and evidence, then recheck Search and Maps.
* **Client advice:** Confirm who acts for each location and agree a way to confirm core profile details quickly. Google may apply some edits without notice, so continue checking the public listing and correct inaccurate source information. Keep automatic alerts and human-approved profile edits distinct. Google's API policy prohibits automatic reversions.[^google-manage-google-updates]

# The pattern: detect → diff → decide → re-assert

Google's Business Profile API documents the mechanics end-to-end ("Manage Google Updates", accessed 2026-12-05):

1. **Detect** — poll the locations you manage and check the **`metadata.hasGoogleUpdated`** flag. `true` means Google's serving version differs from your submitted version and needs review. This flag is the programmatic equivalent of the pending-updates alert in the profile editor.
2. **Diff** — call **`locations.getGoogleUpdated`** for the flagged location. The response carries a **`diffMask`** listing exactly which fields Google's serving data changed (action needed), and a `pendingMask` for fields you submitted that are still in review (no action needed — don't fight your own pending edits).
3. **Decide** — route the diff to a human with the canonical value alongside Google's value. Some Google updates are correct (a real hours change reported by the public); auto-reverting everything re-breaks those. This is a [human-in-the-loop](/agentic/hitl-gbp-management.md) decision point.
4. **Re-assert or accept** — both are the same API call: **`locations.patch`** with an `updateMask` scoped to the disputed fields. To accept, patch in Google's new value; to reject, patch your original value back, which re-submits it through Google's normal review. After a successful patch, `hasGoogleUpdated` clears.

# Training and audit checks for API-managed networks

Google's [2 November 2026 edit status release](/references/google-gbp-api-edit-status.md) gives authorised API partners a way to distinguish a pending edit, a policy rejection and a Google-sourced change across locations.

* **Audit the edit:** When a location's submitted value differs from the live value, record the location ID, field or attribute, both values, latest stage, source, timestamp and any rejection reason. Use `locations.getExtended` for location fields and `locations.attributes.getExtended` for attributes where the integration supports `v1alpha`.
* **Train the support team:** Leave pending edits queued. For rejections, check the named reason and the underlying policy or account restriction before resubmitting. If a client disputes the decision, use the [applicable appeal route](/references/google-gbp-appeals.md). Route a Google-updated value to the person responsible for the canonical location record.
* **Advise clients:** Report whether a change is live, pending or rejected. For a rejected change, explain the policy or evidence issue and who needs to act. Teams without the alpha integration can compare the profile editor status with the public listing.

## Notifications API cut-off on 15 December 2026

Google will pause delivery to unverified Pub/Sub topics from **15 December 2026**. Its [4 December security notice](/references/google-gbp-api-notifications.md#existing-notification-settings-must-be-re-saved-before-15-december) requires partners to re-save existing account settings before the cut-off.[^google-gbp-api-notifications]

* **Audit notification setup:** Inventory each Business Profile account using the API, its OAuth client project, Pub/Sub topic and subscriber project. Record the latest re-save result, the owner of the fix and which branches rely on the alerts. Include accounts with apparently matching projects.
* **Update the integration runbook:** Re-save each account's `pubsubTopic` with `accounts.updateNotificationSetting` and `updateMask=pubsubTopic`, using credentials from the project owning the topic. Record `200 OK` as verification. If Google returns `PUBSUB_TOPIC_NOT_IN_CALLER_PROJECT`, provision the topic in the OAuth project and start the new consumer before switching accounts. Check that the configured events reach the new subscription and drain the old one before retiring it.
* **Advise clients:** Confirm who owns re-verification with the agency, franchise HQ or software vendor. Warn operations teams that API-backed alerts can pause after the cut-off. Where delivery is unconfirmed, use the native Business Profile views relevant to the alerts until the integration team confirms end-to-end delivery.

# Operational notes

* **Keep a canonical record.** Reversion requires a trusted copy of every field's correct value, versioned and dated, outside the profile itself. The [audit checklist](/maps/gbp-profile-audit.md) fields are the natural schema.
* **Patch narrowly.** Always use the tightest `updateMask` that covers the disputed fields — a broad patch can overwrite unrelated pending changes.
* **Expect review latency.** Owner edits are themselves reviewed — Google says edits "usually take up to 10 minutes to review, but sometimes it can take up to 30 days" — so a re-asserted value is not instantly live, and repeated rapid flip-flopping of high-trust fields (name, address, category) invites scrutiny.
* **Alert on the fields that hurt most.** Primary category, name, address, phone, website and hours deserve immediate alerts; attribute-level drift can batch into a daily digest.
* **Non-API fallback.** Check the Edit profile section for Google updates, compare with the branch record, and act in the editor. Use the daily notification checks above for suggested edits awaiting a response.
