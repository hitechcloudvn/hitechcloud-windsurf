# HiTechCloud Managed Services endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-managed-services-sdk (v0.2.1). Paths are relative to `https://api.hitechcloud.vn/api`.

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
| `serviceStatus` | GET | `/statuses` | Returns a list of all statuses with specific status |
| `serviceStatus` | PUT | `/statuses/{id}` | Returns details of status |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `kubernetes` | [vKS / vMKS Kubernetes](https://hitechcloud.vn/vks-kubernetes) | `126-kubernetes-` |
| `managed-database` | [Managed Database (vDB)](https://hitechcloud.vn/vdb-mysql) | `database-as-a-service`, `kafka`, `vdb-opensearch`, `hitechcloud-caching-service--vcas-`, `mariadb`, `mysql`, `postgresql`, `redis`, `hitechcloud-queue-service-vkqs`, `managed-database` |
| `cloud-firewall` | [vCWAF Cloud Firewall](https://hitechcloud.vn/hitechcloud-vcwaf-cloud-firewall) | `cloud-firewall`, `vcwaf` |
| `vwaf` | [HiTechCloud vWAF](https://hitechcloud.vn/hitechcloud-vwaf) | `hitechcloud-waf` |
| `anti-ddos` | [HiTechCloud Anti-DDoS](https://hitechcloud.vn/hitechcloud-vwaf) | `hitechcloud-anti-ddos` |
| `vcsmp` | [vCSMP](https://hitechcloud.vn/cyber-security-maturity-program-vcsmp) | `hitechcloud-vcsmp` |
| `vsoc` | [Virtual SOC](https://hitechcloud.vn/soc-threat-intelligence) | `virtual-soc--vsoc-` |
| `endpoint-security` | [Endpoint Security](https://hitechcloud.vn/hitechcloud-threat-hunting) | `endpoint-security`, `vcloudrity` |
| `vmonitor` | [vMonitor Platform](https://hitechcloud.vn/hitechcloud-vmonitor-platform) | `vmonitor-platform`, `vmonitor-platform-metric-`, `vmonitor-platform-log` |
| `synthetic-monitoring` | [Synthetic Monitoring](https://hitechcloud.vn/synthetic-monitoring) | `synthetic-monitoring` |
| `ai-gateway` | [AI Gateway](https://hitechcloud.vn/ai-platform) | `ai-gateway` |
| `blockchain-node` | [Blockchain Node](https://hitechcloud.vn/blockchain-node) | `blockchain-node` |
