# HiTechCloud RDAP endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-rdap-sdk (v0.2.1). Paths are relative to `https://rdap.hitechcloud.vn`.

| Group | Method | Path | Description |
|---|---|---|---|
| `system` | GET | `/health` | RDAP service health. |
| `rdap` | GET | `/help` | RDAP help: conformance, terms of service and supported queries (application/rdap+json). |
| `rdap` | GET | `/domain/{name}` | RDAP domain lookup (RFC 9083) for domains sponsored by this registrar and the HiTechCloud registry TLDs; personal data redacted. |
| `rdap` | GET | `/nameserver/{name}` | RDAP nameserver lookup (HiTechCloud registry TLDs only; others 404). |
| `rdap` | GET | `/entity/{handle}` | RDAP entity lookup (registry contacts/registrars of HiTechCloud registry TLDs). |
| `legacy` | GET | `/api2/check_exists.php` | Legacy availability check: 1 available, 0 registered, -1 error (text/plain); format=text gives AVAILABLE/REGISTERED/ERROR. |
| `legacy` | GET | `/api2/rdap_check.php` | Legacy check returning AVAILABLE/REGISTERED/ERROR (text/plain). |
| `legacy` | GET | `/api2/whois.php` | Legacy WHOIS text (redacted). |
| `legacy` | GET | `/api2/rdap_whois.php` | Legacy RDAP-derived WHOIS text. |

Call any other path with the generic `request` method of each client.
