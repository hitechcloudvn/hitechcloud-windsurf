# HiTechCloud Data Center endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-datacenter-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `services` | GET | `/service` | List services |
| `services` | GET | `/service/{id}` | Service details |
| `services` | GET | `/service/{id}/methods` | List service methods |
| `services` | POST | `/service/{id}/cancel` | Cancel Service **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/label` | Service label |
| `services` | POST | `/service/{id}/label` | Change service label |
| `services` | POST | `/service/{id}/renew` | Manual Service Renew **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/cycle` | List Billing Cycle |
| `services` | POST | `/service/{id}/cycle` | Change Billing Cycle |
| `inventoryManagerProvisioning` | GET | `/service/{id}/invmgr/builds` | Service Builds |
| `bareMetalColocation` | GET | `/service/{id}/reinstall/templates` | List OS templates and recipes |
| `bareMetalColocation` | POST | `/service/{id}/diag/cancel` | Cancel Diagnostics |
| `bareMetalColocation` | GET | `/service/{id}/diag/templates` | List Diagnostics templates |
| `bareMetalColocation` | GET | `/service/{id}/diag` | Diagnostics Status |
| `bareMetalColocation` | POST | `/service/{id}/diag` | Run Diagnostics |
| `bareMetalColocation` | GET | `/service/{id}/rescue/templates` | List Rescue templates |
| `bareMetalColocation` | GET | `/service/{id}/rescue` | Rescue Status |
| `bareMetalColocation` | POST | `/service/{id}/rescue` | Rescue |
| `bareMetalColocation` | POST | `/service/{id}/rescue/cancel` | Cancel Rescue |
| `bareMetalColocation` | GET | `/service/{id}/info` | Server Info |
| `bareMetalColocation` | POST | `/service/{id}/hostname` | Update Hostname |
| `bareMetalColocation` | GET | `/service/{id}/ips` | List IPs |
| `bareMetalColocation` | POST | `/service/{id}/ips` | Add IP |
| `bareMetalColocation` | GET | `/service/{id}/vlans` | List VLANs |
| `bareMetalColocation` | GET | `/service/{id}/ips/{ip}` | IP Details |
| `bareMetalColocation` | POST | `/service/{id}/ips/{ip}` | Edit IP |
| `bareMetalColocation` | DELETE | `/service/{id}/ips/{ip}` | Delete IP |
| `bareMetalColocation` | POST | `/service/{id}/reboot` | Reboot |
| `bareMetalColocation` | POST | `/service/{id}/poweroff` | Power OFF |
| `bareMetalColocation` | POST | `/service/{id}/poweron` | Power ON |
| `bareMetalColocation` | GET | `/serverstock` | List Servers In-stock |
| `collocationServices` | GET | `/service/{id}/pdu` | PDU ports |
| `collocationServices` | GET | `/service/{id}/pdu/{port}` | PDU Port state |
| `collocationServices` | POST | `/service/{id}/pdu/{port}` | Set PDU port status |
| `easyDcim` | GET | `/service/{id}/easydcim/info` | Service Info |
| `easyDcimcolocation` | GET | `/service/{id}/easydcimcolo/info` | Service Info |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `colocation` | [Colocation](https://hitechcloud.vn/colocation) | `colocation-viet-nam`, `vcolo`, `130-colocation-hcm-01`, `vhpc-colocation`, `colocation` |
| `dedicated-server-vn` | [Dedicated Server VN](https://hitechcloud.vn/dedicated-server-tai-viet-nam) | `dedicated-server-t-i-vi-t-nam` |
| `dedicated-server-vx1` | [Dedicated Server VX1](https://hitechcloud.vn/dedicated-server-vx1) | `dedicated-server-vx1-` |
| `dedicated-server-singapore` | [Dedicated Server Singapore](https://hitechcloud.vn/dedicated-server-singapore) | `dedicated-server-t-i-singapore` |
| `dedicated-server-usa` | [Dedicated Server USA](https://hitechcloud.vn/dedicated-server-tai-viet-nam) | `dedicated-server-t---i-m----usa` |
| `bare-metal-gpu` | [Bare Metal GPU](https://hitechcloud.vn/bare-metal-gpu) | `bare-metal-gpu`, `dedicated-gpu` |
| `physical-server-rental` | [Thuê Máy Chủ Vật Lý](https://hitechcloud.vn/thue-may-chu-vat-ly-hitechcloud) | `thue-may-chu-vat-ly-vn` |
| `server-clearance` | [Máy Chủ Thanh Lý](https://hitechcloud.vn/may-chu-thanh-ly) | `may-chu-thanh-ly` |
| `server-purchase` | [Mua Máy chủ](https://hitechcloud.vn/mua-may-chu) | `mua-may-chu` |
