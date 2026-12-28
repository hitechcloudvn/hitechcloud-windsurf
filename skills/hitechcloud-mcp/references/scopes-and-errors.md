# Scopes, limits and authentication details

## Scopes

A write scope implies the read scope of the same group (`services:manage` ⇒ `services:read`). Scopes
decide which tools appear in `tools/list`.

| Scope | Allows |
|---|---|
| `services:read` | Services, VPS/cloud resources, SSL, products and prices |
| `services:manage` | Power actions, reinstall, reconfigure, order, renew, upgrade, cancel |
| `billing:read` | Invoices, balance, credit, payment methods |
| `billing:pay` | Pay invoices with credit, top-up invoices, paid renewals |
| `domains:read` | Domains, WHOIS, nameservers, contacts |
| `domains:manage` | Register, renew, change nameservers/contacts, lock, EPP code |
| `dns:read` | DNS records, DNSSEC, rDNS |
| `dns:manage` | Add, edit, delete DNS records, DNSSEC, rDNS |
| `tickets:read` | Support tickets |
| `tickets:write` | Open, reply to, close tickets |
| `account:read` | Profile, contacts, notifications, logs, API clients |
| `account:write` | Edit profile/contacts, mark read, revoke API clients |
| `legal:read` | Customer contracts and documents |
| `legal:sign` | Sign/accept the customer's own legal documents |

Ask for the smallest set of scopes the task needs. Read-only scopes are enough for reporting.

## Tool groups

Checked against the live server on 2026-12-29: 461 tools in 13 groups (a token sees only the tools its
scopes allow). Tools that need `confirm: true` are marked "confirm" below.

| Group | Tools | Scopes | What it covers |
|---|---|---|---|
| Account | `whoami`, `api_clients_list`, `api_clients_revoke` (confirm), `my_get_notifications`, `my_get_notifications_new`, `my_get_notification_by_id` | any, `account:*` | Who is connected, API clients and MCP connections, portal notifications |
| User API (`my_*`) | 339, one per User API endpoint, plus the generic `my_api` | all except `legal:*` | Services, VPS/cloud (VMs, volumes, snapshots, backups, firewall, IPs, rDNS), S3, SSL, domains, DNS, DNSSEC, orders, invoices, balance, tickets, contacts, affiliates and partners, knowledge base. `my_get_service_login_details` returns a secret (confirm) |
| Registrar (`registrar_*`) | 14 | `domains:*`, `dns:read` | Domains at the HiTechCloud registrar: list, details, history, nameservers get/set (confirm), contacts, lock, auto-renew, privacy, DNS, DNSSEC, EPP code (secret, confirm), availability `registrar_check` |
| Managed DNS (`managed_dns_*`) | 10 | `dns:*` | Overview, zone get/add/verify/delete (confirm), record set patch (confirm), DNSSEC (confirm), DNS API tokens, audit log |
| Legal (`legal_*`) | 9 | `legal:read`, `legal:sign` | Documents pending, accepted and issued; accept a document (confirm); personal-data requests: options, list, create and withdraw (confirm) |
| eContract (`econtract_*`) | 11 | `services:*` | Tenant, usage, activity; envelopes list/get/create/send/cancel (confirm), reminders, signing links (confirm) |
| eInvoice (`einvoice_*`) | 13 | `services:*` | Usage, invoices list/get/link, templates, API keys; create a draft, publish and cancel (confirm), refresh, revoke a key (confirm) |
| Helpdesk (`helpdesk_*`) | 13 | `services:*` | Helpdesk services, counts, reports, AI usage, audit; FAQ and labels add/update/delete (delete confirm) |
| Pay Connect (`payconnect_*`) | 14 | `services:*` | Accounts, payment orders, transactions, webhooks, keys, reports, audit; create or cancel an order (cancel confirm), ping a webhook, revoke a key (confirm) |
| eKYC (`ekyc_*`) | 8 | `services:*` | eKYC services, sessions, usage, audit; key IP allow list, revoke a key and data retention (confirm) |
| Private PKI (`pki_*`) | 8 | `services:*` | Tenants, certificates, audit; create the CA, issue and revoke certificates (confirm) |
| Status Page (`status_page_*`) | 6 | `services:*` | Pages, incidents, reports; create and update incidents (confirm) |
| Email Hybrid (`email_hybrid_*`) | 10 | `services:*` | Tenants, domains, connectors, recipients, mail log, quarantine, audit; domain checks, quarantine actions (confirm) |

The service groups (eContract to Email Hybrid) only act on subscriptions owned by the connected customer.

## Limits

| Limit | Value |
|---|---|
| Per IP, `/mcp` | 600 requests/minute |
| Per customer, all `/mcp` calls | 300 requests/minute |
| Per customer, read / write / sensitive tools | 120 / 30 / 10 per minute |
| Request body | 256 KB |
| Result | up to 60,000 characters; lists paginated 50 (max 200) |
| Timeouts | read 20 s, write 60 s |

## Authentication

| Method | Token | Use for |
|---|---|---|
| OAuth 2.1 | access token (1 hour) + rotating refresh token (30 days) | Interactive apps (Claude, ChatGPT, Cursor, VS Code) |
| Personal access token | created at my.hitechcloud.vn → API & MCP, 1–365 days | Scripts, CI, background agents |
| Existing User API client token | route-scoped | Existing integrations; only matching tools appear |

Revocation: my.hitechcloud.vn → API & MCP → Revoke, or `api_clients_revoke`, or `POST /oauth/revoke`.
Revocation takes effect within about 30 seconds. Reusing an old refresh token revokes the whole connection.

Full documentation: https://developers.hitechcloud.vn/mcp-khach-hang
