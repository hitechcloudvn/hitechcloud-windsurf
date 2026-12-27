# terraform-provider-hitechcloud resources and data sources

From the README of https://github.com/hitechcloudvn/terraform-provider-hitechcloud at v1.3.0 (unchanged in v1.3.1). Per-resource arguments and import IDs: `docs/` in the repository.

## Resources

| Resource | Description |
| --- | --- |
| `hitechcloud_service` | Order any product (generic), label, billing cycle, cancel on destroy |
| `hitechcloud_cloud_server` | Order a Cloud Server / VPS / VDS, power state, OS reinstall |
| `hitechcloud_dedicated_server` | Order a dedicated server, power state, reinstall |
| `hitechcloud_gpu_server` | Order a GPU server, power state |
| `hitechcloud_storage_service` | Order S3 object storage (exposes endpoint/region) |
| `hitechcloud_hosting` | Order web / email hosting for a domain |
| `hitechcloud_license` | Order a software licence (exposes licence key/details) |
| `hitechcloud_domain` | Register or transfer a domain, nameservers, registrar lock, auto-renew |
| `hitechcloud_ssl_certificate` | Order an SSL certificate |
| `hitechcloud_s3_access_key` | S3 access/secret key of a storage service, rotation |
| `hitechcloud_pve_snapshot` | Snapshot of a Proxmox cloud server |
| `hitechcloud_cloudns_record` | Record in a managed DNS (ClouDNS) zone |
| `hitechcloud_dns_zone` | DNS zone of a hosted service |
| `hitechcloud_dns_record` | Record inside a DNS zone |
| `hitechcloud_domain_dns_record` | DNS record of a registered domain |
| `hitechcloud_domain_settings` | Domain nameservers / autorenew / registrar lock / ID protection |
| `hitechcloud_vm` | Virtual machine |
| `hitechcloud_vm_interface` | Network interface of a VM |
| `hitechcloud_vm_firewall_rule` | VM firewall rule |
| `hitechcloud_service_ip` | Additional IP of a service |
| `hitechcloud_ai_instance` | AI Factory GPU instance |
| `hitechcloud_ai_ssh_key` | AI Factory SSH key |
| `hitechcloud_ai_volume` | AI Factory volume |
| `hitechcloud_ai_template` | AI Factory template |
| `hitechcloud_ai_cluster` | AI Factory cluster |
| `hitechcloud_s3_bucket` | S3 bucket of a storage service |
| `hitechcloud_s3_subuser` | S3 sub-user (access key / secret key) |
| `hitechcloud_url_shortener_link` | Shortened URL (portal) |
| `hitechcloud_contact` | Account contact (create/update; API has no delete) |
| `hitechcloud_ticket` | Support ticket (destroy closes it) |
| `hitechcloud_rdns` | Reverse DNS (PTR) of a service IP |
| `hitechcloud_dnssec_key` | DNSSEC (DS) key of a registered domain |
| `hitechcloud_email_forwarding` | Email forwarding rule of a domain |
| `hitechcloud_domain_forwarding` | URL forwarding (web redirect) of a domain |
| `hitechcloud_service_autorenew` | Auto-renew flag of a service or domain |
| `hitechcloud_vm_snapshot` | Proxmox VM snapshot |
| `hitechcloud_vm_rdns` | Reverse DNS (PTR) of a VM IP |
| `hitechcloud_pve_rdns` | Reverse DNS (PTR) of a Proxmox service IP |
| `hitechcloud_ipam_rdns` | Reverse DNS (PTR) of an IPAM address |
| `hitechcloud_pve_backup` | Proxmox VE backup |
| `hitechcloud_pmg_domain` | PMG mail domain protection and transport |
| `hitechcloud_service_label` | Display label of a service |
| `hitechcloud_service_billing_cycle` | Billing cycle of a service |
| `hitechcloud_partner_lead` | Partner lead registration |
| `hitechcloud_partner_payout` | Partner wallet payout request |
| `hitechcloud_affiliate_adv_voucher` | Advanced-affiliate discount voucher |
| `hitechcloud_domain_contact_info` | Contact information of a registered domain |

## Data Sources

