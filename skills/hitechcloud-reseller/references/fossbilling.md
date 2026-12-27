# FOSSBilling

Source: READMEs of `hitechcloud-fossbilling-core`, `-cloudserver`, `-domains` and the "Tested"
sections of the other group repositories.

## Repositories and releases (27/12/2026)

Group modules (v0.1.0 each): `cloudserver`, `gpu`, `dedicated`, `storage`, `hostingemail`, `ssl`,
`dns`, `licenses`, `services`, plus the registrar `domains`. Repository pattern:
`https://github.com/hitechcloudvn/hitechcloud-fossbilling-<group>`, for example
[hitechcloud-fossbilling-cloudserver](https://github.com/hitechcloudvn/hitechcloud-fossbilling-cloudserver)
and [hitechcloud-fossbilling-domains](https://github.com/hitechcloudvn/hitechcloud-fossbilling-domains).

The shared code [hitechcloud-fossbilling-core](https://github.com/hitechcloudvn/hitechcloud-fossbilling-core)
(v0.1.1, Packagist `hitechcloud/fossbilling-core`) is bundled in every module zip; you do not
install it separately. Per-group Composer packages are not on Packagist.

## Requirements

FOSSBilling 0.8.x, PHP 8.3+, a token `hbuat_...` and enough account credit.

## Install a service module

1. Verify and extract `hitechcloud-fossbilling-<group>-vX.Y.Z.zip` into FOSSBilling `modules/`
   (you get `modules/Servicehitechcloud<group>/`, dependencies included).
2. Admin → Extensions → activate **HiTechCloud <Group>**.
3. Settings: environment (**OTE sandbox** first), token, *pay upstream invoices from account
   credit*, markup.
4. **Test connection**, then **Import products** (created disabled; review names and prices;
   cycles 1M/3M/6M/1Y/2Y/3Y).
5. Per product, tab *Configuration*: HiTechCloud product id, suspension mode, cancellation mode,
   optional config options JSON such as `{"3656": {"21223": 1}}` (ids from
   `GET /order/{product_id}`).

## Install the registrar

Extract `hitechcloud-fossbilling-domains-vX.Y.Z.zip` into `library/Registrar/Adapter/` (you get
`HiTechCloud.php` and `HiTechCloud/`). Admin → Domain registration → Registrars → install
**HiTechCloud**, set the token; *Test mode* = OTE. Assign to TLDs and set selling prices.

## Function mapping

| FOSSBilling | User API |
|---|---|
| create + activate | `POST /order/{product_id}`, then `POST /invoice/{id}/credit`; retry only pays the open invoice |
| renew | `POST /service/{id}/renew` + credit; unpaid → fails with the reason |
| suspend / unsuspend | Per group (VM suspend, power off/on, otherwise fails unless local only) |
| cancel | `POST /service/{id}/cancel`, end of period (default) or immediate |
| uncancel | Not in the User API → fails |
| delete order | Terminates upstream (`immediate=true`) unless already cancelled, then removes the record |
| change package | Admin API `admin/servicehitechcloud<group>/change_package` → `POST /service/{id}/upgrade` (FOSSBilling has no upgrade hook) |
| client area | Service details, VM list with start / stop / reboot |

Registrar: availability, register/transfer (optional contact, `POST /domain/order`, credit),
renew, nameservers, contact (`PUT /domain/{id}/contact`), EPP, lock/unlock, privacy, details.
`deleteDomain` is refused (let the domain expire, turn off auto-renew). .vn needs legal documents
after the order.

## Tested (from the READMEs)

1. Cloud Server and Storage: release zip installed on FOSSBilling 0.8.9 (PHP 8.5) against OTE:
   import with markup, activation, renewal, package change (Cloud Server), cancellation, delete.
   VM suspension and VM list answered `501 ote_not_simulated` on OTE and were reported as errors.
2. Domains: FOSSBilling 0.8.9 against OTE (register .vn, NS, lock, privacy, EPP, renew, sync).
3. GPU, Dedicated, Hosting & Email, SSL, DNS, Licenses, Services: **not installed in
   FOSSBilling**; generated from the same core, engine calls run on OTE, CI with mock HTTP.
