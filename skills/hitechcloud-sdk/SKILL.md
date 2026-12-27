---
name: hitechcloud-sdk
description: Pick and use the official HiTechCloud User API SDK (hitechcloud-sdk v2.2.0) for a given programming language (Python, Node.js/TypeScript, PHP, Go, Java, C#, Ruby, Rust, Kotlin, Swift, Dart/Flutter and more) from the hitechcloudvn/hitechcloud-sdk repository. Use when the user is writing an application, integration or script against the HiTechCloud User API and wants typed client code instead of raw HTTP, or asks which package to install.
license: MIT
compatibility: Needs the language toolchain the user chose and network access to the HiTechCloud User API.
metadata:
  author: HiTechCloud
  version: "0.2.0"
  docs: https://developers.hitechcloud.vn/sdk
  sdk-version: "2.2.0"
---

# HiTechCloud SDKs

Source, examples and `openapi.json`: https://github.com/hitechcloudvn/hitechcloud-sdk
(docs: https://developers.hitechcloud.vn/sdk). Package names per language:
[references/languages.md](references/languages.md).

## How to choose

1. Whole User API (every group, email/password login with 2FA, refresh tokens, pagination helper):
   use **hitechcloud-sdk** (this skill). One product only (Compute, GPU, Storage, Domains, Sender, AI
   Gateway, Registrar...): use the product SDK skill `hitechcloud-<product>-sdk`; the
   hitechcloud-ecosystem skill lists them all.
2. Use the language of the user's project. If none, suggest Python for scripts and TypeScript for web
   backends. Laravel apps: hitechcloud-laravel skill. Terraform: hitechcloud-terraform skill.
3. If no SDK fits, call the REST API directly (hitechcloud-user-api skill) or generate a client from
   `openapi.json` in the repository (remove the `/api` path prefix so paths match the base URLs below).

## Install (checked on 2026-12-27)

| Language | Command | Status |
|---|---|---|
| PHP 8.1+ | `composer require hitechcloud/sdk:^2.2` | on Packagist (v2.2.0) |
| Go | `go get github.com/hitechcloudvn/hitechcloud-sdk/sdk/go/v2@v2.2.0` | on proxy.golang.org |
| Rust | `cargo add hitechcloud-sdk` (`features = ["blocking"]` for a sync client) | on crates.io (2.1.0, unchanged in 2.2.0) |
| TypeScript / Node.js | `git clone --depth 1 -b v2.2.0 https://github.com/hitechcloudvn/hitechcloud-sdk && npm install ./hitechcloud-sdk/sdk/nodejs` | npm registry: not yet |
| Python 3.10+ | `pip install "hitechcloud-sdk @ git+https://github.com/hitechcloudvn/hitechcloud-sdk@v2.2.0#subdirectory=sdk/python"` | PyPI: not yet |
| Kotlin (JVM 8+, Android) | `implementation("vn.hitechcloud:hitechcloud-sdk-kotlin:2.2.0")` with the repository `https://maven.pkg.github.com/hitechcloudvn/hitechcloud-sdk` (GitHub token with `read:packages`) | GitHub Packages (2.2.0); Maven Central: not yet |
| Swift 5.9+ (iOS 15+, macOS 12+, Linux) | `.package(url: "https://github.com/hitechcloudvn/hitechcloud-sdk.git", from: "2.2.0")`, product `HiTechCloudSDK` (`Package.swift` at the repository root) | SwiftPM from the git tag |
| Dart 3.3+ / Flutter | `hitechcloud_sdk: {git: {url: https://github.com/hitechcloudvn/hitechcloud-sdk.git, path: sdk/dart, ref: v2.2.0}}` | pub.dev: not yet |
| Java, C#, Ruby and 11 more | build from the folder under `sdk/` (see [references/languages.md](references/languages.md)) | Maven Central / NuGet / RubyGems: not yet |

The repository README shows `npm install hitechcloud-sdk` and `pip install hitechcloud-sdk`; those
names are reserved for the coming registry release. Check the registry before relying on them.

## Quick start

```python
from hitechcloud import HiTechCloud

client = HiTechCloud()  # reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
print(client.billing.get_balance())
for ticket in client.paginate("/tickets", "tickets", per_page=50):
    print(ticket["subject"])
```

```ts
import { HiTechCloud } from "hitechcloud-sdk";

const client = new HiTechCloud(); // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
const { services } = await client.services.list();
```

```go
client, err := hitechcloud.NewClient() // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
details, err := client.Users.GetDetails()
```

```php
$client = new HiTechCloud\SDK\HiTechCloud(); // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
$services = $client->services->list();
```

```rust
let client = hitechcloud_sdk::HiTechCloud::new()?; // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
let details = client.users.get_details().await?;
```

```kotlin
val api = HiTechCloud(HiTechCloudOptions()) // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
val details = api.users.getDetails()        // suspend
```

```swift
let api = try HiTechCloud()                 // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
let details = try await api.users.getDetails()
```

```dart
final api = HiTechCloud();                  // reads HITECHCLOUD_API_URL and HITECHCLOUD_TOKEN
final details = await api.users.getDetails();
```

Sandbox: base URL preset `ote` (`https://ote.hitechcloud.vn/api`) with your own OTE token or the public
demo account published in the repository README. Email/password login: set `HITECHCLOUD_USERNAME` /
`HITECHCLOUD_PASSWORD`; the SDK refreshes once on 401 and raises a typed *TwoFactorRequired* error
when a second factor is needed.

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

SDK chung v2.2.0 (repo hitechcloudvn/hitechcloud-sdk): PHP `composer require hitechcloud/sdk:^2.2`, Go `.../sdk/go/v2`, Rust crate `hitechcloud-sdk`; Kotlin `vn.hitechcloud:hitechcloud-sdk-kotlin` trên GitHub Packages, Swift qua SwiftPM theo tag (Package.swift ở gốc repo), Dart/Flutter cài từ git (`path: sdk/dart`); npm/PyPI/Maven Central/NuGet/RubyGems/pub.dev chưa có, cài từ thư mục `sdk/<ngôn ngữ>` theo tag. Chỉ cần một sản phẩm thì dùng skill `hitechcloud-<sản phẩm>-sdk`. Cấu hình: base URL (production
`https://api.hitechcloud.vn/api`, OTE `https://ote.hitechcloud.vn/api`, ghi đè bằng `HITECHCLOUD_API_URL`), token cá nhân đọc từ
`HITECHCLOUD_TOKEN`, chỉ tự thử lại GET khi 429/503. Không ghi cứng token; dùng OTE khi kiểm thử; hỏi
người dùng trước khi chạy lệnh tốn tiền hoặc phá huỷ.
