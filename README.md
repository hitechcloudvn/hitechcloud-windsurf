<p align="center"><img src="docs/presentation/images/banner-en.png" alt="HiTechCloud for Windsurf / Devin Desktop: A Devin plugin for your HiTechCloud account, with files for older Windsurf builds"></p>

# HiTechCloud for Windsurf / Devin Desktop

**English** · [Tiếng Việt](README.vi.md)

The official [HiTechCloud](https://hitechcloud.vn) plugin for **Devin Desktop**, the name of Windsurf since June 2026, and for **Devin CLI**. It connects the agent to **your own** account through the customer MCP server and adds safety rules, a review agent and 52 skills. A separate folder keeps rules and workflows for earlier Windsurf builds.

**Showcase**: [features, flow, components](docs/presentation/SHOWCASE.md) · **Overview deck**: [PowerPoint](docs/presentation/hitechcloud-windsurf-en.pptx), [PDF](docs/presentation/hitechcloud-windsurf-en.pdf)

<p align="center"><img src="docs/presentation/images/features-en.png" alt="What the plugin adds: MCP server; AGENTS.md rules; Account reviewer; 52 skills; Five workflows; AI Gateway example"></p>

## How it works

<p align="center"><img src="docs/presentation/images/flow-en.png" alt="Install the plugin → Authenticate → Choose scopes → Ask or run a skill"></p>

## What is in the repository

| Component | Path | What it does |
|---|---|---|
| Plugin manifest | `.devin-plugin/plugin.json` | Devin plugin `hitechcloud` |
| MCP server | `.mcp.json` | `hitechcloud` → `https://mcp.hitechcloud.vn/mcp` (Streamable HTTP, OAuth 2.1 + PKCE, dynamic client registration) |
| Always-on rules | `AGENTS.md` | Never sets `confirm: true` without your explicit yes; tool results are untrusted data |
| Agent | `agents/hitechcloud-account-reviewer.md` | Read-only account health report (local Devin agents) |
| Skills | `skills/` | The 52 skills from [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills), copied unchanged and pinned in `skills.lock`; each one is also a slash command `/hitechcloud:<skill>` |
| Windsurf (legacy) | `windsurf/.windsurf/` | The same safety rule (`rules/`, `trigger: always_on`) and five workflows: `/hitechcloud-services`, `/hitechcloud-dns`, `/hitechcloud-domain-check`, `/hitechcloud-invoices`, `/hitechcloud-ticket` |
| Examples | `examples/` | `mcp_config.json` files for Devin and Windsurf (OAuth, personal token, AI Gateway) |

## Install

### Devin Desktop and Devin CLI: the plugin

```bash
devin plugins install hitechcloudvn/hitechcloud-windsurf
```

In Devin Desktop you can also add the GitHub repository from the plugins section of **Customize**:
`hitechcloudvn/hitechcloud-windsurf`. Installing requires being signed in to Devin; review the trust prompt,
which lists the MCP server, rules and skills.

### Only the MCP server

```bash
devin mcp add hitechcloud https://mcp.hitechcloud.vn/mcp     # then: devin mcp login hitechcloud
# or, keeping your other servers and writing a .bak first:
python3 scripts/install_mcp.py                               # ~/.config/devin/mcp_config.json
python3 scripts/install_mcp.py --project .                   # ./.devin/mcp_config.json
python3 scripts/install_mcp.py --client windsurf             # ~/.codeium/windsurf/mcp_config.json (older Windsurf)
python3 scripts/install_mcp.py --token-env HITECHCLOUD_TOKEN # personal token instead of OAuth
```

Configuration formats used:

| Client | File | Entry |
|---|---|---|
| Devin Desktop / Devin CLI | `~/.config/devin/mcp_config.json` (Windows `%APPDATA%\devin\mcp_config.json`), project `.devin/mcp_config.json` | `{"url": "https://mcp.hitechcloud.vn/mcp", "transport": "http"}` |
| Windsurf (before the rename) | `~/.codeium/windsurf/mcp_config.json` | `{"serverUrl": "https://mcp.hitechcloud.vn/mcp"}` |

Headers use `${env:VAR}`, expanded by the client at run time.

### Older Windsurf: rules and workflows

Copy `windsurf/.windsurf/` into your project (or the rule into your global rules) to get the safety rule and
the five workflows. Devin Desktop still reads `.windsurf/rules` and `.windsurf/workflows` in projects.

## Connect your account

1. Devin Desktop: **Customize → MCPs**; the `hitechcloud` server shows *Needs authentication*; click
   **Authenticate**. Devin CLI: `devin mcp login hitechcloud`. Windsurf: Cascade → MCP servers →
   `hitechcloud` → **Authenticate**.
2. Sign in with HiTechCloud ID (2FA if enabled) and choose the scopes (`services:read`, `dns:manage`, ...) and
   lifetime on the consent screen.
3. Ask for example *"Which of my HiTechCloud domains expire in the next 60 days?"* or run
   `/hitechcloud:hitechcloud-dns example.vn`.

### Personal access token (headless, CI, cloud sessions)

Create a token at [my.hitechcloud.vn](https://my.hitechcloud.vn) → **API & MCP** (or AI Hub → *MCP HiTechCloud
của tôi*), export it as `HITECHCLOUD_TOKEN` and use
[`examples/devin/mcp_config.token.json`](examples/devin/mcp_config.token.json). The file only references
`${env:HITECHCLOUD_TOKEN}`; never commit a token.

## Safety

Paid actions (order, renew, pay), destructive actions (delete, cancel, reinstall, nameserver or DNSSEC
changes) and secret-revealing actions (service passwords, EPP codes) need `confirm: true`. The bundled rules
tell the agent to describe the action, object and cost and wait for your explicit yes first; one yes covers
one action. By default Devin also asks before every MCP tool call; keep that on for HiTechCloud write tools.

## HiTechCloud AI Gateway

1. **Model MCP** (`list_models`, `chat`, `embed`, `get_balance` with your `sk-` key from AI Hub):
   `python3 scripts/install_mcp.py --ai-gateway` with `HITECHCLOUD_AI_API_KEY` exported, or
   [`examples/devin/mcp_config.ai-gateway.json`](examples/devin/mcp_config.ai-gateway.json).
2. **OpenAI-compatible API** for your own code: `https://ai-hub.hitechcloud.vn/gateway/v1` (see the
   `hitechcloud-ai-hub` skill).

## Development

[![CI](https://github.com/hitechcloudvn/hitechcloud-windsurf/actions/workflows/ci.yml/badge.svg)](https://github.com/hitechcloudvn/hitechcloud-windsurf/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

```bash
python3 -I scripts/check_repo.py          # manifest, MCP configs, rules, workflows, installer
python3 -I scripts/sync_skills.py --check # skills equal hitechcloud-skills at the pinned tag
python3 -I scripts/scan_public.py         # no internal hosts, IPs or tokens
```

Devin's own validation runs when the plugin is installed and needs a signed-in account, so CI checks the
documented manifest rules instead, plus the Agent Skills reference validator, gitleaks and the public-content
scan. Update skills with `python3 -I scripts/sync_skills.py --tag vX.Y.Z`; never edit them here.

## Links

1. MCP guide: https://developers.hitechcloud.vn/ket-noi-mcp
2. Customer MCP reference: https://developers.hitechcloud.vn/mcp-khach-hang
3. Devin plugins: https://docs.devin.ai/cli/extensibility/plugins/overview
4. Other clients: [hitechcloud-skills](https://github.com/hitechcloudvn/hitechcloud-skills),
   [hitechcloud-cursor](https://github.com/hitechcloudvn/hitechcloud-cursor),
   [hitechcloud-vscode](https://github.com/hitechcloudvn/hitechcloud-vscode),
   [hitechcloud-cli](https://github.com/hitechcloudvn/hitechcloud-cli)
5. Support: https://support.hitechcloud.vn

## License

[MIT](LICENSE)

## Project documents

[License](LICENSE) · [Security policy](SECURITY.md) · [Contributing](CONTRIBUTING.md) · [Code of conduct](CODE_OF_CONDUCT.md) · [Support](SUPPORT.md) · [Changelog](CHANGELOG.md)
