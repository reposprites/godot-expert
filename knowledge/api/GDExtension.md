# GDExtension (Godot 4.8)

Inherits: `Resource`

A native library for GDExtension.

## Methods

- `get_minimum_library_initialization_level() -> int const`: Returns the lowest level required for this extension to be properly initialized (see the `InitializationLevel` enum).
- `is_library_open() -> bool const`: Returns `true` if this extension's library has been opened.

## Constants

- `INITIALIZATION_LEVEL_CORE = 0 [InitializationLevel]`: The library is initialized at the same time as the core features of the engine.
- `INITIALIZATION_LEVEL_SERVERS = 1 [InitializationLevel]`: The library is initialized at the same time as the engine's servers (such as `RenderingServer` or `PhysicsServer3D`).
- `INITIALIZATION_LEVEL_SCENE = 2 [InitializationLevel]`: The library is initialized at the same time as the engine's scene-related classes.
- `INITIALIZATION_LEVEL_EDITOR = 3 [InitializationLevel]`: The library is initialized at the same time as the engine's editor classes. Only happens when loading the GDExtension in the editor.

## Removed (do NOT use, old AI training data may still suggest these)

- `close_library() -> void` (last seen in 4.2)
- `initialize_library(level: int) -> void` (last seen in 4.2)
- `open_library(path: String, entry_symbol: String) -> int` (last seen in 4.2)
