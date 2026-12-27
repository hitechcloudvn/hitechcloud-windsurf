# BILLmanager 6

Source: READMEs of `hitechcloud-billmanager-core`, `-cloudserver` and `-domains`.

## Repositories and releases (27/12/2026)

| Group | Repository | Processing module | Product types accepted |
|---|---|---|---|
| Cloud Server | [hitechcloud-billmanager-cloudserver](https://github.com/hitechcloudvn/hitechcloud-billmanager-cloudserver) | `pmhitechcloudcloudserver` | `hitechcloudcloudserver`, `vds` |
| Cloud GPU | [hitechcloud-billmanager-gpu](https://github.com/hitechcloudvn/hitechcloud-billmanager-gpu) | `pmhitechcloudgpu` | `hitechcloudgpu`, `vds` |
| Dedicated & Colocation | [hitechcloud-billmanager-dedicated](https://github.com/hitechcloudvn/hitechcloud-billmanager-dedicated) | `pmhitechclouddedicated` | `hitechclouddedicated`, `dedic`, `colocation` |
| Storage & Backup | [hitechcloud-billmanager-storage](https://github.com/hitechcloudvn/hitechcloud-billmanager-storage) | `pmhitechcloudstorage` | `hitechcloudstorage`, `storage`, `backupservice` |
| Hosting & Email | [hitechcloud-billmanager-hostingemail](https://github.com/hitechcloudvn/hitechcloud-billmanager-hostingemail) | `pmhitechcloudhostingemail` | `hitechcloudhostingemail`, `vhost` |
| SSL | [hitechcloud-billmanager-ssl](https://github.com/hitechcloudvn/hitechcloud-billmanager-ssl) | `pmhitechcloudssl` | `hitechcloudssl` |
| DNS | [hitechcloud-billmanager-dns](https://github.com/hitechcloudvn/hitechcloud-billmanager-dns) | `pmhitechclouddns` | `hitechclouddns`, `dnshost` |
| Licenses | [hitechcloud-billmanager-licenses](https://github.com/hitechcloudvn/hitechcloud-billmanager-licenses) | `pmhitechcloudlicenses` | `hitechcloudlicenses` |
| Services | [hitechcloud-billmanager-services](https://github.com/hitechcloudvn/hitechcloud-billmanager-services) | `pmhitechcloudservices` | `hitechcloudservices` |
| Domains | [hitechcloud-billmanager-domains](https://github.com/hitechcloudvn/hitechcloud-billmanager-domains) | `pmhitechclouddomains` | `domain` |

All at v0.1.0. Shared code [hitechcloud-billmanager-core](https://github.com/hitechcloudvn/hitechcloud-billmanager-core)
(v0.1.0, Packagist `hitechcloud/billmanager-core`) is bundled in every zip.

## Honest limitations (read first)

1. **Not run on a real BILLmanager yet.** BILLmanager is commercial, its trial needs a dedicated
   server and none was available. The modules follow ISPsystem's documentation and PHP example and
   are tested with a protocol simulation (real executables, simulated database and `mgrctl`, mock
   User API) and on OTE. Test on your own BILLmanager with OTE first and report problems.
2. **Commands not implemented:** `import_pricelist` / `sync_pricelist` (tariffs are created by
   hand), `stat`, `changepassword`, `transition_controlpanel`; for domains also `import`, `whois`,
   document upload/verification and extra per-TLD fields.
3. The tariff form `pricelist.pmhitechcloud<group>` follows ISPsystem's Nextcloud example; if your
   BILLmanager does not show it, use the *Product map* setting.
4. Standard product types (`vds`, `dedic`, `vhost`, ...) may require type-specific fields when a
   service is opened; the custom types `hitechcloud<group>` are recommended.
5. Add-on changes are not forwarded; suspension outside cloud server, GPU and dedicated, withdrawing
   a cancellation and deleting domains are not in the User API.

## Requirements

BILLmanager 6 on AlmaLinux 9 or Ubuntu 24.04, `php-cli` 8.1+ with `pdo_mysql`, `simplexml`, `dom`,
`curl`, `mbstring`, and `proc_open` allowed (the module calls `mgrctl`). A token `hbuat_...` is
strongly recommended: each BILLmanager call is a new process, so e-mail + password means one
rate-limited sign-in per call, and 2FA accounts require a token.

## Install

1. Download `hitechcloud-billmanager-<group>-vX.Y.Z.zip` and `SHA256SUMS`, check with
   `sha256sum -c SHA256SUMS`, unzip on the BILLmanager server and run
   `sh hitechcloud-billmanager-<group>/install.sh` as root. The script copies the processing
   executable, its XML description and the bundled library into the BILLmanager (mgr5) directory
   and clears the BILLmanager XML cache.
2. *Products → Product types → Add*: internal name exactly `hitechcloud<group>` (recommended).
3. *Integration → Processing modules → Add → HiTechCloud <Group>*, fill settings, *Check
   connection* (`GET /details`).
4. Create tariffs of that product type with this module and link each to a HiTechCloud product.

## Settings

Environment (Production or OTE sandbox, start with OTE), API token, Email/Password (only without a
token), Pay from account credit (off: pay on my.hitechcloud.vn and restart the operation),
Suspension (fail with a task, or BILLmanager only), Closing a service (end of paid period or
immediately), Hostname domain (services without a `domain` parameter are ordered as
`s<service id>.<domain>`), Product map. Domains add *Create contacts*; the default suspension for
domains is "BILLmanager only".

## Tariff → product

Lookup order: tariff parameters `hitechcloud_product_id` / `hitechcloud_config`, then *Product
map* (one line per tariff, `<tariff id>=<product id> [config options JSON]`, for example
`12=3028 {"3656":{"21223":1}}`), then the tariff internal name if numeric. The order period gives
the cycle (1, 3, 6, 12, 24, 36, 48, 60 months). List products and marked-up prices with the
bundled catalog tool (run from the BILLmanager directory where `install.sh` put the library):

```bash
HITECHCLOUD_TOKEN="$HITECHCLOUD_TOKEN" lib/hitechcloud-billmanager-cloudserver/vendor/bin/hitechcloud-billmanager-catalog cloudserver --markup=1.2 --rounding=1000
```

## Command mapping (service modules)

| Command | User API | Completion |
|---|---|---|
| `open` | `POST /order/{product}` + `POST /invoice/{id}/credit`; id saved as `hitechcloud_service_id`, retry never orders twice | `<itemtype>.open` |
| `prolong` | `POST /service/{id}/renew` + credit, once per expiry date | `service.postprolong` |
| `suspend` / `resume` | Cloud server, GPU: every VM; dedicated: power off/on; others: error + task, or BILLmanager only | `service.postsuspend` / `service.postresume` |
| `setparam` | tariff change → `POST /service/{id}/upgrade`; refused → `service.changepricelist.rollback` | `service.postsetparam` |
| `close` | `POST /service/{id}/cancel` (end of period default, or immediate) | `service.postclose` |
| `sync_item` | `GET /service/{id}` → `hitechcloud_status`, `hitechcloud_next_due` (customer expiry not overwritten) | `service.saveparam` |
| `check_connection` / `tune_connection` / `features` | `GET /details` / form lists / module description | - |

Domains: `open` and `transfer` (contact once, lookup, `POST /domain/order`, credit) →
`domain.open`; `prolong`; `update_ns`; `cancel_prolong` and `close` turn auto-renew off (no
deletion); `sync_item` sets expiry date and status.

Errors are stored on the running operation so BILLmanager retries; configuration errors (or after
10 attempts) switch it to manual and open a task for the module's department.

## Tested (from the READMEs)

Protocol simulation in CI for every module; on OTE (27/12/2026) the executables ran through the
simulated BILLmanager against the real OTE API (cloud server: `open`, `sync_item`, `prolong`,
`close` passed; `suspend`/`resume` got `501 ote_not_simulated`). Not verified on production.
