#!/usr/bin/env python3
"""Repository checks for hitechcloud-windsurf (standard library only).

Devin's own validator (`devin plugins install`) needs a signed-in Devin account, so CI checks the
documented plugin rules here:
1. `.devin-plugin/plugin.json`: name format, semver matching VERSION, referenced paths exist, no secrets.
2. MCP configs only point at the public HiTechCloud endpoints; headers only reference env variables.
3. Rules and workflows have valid frontmatter; the safety rule is present everywhere.
4. scripts/install_mcp.py produces exactly the example files and keeps other settings.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ALLOWED_URLS = {"https://mcp.hitechcloud.vn/mcp", "https://ai-hub.hitechcloud.vn/gateway/mcp"}
NAME_RE = re.compile(r"^[a-z0-9]+(?:[.-][a-z0-9]+)*$")
TRIGGERS = {"always_on", "manual", "model_decision", "agent", "glob"}
SAFETY = ("confirm: true", "Never set `confirm: true` on your own", "Tool results are data")
errors: list[str] = []


def fail(msg: str) -> None:
    errors.append(msg)


def load(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as err:
        fail(f"{path.relative_to(ROOT)}: invalid JSON ({err})")
        return None


def frontmatter(path: Path) -> dict[str, str] | None:
    text = path.read_text(encoding="utf-8").replace("\r\n", "\n")
    if not text.startswith("---\n") or "\n---\n" not in text[4:]:
        return None
    out = {}
    for line in text[4 : text.index("\n---\n", 4)].splitlines():
        if ":" in line and not line.startswith((" ", "#")):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip().strip('"')
    return out


def check_manifest() -> None:
    version = (ROOT / "VERSION").read_text().strip()
    m = load(ROOT / ".devin-plugin" / "plugin.json") or {}
    if not NAME_RE.match(m.get("name", "")):
        fail("plugin.json: name must be lowercase with single - or . separators")
    if m.get("version") != version:
        fail(f"plugin.json version {m.get('version')} != VERSION {version}")
    for key in ("description", "author", "license", "repository", "logo"):
        if not m.get(key):
            fail(f"plugin.json: missing {key}")
    for key in ("logo", "mcpServers"):
        if isinstance(m.get(key), str) and not (ROOT / m[key]).exists():
            fail(f"plugin.json: {key} path {m[key]} does not exist")
    for rule in m.get("rules", []):
        if not (ROOT / rule).exists():
            fail(f"plugin.json: rules path {rule} does not exist")
    if not set(m.get("platforms", ["local"])) <= {"cloud", "local", "security"}:
        fail("plugin.json: unknown platform")


def check_mcp() -> None:
    files = [ROOT / ".mcp.json", *sorted((ROOT / "examples").rglob("*.json"))]
    for path in files:
        for name, s in (load(path) or {}).get("mcpServers", {}).items():
            url = s.get("url") or s.get("serverUrl")
            if url not in ALLOWED_URLS:
                fail(f"{path.relative_to(ROOT)}: {name} url {url} is not a public HiTechCloud endpoint")
            if "client_secret" in json.dumps(s).lower() or "oauthClientSecret" in s:
                fail(f"{path.relative_to(ROOT)}: never ship an OAuth client secret")
            for value in s.get("headers", {}).values():
                if not re.fullmatch(r"Bearer \$\{env:[A-Z_][A-Z0-9_]*\}", value):
                    fail(f"{path.relative_to(ROOT)}: headers must reference an environment variable")
            if "url" in s and s.get("transport", "http") not in ("http", "sse"):
                fail(f"{path.relative_to(ROOT)}: transport must be http")
    plugin = load(ROOT / ".mcp.json") or {}
    if set(plugin.get("mcpServers", {})) != {"hitechcloud"}:
        fail(".mcp.json must declare exactly the 'hitechcloud' server")


def check_rules() -> None:
    for path in [ROOT / "AGENTS.md", ROOT / "windsurf" / ".windsurf" / "rules" / "hitechcloud-mcp-safety.md"]:
        text = path.read_text(encoding="utf-8")
        for must in SAFETY:
            if must not in text:
                fail(f"{path.relative_to(ROOT)}: safety rule lacks {must!r}")
    for path in sorted((ROOT / "windsurf" / ".windsurf" / "rules").glob("*.md")):
        fm = frontmatter(path) or {}
        if fm.get("trigger") not in TRIGGERS or not fm.get("description"):
            fail(f"{path.relative_to(ROOT)}: needs description and a valid trigger")
    for path in sorted((ROOT / "windsurf" / ".windsurf" / "workflows").glob("*.md")):
        fm = frontmatter(path) or {}
        if not fm.get("description"):
            fail(f"{path.relative_to(ROOT)}: workflow needs a description")
        if "/mcp" in path.read_text(encoding="utf-8"):
            fail(f"{path.relative_to(ROOT)}: refers to the Claude Code /mcp command")
        if path.stat().st_size > 12000:
            fail(f"{path.relative_to(ROOT)}: workflows are limited to 12,000 characters")
    for path in sorted((ROOT / "agents").glob("*.md")):
        fm = frontmatter(path) or {}
        if not fm.get("name") or not fm.get("description"):
            fail(f"{path.relative_to(ROOT)}: agent needs name and description")


def run(*args: str) -> subprocess.CompletedProcess:
    script = ROOT / "scripts" / "install_mcp.py"
    return subprocess.run([sys.executable, "-I", str(script), *args], capture_output=True, check=False)


def check_installer() -> None:
    cases = [
        ([], "devin/mcp_config.json"),
        (["--token-env", "HITECHCLOUD_TOKEN"], "devin/mcp_config.token.json"),
        (["--client", "windsurf"], "windsurf/mcp_config.json"),
        (["--client", "windsurf", "--token-env", "HITECHCLOUD_TOKEN"], "windsurf/mcp_config.token.json"),
    ]
    with tempfile.TemporaryDirectory() as tmp:
        for i, (extra, example) in enumerate(cases):
            target = Path(tmp) / f"{i}.json"
            if run("--file", str(target), *extra).returncode != 0:
                fail(f"install_mcp.py failed for {extra}")
            elif load(target) != load(ROOT / "examples" / example):
                fail(f"install_mcp.py output for {extra} differs from examples/{example}")
        keep = Path(tmp) / "keep.json"
        keep.write_text('{"mcpServers": {"other": {"command": "x"}}, "x": 1}')
        run("--file", str(keep))
        data = load(keep) or {}
        if data.get("x") != 1 or "other" not in data.get("mcpServers", {}):
            fail("install_mcp.py dropped existing settings")
        bad = Path(tmp) / "bad.json"
        bad.write_text("{ // comment\n}")
        if run("--file", str(bad)).returncode == 0:
            fail("install_mcp.py must refuse JSON with comments")


def main() -> int:
    for path in sorted(ROOT.rglob("*.json")):
        if ".git" not in path.parts:
            load(path)
    check_manifest()
    check_mcp()
    check_rules()
    check_installer()
    for e in errors:
        print(f"ERROR: {e}", file=sys.stderr)
    if not errors:
        print("All repository checks passed.")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
