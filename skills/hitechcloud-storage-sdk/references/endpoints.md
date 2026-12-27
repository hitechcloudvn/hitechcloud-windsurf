# HiTechCloud Storage endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-storage-sdk (v0.1.0). Paths are relative to `https://api.hitechcloud.vn/api`.

| Group | Method | Path | Description |
|---|---|---|---|
| `services` | GET | `/service` | List services |
| `services` | GET | `/service/{id}` | Service details |
| `services` | GET | `/service/{id}/methods` | List service methods |
| `services` | POST | `/service/{id}/cancel` | Cancel Service **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/label` | Service label |
| `services` | POST | `/service/{id}/label` | Change service label |
| `services` | POST | `/service/{id}/renew` | Manual Service Renew **(real, billable or irreversible)** |
| `services` | GET | `/service/{id}/cycle` | List Billing Cycle |
| `services` | POST | `/service/{id}/cycle` | Change Billing Cycle |
| `cephS3` | GET | `/service/{id}/s3` | S3 Connection Info |
| `cephS3` | GET | `/service/{id}/s3/credentials` | S3 Credentials |
| `cephS3` | GET | `/service/{id}/s3/usage` | S3 Usage |
| `cephS3` | GET | `/service/{id}/s3/metrics` | S3 Metrics |
| `cephS3` | GET | `/service/{id}/s3/buckets` | List Buckets |
| `cephS3` | POST | `/service/{id}/s3/buckets` | Create Bucket |
| `cephS3` | DELETE | `/service/{id}/s3/buckets/{bucket}` | Delete Bucket **(real, billable or irreversible)** |
| `cephS3` | GET | `/service/{id}/s3/subusers` | List Sub-users |
| `cephS3` | POST | `/service/{id}/s3/subusers` | Create Sub-user |
| `cephS3` | DELETE | `/service/{id}/s3/subusers/{subuser}` | Delete Sub-user **(real, billable or irreversible)** |
| `cephS3` | POST | `/service/{id}/s3/key` | Rotate Secret Key |

Call any other path with the generic `request` method of each client.

## Products

Filter your services by product with `servicesByProduct(key)` (TypeScript), `services_by_product(key)` (Python) or `ServicesByProduct(ctx, key)` (Go); the helpers call `GET /service` and keep the services whose `category_url` belongs to the product.

| Key | Product | Portal categories |
|---|---|---|
| `vstorage` | [vStorage](https://hitechcloud.vn/vstorage) | `vstorage` |
| `cloud-object-storage` | [Cloud Object Storage](https://hitechcloud.vn/cloud-object-storage) | `cloud-object-storage`, `object-storage-s3-hn01` |
| `enterprise-file-storage` | [Enterprise File Storage](https://hitechcloud.vn/enterprise-file-storage) | `enterprise-file-storage` |
| `ha-nas` | [HA-NAS](https://hitechcloud.vn/ha-nas) | `ha-nas` |
| `backup` | [Cloud Backup Center](https://hitechcloud.vn/cloud-backup-center) | `backup-service` |
