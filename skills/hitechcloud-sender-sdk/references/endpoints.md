# HiTechCloud Sender endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-sender-sdk (v0.2.0). Paths are relative to `https://api-sender.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `send` | POST | `/send` | Send a transactional email to 1..max_recipients recipients (one message per recipient). Optional Idempotency-Key header (max 100 chars) replays the earlier result. |
| `send` | POST | `/emails` | Alias of POST /send (same handler). |
| `messages` | GET | `/messages` | List sent messages (newest first, cursor pagination). |
| `messages` | GET | `/messages/{id}` | Get one message with its event timeline. |
| `events` | GET | `/events` | List delivery events (newest first). |
| `stats` | GET | `/stats` | Daily aggregated statistics (default last 30 days), split by stream and sending domain. |
| `domains` | GET | `/domains` | List sending/inbound domains with required DNS records. |
| `domains` | POST | `/domains` | Add a domain (returns DNS records to publish). |
| `domains` | GET | `/domains/{id}` | Get a domain and its verification state. |
| `domains` | PATCH | `/domains/{id}` | Enable/disable inbound mail on a domain. |
| `domains` | DELETE | `/domains/{id}` | Remove a domain. |
| `domains` | POST | `/domains/{id}/verify` | Re-check DNS now (ownership, DKIM, SPF, DMARC, Return-Path, MX). |
| `suppressions` | GET | `/suppressions` | List suppressed addresses. |
| `suppressions` | POST | `/suppressions` | Add an address to the suppression list. |
| `suppressions` | DELETE | `/suppressions/{email}` | Remove an address from the suppression list (complaints cannot be removed). |
| `webhooks` | GET | `/webhooks` | List webhooks with delivery counters. |
| `webhooks` | POST | `/webhooks` | Create a webhook (max 10). The signing secret (whsec_…) is returned only once. |
| `webhooks` | DELETE | `/webhooks/{id}` | Remove a webhook (pending deliveries are failed). |
| `webhooks` | POST | `/webhooks/{id}/test` | Send a signed webhook.test event now and return the HTTP result. |
| `webhooks` | GET | `/webhooks/{id}/deliveries` | Delivery history of a webhook. |
| `templates` | GET | `/templates` | List templates. |
| `templates` | POST | `/templates` | Create a template. |
| `templates` | PUT | `/templates/{id}` | Create or replace a template with the given id. |
| `templates` | DELETE | `/templates/{id}` | Delete a template. |
| `inbound` | GET | `/routes` | List inbound routing rules. |
| `inbound` | POST | `/routes` | Create an inbound route for a verified inbound domain. |
| `inbound` | DELETE | `/routes/{id}` | Delete an inbound route. |
| `inbound` | GET | `/inbound` | List received inbound messages (metadata). |
| `inbound` | GET | `/inbound/{id}/raw` | Download the raw RFC 822 message (kept 30 days, 410 after). |
| `account` | GET | `/account` | Account details, plan limits, current usage, SMTP settings. |
| `marketing` | GET | `/lists` | List marketing lists. |
| `marketing` | POST | `/lists` | Create a marketing list (from_email domain must be verified). |
| `marketing` | GET | `/contacts` | List contacts. |
| `marketing` | POST | `/contacts` | Add or update a contact in a list with consent evidence (double opt-in unless consent_confirmed). |
| `marketing` | POST | `/contacts/import` | Import contacts from CSV (header row with an email column, ≤8 MB). |
| `marketing` | DELETE | `/contacts/{id}` | Delete a contact. |
| `marketing` | GET | `/contacts/{id}/consent` | Consent history of a contact. |
| `marketing` | GET | `/campaigns` | List campaigns. |
| `marketing` | POST | `/campaigns` | Create a campaign draft. |
| `marketing` | GET | `/campaigns/{id}` | Get a campaign. |
| `marketing` | PUT | `/campaigns/{id}` | Create or replace a campaign with the given id. |
| `marketing` | POST | `/campaigns/{id}/schedule` | Schedule (or send now) a campaign — sends real email to the list. **(real, billable or irreversible)** |
| `marketing` | POST | `/campaigns/{id}/cancel` | Cancel a draft/scheduled/sending campaign. |
| `marketing` | POST | `/campaigns/{id}/test` | Send test copies of a campaign to 1..5 addresses. |

Call any other path with the generic `request` method of each client.

## Webhooks

HiTechCloud Sender signs every delivery in `X-HiTechCloud-Signature` (timestamp in `X-HiTechCloud-Timestamp`). Verify the **raw** request body before parsing it; every SDK exposes `verifyWebhook` / `verify_webhook` / `VerifyWebhook` and a boolean helper (constant-time comparison, timestamp tolerance 300 s).

Events: `email.accepted`, `email.delivered`, `email.deferred`, `email.bounced`, `email.complained`, `email.suppressed`, `email.opened`, `email.clicked`, `email.unsubscribed`, `email.failed`, `inbound.received`, `webhook.test`.
