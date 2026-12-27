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

1. **User API tools** (`my_*`): one tool per User API endpoint, generated automatically.
2. **Common tools**: `whoami`, `my_api` (generic User API call, same rules), `api_clients_list`,
   `api_clients_revoke` (confirm), `my_get_service_login_details` (secret, confirm).
3. **Registrar tools** (`registrar_*`): domains at the HiTechCloud registrar: list, details, history,
   nameservers get/set (set needs confirm), contacts, lock, auto-renew, privacy, DNS, DNSSEC, EPP code
   (secret, confirm), availability check `registrar_check`.
4. **Managed DNS tools** (`managed_dns_*`): overview, zone get/add/verify/delete (delete needs confirm),
   record set patch (confirm), DNSSEC (confirm), DNS API tokens, audit log.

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
