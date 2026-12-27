# User API endpoints by area

Paths are relative to the base URL (no `/api` prefix). `{id}` is the numeric object ID returned by the
list call. Methods marked **write** need explicit user confirmation first. Full list (348 endpoints):
https://developers.hitechcloud.vn/user-api

## Account

| Method | Path | Purpose |
|---|---|---|
| POST | `/login` | Get a JWT (`{token, refresh}`) |
| POST | `/token` | Refresh a JWT |
| POST | `/logout`, `/revoke` | End a session / revoke a token |
| GET | `/details` | Profile |
| PUT | `/details` | Update profile (**write**) |
| GET | `/logs` | Account activity log |
| GET | `/contact` | Contacts |
| GET | `/notifications`, `/notifications/new` | Portal notifications |

## Services

| Method | Path | Purpose |
|---|---|---|
| GET | `/service` | List services |
| GET | `/service/{id}` | Service details |
| GET | `/service/{id}/methods` | Actions available for this service |
| GET/POST | `/service/{id}/label` | Read / change label (**write**) |
| GET/POST | `/service/{id}/cycle` | Billing cycle (**write, may change cost**) |
| POST | `/service/{id}/renew` | Renew (**write, costs money**) |
| POST | `/service/{id}/cancel` | Cancel (**write, destructive**) |
| PUT | `/service/{id}/vms/start`, `/stop`, `/reboot` | VM power (**write, disruptive**) |
| GET | `/category`, `/category/{category_id}/product` | Catalogue |
| POST | `/quote` | Price quote (read-like) |
| POST | `/order/{product_id}`, `/order` | Order (**write, costs money**) |

## Domains

| Method | Path | Purpose |
|---|---|---|
| GET | `/domain` | List domains |
| GET | `/domain/{id}`, `/domain/name/{name}` | Details |
| GET | `/domain/availability/{domain}` | Availability check |
| GET | `/whois/{domain}` | WHOIS |
| GET | `/domain/order` | TLDs and prices |
| POST | `/domain/order` | Register (**write, costs money**) |
| POST | `/domain/{id}/renew` | Renew (**write, costs money**) |
| GET/PUT | `/domain/{id}/ns` | Nameservers (**PUT is disruptive**) |
| GET/PUT | `/domain/{id}/reglock` | Transfer lock |
| PUT | `/domain/{id}/idprotection` | WHOIS privacy |
| GET/PUT | `/domain/{id}/contact` | Contacts |
| GET | `/domain/{id}/epp` | EPP/auth code (**secret**) |

## DNS

| Method | Path | Purpose |
|---|---|---|
| GET | `/domain/{id}/dns` | Records of a domain's DNS |
| POST | `/domain/{id}/dns` | Add record (**write**) |
| PUT/DELETE | `/domain/{id}/dns/{index}` | Edit / remove record (**write**) |
| GET | `/domain/{id}/dns/types` | Supported record types |
| GET/POST/DELETE | `/domain/{id}/dnssec` | DNSSEC (**POST/DELETE disruptive**) |
| GET | `/dns` | DNS zones (DNS hosting services) |
| GET | `/service/{service_id}/dns/{zone_id}` | Zone details |
| POST/PUT/DELETE | `/service/{service_id}/dns/{zone_id}/records[/{record_id}]` | Records (**write**) |

## Billing

| Method | Path | Purpose |
|---|---|---|
| GET | `/balance` | Balance and credit |
| GET | `/invoice`, `/invoice/{id}` | Invoices |
| POST | `/invoice/{id}/credit` | Pay with credit (**write, costs money**) |
| GET | `/payment`, `/payment/fees` | Payment methods and fees |

## Support

| Method | Path | Purpose |
|---|---|---|
| GET | `/tickets`, `/tickets/{number}` | List / read tickets |
| GET | `/ticket/departments` | Departments |
| POST | `/tickets` | Open ticket (**write**) |
| POST | `/tickets/{number}` | Reply (**write**) |
| PUT | `/tickets/{number}/close`, `/open` | Close / reopen (**write**) |
| GET | `/knowledgebase`, `/news` | Knowledge base, news |
