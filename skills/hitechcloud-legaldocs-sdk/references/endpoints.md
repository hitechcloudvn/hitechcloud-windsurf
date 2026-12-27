# HiTechCloud Legal Docs endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-legaldocs-sdk (v0.1.0). Paths are relative to `https://legaldocs-public.hitechcloud.vn/v1/open`.

| Group | Method | Path | Description |
|---|---|---|---|
| `documents` | GET | `/documents` | Active documents with their current version: slug, kind, lang, current_version, verify_code, title, effective_at, sha256, url, pdf_url. |
| `acceptances` | POST | `/acceptances` | Record that a subject accepted a document version; returns {receipt, document, version, verify_code, content_sha256, accepted_at, proof}. |
| `acceptances` | GET | `/subjects` | Acceptance status of one subject for every active document: slug, current_version, accepted_version, accepted_at, up_to_date. |

Call any other path with the generic `request` method of each client.
