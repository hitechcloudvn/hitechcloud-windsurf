# HiTechCloud Licensing (ELMS) endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-licensing-sdk (v0.1.0). Paths are relative to `https://licensing.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `license` | POST | `/license/verify` | Verify a license (no activation recorded); returns license data and a signed local key. (public) |
| `license` | POST | `/license/activate` | Register an activation for a domain (respects activation_limit). (public) |
| `license` | POST | `/license/deactivate` | Remove the activation of a domain. (public) |
| `license` | POST | `/license/verify_local` | Check a previously issued local key offline-style. (public) |
| `license` | POST | `/license/public_verify` | Public lookup of a license status (can be disabled by the operator → 403). (public) |
| `updates` | POST | `/updates/check` | Latest published version of a product; license must be active/reissued if given. (public) |
| `products` | GET | `/products` | Active products (id, product_name, product_key, latest_version, download_url, update_notes, description). POST is also accepted. (public) |
| `products` | GET | `/products/{product_key}/version.json` | version.json of the latest published version (pretty JSON, not the {status,message,data} envelope). (public) |
| `partner` | POST | `/license/create` | [Partner, signed] Create a license. If the key is bound to a product, product_* is forced to it. **(real, billable or irreversible)** |
| `partner` | POST | `/license/renew` | [Partner, signed] Renew a license. **(real, billable or irreversible)** |
| `partner` | POST | `/license/reset` | [Partner, signed] Reset activations/bindings of a license. |
| `partner` | POST | `/license/reissue` | [Partner, signed] Reissue a license. |
| `partner` | POST | `/license/revoke` | [Partner, signed] Revoke a license (deletes the license row — irreversible). **(real, billable or irreversible)** |
| `partner` | POST | `/license/suspend` | [Partner, signed] Suspend a license. |
| `partner` | POST | `/license/unsuspend` | [Partner, signed] Reactivate a suspended license. |
| `partner` | POST | `/license/terminate` | [Partner, signed] Terminate a license. **(real, billable or irreversible)** |
| `contract` | POST | `/contract/create` | [Partner, signed] Generate a license from a contract key. **(real, billable or irreversible)** |
| `contract` | POST | `/contract/destroy` | [Partner, signed] Delete a license generated under a contract (if the contract allows). **(real, billable or irreversible)** |
| `contract` | POST | `/contract/info` | [Partner, signed] Contract quota and permissions. |
| `downloads` | POST | `/downloads/get` | [Partner, signed] Get a download for a product version (license required if the version demands it). |

Call any other path with the generic `request` method of each client.
