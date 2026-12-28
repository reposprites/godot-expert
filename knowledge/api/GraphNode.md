# GraphNode (Godot 4.8)

Inherits: `GraphElement`

A container with connection ports, representing a node in a `GraphEdit`.

## Properties

- `focus_mode: int = 3` *(since 4.5)*
- `ignore_invalid_connection_type: bool = false` *(since 4.3)*: If `true`, you can connect ports with different types, even if the connection was not explicitly allowed in the parent `GraphEdit`.
- `mouse_filter: int = 0`
- `slots_focus_mode: int = 3` *(since 4.5)*: Determines how connection slots can be focused.
- `title: String = ""`: The text displayed in the GraphNode's title bar.

## Methods

- `_draw_port(slot_index: int, position: Vector2i, left: bool, color: Color) -> void virtual` *(since 4.2)*
- `clear_all_slots() -> void`: Disables all slots of the GraphNode. This will remove all input/output ports from the GraphNode.
- `clear_slot(slot_index: int) -> void`: Disables the slot with the given `slot_index`. This will remove the corresponding input and output port from the GraphNode.
- `get_input_port_color(port_idx: int) -> Color` *(since 4.2)*: Returns the `Color` of the input port with the given `port_idx`.
- `get_input_port_count() -> int` *(since 4.2)*: Returns the number of slots with an enabled input port.
- `get_input_port_position(port_idx: int) -> Vector2` *(since 4.2)*: Returns the position of the input port with the given `port_idx`.
- `get_input_port_slot(port_idx: int) -> int` *(since 4.2)*: Returns the corresponding slot index of the input port with the given `port_idx`.
- `get_input_port_type(port_idx: int) -> int` *(since 4.2)*: Returns the type of the input port with the given `port_idx`.
- `get_output_port_color(port_idx: int) -> Color` *(since 4.2)*: Returns the `Color` of the output port with the given `port_idx`.
- `get_output_port_count() -> int` *(since 4.2)*: Returns the number of slots with an enabled output port.
- `get_output_port_position(port_idx: int) -> Vector2` *(since 4.2)*: Returns the position of the output port with the given `port_idx`.
- `get_output_port_slot(port_idx: int) -> int` *(since 4.2)*: Returns the corresponding slot index of the output port with the given `port_idx`.
- `get_output_port_type(port_idx: int) -> int` *(since 4.2)*: Returns the type of the output port with the given `port_idx`.
- `get_slot_color_left(slot_index: int) -> Color const`: Returns the left (input) `Color` of the slot with the given `slot_index`.
- `get_slot_color_right(slot_index: int) -> Color const`: Returns the right (output) `Color` of the slot with the given `slot_index`.
- `get_slot_custom_icon_left(slot_index: int) -> Texture2D const` *(since 4.3)*: Returns the left (input) custom `Texture2D` of the slot with the given `slot_index`.
- `get_slot_custom_icon_right(slot_index: int) -> Texture2D const` *(since 4.3)*: Returns the right (output) custom `Texture2D` of the slot with the given `slot_index`.
- `get_slot_metadata_left(slot_index: int) -> Variant const` *(since 4.6)*: Returns the left (input) metadata of the slot with the given `slot_index`.
- `get_slot_metadata_right(slot_index: int) -> Variant const` *(since 4.6)*: Returns the right (output) metadata of the slot with the given `slot_index`.
- `get_slot_type_left(slot_index: int) -> int const`: Returns the left (input) type of the slot with the given `slot_index`.
- `get_slot_type_right(slot_index: int) -> int const`: Returns the right (output) type of the slot with the given `slot_index`.
- `get_titlebar_hbox() -> HBoxContainer` *(since 4.2)*: Returns the `HBoxContainer` used for the title bar, only containing a `Label` for displaying the title by default. This can be used to add custom controls to the title bar such as option or close buttons.
- `is_slot_draw_stylebox(slot_index: int) -> bool const`: Returns `true` if the background `StyleBox` of the slot with the given `slot_index` is drawn.
- `is_slot_enabled_left(slot_index: int) -> bool const`: Returns `true` if left (input) side of the slot with the given `slot_index` is enabled.
- `is_slot_enabled_right(slot_index: int) -> bool const`: Returns `true` if right (output) side of the slot with the given `slot_index` is enabled.
- `set_slot(slot_index: int, enable_left_port: bool, type_left: int, color_left: Color, enable_right_port: bool, type_right: int, color_right: Color, custom_icon_left: Texture2D = null, custom_icon_right: Texture2D = null, draw_stylebox: bool = true) -> void`: Sets properties of the slot with the given `slot_index`.
- `set_slot_color_left(slot_index: int, color: Color) -> void`: Sets the `Color` of the left (input) side of the slot with the given `slot_index` to `color`.
- `set_slot_color_right(slot_index: int, color: Color) -> void`: Sets the `Color` of the right (output) side of the slot with the given `slot_index` to `color`.
- `set_slot_custom_icon_left(slot_index: int, custom_icon: Texture2D) -> void` *(since 4.3)*: Sets the custom `Texture2D` of the left (input) side of the slot with the given `slot_index` to `custom_icon`.
- `set_slot_custom_icon_right(slot_index: int, custom_icon: Texture2D) -> void` *(since 4.3)*: Sets the custom `Texture2D` of the right (output) side of the slot with the given `slot_index` to `custom_icon`.
- `set_slot_draw_stylebox(slot_index: int, enable: bool) -> void`: Toggles the background `StyleBox` of the slot with the given `slot_index`.
- `set_slot_enabled_left(slot_index: int, enable: bool) -> void`: Toggles the left (input) side of the slot with the given `slot_index`. If `enable` is `true`, a port will appear on the left side and the slot will be able to be connected from this side.
- `set_slot_enabled_right(slot_index: int, enable: bool) -> void`: Toggles the right (output) side of the slot with the given `slot_index`. If `enable` is `true`, a port will appear on the right side and the slot will be able to be connected from this side.
- `set_slot_metadata_left(slot_index: int, value: Variant) -> void` *(since 4.6)*: Sets the custom metadata for the left (input) side of the slot with the given `slot_index` to `value`.
- `set_slot_metadata_right(slot_index: int, value: Variant) -> void` *(since 4.6)*: Sets the custom metadata for the right (output) side of the slot with the given `slot_index` to `value`.
- `set_slot_type_left(slot_index: int, type: int) -> void`: Sets the left (input) type of the slot with the given `slot_index` to `type`. If the value is negative, all connections will be disallowed to be created via user inputs.
- `set_slot_type_right(slot_index: int, type: int) -> void`: Sets the right (output) type of the slot with the given `slot_index` to `type`. If the value is negative, all connections will be disallowed to be created via user inputs.

