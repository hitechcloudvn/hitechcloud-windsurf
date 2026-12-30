<p align="center"><img src="images/banner-vi.png" alt="HiTechCloud cho Windsurf / Devin Desktop"></p>

# Showcase: HiTechCloud cho Windsurf / Devin Desktop

[English](SHOWCASE.md) · **Tiếng Việt** · [Về README](../../README.vi.md)

Plugin Devin cho tài khoản HiTechCloud, kèm tệp cho bản Windsurf cũ.

Tải về: [PowerPoint](hitechcloud-windsurf-vi.pptx) · [PDF](hitechcloud-windsurf-vi.pdf)

## Khi sản phẩm đổi tên

| Trước đây | Với dự án này |
| --- | --- |
| Đường dẫn cấu hình đổi theo tên mới | Có mẫu cho cả đường dẫn Devin lẫn Windsurf |
| Workflow cũ không có chỗ trong plugin mới | Skill thành lệnh gạch chéo, workflow giữ cho Windsurf |
| Sửa tay mcp_config.json dễ hỏng máy chủ khác | Trình cài giữ nguyên chúng và tạo .bak trước |

## Plugin thêm những gì

<img src="images/features-vi.png" alt="Máy chủ MCP; Quy tắc AGENTS.md; Agent rà soát; 52 skill; Năm workflow; Mẫu AI Gateway">

## Kết nối tài khoản

<img src="images/flow-vi.png" alt="Cài plugin → Xác thực → Chọn quyền → Hỏi hoặc chạy skill">

## Trong repo có gì

| Thành phần | Nhiệm vụ |
| --- | --- |
| .devin-plugin/plugin.json, .mcp.json | Plugin Devin và máy chủ MCP |
| agents/, skills/, AGENTS.md | Agent rà soát, 52 skill và quy tắc luôn bật |
| windsurf/.windsurf/ | Rule và workflow cho Windsurf cũ |
| examples/ | Tệp mcp_config.json cho Devin và Windsurf |
| scripts/install_mcp.py | Chỉ thêm máy chủ MCP |

## Cài và kết nối

1. Đăng nhập Devin rồi cài plugin
2. Xác thực hitechcloud với quyền đọc
3. Hỏi tên miền nào hết hạn trong 60 ngày tới

```bash
devin plugins install hitechcloudvn/hitechcloud-windsurf

# only the MCP server
devin mcp add hitechcloud https://mcp.hitechcloud.vn/mcp
devin mcp login hitechcloud

# from a clone, for older Windsurf builds
python3 scripts/install_mcp.py --client windsurf
```

## Điều cần biết

- **Devin kiểm khi cài.** Bước kiểm của Devin cần tài khoản nên CI chỉ kiểm theo quy tắc trong tài liệu
- **Giữ bước hỏi trước.** Mặc định Devin hỏi trước khi gọi MCP; nên giữ với công cụ ghi
- **Agent chạy cục bộ.** Agent rà soát dành cho agent Devin chạy trên máy

## Xem trước bài giới thiệu

[<img src="images/deck-vi.png" alt="Xem trước bài giới thiệu">](hitechcloud-windsurf-vi.pdf)
