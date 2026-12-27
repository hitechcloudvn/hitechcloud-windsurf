#!/usr/bin/env python3
"""Add the HiTechCloud MCP server to an MCP client configuration file, keeping everything else.

Standard library only. The file is parsed as plain JSON; files with comments are refused so nothing is
lost. A backup `<file>.bak` is written before the first change. Tokens are never written: with
`--token-env NAME` the entry references the environment variable, which the client expands at run time.

Examples:
  python3 scripts/install_mcp.py                       # user config, OAuth sign-in in the client
  python3 scripts/install_mcp.py --project .           # <project>/<project file>
  python3 scripts/install_mcp.py --token-env HITECHCLOUD_TOKEN
  python3 scripts/install_mcp.py --ai-gateway          # also add the AI Gateway model MCP (sk- key)
  python3 scripts/install_mcp.py --dry-run
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
from pathlib import Path

MCP_URL = "https://mcp.hitechcloud.vn/mcp"
AI_MCP_URL = "https://ai-hub.hitechcloud.vn/gateway/mcp"
ENV_NAME = re.compile(r"^[A-Za-z_][A-Za-z0-9_]*$")

# Client presets: where the file lives and how a remote server entry looks.
PRESETS = {
    "cursor": {
        "user": lambda home, env: home / ".cursor" / "mcp.json",
        "project": Path(".cursor") / "mcp.json",
        "url_key": "url",
        "extra": {},
    },
    "devin": {
        "user": lambda home, env: (
            Path(env["APPDATA"]) / "devin" / "mcp_config.json"
            if os.name == "nt" and env.get("APPDATA")
            else home / ".config" / "devin" / "mcp_config.json"
        ),
        "project": Path(".devin") / "mcp_config.json",
        "url_key": "url",
        "extra": {"transport": "http"},
    },
    "windsurf": {
        "user": lambda home, env: home / ".codeium" / "windsurf" / "mcp_config.json",
        "project": None,
        "url_key": "serverUrl",
        "extra": {},
    },
}
DEFAULT_CLIENT = "devin"


def entry(preset: dict, url: str, token_env: str | None) -> dict:
    e = {preset["url_key"]: url, **preset["extra"]}
    if token_env:
        e["headers"] = {"Authorization": "Bearer ${env:" + token_env + "}"}
    return e


def merge(text: str, servers: dict[str, dict]) -> str:
    root: dict = {}
    if text.strip():
        try:
            root = json.loads(text)
        except json.JSONDecodeError as err:
            raise SystemExit(f"Existing file is not plain JSON ({err}); edit it by hand.") from err
        if not isinstance(root, dict):
            raise SystemExit("Existing file is not a JSON object; edit it by hand.")
    section = root.setdefault("mcpServers", {})
    if not isinstance(section, dict):
        raise SystemExit('"mcpServers" is not an object; edit the file by hand.')
    section.update(servers)
    return json.dumps(root, indent=2, ensure_ascii=False) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--client", choices=sorted(PRESETS), default=DEFAULT_CLIENT)
    parser.add_argument("--project", metavar="DIR", help="write the project file in DIR instead of the user file")
    parser.add_argument("--file", help="explicit config file path")
    parser.add_argument("--name", default="hitechcloud", help="server name (default: hitechcloud)")
    parser.add_argument("--token-env", metavar="VAR", help="send 'Authorization: Bearer ${env:VAR}' instead of OAuth")
    parser.add_argument("--ai-gateway", action="store_true", help="also add the AI Gateway model MCP server")
    parser.add_argument("--ai-key-env", default="HITECHCLOUD_AI_API_KEY", metavar="VAR")
    parser.add_argument("--dry-run", action="store_true", help="print the result instead of writing")
    args = parser.parse_args(argv)

    preset = PRESETS[args.client]
    for var in filter(None, [args.token_env, args.ai_key_env]):
        if not ENV_NAME.match(var):
            parser.error(f"invalid environment variable name: {var}")
    if not re.match(r"^[A-Za-z0-9_-]+$", args.name):
        parser.error("server name may contain letters, digits, - and _ only")

    if args.file:
        path = Path(args.file).expanduser()
    elif args.project:
        if preset["project"] is None:
            parser.error(f"{args.client} has no project-level file; omit --project")
        path = Path(args.project) / preset["project"]
    else:
        path = preset["user"](Path.home(), os.environ)

    servers = {args.name: entry(preset, MCP_URL, args.token_env)}
    if args.ai_gateway:
        servers[args.name + "-ai"] = entry(preset, AI_MCP_URL, args.ai_key_env)

    existing = path.read_text(encoding="utf-8") if path.exists() else ""
    result = merge(existing, servers)
    if args.dry_run:
        print(f"# {path}")
        print(result, end="")
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    if existing and not path.with_name(path.name + ".bak").exists():
        shutil.copy2(path, path.with_name(path.name + ".bak"))
    path.write_text(result, encoding="utf-8")
    print(f"Updated {path} ({', '.join(servers)}).")
    if not args.token_env:
        print("Next: open the client's MCP settings, find 'hitechcloud' and sign in with HiTechCloud ID.")
    else:
        print(
            f"Next: export {args.token_env}=<personal token from my.hitechcloud.vn -> API & MCP> before starting the client."
        )
    return 0


if __name__ == "__main__":
    sys.exit(main())
