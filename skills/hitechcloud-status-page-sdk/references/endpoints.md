# HiTechCloud Status Page endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-status-page-sdk (v0.2.1). Paths are relative to `https://status-page.hitechcloud.vn`.

| Group | Method | Path | Description |
|---|---|---|---|
| `public` | GET | `/{slug}/status.json` | Machine-readable page status: overall indicator, components (status, 90-day uptime), active incidents, scheduled maintenances. CORS *. |
| `public` | GET | `/{slug}/badge.svg` | SVG status badge (image/svg+xml, CORS *). |
| `public` | GET | `/{slug}/feed.atom` | Atom feed of active and recent (14 days) incidents. |
| `public` | GET | `/{slug}/feed.rss` | RSS feed of active and recent (14 days) incidents. |

Call any other path with the generic `request` method of each client.

## Webhooks

HiTechCloud Status Page signs every delivery in `X-HiTechCloud-Signature`. Verify the **raw** request body before parsing it; every SDK exposes `verifyWebhook` / `verify_webhook` / `VerifyWebhook` and a boolean helper (constant-time comparison).

Events: `incident.created`, `incident.updated`, `incident.resolved`, `maintenance.scheduled`.