## Signals

- `slot_sizes_changed()` *(since 4.5)*: Emitted when any slot's size might have changed.
- `slot_updated(slot_index: int)`: Emitted when any GraphNode's slot is updated.

## Removed (do NOT use, old AI training data may still suggest these)

- `OVERLAY_BREAKPOINT = 1 [Overlay]` (last seen in 4.1)
- `OVERLAY_DISABLED = 0 [Overlay]` (last seen in 4.1)
- `OVERLAY_POSITION = 2 [Overlay]` (last seen in 4.1)
- `close_request()` (last seen in 4.1)
- `comment: bool = false` (last seen in 4.1)
- `draggable: bool = true` (last seen in 4.1)
- `dragged(from: Vector2, to: Vector2)` (last seen in 4.1)
- `get_connection_input_color(port: int) -> Color` (last seen in 4.1)
- `get_connection_input_count() -> int` (last seen in 4.1)
- `get_connection_input_height(port: int) -> int` (last seen in 4.1)
- `get_connection_input_position(port: int) -> Vector2` (last seen in 4.1)
- `get_connection_input_slot(port: int) -> int` (last seen in 4.1)
- `get_connection_input_type(port: int) -> int` (last seen in 4.1)
- `get_connection_output_color(port: int) -> Color` (last seen in 4.1)
- `get_connection_output_count() -> int` (last seen in 4.1)
- `get_connection_output_height(port: int) -> int` (last seen in 4.1)
- `get_connection_output_position(port: int) -> Vector2` (last seen in 4.1)
- `get_connection_output_slot(port: int) -> int` (last seen in 4.1)
- `get_connection_output_type(port: int) -> int` (last seen in 4.1)
- `language: String = ""` (last seen in 4.1)
- `node_deselected()` (last seen in 4.1)
- `node_selected()` (last seen in 4.1)
- `overlay: int = 0` (last seen in 4.1)
- `position_offset: Vector2 = Vector2(0, 0)` (last seen in 4.1)
- `position_offset_changed()` (last seen in 4.1)
- `raise_request()` (last seen in 4.1)
- `resizable: bool = false` (last seen in 4.1)
- `resize_request(new_minsize: Vector2)` (last seen in 4.1)
- `selectable: bool = true` (last seen in 4.1)
- `selected: bool = false` (last seen in 4.1)
- `show_close: bool = false` (last seen in 4.1)
- `text_direction: int = 0` (last seen in 4.1)
