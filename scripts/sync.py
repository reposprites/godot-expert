#!/usr/bin/env python3
"""Rebuild knowledge/ from the official Godot repositories (stdlib only).

Sources:
  https://github.com/godotengine/godot       class reference XML, one tag per 4.x minor, plus master
  https://github.com/godotengine/godot-docs  migration, performance, rendering and 3D pages
"""

import json
import os
import re
import shutil
import subprocess
import sys
import tarfile
import io
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "knowledge"
CACHE = Path(os.environ.get("GODOT_CACHE", ROOT / ".cache"))
ENGINE = "https://github.com/godotengine/godot"
DOCS = "https://github.com/godotengine/godot-docs"
# Everything written by hand in godot-docs; `classes/` is generated from the XML we read directly.
DOC_DIRS = ["tutorials", "getting_started", "engine_details", "about"]


def git(*args, cwd=None):
    return subprocess.run(["git", *args], cwd=cwd, check=True,
                          capture_output=True).stdout


def clone(url, name):
    path = CACHE / name
    if not path.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        git("clone", "--quiet", "--filter=blob:none", "--no-checkout", url, str(path))
    else:
        git("fetch", "--quiet", "--tags", "--force", "--prune", "origin", cwd=path)
    return path


def stable_tags(repo):
    """{(4, minor): tag} using the highest patch release of every 4.x minor."""
    best = {}
    for tag in git("tag", cwd=repo).decode().split():
        m = re.fullmatch(r"4\.(\d+)(?:\.(\d+))?-stable", tag)
        if m:
            minor, patch = int(m[1]), int(m[2] or 0)
            if patch >= best.get((4, minor), (-1, ""))[0]:
                best[(4, minor)] = (patch, tag)
    return {k: v[1] for k, v in sorted(best.items())}


def clean(text):
    """First paragraph of a BBCode description, as Markdown."""
    text = (text or "").strip()
    text = text.split("\n", 1)[0]
    text = re.sub(r"\[(?:method|member|signal|constant|enum|annotation|constructor|operator|theme_item) ([^\]]+)\]", r"`\1`", text)
    text = re.sub(r"\[param ([^\]]+)\]", r"`\1`", text)
    text = re.sub(r"\[/?(?:b|i|u|code|codeblock|codeblocks|gdscript|csharp|kbd|center)[^\]]*\]", "`", text)
    text = re.sub(r"\[url=([^\]]+)\](.*?)\[/url\]", r"\2 (\1)", text)
    text = re.sub(r"\[([A-Z@]\w*)\]", r"`\1`", text)
    return text.replace("``", "`")


def signature(node):
    params = sorted(node.findall("param"), key=lambda p: int(p.get("index", 0)))
    args = ", ".join(
        f"{p.get('name')}: {p.get('type')}" + (f" = {p.get('default')}" if p.get("default") is not None else "")
        for p in params)
    ret = node.find("return")
    quals = node.get("qualifiers", "")
    sig = f"{node.get('name')}({args})"
    if ret is not None:
        sig += f" -> {ret.get('type')}"
    return f"{sig} {quals}".strip()


def parse_class(xml_bytes):
    root = ET.fromstring(xml_bytes)
    members = {}

    def add(kind, node, sig, desc, default=None):
        key = f"{kind}:{node.get('name')}"
        if key in members:  # overloads (constructors, operators)
            key += f":{sig}"
        dep = node.get("deprecated")
        members[key] = {"kind": kind, "name": node.get("name"), "sig": sig,
                        "desc": clean(desc), "default": default, "deprecated": dep}

    for kind, path in (("method", "methods/method"), ("signal", "signals/signal"),
                       ("annotation", "annotations/annotation")):
        for n in root.findall(path):
            add(kind, n, signature(n), n.findtext("description"))
    for n in root.findall("members/member"):
        default = n.get("default")
        sig = f"{n.get('name')}: {n.get('type')}" + (f" = {default}" if default is not None else "")
        add("property", n, sig, n.text, default)
    for n in root.findall("constants/constant"):
        enum = f" [{n.get('enum')}]" if n.get("enum") else ""
        add("constant", n, f"{n.get('name')} = {n.get('value')}{enum}", n.text)
    return {"name": root.get("name"), "inherits": root.get("inherits"),
            "brief": clean(root.findtext("brief_description")),
            "deprecated": root.get("deprecated"), "members": members}


def load_api(repo, ref):
    paths = [p for p in git("ls-tree", "-r", "--name-only", ref, "doc/classes", "modules", "platform", cwd=repo).decode().splitlines()
             if p.endswith(".xml") and ("/doc_classes/" in p or p.startswith("doc/classes/"))]
    tar = git("archive", "--format=tar", ref, "--", *paths, cwd=repo)
    api = {}
    with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
        for info in tf:
            if info.isfile():
                cls = parse_class(tf.extractfile(info).read())
                api[cls["name"]] = cls
    return api


