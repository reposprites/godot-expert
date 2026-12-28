#!/usr/bin/env python3
"""Fail if a hand-written file names a class, member or setting Godot no longer has."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
API = ROOT / "knowledge" / "api"
SETTING = re.compile(r"^(?:application|display|rendering|physics|input_devices|gui|audio|navigation|debug)/[a-z0-9_./]+$")
MEMBER = re.compile(r"^([A-Z]\w+)\.(\w+)(?:\(.*\))?$")


def page(cls):
    path = API / f"{cls}.md"
    return path.read_text(encoding="utf-8").split("\n## Removed (")[0] if path.exists() else None


def has(cls, member):
    """Look through the class and its parents."""
    while cls:
        text = page(cls)
        if text is None:
            return False
        if re.search(rf"^- `{re.escape(member)}\b", text, re.M):
            return True
        parent = re.search(r"^Inherits: `(\w+)`", text, re.M)
        cls = parent[1] if parent else None
    return False


def main():
    settings = page("ProjectSettings")
    errors, checked = [], 0
    for path in sorted([*(ROOT / "guides").glob("*.md"), ROOT / "SKILL.md"]):
        for token in re.findall(r"`([^`\n]+)`", path.read_text(encoding="utf-8")):
            ok = None
            if SETTING.match(token):
                ok = f"- `{token}:" in settings
            elif (m := MEMBER.match(token)) and page(m[1]) is not None:
                ok = has(m[1], m[2])
            if ok is not None:
                checked += 1
                if not ok:
                    errors.append(f"{path.name}: {token}")
    print(f"{checked} references checked, {len(errors)} unknown")
    for error in errors:
        print("  " + error)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
