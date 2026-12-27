# HiTechCloud Domains & DNS endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-domain-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `domains` | GET | `/whois/{domain}` | Whois Domain |
| `domains` | GET | `/domain` | List Domains |
| `domains` | GET | `/domain/{id}` | Domain details |
| `domains` | GET | `/domain/name/{name}` | Domain details by name |
| `domains` | GET | `/domain/{id}/ns` | Get domain nameservers |
| `domains` | PUT | `/domain/{id}/ns` | Update domain nameservers |
| `domains` | GET | `/domain/{id}/epp` | Get domain EPP Code |
| `domains` | POST | `/domain/{id}/sync` | Synchronize domain |
| `domains` | GET | `/domain/{id}/reglock` | Get domain lock |
| `domains` | PUT | `/domain/{id}/reglock` | Update domain lock |
| `domains` | PUT | `/domain/{id}/idprotection` | Update domain ID Protection |
| `domains` | GET | `/domain/{id}/contact` | Get domain contact info |
| `domains` | PUT | `/domain/{id}/contact` | Update domain contact info |
| `domains` | GET | `/domain/{id}/emforwarding` | Get email forwarding |
| `domains` | PUT | `/domain/{id}/emforwarding` | Update email forwarding |
| `domains` | PUT | `/domain/{id}/forwarding` | Update domain forwarding |
| `domains` | GET | `/domain/{id}/autorenew` | Get domain autorenew |
| `domains` | PUT | `/domain/{id}/autorenew` | Enable/disable domain autorenew **(real, billable or irreversible)** |
| `domains` | POST | `/domain/lookup` | Domain availability |
| `domains` | GET | `/domain/order` | Available TLDs |
| `domains` | POST | `/domain/order` | Order new domain **(real, billable or irreversible)** |
| `domains` | GET | `/domain/order/{id}/form` | Additinal data for TLD |
| `domains` | POST | `/domain/{id}/renew` | Renew domain **(real, billable or irreversible)** |
| `domains` | GET | `/domain/{id}/dnssec/fetch` | Fetch DNSSEC key from nameservers |
| `domains` | GET | `/whoislookup/{domain}` | Perform WHOIS Lookup |
| `domains` | GET | `/domain/{id}/documents` | Get Documents |
| `dnsManage` | POST | `/domain/{id}/reg` | Register domain nameservers |
| `dnsManage` | GET | `/domain/{id}/dns` | DNS RecordsDNS Records |
| `dnsManage` | POST | `/domain/{id}/dns` | Create DNS Records |
| `dnsManage` | PUT | `/domain/{id}/dns/{index}` | Update DNS Records |
| `dnsManage` | DELETE | `/domain/{id}/dns/{index}` | Remove DNS Records |
| `dnsManage` | GET | `/domain/{id}/dns/types` | DNS Records Types |
| `dnsManage` | GET | `/domain/{id}/dnssec/flags` | Returns the available flags |
| `dnsManage` | GET | `/domain/{id}/dnssec` | Returns the list of DNSSEC keys |
| `dnsManage` | PUT | `/domain/{id}/dnssec` | Adds the DNSSEC key |
| `dnsManage` | DELETE | `/domain/{id}/dnssec/{key}` | Remove the DNSSEC key |
| `services` | GET | `/service` | List services |
| `services` | GET | `/service/{id}` | Service details |
| `services` | GET | `/service/{id}/methods` | List service methods |
| `services` | POST | `/service/{id}/cancel` | Cancel Service **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/label` | Service label |
| `services` | POST | `/service/{id}/label` | Change service label |
| `services` | POST | `/service/{id}/renew` | Manual Service Renew **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/cycle` | List Billing Cycle |
| `services` | POST | `/service/{id}/cycle` | Change Billing Cycle |
| `dns` | GET | `/dns` | List DNS |
| `dns` | POST | `/service/{service_id}/dns` | Add DNS Zone |
| `dns` | GET | `/service/{service_id}/dns` | List DNS for service |
| `dns` | GET | `/service/{service_id}/dns/{zone_id}` | Get DNS details |
| `dns` | DELETE | `/service/{service_id}/dns/{zone_id}` | Remove DNS zone **(real, billable or irreversible)** |
| `dns` | POST | `/service/{service_id}/dns/{zone_id}/records` | Add DNS Record |
| `dns` | PUT | `/service/{service_id}/dns/{zone_id}/records/{record_id}` | Edit DNS Record |
| `dns` | DELETE | `/service/{service_id}/dns/{zone_id}/records/{record_id}` | Remove DNS Record **(real, billable or irreversible)** |
| `dns` | PUT | `/service/{service_id}/dns/{zone_id}/comment` | Set DNS zone comment |
| `clouDns` | GET | `/service/{id}/cloudns/zones` | List DNS Zones |
| `clouDns` | GET | `/service/{id}/cloudns/zone/{domain}/records` | List Zone Records |
| `clouDns` | POST | `/service/{id}/cloudns/zone/{domain}/record` | Add DNS Record |
| `clouDns` | PUT | `/service/{id}/cloudns/zone/{domain}/record/{record}` | Edit DNS Record |
| `clouDns` | DELETE | `/service/{id}/cloudns/zone/{domain}/record/{record}` | Delete DNS Record **(real, billable or irreversible)** |
| `willExpired` | GET | `/willexpired` | List Expiring |
| `willExpired` | GET | `/willexpired/summary` | Expiring Summary |
| `willExpired` | GET | `/willexpired/config` | Module Config |
| `willExpired` | GET | `/willexpired/invoices` | Open Renewal Invoices |
| `willExpired` | GET | `/willexpired/requests` | Renewal Request Log |
| `willExpired` | GET | `/willexpired/export` | Export All |
| `willExpired` | GET | `/willexpired/{type}/{id}` | Item Detail |
| `willExpired` | POST | `/willexpired/{type}/{id}/renew` | Renew **(real, billable or irreversible)** |
| `willExpired` | GET | `/willexpired/{type}/{id}/autorenew` | Get AutoRenew |
| `willExpired` | PUT | `/willexpired/{type}/{id}/autorenew` | Set AutoRenew **(real, billable or irreversible)** |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `domains` | [Đăng ký tên miền](https://hitechcloud.vn/ten-mien) | `ten-mien` |
| `dns-zone` | [DNS Zone](https://hitechcloud.vn/ten-mien) | `dns-zone` |
