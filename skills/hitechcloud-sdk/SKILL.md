---
name: hitechcloud-sdk
description: Pick and use the official HiTechCloud User API SDK for a given programming language (Python, Node.js/TypeScript, PHP, Go, Java, C#, Ruby, Rust and more) from the hitechcloudvn/hitechcloud-sdk repository. Use when the user is writing an application, integration or script against the HiTechCloud User API and wants typed client code instead of raw HTTP, or asks which package to install.
license: MIT
compatibility: Needs the language toolchain the user chose and network access to the HiTechCloud User API.
metadata:
  author: HiTechCloud
  version: "0.1.0"
  docs: https://developers.hitechcloud.vn/sdk
---

# HiTechCloud SDKs

Source, examples and `openapi.json`: https://github.com/hitechcloudvn/hitechcloud-sdk
(docs: https://developers.hitechcloud.vn/sdk). Package names per language:
[references/languages.md](references/languages.md).

## How to choose

1. Use the language of the user's project. If none, suggest Python for scripts and Node.js/TypeScript
   for web backends.
2. Check the SDK's README in the repository for the current install command and client constructor.
   Package availability in public registries can lag behind the repository; if a package is not
   published yet, install from the repository path described in its README.
3. If no SDK fits, call the REST API directly (see the hitechcloud-user-api skill) or generate a client
   from `openapi.json` (remove the `/api` path prefix so paths match the base URLs below).

## Configuration every SDK should get

| Setting | Value |
|---|---|
| Base URL | `https://api.hitechcloud.vn/api` (production), `https://ote.hitechcloud.vn/api` (sandbox) |
| Override | environment variable `HITECHCLOUD_API_URL` |
| Token | personal access token from my.hitechcloud.vn → **API & MCP**, read from `HITECHCLOUD_TOKEN` |
| Retries | GET/idempotent only, on 429/503 honouring `Retry-After`, exponential backoff with jitter, small cap |

The `/api` prefix belongs to the base URL; endpoint paths never repeat it (`GET /details`).

## Code rules

1. Load secrets from the environment or a secret manager; never hard-code tokens in code or tests.
2. Use the OTE sandbox in tests and examples.
3. Wrap paid or destructive calls (order, renew, pay, cancel, delete, reinstall) behind an explicit
   confirmation in the application, and ask the user before running them during development.
4. Handle 401 (re-authenticate), 403 (missing scope), 404 (not in this account), 429/503 (back off).

## Tóm tắt tiếng Việt

Chọn SDK theo ngôn ngữ dự án từ repo hitechcloudvn/hitechcloud-sdk (bảng gói ở references/languages.md);
xem README của từng SDK để có lệnh cài hiện hành. Cấu hình: base URL (production
`https://api.hitechcloud.vn/api`, OTE `https://ote.hitechcloud.vn/api`, ghi đè bằng `HITECHCLOUD_API_URL`), token cá nhân đọc từ
`HITECHCLOUD_TOKEN`, chỉ tự thử lại GET khi 429/503. Không ghi cứng token; dùng OTE khi kiểm thử; hỏi
người dùng trước khi chạy lệnh tốn tiền hoặc phá huỷ.
