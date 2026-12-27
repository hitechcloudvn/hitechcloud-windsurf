# Blesta

Source: READMEs of `hitechcloud-blesta-core`, `-cloudserver` and `-domains`.

## Repositories and releases (27/12/2026)

Modules `hitechcloud_<group>` (v0.1.0 each) for `cloudserver`, `gpu`, `dedicated`, `storage`,
`hostingemail`, `ssl`, `dns`, `licenses`, `services`, and the registrar `hitechcloud_domains`.
Repository pattern `https://github.com/hitechcloudvn/hitechcloud-blesta-<group>`, for example
[hitechcloud-blesta-cloudserver](https://github.com/hitechcloudvn/hitechcloud-blesta-cloudserver) and
[hitechcloud-blesta-domains](https://github.com/hitechcloudvn/hitechcloud-blesta-domains).
Shared code [hitechcloud-blesta-core](https://github.com/hitechcloudvn/hitechcloud-blesta-core)
(v0.1.1, Packagist `hitechcloud/blesta-core`) is bundled in each zip.

## Important limitation

**Not run on a real Blesta.** Blesta is commercial and no licence was available. The HiTechCloud
calls were run on OTE and the Blesta glue is unit-tested against stubs with a mock HTTP handler.
Always try a staging Blesta with the OTE environment first and report problems on the repository.

## Requirements

Blesta 5.x / 6.x, PHP 8.2+, token `hbuat_...`, enough account credit.

## Install

1. Verify and extract `hitechcloud-blesta-<group>-vX.Y.Z.zip` into `components/modules/` (you get
   `components/modules/hitechcloud_<group>/` with `vendor/`).
2. Settings → Company → Modules → Available → install **HiTechCloud <Group>**, add an account
   (module row): environment **OTE sandbox** first, token (stored encrypted), *pay upstream
   invoices from account credit*. Saving tests `GET /details`.
3. Module manage page → **Import products** (markup, rounding, currency/rate): packages created
   inactive, one per cycle (1/3/6 months, 1 to 5 years). Review and activate.
4. Domains: install **HiTechCloud Domains**, add an account, create a domain package (or use the
   Domains plugin) and set TLD prices.

## Function mapping

| Blesta | User API |
|---|---|
| `addService` | `POST /order/{id}` + `POST /invoice/{id}/credit`; if payment fails, ids are kept and the HiTechCloud tab shows *Pay upstream invoice* |
| `renewService` | `POST /service/{id}/renew` + credit |
| `suspendService` / `unsuspendService` | Per group |
| `cancelService` | `POST /service/{id}/cancel`, immediate (default) or end of period |
| `uncancelService` | Not in the User API → error |
| `changeServicePackage` | `POST /service/{id}/upgrade` + credit |

Registrar: availability, register/transfer, renew, nameservers, lock, contacts, EPP tab;
`cancelService` turns auto-renew off (domains cannot be deleted); `suspendService` and
`updateEppCode` return an error.
