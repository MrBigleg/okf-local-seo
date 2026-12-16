---
type: Reference
title: Google Business Profile APIs — Notification topic ownership
description: "Google requires matching Cloud projects for OAuth and Pub/Sub, with a 31 January 2027 cut-off for delivery to unverified topics."
resource: https://developers.google.com/my-business/content/notification-setup
publisher: Google for Developers
published: living document
accessed: 2026-12-16
confidence: high
scope: "My Business Notifications API v1, all markets where the integration is used. Applies to new registrations and existing notification settings."
tags: [reference, gbp, api, notifications]
generated: { by: openai/gpt-6, at: 2026-12-08T02:34:53Z }
verified: { by: openai/gpt-6, at: 2026-12-16T02:19:00Z }
status: stable
stale_after: 2027-01-16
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
  - id: notification-deadline-extension
    resource: https://developers.google.com/my-business/content/latest-updates#2026-12-15
    title: Google Business Profile APIs — 15 December 2026 Pub/Sub delivery cut-off extension
---

Google's [13 November 2026 changelog](https://developers.google.com/my-business/content/notifications/change-log) added `PUBSUB_TOPIC_NOT_IN_CALLER_PROJECT` for updates where the submitted Pub/Sub topic is outside the Google Cloud project that owns the calling OAuth client. The [setup guide](https://developers.google.com/my-business/content/notification-setup) updated on 25 November instructs integrators to create the topic in the OAuth client's project and grant the Business Profile notification service account permission to publish.

# Re-verify existing notification settings

Google’s [4 December 2026 security notice](https://developers.google.com/my-business/content/latest-updates#2026-12-04) initially set the delivery cut-off for 15 December 2026. On 15 December, Google [extended the cut-off to 31 January 2027](https://developers.google.com/my-business/content/latest-updates#2026-12-15). From that date, Google will stop delivering notifications to existing topics whose ownership has not been verified against the OAuth client’s Cloud project. Same-project ownership is already enforced for new and updated settings. This applies to Notifications API integrations across markets. Google lists no geographic exceptions. The extension was checked on 16 December 2026.[^notification-deadline-extension][^notification-change-log][^notification-setup]

* For each existing Business Profile account configuration, call `accounts.updateNotificationSetting` with `updateMask=pubsubTopic` and the topic name, using OAuth 2.0 credentials from the Cloud project that owns the topic. Re-save before **31 January 2027** if there is no confirmed successful verification, even if the projects appear to match.
* `200 OK` confirms that topic ownership was verified. If Google returns `400 INVALID_ARGUMENT` with `PUBSUB_TOPIC_NOT_IN_CALLER_PROJECT`, use the [cross-project migration guide](https://developers.google.com/my-business/content/cross-project-notifications#migrate_an_existing_cross-project_topic).
* Google says paused delivery resumes after the account setting is updated with a matching-project topic. The notice gives no commitment about replaying events missed during the pause.[^notification-deadline-extension][^notification-security-update]

# Keep cross-project consumers running during migration

Create the new topic in the OAuth client's project and grant the Business Profile publisher permission. Connect the new subscription and start its consumers while the old subscription still runs. Switch each affected account to the new topic, verify configured alerts arrive, and let in-flight messages on the old subscription drain before retiring it. Subscribers and workloads can remain in another project using Google's documented access controls.[^cross-project-notifications]
