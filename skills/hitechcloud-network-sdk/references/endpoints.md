# HiTechCloud Network endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-network-sdk (v0.2.1). Paths are relative to `https://api.hitechcloud.vn/api`.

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
| `networkServices` | GET | `/service/{id}/ip` | IP Addresses |
| `networkServices` | GET | `/service/{id}/rdns` | Reverse DNS |
| `networkServices` | POST | `/service/{id}/rdns` | Update rDNS |
| `ipprovisioningSingle` | GET | `/service/{id}/ipsingle/info` | Assigned IPs |
| `hiTechCloudIpam` | GET | `/service/{id}/htcipam/ips` | Service IP addresses |
| `hiTechCloudIpam` | GET | `/service/{id}/htcipam/subnets` | Service subnets |
| `hiTechCloudIpam` | GET | `/service/{id}/htcipam/rdns` | Read reverse DNS |
| `hiTechCloudIpam` | POST | `/service/{id}/htcipam/rdns` | Set reverse DNS |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `vcdn` | [vCDN](https://hitechcloud.vn/vcdn) | `vcdn` |
| `vpn` | [Virtual Private Network (VPN)](https://hitechcloud.vn/virtual-private-network-vpn) | `virtual-private-network--vpn-` |
| `ip-ranges` | [IP address ranges](https://hitechcloud.vn/colocation) | `v-ng--a-ch--ip` |
