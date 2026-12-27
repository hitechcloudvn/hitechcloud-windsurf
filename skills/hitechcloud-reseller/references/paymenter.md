# Paymenter

Source: READMEs of `hitechcloud-paymenter-core`, `-cloudserver` and the "Tested" sections of the
other group repositories.

## Repositories and releases (27/12/2026)

| Repository | Extension | Release |
|---|---|---|
| [hitechcloud-paymenter-cloudserver](https://github.com/hitechcloudvn/hitechcloud-paymenter-cloudserver) | `HiTechCloudCloudserver` | v0.1.0 |
| [hitechcloud-paymenter-gpu](https://github.com/hitechcloudvn/hitechcloud-paymenter-gpu) | `HiTechCloudGpu` | v0.1.0 |
| [hitechcloud-paymenter-dedicated](https://github.com/hitechcloudvn/hitechcloud-paymenter-dedicated) | `HiTechCloudDedicated` | v0.1.0 |
| [hitechcloud-paymenter-storage](https://github.com/hitechcloudvn/hitechcloud-paymenter-storage) | `HiTechCloudStorage` | v0.1.0 |
| [hitechcloud-paymenter-hostingemail](https://github.com/hitechcloudvn/hitechcloud-paymenter-hostingemail) | `HiTechCloudHostingemail` | v0.1.0 |
| [hitechcloud-paymenter-ssl](https://github.com/hitechcloudvn/hitechcloud-paymenter-ssl) | `HiTechCloudSsl` | v0.1.0 |
| [hitechcloud-paymenter-dns](https://github.com/hitechcloudvn/hitechcloud-paymenter-dns) | `HiTechCloudDns` | v0.1.0 |
| [hitechcloud-paymenter-licenses](https://github.com/hitechcloudvn/hitechcloud-paymenter-licenses) | `HiTechCloudLicenses` | v0.1.0 |
| [hitechcloud-paymenter-services](https://github.com/hitechcloudvn/hitechcloud-paymenter-services) | `HiTechCloudServices` | v0.1.0 |

**No domains**: Paymenter has no registrar extension type. The shared code
[hitechcloud-paymenter-core](https://github.com/hitechcloudvn/hitechcloud-paymenter-core) (v0.1.1,
Packagist `hitechcloud/paymenter-core`) is bundled in each zip.

## Requirements

Paymenter 1.6+, PHP 8.3+, token `hbuat_...`, enough account credit. Guzzle comes from Paymenter
(the README reports the SDK ran against Paymenter's Guzzle 8 on OTE without problems).

## Install

1. Verify and extract `hitechcloud-paymenter-<group>-vX.Y.Z.zip` into `extensions/Servers/` (you
   get `extensions/Servers/HiTechCloud<Group>/` with bundled libraries in `lib/`).
2. Admin → Servers → New: extension **HiTechCloud <Group>**. Environment **OTE sandbox** first,
   token, *pay from account credit*, *renew on payment*. Saving tests the connection.
3. Import products:

   ```bash
   php artisan hitechcloud:import cloudserver --server=<server id> --markup=1.2 --rounding=1000 --currency=VND --dry-run
   ```

   Add `--rate=` if your currency is not VND and `--publish` to make products visible. Or create a
   product by hand and pick the HiTechCloud product in its server settings.

## Function mapping

| Paymenter | User API |
|---|---|
| `createServer` (first invoice paid) | `POST /order/{product_id}` + `POST /invoice/{id}/credit`; retry only pays the open invoice |
| Renewal invoice paid | Listener on `Invoice\Paid` → `POST /service/{id}/renew` + credit (Paymenter has no renewal hook; can be turned off) |
| `suspendServer` / `unsuspendServer` | Per group (VM suspend, power off/on, otherwise fails unless local only) |
| `terminateServer` | `POST /service/{id}/cancel` `immediate=true` (skipped if already cancelled) |
| `upgradeServer` | `POST /service/{id}/upgrade` + credit |
| `getActions` | Status, next due, domain, IP; Start / Stop / Reboot VM buttons |
| `testConfig` | `GET /details` |

Plans must use 1/3/6 months or 1 to 5 years; other periods are refused before ordering.

## Tested (from the READMEs)

Only the **Storage** extension was installed and run end to end in Paymenter 1.6.1 against OTE.
Cloud Server passed the connection test inside Paymenter; the other extensions were **not** run
inside Paymenter (same core, engine calls run on OTE, CI with mock HTTP).
