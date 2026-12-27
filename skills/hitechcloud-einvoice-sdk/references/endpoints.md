# HiTechCloud eInvoice Connect endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-einvoice-sdk (v0.1.0). Paths are relative to `https://einvoice-connect-api.hitechcloud.vn/api/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `account` | GET | `/ping` | Check the key; returns service status, monthly quota and usage. |
| `invoices` | POST | `/invoices` | Create a draft invoice. Idempotent on ref_id: same ref_id returns the existing invoice with idempotent:true. |
| `invoices` | GET | `/invoices/{ref_id}` | Invoice details with your input and computed totals. |
| `invoices` | POST | `/invoices/{ref_id}/publish` | Publish the invoice under your own provider account (real, legally binding). **(real, billable or irreversible)** |
| `invoices` | POST | `/invoices/{ref_id}/status` | Refresh the tax-authority status from the provider (tax_state pending\|accepted\|rejected). |
| `invoices` | GET | `/invoices/{ref_id}/file` | Download the published invoice as PDF or XML (JSON with content_base64). |

Call any other path with the generic `request` method of each client.
