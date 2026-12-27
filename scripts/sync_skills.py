#!/usr/bin/env python3
"""Vendor the official HiTechCloud Agent Skills from hitechcloudvn/hitechcloud-skills.

The skills are written once, in https://github.com/hitechcloudvn/hitechcloud-skills, and copied
unchanged into this repository so the client can load them without network access. `skills.lock`
records the upstream tag and a SHA-256 for every copied file.

Usage:
  python -I scripts/sync_skills.py            # copy the tag pinned in skills.lock
  python -I scripts/sync_skills.py --tag v0.2.0   # move to another upstream tag
  python -I scripts/sync_skills.py --check    # CI: files match skills.lock and the upstream tag
  python -I scripts/sync_skills.py --check --offline   # only compare files with skills.lock
"""

from __future__ import annotations

import argparse
import hashlib
import io
import json
import shutil
import sys
import tarfile
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCK = ROOT / "skills.lock"
UPSTREAM = "hitechcloudvn/hitechcloud-skills"
UPSTREAM_DIR = "plugins/hitechcloud/skills"
SKIP_PARTS = {"__pycache__", ".DS_Store"}


def load_lock() -> dict:
    return json.loads(LOCK.read_text(encoding="utf-8"))


def fetch(tag: str) -> dict[str, bytes]:
    """Return {relative path under the skills dir: bytes} for an upstream tag."""
    url = f"https://codeload.github.com/{UPSTREAM}/tar.gz/refs/tags/{tag}"
    request = urllib.request.Request(url, headers={"User-Agent": "hitechcloud-sync-skills"})
    with urllib.request.urlopen(request, timeout=60) as response:  # noqa: S310 (fixed https URL)
        data = response.read()
    files: dict[str, bytes] = {}
    with tarfile.open(fileobj=io.BytesIO(data), mode="r:gz") as archive:
        for member in archive.getmembers():
            if not member.isfile():
                continue
            parts = member.name.split("/", 1)
            if len(parts) != 2 or not parts[1].startswith(UPSTREAM_DIR + "/"):
                continue
            rel = parts[1][len(UPSTREAM_DIR) + 1 :]
            if any(p in SKIP_PARTS for p in rel.split("/")) or rel.endswith(".pyc") or ".." in rel.split("/"):
                continue
            extracted = archive.extractfile(member)
            if extracted is not None:
                files[rel] = extracted.read()
    if not files:
        raise SystemExit(f"No skills found in {UPSTREAM}@{tag}")
    return files


def local_files(dest: Path) -> dict[str, bytes]:
    if not dest.is_dir():
        return {}
    out = {}
    for path in sorted(dest.rglob("*")):
        rel = path.relative_to(dest).as_posix()
        if path.is_file() and not any(p in SKIP_PARTS for p in rel.split("/")) and not rel.endswith(".pyc"):
            out[rel] = path.read_bytes()
    return out


def digest(files: dict[str, bytes]) -> dict[str, str]:
    return {rel: hashlib.sha256(data).hexdigest() for rel, data in sorted(files.items())}


def write(dest: Path, files: dict[str, bytes], tag: str, lock: dict) -> None:
    if dest.exists():
        shutil.rmtree(dest)
    for rel, data in files.items():
        target = dest / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        if rel.endswith(".py") or rel.endswith(".sh"):
            target.chmod(0o755)
    lock.update({"upstream": UPSTREAM, "tag": tag, "path": UPSTREAM_DIR, "files": digest(files)})
    LOCK.write_text(json.dumps(lock, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--tag", help="upstream tag to vendor (default: the one in skills.lock)")
    parser.add_argument("--check", action="store_true", help="verify instead of writing")
    parser.add_argument("--offline", action="store_true", help="with --check: do not download upstream")
    args = parser.parse_args()

    lock = load_lock()
    dests = [ROOT / d for d in ([lock["dest"]] if isinstance(lock["dest"], str) else lock["dest"])]
    tag = args.tag or lock["tag"]

    if args.check:
        problems = []
        for dest in dests:
            have = digest(local_files(dest))
            if have != lock.get("files"):
                problems.append(f"{dest.relative_to(ROOT)} differs from skills.lock; run scripts/sync_skills.py")
        if not args.offline:
            if digest(fetch(tag)) != lock.get("files"):
                problems.append(f"skills.lock does not match {UPSTREAM}@{tag}")
        for p in problems:
            print(f"ERROR: {p}", file=sys.stderr)
        if not problems:
            print(f"Vendored skills match {UPSTREAM}@{tag} ({len(lock['files'])} files).")
        return 1 if problems else 0

    files = fetch(tag)
    for dest in dests:
        write(dest, files, tag, lock)
    print(f"Copied {len(files)} files from {UPSTREAM}@{tag} into {', '.join(str(d.relative_to(ROOT)) for d in dests)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
