# HiTechCloud Registrar endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-registrar-sdk (v0.1.0). Paths are relative to `https://epp.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `system` | GET | `/health` | Service health (no authentication). |
| `system` | GET | `/whoami` | Identity, scopes and client scope of the calling API key. |
| `catalog` | GET | `/tlds` | TLDs on sale with VND sale prices (register/renew/transfer/restore by years) and rules. |
| `catalog` | POST | `/check` | Check availability for 1-50 domains (domains[] or sld + tlds[]); returns an array. |
| `catalog` | POST | `/quote` | Live price quote (read-only) for an operation and one or more term lengths. |
| `catalog` | GET | `/whois/{domain}` | WHOIS/RDAP lookup with personal data redacted. |
| `locations` | GET | `/locations/states` | Vietnamese provinces (administrative units v2) for .vn registrant profiles. |
| `locations` | GET | `/locations/wards` | Wards of a province (administrative units v2). |
| `domains` | GET | `/domains` | List domains visible to the key, with filters, sorting and pagination. |
| `domains` | GET | `/domains/{name}` | Domain detail. |
| `domains` | POST | `/domains/{name}/sync` | Refresh domain data from the upstream registry/provider. |
| `domains` | GET | `/domains/{name}/history` | Operations and audit history of a domain. |
| `domains` | GET | `/domains/{name}/vn-dossier` | Status of the VNNIC registrant dossier (.vn only): declaration, eKYC, sign/eKYC links, deadline. |
| `orders` | POST | `/domains/register` | Register a domain (paid). Requires scope orders and Idempotency-Key. 200 = completed, 202 = pending. **(real, billable or irreversible)** |
| `orders` | POST | `/domains/transfer` | Transfer a domain in (paid). Requires scope orders and Idempotency-Key. **(real, billable or irreversible)** |
| `orders` | POST | `/domains/{name}/renew` | Renew a domain (paid). Requires scope orders and Idempotency-Key; total term max 10 years. **(real, billable or irreversible)** |
| `orders` | POST | `/domains/{name}/restore` | Restore a domain in redemption (paid, RGP). Requires scope orders and Idempotency-Key. **(real, billable or irreversible)** |
| `lifecycle` | POST | `/domains/{name}/delete` | Request domain deletion (scope orders). 202 if queued for manual handling. **(real, billable or irreversible)** |
| `lifecycle` | GET | `/domains/{name}/transfer` | Status of a pending transfer (transfer query). |
| `lifecycle` | POST | `/domains/{name}/transfer/{action}` | Approve, reject or cancel a transfer; action = approve\|reject\|cancel. Reject needs an ICANN reason code. **(real, billable or irreversible)** |
| `lifecycle` | GET | `/domains/{name}/statuses` | Current EPP status flags split into client* /server*. |
| `lifecycle` | PUT | `/domains/{name}/statuses` | Add/remove client* flags (clientHold, clientUpdateProhibited, clientDeleteProhibited, clientRenewProhibited, clientTransferProhibited). |
| `lifecycle` | POST | `/domains/{name}/restore-report` | Submit an RGP restore report (RFC 3915) after a restore request (scope orders). |
| `manage` | GET | `/domains/{name}/nameservers` | Get nameservers. |
| `manage` | PUT | `/domains/{name}/nameservers` | Replace nameservers; in-bailiwick NS as host=IP[,IP] creates glue. |
| `manage` | GET | `/domains/{name}/contacts` | Get domain contacts (personal data masked). |
| `manage` | PUT | `/domains/{name}/contacts` | Update contacts (Change of Registrant: 60-day transfer lock unless opted out; email change triggers re-verification). |
| `manage` | GET | `/domains/{name}/epp-code` | Retrieve the EPP auth code (some providers only email it to the registrant). Needs write scope. |
| `manage` | POST | `/domains/{name}/epp-code/send` | Email the EPP code directly to the registrant (code not returned). |
| `manage` | POST | `/domains/{name}/verification/resend` | Resend the registrant verification email (max once per 10 minutes). |
| `manage` | GET | `/domains/{name}/lock` | Get transfer lock state. |
| `manage` | PUT | `/domains/{name}/lock` | Set transfer lock. |
| `manage` | PUT | `/domains/{name}/privacy` | Enable/disable WHOIS privacy. |
| `manage` | PUT | `/domains/{name}/autorenew` | Enable/disable auto-renew. |
| `dns` | GET | `/domains/{name}/dns` | DNS records hosted at the provider. |
| `dns` | PUT | `/domains/{name}/dns` | Replace the full DNS record set at the provider. Body is a JSON array of records. |
| `dns` | GET | `/domains/{name}/hosts` | List host objects (child nameservers/glue). |
| `dns` | POST | `/domains/{name}/hosts` | Create a host object with IPs. |
| `dns` | POST | `/domains/{name}/hosts/{host}` | Replace the IP set of a host (upsert). |
| `dns` | DELETE | `/domains/{name}/hosts/{host}` | Delete a host object. |
| `dns` | GET | `/domains/{name}/dnssec` | Get DS records. |
| `dns` | PUT | `/domains/{name}/dnssec` | Replace DS records (empty array disables DNSSEC). Body is a JSON array. |
| `dns` | GET | `/domains/{name}/dnssec/keys` | Get DNSSEC data as DNSKEY view. |
| `dns` | PUT | `/domains/{name}/dnssec/keys` | Submit DNSKEYs; server computes DS (SHA-256) and replaces DS at the registry. Body is a JSON array. |
| `contacts` | GET | `/contacts` | List standalone contact objects (EPP contact). |
| `contacts` | POST | `/contacts` | Create a contact object; .vn ID number/birthday stored encrypted. |
| `contacts` | GET | `/contacts/{id}` | Get a contact object (ID number masked). |
| `contacts` | PUT | `/contacts/{id}` | Update a contact object (full Contact body). |
| `contacts` | DELETE | `/contacts/{id}` | Soft-delete a contact object; refused if linked to a domain. |
| `poll` | GET | `/poll` | Unacknowledged event messages, oldest first (EPP poll req). epp_result 1300 = empty, 1301 = has messages. |
| `poll` | POST | `/poll/{id}/ack` | Acknowledge a poll message. |

Call any other path with the generic `request` method of each client.

## Webhooks

HiTechCloud Registrar signs every delivery in `X-Registrar-Signature` (timestamp in `X-Registrar-Timestamp`). Verify the **raw** request body before parsing it; every SDK exposes `verifyWebhook` / `verify_webhook` / `VerifyWebhook` and a boolean helper (constant-time comparison, timestamp tolerance 300 s).

Events: `domain.register`, `domain.transfer`, `domain.renew`, `domain.restore`, `domain.status_changed`, `domain.delete_requested`, `domain.delete`, `domain.nameservers`, `domain.contacts`, `domain.lock`, `domain.privacy`, `domain.dns`, `domain.dnssec`, `domain.host.upsert`, `domain.host.delete`, `domain.statuses`, `domain.transfer_approve`, `domain.transfer_reject`, `domain.transfer_cancel`, `domain.epp_code`, `domain.epp_code_send`, `domain.restore_report`, `operation.succeeded`.
