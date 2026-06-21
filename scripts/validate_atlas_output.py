#!/usr/bin/env python3
"""Validate a generated stargazer atlas data.js artifact."""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any


REQUIRED_FIELDS = {
    "repo",
    "generated",
    "totalStars",
    "located",
    "withOrg",
    "schoolCount",
    "companyCount",
    "countryCount",
    "cities",
    "schools",
    "companies",
    "countries",
}

FORBIDDEN_KEYS = {"login", "avatar_url", "html_url", "url", "followers_url", "following_url", "gists_url"}


def load_atlas(path: Path) -> dict[str, Any]:
    content = path.read_text(encoding="utf-8").strip()
    if not content.startswith("window.ATLAS=") or not content.endswith(";"):
        raise ValueError("atlas file must start with window.ATLAS= and end with ;")
    return json.loads(content.removeprefix("window.ATLAS=").removesuffix(";"))


def walk(value: Any) -> list[Any]:
    values = [value]
    if isinstance(value, dict):
        for key, nested in value.items():
            values.append(key)
            values.extend(walk(nested))
    elif isinstance(value, list):
        for item in value:
            values.extend(walk(item))
    return values


def validate(path: Path) -> list[str]:
    errors: list[str] = []
    atlas = load_atlas(path)
    missing = REQUIRED_FIELDS - set(atlas)
    if missing:
        errors.append("missing required field(s): " + ", ".join(sorted(missing)))

    for field in ("cities", "schools", "companies"):
        if not isinstance(atlas.get(field), list):
            errors.append(f"{field} must be a list")
    if not isinstance(atlas.get("countries"), dict):
        errors.append("countries must be an object")

    flattened = walk(atlas)
    leaked_keys = sorted({value for value in flattened if isinstance(value, str) and value in FORBIDDEN_KEYS})
    if leaked_keys:
        errors.append("forbidden raw profile key(s): " + ", ".join(leaked_keys))

    content = path.read_text(encoding="utf-8")
    if re.search(r'"login"\s*:', content):
        errors.append("raw login field appears in output")
    if re.search(r'https://avatars\.githubusercontent\.com|https://github\.com/[A-Za-z0-9-]+["/]', content):
        errors.append("raw GitHub profile/avatar URL appears in output")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("data_js", type=Path)
    args = parser.parse_args(argv or sys.argv[1:])
    errors = validate(args.data_js)
    if errors:
        for error in errors:
            print(f"ERROR: {error}", file=sys.stderr)
        return 1
    print(f"OK: {args.data_js}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
