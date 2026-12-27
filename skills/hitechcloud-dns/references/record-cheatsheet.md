# DNS record cheat sheet

| Type | Name example | Value example | Notes |
|---|---|---|---|
| A | `@`, `www` | `203.0.113.10` | IPv4 address |
| AAAA | `@`, `www` | `2001:db8::10` | IPv6 address |
| CNAME | `www` | `example.com.` | Not at apex; no other records with the same name |
| MX | `@` | `10 mail.example.com.` | Priority + host; host must have A/AAAA, not CNAME |
| TXT (SPF) | `@` | `v=spf1 include:_spf.example.net -all` | Only one SPF record per name |
| TXT (DKIM) | `selector._domainkey` | `v=DKIM1; k=rsa; p=...` | Long values may be split into strings |
| TXT (DMARC) | `_dmarc` | `v=DMARC1; p=quarantine; rua=mailto:dmarc@example.com` | |
| SRV | `_sip._tcp` | `10 5 5060 sip.example.com.` | priority weight port target |
| CAA | `@` | `0 issue "letsencrypt.org"` | Limits which CAs may issue certificates |
| NS | `sub` | `ns1.example.net.` | Delegates a subdomain |

Values in this table use documentation addresses (RFC 5737 / RFC 3849) and example domains.

Verification commands:

```bash
dig +short example.com A
dig +short example.com MX
dig +short TXT _dmarc.example.com
dig +dnssec example.com SOA
```
