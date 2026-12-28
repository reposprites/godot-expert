# Traps for AIs with outdated Godot knowledge

Check this before writing or reviewing GDScript. Then confirm names in
`../knowledge/api/`.

## Godot 3 code that no longer works
| Old | Godot 4 |
|---|---|
| `yield(obj, "sig")` | `await obj.sig` |
| `export var`, `onready var` | `@export var`, `@onready var` |
| `connect("sig", self, "fn")` | `sig.connect(fn)` |
| `instance()` | `instantiate()` |
| `KinematicBody(2D)` | `CharacterBody3D` / `CharacterBody2D` |
| `move_and_slide(velocity, up)` | set `velocity`, call `move_and_slide()` |
| `Spatial` | `Node3D` |
| `Pool*Array` | `Packed*Array` |
| `Tween` node | `create_tween()` |

## Changes inside Godot 4 (details in `../knowledge/changes/`)
| Since | Change |
|---|---|
| 4.3 | `TileMap` deprecated, use `TileMapLayer`. Reverse Z: custom depth shaders from older code break. |
| 4.4 | Typed dictionaries `Dictionary[String, int]`. `Curve` enforces its min/max range. |
| 4.5 | `Resource.duplicate(true)` no longer copies external resources; use `Resource.duplicate_deep`. |
| 4.6 | New projects use Jolt Physics. Glow defaults to Screen blend and looks different, especially on Mobile. `load_steps` is no longer written to scene files. |
| 4.7 | Mouse and keyboard device IDs are `InputEvent.DEVICE_ID_MOUSE` / `InputEvent.DEVICE_ID_KEYBOARD`, not 0. |
| 4.8 | `Image.compress` takes `profile` instead of `astc_format`. New `Trail3D`. The `_enter_world` / `_exit_world` callbacks on `Node3D` are gone. |

## Upgrading an existing project
Read `../knowledge/docs/tutorials/migrating/upgrading_to_godot_4.X.rst` for every
version between the project's and the target. The project's version is in
`project.godot` under `config/features`.
