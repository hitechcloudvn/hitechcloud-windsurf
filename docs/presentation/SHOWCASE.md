<p align="center"><img src="images/banner-en.png" alt="HiTechCloud for Windsurf / Devin Desktop"></p>

# HiTechCloud for Windsurf / Devin Desktop: showcase

**English** · [Tiếng Việt](SHOWCASE.vi.md) · [Back to README](../../README.md)

A Devin plugin for your HiTechCloud account, with files for older Windsurf builds.

Download: [PowerPoint](hitechcloud-windsurf-en.pptx) · [PDF](hitechcloud-windsurf-en.pdf)

## Through the rename

| Before | With this project |
| --- | --- |
| Configuration paths changed with the rename | Examples for both Devin and Windsurf locations |
| Old workflows have no home in the new plugin | Skills become slash commands, workflows stay for Windsurf |
| Editing mcp_config.json by hand breaks other servers | The installer keeps them and writes a .bak first |

## What the plugin adds

<img src="images/features-en.png" alt="MCP server; AGENTS.md rules; Account reviewer; 52 skills; Five workflows; AI Gateway example">

## Connecting an account

<img src="images/flow-en.png" alt="Install the plugin → Authenticate → Choose scopes → Ask or run a skill">

## What is in the repository

| Part | What it does |
| --- | --- |
| .devin-plugin/plugin.json, .mcp.json | The Devin plugin and its MCP server |
| agents/, skills/, AGENTS.md | Reviewer agent, 52 skills and always-on rules |
| windsurf/.windsurf/ | Rule and workflows for older Windsurf |
| examples/ | mcp_config.json files for Devin and Windsurf |
| scripts/install_mcp.py | Adds only the MCP server |

## Install and connect

1. Sign in to Devin and install the plugin
2. Authenticate hitechcloud with read scopes
3. Ask which domains expire in the next 60 days

```bash
devin plugins install hitechcloudvn/hitechcloud-windsurf

# only the MCP server
devin mcp add hitechcloud https://mcp.hitechcloud.vn/mcp
devin mcp login hitechcloud

# from a clone, for older Windsurf builds
python3 scripts/install_mcp.py --client windsurf
```

## Good to know

- **Devin checks at install time.** Its own validation needs an account, so CI checks the documented manifest rules
- **Keep the approval prompt on.** Devin asks before MCP calls by default; leave it on for write tools
- **Agents run locally.** The reviewer agent is for local Devin agents

## Deck preview

[<img src="images/deck-en.png" alt="Deck preview">](hitechcloud-windsurf-en.pdf)
