---
type: Reference
title: Google Business Profile APIs — Notification topic ownership
description: "Google requires matching Cloud projects for OAuth and Pub/Sub, with a 15 December 2026 cut-off for delivery to unverified topics."
resource: https://developers.google.com/my-business/content/notification-setup
publisher: Google for Developers
published: living document
accessed: 2026-12-08
confidence: high
scope: "My Business Notifications API v1, all markets where the integration is used. Applies to new registrations and existing notification settings."
tags: [reference, gbp, api, notifications]
generated: { by: openai/gpt-6, at: 2026-12-08T02:34:53Z }
verified: { by: openai/gpt-6, at: 2026-12-08T02:34:53Z }
status: stable
stale_after: 2027-01-08
sources:
  - id: notification-setup
    resource: https://developers.google.com/my-business/content/notification-setup
    title: Manage real-time notifications
  - id: notification-change-log
    resource: https://developers.google.com/my-business/content/notifications/change-log
    title: Notifications API change log
  - id: cross-project-notifications
    resource: https://developers.google.com/my-business/content/cross-project-notifications
    title: Receive notifications in another Cloud project
  - id: notification-security-update
    resource: https://developers.google.com/my-business/content/latest-updates#2026-12-04
    title: Google Business Profile APIs — 4 December 2026 Pub/Sub topic ownership security update
---

Google's [13 November 2026 changelog](https://developers.google.com/my-business/content/notifications/change-log) added `PUBSUB_TOPIC_NOT_IN_CALLER_PROJECT` for updates where the submitted Pub/Sub topic is outside the Google Cloud project that owns the calling OAuth client. The [setup guide](https://developers.google.com/my-business/content/notification-setup) updated on 25 November instructs integrators to create the topic in the OAuth client's project and grant the Business Profile notification service account permission to publish.

# Existing notification settings must be re-saved before 15 December

The [4 December 2026 security notice](https://developers.google.com/my-business/content/latest-updates#2026-12-04) adds a delivery cut-off to November's same-project configuration rule. From **15 December 2026**, Google will stop delivering notifications to topics that have not been verified as belonging to the OAuth client's Cloud project. The notice applies to Notifications API partners and gives no geographic carve-out. It was checked on 8 December 2026.[^notification-security-update][^notification-change-log]

* For each existing Business Profile account configuration, call `accounts.updateNotificationSetting` with `updateMask=pubsubTopic` and the topic name, using OAuth 2.0 credentials from the Cloud project that owns the topic. Re-save before the cut-off even if the topic already appears to match.
* `200 OK` confirms that topic ownership was verified. If Google returns `400 INVALID_ARGUMENT` with `PUBSUB_TOPIC_NOT_IN_CALLER_PROJECT`, use the [cross-project migration guide](https://developers.google.com/my-business/content/cross-project-notifications#migrate_an_existing_cross-project_topic).
* Google says paused delivery resumes after the account setting is updated with a matching-project topic. The notice gives no commitment about replaying events missed during the pause.[^notification-security-update][^notification-setup]

# Keep cross-project consumers running during migration

Create the new topic in the OAuth client's project and grant the Business Profile publisher permission. Connect the new subscription and start its consumers while the old subscription still runs. Switch each affected account to the new topic, verify configured alerts arrive, and let in-flight messages on the old subscription drain before retiring it. Subscribers and workloads can remain in another project using Google's documented access controls.[^cross-project-notifications]