| Data Source | Description |
| --- | --- |
| `hitechcloud_product_groups` | Service groups and product pages (from the group SDKs) |
| `hitechcloud_group_services` | Your services in one group (compute, gpu, storage, ...) |
| `hitechcloud_subcategories`, `hitechcloud_product` | Catalogue lookup (cycles, prices, config) |
| `hitechcloud_order_quote` | Price quote before ordering |
| `hitechcloud_invoice` | One invoice |
| `hitechcloud_service_methods`, `hitechcloud_server_power` | Module routes and power state of a service |
| `hitechcloud_license`, `hitechcloud_certificate`, `hitechcloud_ssl_products` | Licence, certificate (PEM) and SSL products |
| `hitechcloud_s3_credentials` | S3 credentials of a storage service |
| `hitechcloud_cloudns_zones`, `hitechcloud_cloudns_records` | Managed DNS zones and records |
| `hitechcloud_account` | Account / billing profile |
| `hitechcloud_contacts` | Account contacts |
| `hitechcloud_services` | All services of the account |
| `hitechcloud_service` | One service by id |
| `hitechcloud_invoices` | Invoices |
| `hitechcloud_payment_methods` | Available payment methods |
| `hitechcloud_products` | Products of a category |
| `hitechcloud_certificates` | SSL certificates |
| `hitechcloud_domains` | Registered domains |
| `hitechcloud_domain` | One domain by id or name |
| `hitechcloud_domain_tlds` | Available TLDs |
| `hitechcloud_dns_zones` | DNS zones of a service (with records) |
| `hitechcloud_vms` | VMs of a service |
| `hitechcloud_ai_instance_types` | AI instance types |
| `hitechcloud_ai_ssh_keys` | AI SSH keys |
| `hitechcloud_ai_volumes` | AI volumes |
| `hitechcloud_ai_cluster_types` | AI cluster types |
| `hitechcloud_s3_buckets` | S3 buckets of a service |
| `hitechcloud_s3_subusers` | S3 sub-users of a service |
| `hitechcloud_balance` | Account balance |
| `hitechcloud_categories` | Product categories |
| `hitechcloud_payment_fees` | Payment method fees |
| `hitechcloud_whois` | WHOIS lookup for a domain |
| `hitechcloud_domain_dns_types` | DNS record types supported by a domain |
| `hitechcloud_domain_availability` | Domain availability check |
| `hitechcloud_url_shortener_links` | Shortened URLs |
| `hitechcloud_tickets` | Support tickets |
| `hitechcloud_ticket_departments` | Support departments |
| `hitechcloud_dnssec_keys` | DNSSEC keys and available flags of a domain |
| `hitechcloud_domain_contact` | Domain contacts, EPP code, lock state |
| `hitechcloud_pbs` | Proxmox Backup Server info, usage, snapshots |
| `hitechcloud_s3_connection` | S3 connection info, credentials, usage |
| `hitechcloud_pve` | Proxmox VE status, VMs, IPs, backups, snapshots |
| `hitechcloud_ipam` | IPAM IPs, subnets and reverse DNS |
| `hitechcloud_partner` | Partner profile, tiers, rate card, wallet |
| `hitechcloud_willexpired` | Expiring services/domains and invoices |
| `hitechcloud_account_logs` | Account activity log |
| `hitechcloud_locations` | Supported countries and states |
| `hitechcloud_mfa_status` | Passkey / email MFA status of a user |
| `hitechcloud_notifications` | Portal notifications |
| `hitechcloud_statuses` | Service status entries |
| `hitechcloud_news` | News and knowledgebase categories |
| `hitechcloud_server_stock` | Dedicated server stock |
| `hitechcloud_service_resources` | Service resource summary and upgrade options |
| `hitechcloud_product_config` | Order form configuration of a product |
| `hitechcloud_affiliate` | Affiliate summary, campaigns, commissions, payouts, vouchers |
| `hitechcloud_affiliate_adv` | Advanced affiliate profile, stats, referrals, vouchers |

## Importing Existing Resources

Resources support `terraform import` with composite IDs:

```sh
terraform import hitechcloud_dns_zone.example service_id/zone_id
terraform import hitechcloud_dns_record.www service_id/zone_id/record_id
terraform import hitechcloud_vm.web service_id/vm_id
terraform import hitechcloud_ai_instance.gpu service_id/instance_id
terraform import hitechcloud_s3_bucket.photos service_id/bucket_name
```

See the resource documentation under `docs/` in the repository for the exact import ID
format of every resource.

