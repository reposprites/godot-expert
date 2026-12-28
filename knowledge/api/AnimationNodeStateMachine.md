# AnimationNodeStateMachine (Godot 4.8)

Inherits: `AnimationRootNode`

A state machine with multiple `AnimationRootNode`s, used by `AnimationTree`.

## Properties

- `allow_transition_to_self: bool = false`: If `true`, allows teleport to the self state with `AnimationNodeStateMachinePlayback.travel`. When the reset option is enabled in `AnimationNodeStateMachinePlayback.travel`, the animation is restarted. If `false`, nothing happens on the teleportation to the self state.
- `reset_ends: bool = false` *(since 4.1)*: If `true`, treat the cross-fade to the start and end nodes as a blend with the RESET animation.
- `state_machine_type: int = 0` *(since 4.1)*: This property can define the process of transitions for different use cases. See also `AnimationNodeStateMachine.StateMachineType`.

## Methods

- `add_node(name: StringName, node: AnimationNode, position: Vector2 = Vector2(0, 0)) -> void`: Adds a new animation node to the graph. The `position` is used for display in the editor.
- `add_transition(from: StringName, to: StringName, transition: AnimationNodeStateMachineTransition) -> void`: Adds a transition between the given animation nodes.
- `get_graph_offset() -> Vector2 const`: Returns the draw offset of the graph. Used for display in the editor.
- `get_node(name: StringName) -> AnimationNode const`: Returns the animation node with the given name.
- `get_node_list() -> StringName[] const` *(since 4.5)*: Returns a list containing the names of all animation nodes in this state machine.
- `get_node_name(node: AnimationNode) -> StringName const`: Returns the given animation node's name.
- `get_node_position(name: StringName) -> Vector2 const`: Returns the given animation node's coordinates. Used for display in the editor.
- `get_transition(idx: int) -> AnimationNodeStateMachineTransition const`: Returns the given transition.
- `get_transition_count() -> int const`: Returns the number of connections in the graph.
- `get_transition_from(idx: int) -> StringName const`: Returns the given transition's start node.
- `get_transition_to(idx: int) -> StringName const`: Returns the given transition's end node.
- `has_node(name: StringName) -> bool const`: Returns `true` if the graph contains the given animation node.
- `has_transition(from: StringName, to: StringName) -> bool const`: Returns `true` if there is a transition between the given animation nodes.
- `remove_node(name: StringName) -> void`: Deletes the given animation node from the graph.
- `remove_transition(from: StringName, to: StringName) -> void`: Deletes the transition between the two specified animation nodes.
- `remove_transition_by_index(idx: int) -> void`: Deletes the given transition by index.
- `rename_node(name: StringName, new_name: StringName) -> void`: Renames the given animation node.
- `replace_node(name: StringName, node: AnimationNode) -> void`: Replaces the given animation node with a new animation node.
- `set_graph_offset(offset: Vector2) -> void`: Sets the draw offset of the graph. Used for display in the editor.
- `set_node_position(name: StringName, position: Vector2) -> void`: Sets the animation node's coordinates. Used for display in the editor.

## Constants

- `STATE_MACHINE_TYPE_ROOT = 0 [StateMachineType]` *(since 4.1)*: Seeking to the beginning is treated as playing from the start state. Transition to the end state is treated as exiting the state machine.
- `STATE_MACHINE_TYPE_NESTED = 1 [StateMachineType]` *(since 4.1)*: Seeking to the beginning is treated as seeking to the beginning of the animation in the current state. Transition to the end state, or the absence of transitions in each state, is treated as exiting the state machine.
- `STATE_MACHINE_TYPE_GROUPED = 2 [StateMachineType]` *(since 4.1)*: This is a grouped state machine that can be controlled from a parent state machine. It does not work independently. There must be a state machine with `state_machine_type` of `STATE_MACHINE_TYPE_ROOT` or `STATE_MACHINE_TYPE_NESTED` in the parent or ancestor.
