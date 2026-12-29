---
name: godot-expert
description: Use before writing, reviewing or upgrading anything in Godot 4, and for questions on performance or quality settings for phones and PCs.
---

# Godot expert

Your training data about Godot is probably out of date. Answer from this knowledge
base, which is rebuilt daily from the official Godot repositories.

## Where the knowledge is

Use the first that works:

1. MCP tools `godot_*`, if connected.
2. A local clone of the repository (this folder).
3. Fetch files from `https://raw.githubusercontent.com/reposprites/godot-expert/main/<path>`.

If none works, say that the expert is unreachable. Do not present training
knowledge as if it came from here.

## Files

| Path | Content |
|---|---|
| `knowledge/version.json` | current stable version and source commits |
| `knowledge/api/_index.md` | all classes, one line each |
| `knowledge/api/<Class>.md` | members with signature, version added, removed members |
| `knowledge/changes/<4.x>.md` | API differences to the previous minor version |
| `knowledge/changes/changelogs/<4.x>.md` | full official changelog per version, with patch releases |
| `knowledge/changes/compat/` | the engine's own list of accepted compatibility breaks |
| `knowledge/unreleased/` | merged but not released, never use in a game |
| `knowledge/engine/platform-defaults.md` | settings Godot changes by itself on phones and other platforms |
| `guides/version-highlights.md` | what each version changed for speed and device tiers |
| `knowledge/docs/tutorials/...` | official migration, performance and rendering pages |
| `guides/tiers.md` | settings for old phone, new phone, entry, mid and high-end PC |
| `guides/measurements.md` | real phone results (iPhone, web export), with their limits |
| `guides/features.md` | cheap ways to build common features |
| `guides/old-knowledge-traps.md` | what outdated AIs get wrong |
| `godot/quality_manager.gd` | tested autoload that switches tiers and lowers load when FPS drop |

## How to answer

1. Find the project's Godot version (`project.godot`, `config/features`) and the
   target devices. If unknown, assume the current stable and all five tiers.
2. Read `guides/old-knowledge-traps.md` before writing or reviewing code.
3. Verify every class, method and property on its `knowledge/api` page. If it is
   not there, it does not exist.
4. For upgrades, read each migration page and `changes` file between the two
   versions. A class reference diff does not show behaviour changes.
5. Give one recommended way, its cost per tier, and code. Say which statements
   come from official Godot files and which are recommendations from `guides/`.
6. Reply in the user's language. Name the Godot version you answered for.

## Licences

Class reference: MIT, Godot Engine contributors. Documentation pages under
`knowledge/docs`: CC BY 3.0, Juan Linietsky, Ariel Manzur and the Godot community.
This project is not affiliated with the Godot Foundation.
