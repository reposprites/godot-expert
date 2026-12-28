#!/usr/bin/env python3
"""MCP server (stdio, stdlib only) over the knowledge base in this repository."""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
KNOW = ROOT / "knowledge"
PAGE = 20000


def read(path, offset=0):
    text = path.read_text(encoding="utf-8")
    part = text[offset:offset + PAGE]
    if offset + PAGE < len(text):
        part += f"\n\n[truncated, call again with offset={offset + PAGE}]"
    return part


def files():
    return [*(ROOT / "guides").glob("*.md"), *(KNOW / "docs").rglob("*.rst"),
            *(KNOW / "changes").rglob("*.md"), *(KNOW / "unreleased").glob("*.md"),
            *(KNOW / "engine").glob("*.md"), *(KNOW / "api").glob("*.md")]


def rel(path):
    return path.relative_to(ROOT).as_posix()


def godot_version(args):
    return read(KNOW / "version.json")


def godot_class(args):
    name = args["name"]
    pages = {p.stem.lower(): p for p in (KNOW / "api").glob("*.md")}
    path = pages.get(name.lower())
    if not path:
        near = sorted(p.stem for k, p in pages.items() if name.lower() in k)[:20]
        return f"No class '{name}' in the current Godot version. Similar: {', '.join(near) or 'none'}"
    member = args.get("member")
    if not member:
        return read(path, args.get("offset", 0))
    hits = [l for l in path.read_text(encoding="utf-8").splitlines() if l.startswith("- ") and member.lower() in l.lower()]
    parent = re.search(r"^Inherits: `(\w+)`", path.read_text(encoding="utf-8"), re.M)
    if not hits and parent:
        return godot_class({"name": parent[1], "member": member})
    return f"{path.stem}:\n" + "\n".join(hits[:60]) if hits else f"{path.stem} has no member like '{member}'."


def godot_search(args):
    words = args["query"].lower().split()
    if not words:
        return "Empty query."
    results = []
    for path in files():
        lines = path.read_text(encoding="utf-8").splitlines()
        hits = [l.strip()[:200] for l in lines if all(w in l.lower() for w in words)]
        if hits:
            # Guides and official docs rank above the class reference.
            weight = 0 if "guides" in path.parts else 1 if "docs" in path.parts else 2
            results.append((weight, -len(hits), rel(path), hits[:3]))
    results.sort()
    return "\n".join(f"## {name}\n" + "\n".join(hits) for _, _, name, hits in results[:15]) or "No match."


def godot_changes(args):
    def key(v):
        return tuple(int(x) for x in v.split(".")[:2])

    latest = json.loads((KNOW / "version.json").read_text())["stable"]
    low, high = key(args["from_version"]), key(args.get("to_version") or latest)
    out = []
    for minor in range(low[1] + 1, high[1] + 1):
        version = f"4.{minor}"
        guide = KNOW / "docs" / "tutorials" / "migrating" / f"upgrading_to_godot_{version}.rst"
        for path in (guide, KNOW / "changes" / f"{version}.md"):
            if path.exists():
                out.append(f"- {rel(path)} ({path.stat().st_size} bytes)")
    if not out:
        return f"Nothing between {args['from_version']} and {latest}."
    return "Read each of these with godot_read:\n" + "\n".join(out)


def godot_read(args):
    path = (ROOT / args["path"]).resolve()
    allowed = (KNOW, ROOT / "guides", ROOT / "godot")
    if not any(path.is_relative_to(a) for a in allowed) or not path.is_file():
        return "Unknown path. Use guides/..., godot/... or knowledge/..."
    return read(path, args.get("offset", 0))


def schema(required=(), **props):
    return {"type": "object", "required": list(required),
            "properties": {k: {"type": t} for k, t in props.items()}}


TOOLS = {
    "godot_version": (godot_version, "Current stable Godot version of this knowledge base.", schema()),
    "godot_class": (godot_class, "Official class reference for the current Godot: all members, or those matching `member`.",
                    schema(["name"], name="string", member="string", offset="integer")),
    "godot_search": (godot_search, "Search guides, official docs, changes and class reference. All words must be on one line.",
                     schema(["query"], query="string")),
    "godot_changes": (godot_changes, "What to read when upgrading a project, e.g. from_version 4.3.",
                      schema(["from_version"], from_version="string", to_version="string")),
    "godot_read": (godot_read, "Read a file, e.g. guides/tiers.md, guides/features.md, guides/old-knowledge-traps.md, godot/quality_manager.gd.",
                   schema(["path"], path="string", offset="integer")),
}


def handle(method, params):
    if method == "initialize":
        return {"protocolVersion": params.get("protocolVersion", "2025-06-18"),
                "capabilities": {"tools": {}},
                "serverInfo": {"name": "godot-experte", "version": "1.0.0"},
                "instructions": "Check Godot APIs here before writing code; training data is likely outdated. Start with guides/old-knowledge-traps.md."}
    if method == "ping":
        return {}
    if method == "tools/list":
        return {"tools": [{"name": n, "description": d, "inputSchema": s} for n, (_, d, s) in TOOLS.items()]}
    if method == "tools/call":
        try:
            text, failed = TOOLS[params["name"]][0](params.get("arguments") or {}), False
        except Exception as error:  # report to the caller instead of dying
            text, failed = f"Error: {error!r}", True
        return {"content": [{"type": "text", "text": text}], "isError": failed}
    return None


def main():
    for line in sys.stdin:
        try:
            msg = json.loads(line)
        except json.JSONDecodeError:
            continue
        if "id" not in msg:
            continue  # notification
        result = handle(msg.get("method"), msg.get("params") or {})
        reply = {"jsonrpc": "2.0", "id": msg["id"]}
        if result is None:
            reply["error"] = {"code": -32601, "message": "Method not found"}
        else:
            reply["result"] = result
        print(json.dumps(reply), flush=True)


if __name__ == "__main__":
    main()
