---
name: hitechcloud-ai-clients
description: Connect an AI coding assistant or chat app to HiTechCloud using the official per-client plugins and extensions (Claude Code, OpenAI Codex, ChatGPT, Gemini CLI and Antigravity, Google ADK, GitHub Copilot, Copilot Studio, Kiro and Amazon Q, Cursor, Windsurf/Devin, Cline, Roo Code, Continue, Zed, Neovim, JetBrains, VS Code, Visual Studio). Use when the user asks how to install the HiTechCloud plugin or MCP server in a specific AI client, which repository to use, or why OAuth or a token does not work in that client.
license: MIT
compatibility: Needs the chosen AI client and network access to mcp.hitechcloud.vn. OAuth 2.1 where the client supports it, otherwise a personal access token in an environment variable.
metadata:
  author: HiTechCloud
  version: "0.3.0"
  docs: https://developers.hitechcloud.vn/ket-noi-mcp
---

# HiTechCloud plugins for AI clients

Every client connects to the same customer MCP server `https://mcp.hitechcloud.vn/mcp` (see the
hitechcloud-mcp skill for tools, scopes and the confirmation rule). Each repository below is public
(MIT), ships the HiTechCloud Agent Skills unchanged from hitechcloudvn/hitechcloud-skills (pinned in
`skills.lock`) where the client supports skills, and has a README in English and Vietnamese. Use the
latest release of each repository.

| Client | Repository | Install |
|---|---|---|
| Claude Code | hitechcloudvn/hitechcloud-skills | `/plugin marketplace add hitechcloudvn/hitechcloud-skills` then `/plugin install hitechcloud@hitechcloud`, then `/mcp` → Authenticate |
| claude.ai / Claude Desktop | hitechcloudvn/hitechcloud-skills | Settings → Connectors → custom connector with the MCP URL; skills: upload `<skill>.zip` from the skills release |
| OpenAI Codex (CLI, IDE, app) | hitechcloudvn/hitechcloud-codex | `codex plugin marketplace add hitechcloudvn/hitechcloud-codex`, `codex plugin add hitechcloud@hitechcloud`, `codex mcp login hitechcloud` |
| ChatGPT | hitechcloudvn/hitechcloud-chatgpt | Plugins → Add custom MCP server → MCP URL → OAuth (leave client empty) |
| Gemini CLI, Antigravity | hitechcloudvn/hitechcloud-gemini | `gemini extensions install https://github.com/hitechcloudvn/hitechcloud-gemini` then `/mcp auth hitechcloud`; `agy plugin install https://github.com/hitechcloudvn/hitechcloud-gemini` |
| Google ADK, Agent Engine, Gemini Enterprise | hitechcloudvn/hitechcloud-adk | sample Python agent (McpToolset, read-only by default), `adk web`, `adk deploy agent_engine`; token from Secret Manager |
| GitHub Copilot (CLI, cloud agent, IDEs) | hitechcloudvn/hitechcloud-copilot | `copilot plugin marketplace add hitechcloudvn/hitechcloud-copilot`, `copilot plugin install hitechcloud@hitechcloud` |
| Microsoft Copilot Studio | hitechcloudvn/hitechcloud-copilot-studio | Add MCP server wizard (OAuth discovery) or the custom connector (token or OAuth) |
| Kiro, Amazon Q Developer | hitechcloudvn/hitechcloud-kiro | Kiro: Powers → Import from GitHub → `.../hitechcloud-kiro/tree/main/power` |
| Cursor | hitechcloudvn/hitechcloud-cursor | Cursor plugin (`plugins/hitechcloud` into `~/.cursor/plugins/local`), Add to Cursor button, or `scripts/install_mcp.py` |
| Windsurf, Devin Desktop, Devin CLI | hitechcloudvn/hitechcloud-windsurf | `devin plugins install hitechcloudvn/hitechcloud-windsurf`; older Windsurf: copy `windsurf/.windsurf` |
| Cline (CLI, VS Code, JetBrains) | hitechcloudvn/hitechcloud-cline | `python3 scripts/install.py plugin` or `cline mcp install` |
| Roo Code | hitechcloudvn/hitechcloud-roo | `install.py project DIR` / `install.py global` (token via `${env:HITECHCLOUD_TOKEN}`; no OAuth in Roo) |
| Continue | hitechcloudvn/hitechcloud-continue | `install.py global` / `install.py project DIR` (token block, AI Hub model) |
| Zed | hitechcloudvn/hitechcloud-zed | `context_servers.hitechcloud.url` in settings.json (Zed does OAuth) or the dev extension |
| Neovim | hitechcloudvn/hitechcloud-neovim | lazy.nvim `hitechcloudvn/hitechcloud-neovim`, `:HiTechCloud ...`, `:HiTechCloud mcp install mcphub` |
| JetBrains IDEs 2024.3+ | hitechcloudvn/hitechcloud-jetbrains | release zip → Install Plugin from Disk (tool window, API calls, connect AI Assistant/Junie) |
| VS Code (and Open VSX forks) | hitechcloudvn/hitechcloud-vscode | VS Code extension from the release `.vsix` / marketplace |
| Visual Studio 2022 17.14+ / 2026 | hitechcloudvn/hitechcloud-visualstudio | release `.vsix` → double-click |
| Any client, from a terminal | hitechcloudvn/hitechcloud-cli | `hitechcloud mcp install <client>` (19 clients, backs up the old file) |

## Choosing OAuth or a token

1. Prefer OAuth: the user signs in with HiTechCloud ID, picks scopes and lifetime, and no secret is
   stored in files. Supported by Claude, ChatGPT, Codex, Gemini CLI, Antigravity, Copilot, Cursor, Cline,
   Zed, Kiro and Copilot Studio.
2. Use a personal access token (`hbuat_...`, my.hitechcloud.vn → **API & MCP**, smallest scopes, short
   expiry) for clients without OAuth (Roo Code, Continue by default), CI, and server-side agents. Keep it
   in an environment variable or secret manager, referenced as `${HITECHCLOUD_TOKEN}`; never commit it.
3. Kiro without explicit `oauthScopes` asks only for OpenID scopes and gets the default read scopes.

## Troubleshooting

| Symptom | Cause / fix |
|---|---|
| `invalid_redirect_uri` | The client uses an unregistered custom scheme; use the plugin from the table, or a token |
| `invalid_scope` | Requested scope is not a HiTechCloud scope; remove it or pick from the hitechcloud-mcp scope list |
| Tools missing | The token lacks scopes; reconnect with more scopes or create a new token |
| 401 after it worked | Token expired or revoked (revocation applies within about 30 s) |
| Client only offers SSE or stdio | The server speaks Streamable HTTP only (no `/sse`); use the `mcp-remote` bridge: `npx -y mcp-remote@0.20.0 https://mcp.hitechcloud.vn/mcp --transport http-only` |

## Tóm tắt tiếng Việt

Mỗi ứng dụng AI có repo plugin riêng trong hitechcloudvn (bảng trên), đều nối MCP khách
`https://mcp.hitechcloud.vn/mcp` và nhúng nguyên bộ skill từ hitechcloud-skills (khoá phiên bản trong
`skills.lock`). Ưu tiên OAuth; ứng dụng không có OAuth (Roo, Continue) hoặc CI thì dùng token hbuat_
phạm vi nhỏ, hạn ngắn, để trong biến môi trường. Nhanh nhất từ terminal: `hitechcloud mcp install <client>`.
