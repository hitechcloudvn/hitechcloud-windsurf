# HiTechCloud Pay Connect endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-payconnect-sdk (v0.1.0). Paths are relative to `https://payconnect-api.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `orders` | POST | `/orders` | Create a pending order with its VietQR (includes qr_png_base64). |
| `orders` | GET | `/orders` | Find an order by your order_ref. |
| `orders` | GET | `/orders/{id}` | Order details (status pending\|paid\|partial\|overpaid\|expired\|cancelled, transfer info, qr_payload). |
| `orders` | GET | `/orders/{id}/qr` | Order details plus the VietQR image as qr_png_base64. |
| `orders` | POST | `/orders/{id}/cancel` | Cancel a pending or expired order. |
| `transactions` | GET | `/transactions` | Reconciled bank transactions, 100 per call: newest first, or ascending after after_id. |
| `banks` | GET | `/banks` | Supported banks [{bin, name}]. |

Call any other path with the generic `request` method of each client.

## Webhooks

HiTechCloud Pay Connect signs every delivery in `X-PayConnect-Signature` (timestamp in `X-PayConnect-Timestamp`). Verify the **raw** request body before parsing it; every SDK exposes `verifyWebhook` / `verify_webhook` / `VerifyWebhook` and a boolean helper (constant-time comparison, timestamp tolerance 300 s).

Events: `order.paid`, `order.partial`, `order.overpaid`, `transaction.review`, `ping`.
