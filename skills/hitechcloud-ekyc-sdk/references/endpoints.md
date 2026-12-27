# HiTechCloud eKYC API endpoints

Generated from the README of https://github.com/hitechcloudvn/hitechcloud-ekyc-sdk (v0.2.1). Paths are relative to `https://ekyc-api.hitechcloud.vn/v1`.

| Group | Method | Path | Description |
|---|---|---|---|
| `sessions` | POST | `/sessions` | Create a verification session (201). |
| `sessions` | PUT | `/sessions/{id}/images/{kind}` | Upload one raw image for the session. kind: front\|back\|selfie (id_card) or passport\|selfie (passport). |
| `sessions` | POST | `/sessions/{id}/verify` | Queue the check (202). Re-calling while queued/verifying/verified returns the current state. |
| `sessions` | GET | `/sessions/{id}` | Session status (open\|queued\|verifying\|verified\|failed) with result when verified; poll until verified or failed. |
| `sessions` | DELETE | `/sessions/{id}` | Erase the session and its images now. |
| `usage` | GET | `/usage` | This month's usage, plan and data retention hours. |

Call any other path with the generic `request` method of each client.
