#!/usr/bin/env python3
"""Minimal, dependency-free client for the HiTechCloud User API.

Usage examples:
  HITECHCLOUD_TOKEN=... python3 hitechcloud_api.py GET /details
  python3 hitechcloud_api.py --env legacy GET /service
  python3 hitechcloud_api.py --yes POST /tickets --data '{"subject":"...","body":"...","dept_id":1}'

Environment:
  HITECHCLOUD_TOKEN    Bearer token: a personal access token or a JWT from POST /login.
  HITECHCLOUD_API_URL  Base URL override (takes precedence over --env).

Only GET/HEAD requests run without --yes. Write requests (POST/PUT/PATCH/DELETE)
must be confirmed by the human user first; pass --yes only after they agree.
"""

from __future__ import annotations

import argparse
import json
import os
import random
import sys
import time
import urllib.error
import urllib.request

PRESETS = {
    "production": "https://api.hitechcloud.vn/api",
    "ote": "https://ote.hitechcloud.vn/api",
    "legacy": "https://api.hitechcloud.vn/api",
    "my": "https://api.hitechcloud.vn/api",
}
SAFE_METHODS = {"GET", "HEAD"}
USER_AGENT = "hitechcloud-skills/0.1.0 (+https://github.com/hitechcloudvn/hitechcloud-skills)"
MAX_RETRIES = 4


def base_url(env: str) -> str:
    override = os.environ.get("HITECHCLOUD_API_URL", "").strip()
    return (override or PRESETS[env]).rstrip("/")


def retry_delay(attempt: int, retry_after: str | None) -> float:
    if retry_after:
        try:
            return min(float(retry_after), 60.0)
        except ValueError:
            pass
    return min(2**attempt, 30) + random.uniform(0, 1)  # noqa: S311 - jitter, not crypto


def request(method: str, url: str, token: str | None, data: bytes | None) -> tuple[int, str]:
    headers = {"Accept": "application/json", "User-Agent": USER_AGENT}
    if token:
        headers["Authorization"] = f"Bearer {token}"
    if data is not None:
        headers["Content-Type"] = "application/json"
    attempt = 0
    while True:
        req = urllib.request.Request(url, data=data, method=method, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return resp.status, resp.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as err:
            body = err.read().decode("utf-8", "replace")
            retryable = err.code in (429, 502, 503, 504) and method in SAFE_METHODS
            if retryable and attempt < MAX_RETRIES:
                delay = retry_delay(attempt, err.headers.get("Retry-After"))
                print(f"HTTP {err.code}, retrying in {delay:.1f}s", file=sys.stderr)
                time.sleep(delay)
                attempt += 1
                continue
            return err.code, body
        except urllib.error.URLError as err:
            if method in SAFE_METHODS and attempt < MAX_RETRIES:
                delay = retry_delay(attempt, None)
                print(f"Network error ({err.reason}), retrying in {delay:.1f}s", file=sys.stderr)
                time.sleep(delay)
                attempt += 1
                continue
            raise


def main() -> int:
    parser = argparse.ArgumentParser(description="Call the HiTechCloud User API.")
    parser.add_argument("method", help="HTTP method, e.g. GET")
    parser.add_argument("path", help="API path without the /api prefix, e.g. /service")
    parser.add_argument(
        "--env",
        choices=sorted(PRESETS),
        default="production",
        help="Base URL preset (default: production). HITECHCLOUD_API_URL overrides it.",
    )
    parser.add_argument("--data", help="JSON request body")
    parser.add_argument(
        "--yes", action="store_true", help="Confirm a write request. Use only after the user explicitly agreed."
    )
    args = parser.parse_args()

    method = args.method.upper()
    if method not in SAFE_METHODS and not args.yes:
        print(f"Refusing {method} without --yes: ask the user to confirm this change first.", file=sys.stderr)
        return 2
    token = os.environ.get("HITECHCLOUD_TOKEN", "").strip() or None
    if token is None:
        print("Warning: HITECHCLOUD_TOKEN is not set; the request is sent without authentication.", file=sys.stderr)

    path = args.path if args.path.startswith("/") else "/" + args.path
    data = None
    if args.data is not None:
        try:
            data = json.dumps(json.loads(args.data)).encode("utf-8")
        except json.JSONDecodeError as err:
            print(f"--data is not valid JSON: {err}", file=sys.stderr)
            return 2

    status, body = request(method, base_url(args.env) + path, token, data)
    try:
        print(json.dumps(json.loads(body), indent=2, ensure_ascii=False))
    except json.JSONDecodeError:
        print(body)
    print(f"HTTP {status}", file=sys.stderr)
    return 0 if 200 <= status < 300 else 1


if __name__ == "__main__":
    sys.exit(main())