def diff_api(old, new):
    lines = []
    added = sorted(set(new) - set(old))
    removed = sorted(set(old) - set(new))
    if added:
        lines += ["## New classes", ""] + [f"- `{c}`: {new[c]['brief']}" for c in added] + [""]
    if removed:
        lines += ["## Removed classes", ""] + [f"- `{c}`" for c in removed] + [""]
    body = []
    for name in sorted(set(old) & set(new)):
        a, b = old[name]["members"], new[name]["members"]
        rows = []
        for k in sorted(set(b) - set(a)):
            rows.append(f"- added {b[k]['kind']} `{b[k]['sig']}`")
        for k in sorted(set(a) - set(b)):
            rows.append(f"- removed {a[k]['kind']} `{a[k]['sig']}`")
        for k in sorted(set(a) & set(b)):
            if a[k]["sig"] != b[k]["sig"]:
                rows.append(f"- changed {b[k]['kind']} `{a[k]['sig']}` -> `{b[k]['sig']}`")
            if b[k]["deprecated"] is not None and a[k]["deprecated"] is None:
                rows.append(f"- deprecated `{b[k]['name']}`: {clean(b[k]['deprecated'])}")
        if rows:
            body += [f"### {name}", ""] + rows + [""]
    if body:
        lines += ["## Changed classes", ""] + body
    return "\n".join(lines) or "No class reference changes.\n"


def merged_changes(repo, since, until):
    """One line per pull request merged in since..until: '- title (GH-123)'."""
    log = git("log", "--merges", "--format=%s%x1f%b%x1e", f"{since}..{until}", cwd=repo).decode()
    lines = []
    for entry in log.split("\x1e"):
        subject, _, body = entry.strip().partition("\x1f")
        number = re.match(r"Merge pull request #(\d+)", subject)
        if number:
            title = body.strip().split("\n")[0] or subject
            lines.append(f"- {title} (GH-{number[1]})")
    return lines


def platform_defaults(repo, ref):
    """Project settings whose default differs per platform, such as `.mobile`."""
    xml = git("show", f"{ref}:doc/classes/ProjectSettings.xml", cwd=repo)
    members = {m.get("name"): m.get("default") for m in ET.fromstring(xml).findall("members/member")}
    rows = []
    for name, default in sorted(members.items()):
        base, _, platform = name.rpartition(".")
        if (base in members and default != members[base]
                and base.startswith(("rendering/", "physics/", "display/", "audio/", "application/"))
                and platform in ("mobile", "android", "ios", "web", "macos", "windows", "linuxbsd", "visionos")):
            rows.append(f"| `{base}` | {members[base]} | {platform} | {default} |")
    return "\n".join(["# Defaults Godot itself changes per platform", "",
                      "| Setting | Default | Platform | Default there |", "|---|---|---|---|", *rows]) + "\n"


def class_page(name, apis):
    """apis: list of (version, api) oldest first; the last one is current."""
    version, current = apis[-1]
    cls = current[name]
    first_seen = next(v for v, a in apis if name in a)
    out = [f"# {name} (Godot {version})", ""]
    if cls["inherits"]:
        out.append(f"Inherits: `{cls['inherits']}`")
    if first_seen != apis[0][0]:
        out.append(f"New in {first_seen}")
    if cls["deprecated"] is not None:
        out.append(f"**Deprecated**: {clean(cls['deprecated'])}")
    out += ["", cls["brief"], ""]
    groups = {}
    for key, m in cls["members"].items():
        groups.setdefault(m["kind"], []).append((key, m))
    for kind, title in (("property", "Properties"), ("method", "Methods"), ("signal", "Signals"),
                        ("constant", "Constants"), ("annotation", "Annotations")):
        if kind not in groups:
            continue
        out += [f"## {title}", ""]
        for key, m in groups[kind]:
            since = next(v for v, a in apis if name in a and key in a[name]["members"])
            tag = f" *(since {since})*" if since != first_seen else ""
            if m["deprecated"] is not None:
                tag += f" **deprecated** {clean(m['deprecated'])}"
            out.append(f"- `{m['sig']}`{tag}" + (f": {m['desc']}" if m["desc"] else ""))
        out.append("")
    gone = {}
    for v, a in apis[:-1]:
        for key, m in a.get(name, {}).get("members", {}).items():
            if key not in cls["members"]:
                gone[key] = (m["sig"], v)
    if gone:
        out += ["## Removed (do NOT use, old AI training data may still suggest these)", ""]
        out += [f"- `{sig}` (last seen in {v})" for sig, v in sorted(gone.values())] + [""]
    return "\n".join(out)


