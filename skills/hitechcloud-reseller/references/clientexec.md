# ClientExec

Source: READMEs of `hitechcloud-clientexec-core`, `-cloudserver` and `-domains`.

## Repositories and releases (27/12/2026)

Server plugins `hitechcloud<group>` (v0.1.0 each) for `cloudserver`, `gpu`, `dedicated`,
`storage`, `hostingemail`, `ssl`, `dns`, `licenses`, `services`, and the registrar plugin
`hitechcloud`. Repository pattern `https://github.com/hitechcloudvn/hitechcloud-clientexec-<group>`,
for example [hitechcloud-clientexec-cloudserver](https://github.com/hitechcloudvn/hitechcloud-clientexec-cloudserver)
and [hitechcloud-clientexec-domains](https://github.com/hitechcloudvn/hitechcloud-clientexec-domains).
Shared code [hitechcloud-clientexec-core](https://github.com/hitechcloudvn/hitechcloud-clientexec-core)
(v0.1.1, Packagist `hitechcloud/clientexec-core`) is bundled in each zip.

## Important limitations

1. **Not run on a real ClientExec** (commercial, no licence available). HiTechCloud calls were run
   on OTE; the ClientExec glue is unit-tested against stubs. Try a staging ClientExec with OTE
   first.
2. **No product import**: ClientExec has no documented way for a plugin to create products. Create
   products yourself and set the HiTechCloud product id in the plugin settings.
3. **No renewal hook** for server plugins: run the **RenewUpstream** admin action when the customer
   renews (or automate it).
4. Registrar: domain delete, `getTLDsAndPrices` and DNS are not offered (clear error).

## Requirements

ClientExec 6.x, PHP 8.1+, token `hbuat_...`, enough account credit.

## Install

1. Verify and extract `hitechcloud-clientexec-<group>-vX.Y.Z.zip` into `plugins/server/` (you get
   `plugins/server/hitechcloud<group>/` with `vendor/`).
2. Settings → Products → Servers → add a server with plugin **HiTechCloud <Group>**: token
   (encrypted), OTE sandbox first, pay with credit; *Test connection* = `GET /details`.
3. In each product, plugin settings: HiTechCloud product id, cycle (1/3/6 months, 1/2/3 years),
   config options JSON, suspension mode.
4. Domains: extract into `plugins/registrars/` (you get `plugins/registrars/hitechcloud/`), then
   Settings → Plugins → Registrars → **HiTechCloud**: token, OTE first, pay with credit; assign to
   TLDs.

## Function mapping

| ClientExec | User API |
|---|---|
| Create | `POST /order/{id}` + credit; upstream id stored first, so a failed payment never orders twice |
| Suspend / UnSuspend | Per group |
| Delete | `POST /service/{id}/cancel` `immediate=true` (skipped if already cancelled) |
| Upgrade | `POST /service/{id}/upgrade` + credit |
| RenewUpstream (admin action) | `POST /service/{id}/renew` + credit |
| PayUpstreamInvoice (admin action) | `POST /invoice/{id}/credit`, after topping up |

Registrar: checkDomain, register/transfer, renew, nameservers, lock, contacts, EPP
(SendTransferKey), domain import (`fetchDomains`); Cancel turns auto-renew off.
