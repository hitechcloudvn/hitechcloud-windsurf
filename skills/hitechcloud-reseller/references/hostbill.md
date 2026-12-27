# HostBill

Source: READMEs of `hitechcloud-hostbill-core`, `hitechcloud-hostbill-cloud-server` and
`hitechcloud-hostbill-domains`. Read the repository README for anything not listed here.

## Repositories and releases (27/12/2026)

| Repository | Module | Latest release |
|---|---|---|
| [hitechcloud-hostbill-core](https://github.com/hitechcloudvn/hitechcloud-hostbill-core) | plugin `hitechcloud_reseller` (Other module) | v0.1.1 |
| [hitechcloud-hostbill-cloud-server](https://github.com/hitechcloudvn/hitechcloud-hostbill-cloud-server) | Hosting module `hitechcloud_cloudserver` | v0.1.0 |
| [hitechcloud-hostbill-dedicated](https://github.com/hitechcloudvn/hitechcloud-hostbill-dedicated) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-gpu](https://github.com/hitechcloudvn/hitechcloud-hostbill-gpu) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-storage](https://github.com/hitechcloudvn/hitechcloud-hostbill-storage) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-hosting-email](https://github.com/hitechcloudvn/hitechcloud-hostbill-hosting-email) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-ssl](https://github.com/hitechcloudvn/hitechcloud-hostbill-ssl) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-dns](https://github.com/hitechcloudvn/hitechcloud-hostbill-dns) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-licenses](https://github.com/hitechcloudvn/hitechcloud-hostbill-licenses) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-services](https://github.com/hitechcloudvn/hitechcloud-hostbill-services) | Hosting module | v0.1.0 |
| [hitechcloud-hostbill-domains](https://github.com/hitechcloudvn/hitechcloud-hostbill-domains) | Domain module `hitechcloud_domains` | v0.1.1 |

Each release has `hitechcloud-hostbill-<group>-<version>.zip` and `SHA256SUMS`. The core's
Composer name `hitechcloud/hostbill-reseller-core` is **not on Packagist**; install from the zip.

## Requirements

HostBill on PHP 8.1 to 8.4 with `curl`, `json`, `mbstring`, `pdo_mysql`; a HiTechCloud account
with credit and a personal access token.

## Install

1. Unzip the core zip into the HostBill root (`includes/modules/Other/hitechcloud_reseller`, SDK in
   `vendor/`).
2. Settings → Modules → Plugins → activate **HiTechCloud Reseller** (creates its three tables).
3. Extras → HiTechCloud Reseller → **Settings**: environment `ote` first, token or the **Login**
   tab, markup, exchange rate. Credentials are stored encrypted with HostBill
   `Utilities::encrypt()`.
4. Unzip each group zip into the HostBill root (`includes/modules/Hosting/hitechcloud_<group>`),
   activate it in Settings → Modules → Hosting Modules.
5. Settings → Apps → add a connection of that type: hostname `api.hitechcloud.vn` or
   `ote.hitechcloud.vn`, password = token (empty = token of the core plugin). Test connection.
6. Extras → HiTechCloud Reseller → **Import**: pick products, a category and the module. Products
   are created hidden.
7. Domains: unzip into `includes/modules/Domain/hitechcloud_domains`, activate **HiTechCloud
   Domains** in Settings → Modules → Domain Modules (token, environment, auto-pay, registrant
   contacts, currency), assign it to TLDs and set prices.

## Pricing and sync

1. Recurring price = cost × exchange rate × (1 + markup %) + fixed markup, rounded.
2. Cron sync on every HostBill cron run, throttled to "sync every N minutes": status (report only
   by default), optional next due date, mirroring cancellation, price refresh.
3. Own API log (Extras → HiTechCloud Reseller → Log), tokens masked, last 5000 calls kept.

## Known limits of v0.1.x (from the README)

1. Product import writes the HostBill product tables directly; prices go to the main currency only.
2. Service actions are in the client area widget; the admin account page shows the upstream link
   but has no per-action buttons yet.
3. The cron sync uses the token stored in the core plugin.
4. To link an existing upstream service, type its ID in the account detail "HiTechCloud service ID".

## Function mapping

Same as WHMCS (see [whmcs.md](whmcs.md)): Create = order + credit payment (idempotent retry),
Suspend local or power off, Terminate = cancellation request, Renewal = renew + credit,
ChangePackage only when offered by `GET /service/{id}/upgrade`, testConnection = `GET /details`.
Domain module: register, transfer, renew, nameservers, lock, EPP, ID protection (refused for .vn),
DNS, sync, lookup, TLD cost prices; Delete is refused (no domain deletion in the User API); no glue
records or contact editing after registration.
