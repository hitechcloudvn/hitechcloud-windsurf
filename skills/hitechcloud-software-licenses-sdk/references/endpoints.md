# HiTechCloud Software Licenses endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-software-licenses-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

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
| `openProviderLicenses` | GET | `/service/{id}/openproviderlicenses/details` | License Details |
| `openProviderLicenses` | GET | `/service/{id}/openproviderlicenses/key` | License Key |
| `softwareLicensing` | GET | `/service/{id}/licensing/status` | License Status |
| `softwareLicensing` | GET | `/service/{id}/licensing/details` | License Details |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `cpanel` | [cPanel/WHM](https://hitechcloud.vn/cpanel-whm) | `cpanel-whm` |
| `directadmin` | [DirectAdmin](https://hitechcloud.vn/directadmin-license) | `directadmin-license` |
| `plesk` | [Plesk](https://hitechcloud.vn/plesk-obsidian-license) | `plesk-obsidian` |
| `cloudlinux` | [CloudLinux](https://hitechcloud.vn/cloudlinux-license) | `cloudlinux-license` |
| `jetbackup` | [JetBackup](https://hitechcloud.vn/jetbackup-license) | `jetbackup` |
| `imunify360` | [Imunify360](https://hitechcloud.vn/imunify360-license) | `imunify360` |
| `litespeed` | [LiteSpeed Enterprise](https://hitechcloud.vn/litespeed-enterprise) | `litespeed` |
| `softaculous` | [Softaculous](https://hitechcloud.vn/softaculous-license) | `softaculous` |
| `kaspersky` | [Kaspersky](https://hitechcloud.vn/hitechcloud-x-microsoft) | `phan-mem-kaspersky`, `kaspersky` |
| `microsoft` | [Microsoft](https://hitechcloud.vn/hitechcloud-x-microsoft) | `microsoft-365`, `microsoft-copilot`, `microsoft-dynamics-365`, `microsoft-power-platform`, `microsoft-security`, `microsoft-teams`, `microsoft-spla`, `microsoft-volume-licensing`, `microsoft-applications`, `microsoft-windows`, `microsoft-nonprofit`, `microsoft-azure` |
| `hostbill-whmcs-module` | [Module HostBill and WHMCS](https://hitechcloud.vn/dich-vu-developer-module-hostbill-whmcs-chuyen-nghiep) | `module-hostbill` |