def main():
    engine = clone(ENGINE, "godot")
    docs = clone(DOCS, "godot-docs")
    tags = stable_tags(engine)
    apis = [(f"{k[0]}.{k[1]}", load_api(engine, tag)) for k, tag in tags.items()]
    latest, latest_tag = apis[-1][0], list(tags.values())[-1]
    master = load_api(engine, "origin/HEAD")

    # Build into a temporary folder so a failed run never leaves half a knowledge base.
    tmp = ROOT / ".knowledge.tmp"
    shutil.rmtree(tmp, ignore_errors=True)
    for sub in ("api", "changes/compat", "changes/changelogs", "docs", "unreleased", "engine"):
        (tmp / sub).mkdir(parents=True)

    for name in apis[-1][1]:
        (tmp / "api" / f"{name}.md").write_text(class_page(name, apis), encoding="utf-8")

    gone_classes = sorted({c for _, a in apis for c in a} - set(apis[-1][1]))
    index = [f"# Class index, Godot {latest}", "", "Page for a class: `api/<ClassName>.md`", ""]
    index += [f"- {n}: {c['brief']}" for n, c in sorted(apis[-1][1].items())]
    index += ["", "## Classes that existed in an earlier 4.x and are gone", ""] + [f"- {c}" for c in gone_classes]
    (tmp / "api" / "_index.md").write_text("\n".join(index) + "\n", encoding="utf-8")

    for (v_old, a_old), (v_new, a_new) in zip(apis, apis[1:]):
        (tmp / "changes" / f"{v_new}.md").write_text(
            f"# API changes Godot {v_old} -> {v_new}\n\nGenerated from the class reference. "
            f"Behaviour changes are in `../docs/tutorials/migrating/upgrading_to_godot_{v_new}.rst`.\n\n"
            + diff_api(a_old, a_new), encoding="utf-8")
    (tmp / "unreleased" / "api-diff.md").write_text(
        f"# Unreleased API: Godot {latest} -> master\n\n**Not in any stable release. Do not use in a game yet.**\n\n"
        + diff_api(apis[-1][1], master), encoding="utf-8")

    docs_ref = f"origin/{latest}"
    present = git("ls-tree", "--name-only", docs_ref, cwd=docs).decode().split()
    tar = git("archive", "--format=tar", docs_ref, "--", *[d for d in DOC_DIRS if d in present], cwd=docs)
    with tarfile.open(fileobj=io.BytesIO(tar)) as tf:
        for info in tf:
            if info.isfile() and info.name.endswith((".rst", ".gdshader", ".gd")):
                dest = tmp / "docs" / info.name
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(tf.extractfile(info).read())

    # Both licences require that their notice travels with the copied files.
    (tmp / "LICENSE-godot.txt").write_bytes(git("show", f"{latest_tag}:LICENSE.txt", cwd=engine))
    (tmp / "docs" / "LICENSE.txt").write_bytes(git("show", f"{docs_ref}:LICENSE.txt", cwd=docs))

    # Every changelog, including the patch releases of each minor version.
    for (version, _), tag in zip(apis, tags.values()):
        (tmp / "changes" / "changelogs" / f"{version}.md").write_bytes(
            git("show", f"{tag}:CHANGELOG.md", cwd=engine))

    # The engine's own list of accepted compatibility breaks between versions.
    compat = "misc/extension_api_validation"
    for entry in git("ls-tree", "-r", "--name-only", "origin/HEAD", compat, cwd=engine).decode().split():
        if entry.endswith(".txt"):
            name = entry.removeprefix(compat + "/").replace("/", "__")
            (tmp / "changes" / "compat" / name).write_bytes(git("show", f"origin/HEAD:{entry}", cwd=engine))

    (tmp / "engine" / "platform-defaults.md").write_text(platform_defaults(engine, latest_tag), encoding="utf-8")

    warning = "**Not in any stable release. Do not use in a game yet.**"
    for filename, title, branch in (
            ("next-patch.md", f"Fixes waiting for the next Godot {latest} patch release", f"origin/{latest}"),
            ("next-version.md", f"Merged for the version after Godot {latest}", "origin/HEAD")):
        rows = merged_changes(engine, latest_tag, branch)
        (tmp / "unreleased" / filename).write_text(
            "\n".join([f"# {title}", "", warning, "", f"{len(rows)} merged pull requests.", "", *rows]) + "\n",
            encoding="utf-8")

    def rev(repo, ref):
        return git("log", "-1", "--format=%H %cs", ref, cwd=repo).decode().split()

    # Dates come from the commits, so an unchanged upstream produces no diff.
    version = {
        "stable": latest,
        "stable_tag": latest_tag,
        "tags": list(tags.values()),
        "godot_tag_commit": rev(engine, latest_tag),
        "godot_master_commit": rev(engine, "origin/HEAD"),
        "godot_docs_commit": rev(docs, docs_ref),
    }
    (tmp / "version.json").write_text(json.dumps(version, indent=2) + "\n", encoding="utf-8")

    shutil.rmtree(OUT, ignore_errors=True)
    tmp.rename(OUT)
    print(f"Godot {latest} ({latest_tag}): {len(apis[-1][1])} classes", file=sys.stderr)


if __name__ == "__main__":
    main()
