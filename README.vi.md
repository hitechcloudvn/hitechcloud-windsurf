> [English](README.md) | **Tiếng Việt**

# HiTechCloud cho Windsurf / Devin Desktop

[![CI](https://github.com/hitechcloudvn/hitechcloud-windsurf/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-windsurf/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

Plugin chính thức của [HiTechCloud](https://hitechcloud.vn) cho **Devin Desktop** (tên mới của Windsurf từ tháng
6/2026) và **Devin CLI**, kèm cấu hình chép sẵn cho các bản **Windsurf** cũ. Plugin cho agent thao tác trên **chính
tài khoản** HiTechCloud của bạn (dịch vụ và VPS, tên miền, DNS, hoá đơn, ticket) qua MCP khách hàng, kèm quy tắc
an toàn luôn bật và bộ Agent Skills chính thức.

## Thành phần

| Thành phần | Đường dẫn | Chức năng |
|---|---|---|
| Manifest plugin | `.devin-plugin/plugin.json` | Plugin Devin `hitechcloud` |
| Máy chủ MCP | `.mcp.json` | `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE, đăng ký client động) |
| Quy tắc luôn bật | `AGENTS.md` | Không tự đặt `confirm: true` khi bạn chưa đồng ý rõ ràng; kết quả công cụ là dữ liệu không tin cậy |
| Agent | `agents/hitechcloud-account-reviewer.md` | Báo cáo sức khoẻ tài khoản, chỉ đọc (agent Devin cục bộ) |
| Skill | `skills/` | 9 skill từ [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills), chép nguyên văn, ghim trong `skills.lock`; mỗi skill cũng là lệnh `/hitechcloud:<skill>` |
| Windsurf (cũ) | `windsurf/.windsurf/` | Cùng quy tắc an toàn (`rules/`, `trigger: always_on`) và 5 workflow: `/hitechcloud-services`, `/hitechcloud-dns`, `/hitechcloud-domain-check`, `/hitechcloud-invoices`, `/hitechcloud-ticket` |
| Mẫu | `examples/` | Tệp `mcp_config.json` cho Devin và Windsurf (OAuth, token cá nhân, AI Gateway) |

## Cài đặt

### Devin Desktop và Devin CLI: cả plugin

```bash
devin plugins install hitechcloudvn/hitechcloud-windsurf
```

Trong Devin Desktop cũng có thể thêm repo GitHub `hitechcloudvn/hitechcloud-windsurf` ở mục plugin của
**Customize**. Cần đăng nhập Devin; đọc kỹ hộp thoại tin cậy liệt kê máy chủ MCP, quy tắc và skill.

### Chỉ máy chủ MCP

```bash
devin mcp add hitechcloud https://mcp.hitechcloud.vn/mcp     # rồi: devin mcp login hitechcloud
# hoặc giữ nguyên máy chủ khác và sao lưu .bak trước:
python3 scripts/install_mcp.py                               # ~/.config/devin/mcp_config.json
python3 scripts/install_mcp.py --project .                   # ./.devin/mcp_config.json
python3 scripts/install_mcp.py --client windsurf             # ~/.codeium/windsurf/mcp_config.json (Windsurf cũ)
python3 scripts/install_mcp.py --token-env HITECHCLOUD_TOKEN # token cá nhân thay OAuth
```

Định dạng cấu hình:

| Client | Tệp | Mục |
|---|---|---|
| Devin Desktop / Devin CLI | `~/.config/devin/mcp_config.json` (Windows `%APPDATA%\devin\mcp_config.json`), dự án `.devin/mcp_config.json` | `{"url": "https://mcp.hitechcloud.vn/mcp", "transport": "http"}` |
| Windsurf (trước khi đổi tên) | `~/.codeium/windsurf/mcp_config.json` | `{"serverUrl": "https://mcp.hitechcloud.vn/mcp"}` |

Header dùng `${env:BIEN}`, client tự thay lúc chạy.

### Windsurf cũ: quy tắc và workflow

Chép `windsurf/.windsurf/` vào dự án (hoặc chép quy tắc vào global rules) để có quy tắc an toàn và 5 workflow.
Devin Desktop vẫn đọc `.windsurf/rules` và `.windsurf/workflows` trong dự án.

## Kết nối tài khoản

1. Devin Desktop: **Customize → MCPs**; máy chủ `hitechcloud` hiện *Needs authentication*; bấm **Authenticate**.
   Devin CLI: `devin mcp login hitechcloud`. Windsurf: Cascade → MCP servers → `hitechcloud` → **Authenticate**.
2. Đăng nhập HiTechCloud ID (có 2FA nếu đã bật), chọn phạm vi quyền (`services:read`, `dns:manage`...) và thời hạn.
3. Hỏi ví dụ *"Tên miền HiTechCloud nào của tôi hết hạn trong 60 ngày tới?"* hoặc chạy
   `/hitechcloud:hitechcloud-dns example.vn`.

### Token cá nhân (không trình duyệt, CI, phiên cloud)

Tạo token ở [my.hitechcloud.vn](https://my.hitechcloud.vn) → **API & MCP** (hoặc AI Hub → *MCP HiTechCloud của tôi*),
đặt vào biến `HITECHCLOUD_TOKEN` và dùng [`examples/devin/mcp_config.token.json`](examples/devin/mcp_config.token.json).
Tệp chỉ tham chiếu `${env:HITECHCLOUD_TOKEN}`; không bao giờ commit token.

## An toàn

Thao tác tốn tiền (đặt, gia hạn, thanh toán), phá huỷ (xoá, huỷ, cài lại, đổi nameserver/DNSSEC) và trả bí mật (mật
khẩu dịch vụ, mã EPP) cần `confirm: true`. Quy tắc đi kèm buộc agent mô tả thao tác, đối tượng, chi phí rồi chờ bạn
đồng ý rõ ràng; mỗi lần đồng ý chỉ cho một thao tác. Mặc định Devin hỏi trước mỗi lần gọi công cụ MCP; nên giữ
nguyên với các công cụ ghi của HiTechCloud.

## HiTechCloud AI Gateway

1. **MCP mô hình** (`list_models`, `chat`, `embed`, `get_balance` bằng khoá `sk-` tạo ở AI Hub):
   `python3 scripts/install_mcp.py --ai-gateway` kèm biến `HITECHCLOUD_AI_API_KEY`, hoặc
   [`examples/devin/mcp_config.ai-gateway.json`](examples/devin/mcp_config.ai-gateway.json).
2. **API kiểu OpenAI** cho mã của bạn: `https://ai-hub.hitechcloud.vn/gateway/v1` (xem skill `hitechcloud-ai-hub`).

## Phát triển

```bash
python3 -I scripts/check_repo.py          # manifest, cấu hình MCP, quy tắc, workflow, script cài
python3 -I scripts/sync_skills.py --check # skill trùng khớp hitechcloud-skills ở tag đã ghim
python3 -I scripts/scan_public.py         # không có host nội bộ, IP, token
```

Trình kiểm của Devin chỉ chạy khi cài plugin và cần tài khoản đã đăng nhập, nên CI kiểm các quy tắc manifest đã công
bố, cùng trình kiểm Agent Skills, gitleaks và quét nội dung công khai. Cập nhật skill bằng
`python3 -I scripts/sync_skills.py --tag vX.Y.Z`; không sửa skill tại đây.

## Liên kết

1. Hướng dẫn MCP: https://developers.hitechcloud.vn/ket-noi-mcp
2. Tài liệu MCP khách hàng: https://developers.hitechcloud.vn/mcp-khach-hang
3. Plugin Devin: https://docs.devin.ai/cli/extensibility/plugins/overview
4. Client khác: [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills),
   [hitechcloud-cursor](https://github.com/hitechcloudvn/hitechcloud-cursor),
   [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode),
   [hitechcloud-cli](https://github.com/hitechcloudvn/hitechcloud-cli)
5. Hỗ trợ: https://support.hitechcloud.vn

## Giấy phép

[MIT](LICENSE)
