# HiTechCloud Managed DNS endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-managed-dns-sdk (v0.1.0). Paths are relative to `https://dns-api.hitechcloud.vn/api/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `zones` | GET | `/zones` | List the customer's zones visible to the token (limited to the token's zone list if set). |
| `zones` | GET | `/zones/{zone}` | Zone detail by name: service, nameservers, RRsets, record count, serial, DNSSEC, transfer settings; verification TXT if pending. |
| `zones` | PATCH | `/zones/{zone}/rrsets` | Create/replace/delete RRsets (1-50 per call); an empty records array deletes the RRset. Returns the updated zone. Requires a write token. |
| `zones` | POST | `/zones/{zone}/verify` | Check ownership of a pending zone (TXT record or NS delegation) and activate it on success. Requires a write token. |

Call any other path with the generic `request` method of each client.
