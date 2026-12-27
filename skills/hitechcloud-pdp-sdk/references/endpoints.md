# HiTechCloud PDP Suite — Consent API endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-pdp-sdk (v0.1.0). Paths are relative to `https://pdp-consent.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `consent` | GET | `/banner.js` | Embeddable consent banner script (<script src=".../v1/banner.js" data-site="pk_…" data-lang data-subject>). |
| `consent` | GET | `/open/sites/{pk}/config` | Current banner configuration of a site: version, policy_url, dsr_url, texts, purposes, theme, default_lang (CORS *, cached 60 s). |
| `consent` | POST | `/open/sites/{pk}/consents` | Record a visitor's consent decision and get a receipt {receipt, proof, created_at, choices}. The request Origin must be one of the site's allowed origins (browser call). |

Call any other path with the generic `request` method of each client.
