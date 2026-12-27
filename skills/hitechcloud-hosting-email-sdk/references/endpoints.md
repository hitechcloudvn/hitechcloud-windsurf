# HiTechCloud Hosting & Email endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-hosting-email-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `sslCertificates` | GET | `/certificate` | List SSL Certificates |
| `sslCertificates` | GET | `/certificate/{id}` | Certificate details |
| `sslCertificates` | GET | `/certificate/{id}/crt` | Download certificate |
| `sslCertificates` | GET | `/certificate/order` | List available certificates |
| `sslCertificates` | POST | `/certificate/order` | Order new certificates **(real, billable or irreversible)** |
| `sslCertificates` | GET | `/certificate/order/{product_id}/software` | List server software for certificates |
| `services` | GET | `/service` | List services |
| `services` | GET | `/service/{id}` | Service details |
| `services` | GET | `/service/{id}/methods` | List service methods |
| `services` | POST | `/service/{id}/cancel` | Cancel Service **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/label` | Service label |
| `services` | POST | `/service/{id}/label` | Change service label |
| `services` | POST | `/service/{id}/renew` | Manual Service Renew **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/cycle` | List Billing Cycle |
| `services` | POST | `/service/{id}/cycle` | Change Billing Cycle |
| `hostingServices` | GET | `/service/{id}/reinstall` | Reinstal Details |
| `hostingServices` | POST | `/service/{id}/reinstall` | Reinstall Server **(real, billable or irreversible)** |
| `hostingServices` | GET | `/service/{id}/status` | Server Power status |
| `hostingServices` | POST | `/service/{id}/reset` | Reset Server **(real, billable or irreversible)** |
| `hostingServices` | GET | `/service/{id}/bandwidth` | Server Bandwidth |
| `daouSignSsl` | GET | `/service/{id}/daousign_ssl/status` | Certificate Status |
| `daouSignSsl` | GET | `/service/{id}/daousign_ssl/dcv-methods` | Supported DCV Methods |
| `daouSignSsl` | GET | `/service/{id}/daousign_ssl/certificate` | Download Certificate |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/status` | Certificate Status |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/dcv-methods` | Supported DCV Methods |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/certificate` | Download Certificate |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/auth-info` | Validation Details |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/dcv-status` | DCV Status |
| `webNicSsl` | POST | `/service/{id}/webnic_ssl/change-dcv-method` | Change DCV Method |
| `webNicSsl` | POST | `/service/{id}/webnic_ssl/resend-approver-email` | Resend Approver Email |
| `webNicSsl` | GET | `/service/{id}/webnic_ssl/csr` | Decode CSR |
| `webNicSsl` | POST | `/service/{id}/webnic_ssl/generate-csr` | Generate CSR |
| `webNicSslV3` | GET | `/service/{id}/webnic_ssl_v3/status` | Certificate Status |
| `webNicSslV3` | GET | `/service/{id}/webnic_ssl_v3/dcv-methods` | Supported DCV Methods |
| `webNicSslV3` | GET | `/service/{id}/webnic_ssl_v3/certificate` | Download Certificate |
| `daouSignSslV2` | GET | `/service/{id}/daousign_ssl_v2/status` | Certificate Status |
| `daouSignSslV2` | GET | `/service/{id}/daousign_ssl_v2/dcv-methods` | Supported DCV Methods |
| `daouSignSslV2` | GET | `/service/{id}/daousign_ssl_v2/certificate` | Download Certificate |
| `hiTechCloudPmg` | GET | `/service/{id}/htcpmg/config` | Mail filtering configuration |
| `hiTechCloudPmg` | POST | `/service/{id}/htcpmg/domains` | Add a domain |
| `hiTechCloudPmg` | POST | `/service/{id}/htcpmg/transport` | Set target mail server |
| `hiTechCloudPmg` | GET | `/service/{id}/htcpmg/stats` | Mail statistics |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `v-hosting` | [V-Hosting](https://hitechcloud.vn/v-hosting) | `v---hosting`, `40-nvme-hosting` |
| `hitechmail` | [HiTechMail](https://hitechcloud.vn/hitechmail) | `hitechmail` |
| `vmail` | [vMail](https://hitechcloud.vn/vmail) | `vmail---email-t-n-mi-n-gi--r-` |
| `email-server` | [Email Server](https://hitechcloud.vn/email-server) | `email-server` |
| `google-workspace` | [Google Workspace](https://hitechcloud.vn/google-workspace) | `google-workspace` |
| `ssl-certificates` | [SSL Certificates](https://hitechcloud.vn/ssl-certificates) | `sectigo-ssl`, `digicert-ssl`, `globalsign-ssl-certifcates`, `code-signing-certificate`, `ssl` |
