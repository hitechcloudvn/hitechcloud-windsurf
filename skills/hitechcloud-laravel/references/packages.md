# HiTechCloud Laravel packages

All 24 packages are on Packagist at v0.1.1, require PHP 8.2+ and Laravel 10, 11 or 12, and depend on
[`hitechcloud/laravel-core`](https://github.com/hitechcloudvn/hitechcloud-laravel-core). Install with
`composer require hitechcloud/<x>-laravel:^0.1`, publish with `php artisan vendor:publish --tag=hitechcloud-<x>-config`
(creates `config/hitechcloud-<x>.php`). Every package also reads `<PREFIX>_TIMEOUT` and `<PREFIX>_MAX_RETRIES`;
the default base URL of `<PREFIX>_URL` is listed in each repository README.

User API packages (Compute, Data Center, Domains & DNS, GPU, Hosting & Email, Managed Services, Network, Software Licenses, Storage) share `HITECHCLOUD_API_URL` (default `https://api.hitechcloud.vn/api`, OTE `https://ote.hitechcloud.vn/api`), `HITECHCLOUD_TOKEN`, `HITECHCLOUD_TIMEOUT` and `HITECHCLOUD_MAX_RETRIES`. Other products have their own prefix and key (no key = public read API).

| Product | Composer package | Repository | Env prefix (credentials) | Facade alias / client class | Endpoints | Webhook middleware |
|---|---|---|---|---|---|---|
| AI Hub — AI Gateway | `hitechcloud/ai-laravel` | [hitechcloud-ai-laravel](https://github.com/hitechcloudvn/hitechcloud-ai-laravel) | `HITECHCLOUD_AI_*` (KEY) | `HiTechCloudAi` / `HiTechCloud\Ai\AiClient` | 23 |  |
| AI Shield | `hitechcloud/ai-shield-laravel` | [hitechcloud-ai-shield-laravel](https://github.com/hitechcloudvn/hitechcloud-ai-shield-laravel) | `HITECHCLOUD_AI_SHIELD_*` (KEY) | `HiTechCloudAiShield` / `HiTechCloud\AiShield\AiShieldClient` | 3 |  |
| Compute | `hitechcloud/compute-laravel` | [hitechcloud-compute-laravel](https://github.com/hitechcloudvn/hitechcloud-compute-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudCompute` / `HiTechCloud\Compute\ComputeClient` | 71 |  |
| Data Center | `hitechcloud/datacenter-laravel` | [hitechcloud-datacenter-laravel](https://github.com/hitechcloudvn/hitechcloud-datacenter-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudDatacenter` / `HiTechCloud\Datacenter\DatacenterClient` | 36 |  |
| Domains & DNS | `hitechcloud/domain-laravel` | [hitechcloud-domain-laravel](https://github.com/hitechcloudvn/hitechcloud-domain-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudDomain` / `HiTechCloud\Domain\DomainClient` | 69 |  |
| eInvoice Connect | `hitechcloud/einvoice-laravel` | [hitechcloud-einvoice-laravel](https://github.com/hitechcloudvn/hitechcloud-einvoice-laravel) | `HITECHCLOUD_EINVOICE_*` (KEY, SECRET) | `HiTechCloudEinvoice` / `HiTechCloud\Einvoice\EinvoiceClient` | 6 |  |
| eKYC API | `hitechcloud/ekyc-laravel` | [hitechcloud-ekyc-laravel](https://github.com/hitechcloudvn/hitechcloud-ekyc-laravel) | `HITECHCLOUD_EKYC_*` (KEY, SECRET) | `HiTechCloudEkyc` / `HiTechCloud\Ekyc\EkycClient` | 6 |  |
| Cloud GPU | `hitechcloud/gpu-laravel` | [hitechcloud-gpu-laravel](https://github.com/hitechcloudvn/hitechcloud-gpu-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudGpu` / `HiTechCloud\Gpu\GpuClient` | 53 |  |
| Hosting & Email | `hitechcloud/hosting-email-laravel` | [hitechcloud-hosting-email-laravel](https://github.com/hitechcloudvn/hitechcloud-hosting-email-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudHostingEmail` / `HiTechCloud\HostingEmail\HostingEmailClient` | 42 |  |
| ID (OAuth 2.0 / OpenID Connect) | `hitechcloud/id-laravel` | [hitechcloud-id-laravel](https://github.com/hitechcloudvn/hitechcloud-id-laravel) | `HITECHCLOUD_ID_*` (no key) | `HiTechCloudId` / `HiTechCloud\Id\IdClient` | 11 |  |
| Legal Docs | `hitechcloud/legaldocs-laravel` | [hitechcloud-legaldocs-laravel](https://github.com/hitechcloudvn/hitechcloud-legaldocs-laravel) | `HITECHCLOUD_LEGALDOCS_*` (KEY) | `HiTechCloudLegaldocs` / `HiTechCloud\Legaldocs\LegaldocsClient` | 3 |  |
| Licensing (ELMS) | `hitechcloud/licensing-laravel` | [hitechcloud-licensing-laravel](https://github.com/hitechcloudvn/hitechcloud-licensing-laravel) | `HITECHCLOUD_LICENSING_*` (KEY, SECRET) | `HiTechCloudLicensing` / `HiTechCloud\Licensing\LicensingClient` | 20 |  |
| Managed DNS | `hitechcloud/managed-dns-laravel` | [hitechcloud-managed-dns-laravel](https://github.com/hitechcloudvn/hitechcloud-managed-dns-laravel) | `HITECHCLOUD_MANAGED_DNS_*` (KEY) | `HiTechCloudManagedDns` / `HiTechCloud\ManagedDns\ManagedDnsClient` | 4 |  |
| Managed Services | `hitechcloud/managed-services-laravel` | [hitechcloud-managed-services-laravel](https://github.com/hitechcloudvn/hitechcloud-managed-services-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudManagedServices` / `HiTechCloud\ManagedServices\ManagedServicesClient` | 11 |  |
| Network | `hitechcloud/network-laravel` | [hitechcloud-network-laravel](https://github.com/hitechcloudvn/hitechcloud-network-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudNetwork` / `HiTechCloud\Network\NetworkClient` | 17 |  |
| Pay Connect | `hitechcloud/payconnect-laravel` | [hitechcloud-payconnect-laravel](https://github.com/hitechcloudvn/hitechcloud-payconnect-laravel) | `HITECHCLOUD_PAYCONNECT_*` (KEY, SECRET, WEBHOOK_SECRET, WEBHOOK_TOLERANCE) | `HiTechCloudPayconnect` / `HiTechCloud\Payconnect\PayconnectClient` | 7 | yes |
| PDP Suite — Consent API | `hitechcloud/pdp-laravel` | [hitechcloud-pdp-laravel](https://github.com/hitechcloudvn/hitechcloud-pdp-laravel) | `HITECHCLOUD_PDP_*` (no key) | `HiTechCloudPdp` / `HiTechCloud\Pdp\PdpClient` | 3 |  |
| Private PKI — Public Repository | `hitechcloud/pki-laravel` | [hitechcloud-pki-laravel](https://github.com/hitechcloudvn/hitechcloud-pki-laravel) | `HITECHCLOUD_PKI_*` (no key) | `HiTechCloudPki` / `HiTechCloud\Pki\PkiClient` | 7 |  |
| RDAP | `hitechcloud/rdap-laravel` | [hitechcloud-rdap-laravel](https://github.com/hitechcloudvn/hitechcloud-rdap-laravel) | `HITECHCLOUD_RDAP_*` (no key) | `HiTechCloudRdap` / `HiTechCloud\Rdap\RdapClient` | 9 |  |
| Registrar | `hitechcloud/registrar-laravel` | [hitechcloud-registrar-laravel](https://github.com/hitechcloudvn/hitechcloud-registrar-laravel) | `HITECHCLOUD_REGISTRAR_*` (KEY, WEBHOOK_SECRET, WEBHOOK_TOLERANCE) | `HiTechCloudRegistrar` / `HiTechCloud\Registrar\RegistrarClient` | 51 | yes |
| Sender | `hitechcloud/sender-laravel` | [hitechcloud-sender-laravel](https://github.com/hitechcloudvn/hitechcloud-sender-laravel) | `HITECHCLOUD_SENDER_*` (KEY, WEBHOOK_SECRET, WEBHOOK_TOLERANCE) | `HiTechCloudSender` / `HiTechCloud\Sender\SenderClient` | 44 | yes |
| Software Licenses | `hitechcloud/software-licenses-laravel` | [hitechcloud-software-licenses-laravel](https://github.com/hitechcloudvn/hitechcloud-software-licenses-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudSoftwareLicenses` / `HiTechCloud\SoftwareLicenses\SoftwareLicensesClient` | 13 |  |
| Status Page | `hitechcloud/status-page-laravel` | [hitechcloud-status-page-laravel](https://github.com/hitechcloudvn/hitechcloud-status-page-laravel) | `HITECHCLOUD_STATUS_PAGE_*` (WEBHOOK_SECRET, WEBHOOK_TOLERANCE) | `HiTechCloudStatusPage` / `HiTechCloud\StatusPage\StatusPageClient` | 4 | yes |
| Storage | `hitechcloud/storage-laravel` | [hitechcloud-storage-laravel](https://github.com/hitechcloudvn/hitechcloud-storage-laravel) | User API: `HITECHCLOUD_API_URL`, `HITECHCLOUD_TOKEN` | `HiTechCloudStorage` / `HiTechCloud\Storage\StorageClient` | 20 |  |

Webhook middleware aliases: `hitechcloud.payconnect.webhook`, `hitechcloud.registrar.webhook`, `hitechcloud.sender.webhook`, `hitechcloud.status-page.webhook`.

Artisan per package: `php artisan hitechcloud:<x>:ping`, `php artisan hitechcloud:<x>:endpoints`; shared: `php artisan hitechcloud:about`.
