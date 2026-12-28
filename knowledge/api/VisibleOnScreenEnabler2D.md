# VisibleOnScreenEnabler2D (Godot 4.8)

Inherits: `VisibleOnScreenNotifier2D`

A rectangular region of 2D space that, when visible on screen, enables a target node.

## Properties

- `enable_mode: int = 0`: Determines how the target node is enabled. Corresponds to `Node.ProcessMode`. When the node is disabled, it always uses `Node.PROCESS_MODE_DISABLED`.
- `enable_node_path: NodePath = NodePath("..")`: The path to the target node, relative to the `VisibleOnScreenEnabler2D`. The target node is cached; it's only assigned when setting this property (if the `VisibleOnScreenEnabler2D` is inside the scene tree) and every time the `VisibleOnScreenEnabler2D` enters the scene tree. If the path is empty, no node will be affected. If the path is invalid, an error is also generated.

## Constants

- `ENABLE_MODE_INHERIT = 0 [EnableMode]`: Corresponds to `Node.PROCESS_MODE_INHERIT`.
- `ENABLE_MODE_ALWAYS = 1 [EnableMode]`: Corresponds to `Node.PROCESS_MODE_ALWAYS`.
- `ENABLE_MODE_WHEN_PAUSED = 2 [EnableMode]`: Corresponds to `Node.PROCESS_MODE_WHEN_PAUSED`.
