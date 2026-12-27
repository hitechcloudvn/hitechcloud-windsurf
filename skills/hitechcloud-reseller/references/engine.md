# Engine: hitechcloud/reseller (PHP)

Repository: [hitechcloud-reseller-php](https://github.com/hitechcloudvn/hitechcloud-reseller-php),
latest release v0.1.2 (zip + `SHA256SUMS`). Composer package `hitechcloud/reseller` is on
Packagist and requires PHP 8.1+ and `hitechcloud/sdk` `^2.0` (the official SDK,
[hitechcloud-sdk](https://github.com/hitechcloudvn/hitechcloud-sdk), which does authentication,
token refresh, retries and rate-limit handling).

Platform-neutral provisioning used by the Blesta, FOSSBilling, Paymenter, ClientExec and
BILLmanager modules. Use it to build a module for another billing system or a custom portal.
The WHMCS and HostBill cores have their own code on top of the SDK.

```bash
composer require hitechcloud/reseller
```

## Classes (from the README)

| Class | Purpose |
|---|---|
| `Config` | Environment `production` or `ote`, token (or username + password), payment behaviour; `Config::fromArray()` accepts `environment` or `ote`, `token`, `username`, `password`, `refresh_token`, `pay_method`, `pay_with_credit`, `timeout`, `user_agent`, `base_url` |
| `Api` | One error type (`ApiException`); detects `{"error": [...]}` bodies returned with HTTP 200 |
| `Provisioning\Provisioner` | Order, renew, cancel, terminate, change package/cycle, suspend/unsuspend per group |
| `Domain\Registrar` | Lookup, register, transfer, renew, nameservers, EPP, lock, ID protection, contacts, DNS |
| `Catalog\Catalog`, `Catalog\Markup` | Categories/products of a group with selling prices |
| `Actions\ServiceActions` | Client-area actions per group, each a real User API call |
| `Group\GroupRegistry` | The 10 groups: `cloudserver`, `gpu`, `dedicated`, `storage`, `hostingemail`, `ssl`, `dns`, `licenses`, `services`, `domains` |

Accounts with 2FA must use a token; `Config` throws if neither a token nor a username is set.

## Example (OTE)

```php
use HiTechCloud\Reseller\{Api, Config};
use HiTechCloud\Reseller\Catalog\Markup;
use HiTechCloud\Reseller\Group\GroupRegistry;
use HiTechCloud\Reseller\Provisioning\Provisioner;

$api = new Api(Config::fromArray([
    'environment' => 'ote',
    'token' => getenv('HITECHCLOUD_TOKEN'),
]));

// Selling price = round(cost * multiplier + fixed); rounding "none", "integer" or a step like "1000".
$markup = new Markup(1.2, 0, '1000');

// Paid action: places an order (simulated on OTE). Ask before running it on production.
$p = new Provisioner($api, GroupRegistry::get('cloudserver'));
$order = $p->create(3028, 'm', 'vm1.example.com', ['3656' => ['21223' => 1]]);
echo $order->firstItemId(), ' paid: ', var_export($order->invoicePaid, true);
```

Config option ids (OS image, location) come from `GET /order/{product_id}`.

## Honest mapping

| Billing function | User API |
|---|---|
| Create | `POST /order/{product_id}` (cycle, domain, `custom` options, `pay_method`), then `POST /invoice/{id}/credit` when pay with credit is on |
| Renew | `POST /service/{id}/renew` + credit |
| Cancel (end of period) / Terminate | `POST /service/{id}/cancel` `immediate=false` / `true` |
| Change package | `POST /service/{id}/upgrade` `{package, cycle, resources, send:true}` + credit |
| Change cycle | `POST /service/{id}/cycle` |
| Suspend / unsuspend | `cloudserver`, `gpu`: every VM; `dedicated`: power off/on; other groups: `UnsupportedOperationException` unless local-only suspension |
| Withdraw cancellation, delete domain | `UnsupportedOperationException` |

If credit does not cover the invoice the result has `invoicePaid = false` and a note; modules turn
that into a failed activation/renewal. A retry never places a second order. On OTE some endpoints
(for example VM power actions) answer `501 ote_not_simulated`; the engine reports it as is.

## Development

```bash
composer install
vendor/bin/phpunit && vendor/bin/phpstan analyse && vendor/bin/phpcs
```

Tests use a Guzzle mock handler and never call the network.
