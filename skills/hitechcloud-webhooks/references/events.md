# Documented webhook events

Taken from the product SDK and framework READMEs (release v0.1.0 of the `-go-web` / `-rust-web`
repositories). Handle unknown event types gracefully: answer 2xx and ignore them.

| Product | Events |
|---|---|
| Pay Connect | `order.paid`, `order.partial`, `order.overpaid`, `transaction.review`, `ping` |
| Registrar | `domain.register`, `domain.transfer`, `domain.renew`, `domain.restore`, `domain.status_changed`, `domain.delete_requested`, `domain.delete`, `domain.nameservers`, `domain.contacts`, `domain.lock`, `domain.privacy`, `domain.dns`, `domain.dnssec`, `domain.host.upsert`, `domain.host.delete`, `domain.statuses`, `domain.transfer_approve`, `domain.transfer_reject`, `domain.transfer_cancel`, `domain.epp_code`, `domain.epp_code_send`, `domain.restore_report`, `operation.succeeded` |
| Sender | `email.accepted`, `email.delivered`, `email.deferred`, `email.bounced`, `email.complained`, `email.suppressed`, `email.opened`, `email.clicked`, `email.unsubscribed`, `email.failed`, `inbound.received`, `webhook.test` |
| Status Page | `incident.created`, `incident.updated`, `incident.resolved`, `maintenance.scheduled` |

Sender webhooks are created with the Sender API (`POST /webhooks`, max 10); the signing secret
(`whsec_...`) is returned only once, and `POST /webhooks/{id}/test` sends a signed `webhook.test`.
Pay Connect and Status Page webhooks and their secrets are configured in the customer portal.

## Package names per product

| Product | Go modules (v0.1.0) | Go packages | Rust crate (0.1.0) | Laravel (v0.1.1) |
|---|---|---|---|---|
| Pay Connect | `github.com/hitechcloudvn/hitechcloud-payconnect-go-web` + `/gin`, `/echo`, `/fiber` | `payconnectweb`, `payconnectgin`, `payconnectecho`, `payconnectfiber` | `hitechcloud-payconnect-web` | `hitechcloud/payconnect-laravel` |
| Registrar | `github.com/hitechcloudvn/hitechcloud-registrar-go-web` + `/gin`, `/echo`, `/fiber` | `registrarweb`, `registrargin`, `registrarecho`, `registrarfiber` | `hitechcloud-registrar-web` | `hitechcloud/registrar-laravel` |
| Sender | `github.com/hitechcloudvn/hitechcloud-sender-go-web` + `/gin`, `/echo`, `/fiber` | `senderweb`, `sendergin`, `senderecho`, `senderfiber` | `hitechcloud-sender-web` | `hitechcloud/sender-laravel` |
| Status Page | `github.com/hitechcloudvn/hitechcloud-status-page-go-web` + `/gin`, `/echo`, `/fiber` | `statuspageweb`, `statuspagegin`, `statuspageecho`, `statuspagefiber` | `hitechcloud-status-page-web` | `hitechcloud/status-page-laravel` |

Rust axum types per product: `PayconnectClient` / `PayconnectWebhook`, `RegistrarClient` /
`RegistrarWebhook`, `SenderClient` / `SenderWebhook`, `StatusPageClient` / `StatusPageWebhook`;
custom secret: `<Product>Verifier::new(secret)` with `webhook_layer_with` / `webhook_data_with`.
