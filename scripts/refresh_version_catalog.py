"""Append-only Modrinth version catalog refresher for Modrinth Creator Analytics.

Fetches all projects for user 9OgHR6Ef and appends newly published versions
(date_published >= --since, default 2026-10-14) to data/modrinth_version_catalog.json
without modifying or deleting any existing keys.
"""

from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple
import urllib.error
import urllib.request

MODRINTH_API_BASE = "https://api.modrinth.com/v2"
DEFAULT_USER_ID = "9OgHR6Ef"
DEFAULT_SINCE = "2026-10-14"
USER_AGENT = "ModrinthCreatorAnalytics/1.0"
DEFAULT_TOKENS_PATH = Path(r"E:\Minecraft Project\.agents\config\platform_tokens.json")
DEFAULT_CATALOG_PATH = (
    Path(__file__).resolve().parent.parent / "data" / "modrinth_version_catalog.json"
)


def load_modrinth_token(tokens_path: Optional[Path] = None) -> Optional[str]:
    """Load optional Modrinth API token from platform_tokens.json or environment."""
    target = tokens_path if tokens_path is not None else DEFAULT_TOKENS_PATH
    if target.exists() and target.is_file():
        try:
            with open(target, "r", encoding="utf-8") as f:
                payload = json.load(f)
            token = payload.get("modrinth_token")
            if isinstance(token, str) and token.strip():
                return token.strip()
        except Exception:
            pass

    env_token = os.environ.get("MODRINTH_TOKEN", "").strip()
    return env_token or None


def fetch_json(url: str, token: Optional[str] = None, timeout: int = 30) -> Any:
    """Fetch JSON payload from Modrinth REST API v2."""
    headers = {
        "User-Agent": USER_AGENT,
        "Accept": "application/json",
    }
    if token:
        headers["Authorization"] = token

    req = urllib.request.Request(url, headers=headers)
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def build_catalog_entry(project: Dict[str, Any], version: Dict[str, Any]) -> Dict[str, Any]:
    """Construct a catalog entry matching src/loader.py expectations."""
    game_versions = [str(gv) for gv in (version.get("game_versions") or [])]
    primary_gv = game_versions[0] if game_versions else "Unknown"
    return {
        "project_id": str(project.get("id") or version.get("project_id") or ""),
        "project_title": str(project.get("title") or ""),
        "project_slug": str(project.get("slug") or ""),
        "version_id": str(version.get("id") or ""),
        "version_number": str(version.get("version_number") or ""),
        "game_versions": game_versions,
        "primary_game_version": primary_gv,
    }


def merge_versions_append_only(
    catalog: Dict[str, Any],
    project: Dict[str, Any],
    versions: List[Dict[str, Any]],
    since: str = DEFAULT_SINCE,
) -> Tuple[Dict[str, Any], int]:
    """Append qualifying versions (>= since) without overwriting or deleting existing keys."""
    updated = dict(catalog)
    added_keys = 0

    for version in versions:
        published = str(version.get("date_published") or "")
        if len(published) < 10 or published[:10] < since:
            continue

        entry = build_catalog_entry(project, version)
        version_id = entry["version_id"]
        version_number = entry["version_number"]

        if version_id and version_id not in updated:
            updated[version_id] = entry
            added_keys += 1

        if version_number and version_number not in updated:
            updated[version_number] = entry
            added_keys += 1

    return updated, added_keys


def write_catalog_atomic(catalog_path: Path, catalog: Dict[str, Any]) -> None:
    """Atomically write catalog JSON using a temporary file and os.replace()."""
    catalog_path.parent.mkdir(parents=True, exist_ok=True)
    tmp_path = Path(f"{catalog_path}.tmp")
    try:
        with open(tmp_path, "w", encoding="utf-8", newline="\n") as f:
            json.dump(catalog, f, indent=2, ensure_ascii=False)
            f.write("\n")
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, catalog_path)
    finally:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass


def refresh_catalog(
    catalog_path: Path = DEFAULT_CATALOG_PATH,
    user_id: str = DEFAULT_USER_ID,
    since: str = DEFAULT_SINCE,
    tokens_path: Optional[Path] = None,
) -> Tuple[int, int, int]:
    """Fetch user projects/versions and append new entries to the version catalog."""
    if catalog_path.exists() and catalog_path.is_file():
        with open(catalog_path, "r", encoding="utf-8") as f:
            catalog: Dict[str, Any] = json.load(f)
    else:
        catalog = {}

    pre_count = len(catalog)
    token = load_modrinth_token(tokens_path)

    projects_url = f"{MODRINTH_API_BASE}/user/{user_id}/projects"
    projects = fetch_json(projects_url, token=token)
    if not isinstance(projects, list):
        raise ValueError(f"Unexpected projects response type: {type(projects).__name__}")

    updated_catalog = dict(catalog)
    total_added = 0

    for project in projects:
        project_id = project.get("id")
        if not project_id:
            continue
        versions_url = f"{MODRINTH_API_BASE}/project/{project_id}/version"
        versions = fetch_json(versions_url, token=token)
        if not isinstance(versions, list):
            continue
        updated_catalog, added = merge_versions_append_only(
            updated_catalog, project, versions, since=since
        )
        total_added += added

    post_count = len(updated_catalog)
    if total_added > 0:
        write_catalog_atomic(catalog_path, updated_catalog)

    return pre_count, post_count, total_added


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="Append-only Modrinth version catalog refresher."
    )
    parser.add_argument(
        "--since",
        default=DEFAULT_SINCE,
        help=f"Minimum YYYY-MM-DD date_published to include (default: {DEFAULT_SINCE}).",
    )
    parser.add_argument(
        "--catalog",
        type=Path,
        default=DEFAULT_CATALOG_PATH,
        help="Path to modrinth_version_catalog.json.",
    )
    parser.add_argument(
        "--user-id",
        default=DEFAULT_USER_ID,
        help=f"Modrinth user ID (default: {DEFAULT_USER_ID}).",
    )
    parser.add_argument(
        "--tokens-path",
        type=Path,
        default=None,
        help="Optional path to platform_tokens.json.",
    )
    args = parser.parse_args(argv)

    pre_count, post_count, added = refresh_catalog(
        catalog_path=args.catalog,
        user_id=args.user_id,
        since=args.since,
        tokens_path=args.tokens_path,
    )
    print(
        f"Catalog refresh complete (since {args.since}): "
        f"pre={pre_count}, post={post_count}, added={added}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
