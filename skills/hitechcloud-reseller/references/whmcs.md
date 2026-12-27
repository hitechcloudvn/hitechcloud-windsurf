# WHMCS

Source: READMEs of `hitechcloud-whmcs-core`, `hitechcloud-whmcs-cloud-server`,
`hitechcloud-whmcs-domains` and `hitechcloud-whmcs-services`. Read the repository README for
anything not listed here.

## Repositories and releases (27/12/2026)

| Repository | Module | Latest release |
|---|---|---|
| [hitechcloud-whmcs-core](https://github.com/hitechcloudvn/hitechcloud-whmcs-core) | addon `hitechcloud` (HiTechCloud Reseller) | v0.1.1 |
| [hitechcloud-whmcs-cloud-server](https://github.com/hitechcloudvn/hitechcloud-whmcs-cloud-server) | server `hitechcloud_cloudserver` | v0.1.0 |
| [hitechcloud-whmcs-dedicated](https://github.com/hitechcloudvn/hitechcloud-whmcs-dedicated) | server `hitechcloud_dedicated` | v0.1.0 |
| [hitechcloud-whmcs-gpu](https://github.com/hitechcloudvn/hitechcloud-whmcs-gpu) | server `hitechcloud_gpu` | v0.1.0 |
| [hitechcloud-whmcs-storage](https://github.com/hitechcloudvn/hitechcloud-whmcs-storage) | server `hitechcloud_storage` | v0.1.0 |
| [hitechcloud-whmcs-hosting-email](https://github.com/hitechcloudvn/hitechcloud-whmcs-hosting-email) | server `hitechcloud_hostingemail` | v0.1.0 |
| [hitechcloud-whmcs-ssl](https://github.com/hitechcloudvn/hitechcloud-whmcs-ssl) | server `hitechcloud_ssl` | v0.1.0 |
| [hitechcloud-whmcs-dns](https://github.com/hitechcloudvn/hitechcloud-whmcs-dns) | server `hitechcloud_dns` | v0.1.0 |
| [hitechcloud-whmcs-licenses](https://github.com/hitechcloudvn/hitechcloud-whmcs-licenses) | server `hitechcloud_licenses` | v0.1.0 |
| [hitechcloud-whmcs-services](https://github.com/hitechcloudvn/hitechcloud-whmcs-services) | server `hitechcloud_services` (generic, any other orderable product) | v0.1.0 |
| [hitechcloud-whmcs-domains](https://github.com/hitechcloudvn/hitechcloud-whmcs-domains) | registrar `hitechcloud` | v0.1.1 |

Each release has `hitechcloud-whmcs-<group>-<version>.zip` and `SHA256SUMS`. The core's Composer
name `hitechcloud/whmcs-reseller-core` is **not on Packagist**; install from the zip. The core
bundles the official PHP SDK (`hitechcloud/sdk` 2.1.0) in `vendor/`.

Do not confuse with the older repository `hitechcloud-whmcs`, a separate VM module for the
HiTechCloud CMP that uses application credentials.

## Requirements

WHMCS 8.x on PHP 8.1 to 8.4 with `curl`, `json`, `mbstring`; a HiTechCloud account with credit and
a personal access token (`hbuat_...`).

## Install

1. Unzip `hitechcloud-whmcs-core-<version>.zip` into the WHMCS root
   (`modules/addons/hitechcloud/`).
2. System Settings → Addon Modules → **HiTechCloud Reseller** → Activate, grant your admin role.
3. Addons → HiTechCloud Reseller → **Settings**: environment `ote` first, paste the token (or use
   the **Login** tab: e-mail + password with 2FA, exchanged for a token), markup, exchange rate,
   currency. Credentials are stored encrypted with WHMCS `encrypt()`.
4. Unzip each group zip into the WHMCS root (`modules/servers/hitechcloud_<group>/`) and the
   registrar zip (`modules/registrars/hitechcloud/`).
5. Optional per-server token: System Settings → Servers → server of type `hitechcloud_<group>`,
   hostname `api.hitechcloud.vn` or `ote.hitechcloud.vn`, token as password.
6. Addons → HiTechCloud Reseller → **Import**: pick upstream products, a product group and the
   module. Products are created hidden; review description and price, then make them visible.
7. Domains: System Settings → Domain Registrars → **HiTechCloud** → Activate (empty token = the
   addon's token, `ote` to test), then Domain Pricing → import TLDs and set prices.

## Pricing and sync

1. Price = cost × exchange rate × (1 + markup %) + fixed markup, rounded.
2. `DailyCronJob` hook: upstream status (report only by default); optional next due date, price
   refresh and mirroring upstream cancellation.
3. Every API call goes to the WHMCS module log with tokens and passwords masked.
4. Status map: upstream Active / Pending / Suspended / Terminated / Cancelled / Fraud → WHMCS.

## Product settings (service modules)

Upstream product ID, Billing cycle (`auto` or fixed), On suspend (`local` or `poweroff`), On
terminate (`end` or `immediate`), Auto-pay upstream, Option map (`WHMCS option name = upstream
custom field ID`, one per line), Client actions.

## Function mapping

| WHMCS | Upstream |
|---|---|
| CreateAccount | `POST /order/{product}`, invoice paid from credit; retry pays the same invoice |
| Suspend / Unsuspend | Local, optionally power off/on upstream |
| TerminateAccount | `POST /service/{id}/cancel` (end of period or immediate), reported as a request |
| Renew | `POST /service/{id}/renew` + credit |
| ChangePackage | Only if `GET /service/{id}/upgrade` offers the new product |
| TestConnection | `GET /details` |
| Client area actions | Shown only when `GET /service/{id}/methods` lists the route (cloud server: start, stop, shutdown, reboot, reset, reset password, rebuild, console, rescue, snapshot, backup, restart app) |

Registrar: register/transfer (contact with Vietnamese fields for .vn, `POST /domain/order`),
renew, nameservers, registrar lock, EPP code, ID protection (refused for .vn), DNS records,
sync, availability (unknown answers are reported as unknown), TLD cost prices. Not supported:
domain deletion, glue records, contact editing after registration.
