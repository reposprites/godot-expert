# GraphEdit (Godot 4.8)

Inherits: `Control`

An editor for graph-like structures, using `GraphNode`s.

## Properties

- `clip_contents: bool = true`
- `connection_lines_antialiased: bool = true`: If `true`, the lines between nodes will use antialiasing.
- `connection_lines_curvature: float = 0.5`: The curvature of the lines between the nodes. 0 results in straight lines.
- `connection_lines_thickness: float = 4.0`: The thickness of the lines between the nodes.
- `connections: Dictionary[] = []` *(since 4.4)*: The connections between `GraphNode`s.
- `focus_mode: int = 2`
- `grid_pattern: int = 0` *(since 4.3)*: The pattern used for drawing the grid.
- `minimap_enabled: bool = true`: If `true`, the minimap is visible.
- `minimap_opacity: float = 0.65`: The opacity of the minimap rectangle.
- `minimap_size: Vector2 = Vector2(240, 160)`: The size of the minimap rectangle. The map itself is based on the size of the grid area and is scaled to fit this rectangle.
- `panning_scheme: int = 0`: Defines the control scheme for panning with mouse wheel.
- `right_disconnects: bool = false`: If `true`, enables disconnection of existing connections in the GraphEdit by dragging the right end.
- `scroll_offset: Vector2 = Vector2(0, 0)`: The scroll offset.
- `show_arrange_button: bool = true` *(since 4.2)*: If `true`, the button to automatically arrange graph nodes is visible.
- `show_grid: bool = true` *(since 4.2)*: If `true`, the grid is visible.
- `show_grid_buttons: bool = true` *(since 4.2)*: If `true`, buttons that allow to configure grid and snapping options are visible.
- `show_menu: bool = true` *(since 4.2)*: If `true`, the menu toolbar is visible.
- `show_minimap_button: bool = true` *(since 4.2)*: If `true`, the button to toggle the minimap is visible.
- `show_zoom_buttons: bool = true` *(since 4.2)*: If `true`, buttons that allow to change and reset the zoom level are visible.
- `show_zoom_label: bool = false`: If `true`, the label with the current zoom level is visible. The zoom level is displayed in percents.
- `snapping_distance: int = 20` *(since 4.2)*: The snapping distance in pixels, also determines the grid line distance.
- `snapping_enabled: bool = true` *(since 4.2)*: If `true`, enables snapping.
- `type_names: Dictionary = {}` *(since 4.5)*: `Dictionary` of human-readable port type names.
- `zoom: float = 1.0`: The current zoom value.
- `zoom_max: float = 2.0736003`: The upper zoom limit.
- `zoom_min: float = 0.23256795`: The lower zoom limit.
- `zoom_step: float = 1.2`: The step of each zoom level.

## Methods

- `_get_connection_line(from_position: Vector2, to_position: Vector2) -> PackedVector2Array virtual const`: Virtual method which can be overridden to customize how connections are drawn.
- `_is_in_input_hotzone(in_node: Object, in_port: int, mouse_position: Vector2) -> bool virtual`: Returns whether the `mouse_position` is in the input hot zone.
- `_is_in_output_hotzone(in_node: Object, in_port: int, mouse_position: Vector2) -> bool virtual`: Returns whether the `mouse_position` is in the output hot zone. For more information on hot zones, see `_is_in_input_hotzone`.
- `_is_node_hover_valid(from_node: StringName, from_port: int, to_node: StringName, to_port: int) -> bool virtual`: This virtual method can be used to insert additional error detection while the user is dragging a connection over a valid port.
- `add_valid_connection_type(from_type: int, to_type: int) -> void`: Allows the connection between two different port types. The port type is defined individually for the left and the right port of each slot with the `GraphNode.set_slot` method.
- `add_valid_left_disconnect_type(type: int) -> void`: Allows to disconnect nodes when dragging from the left port of the `GraphNode`'s slot if it has the specified type. See also `remove_valid_left_disconnect_type`.
- `add_valid_right_disconnect_type(type: int) -> void`: Allows to disconnect nodes when dragging from the right port of the `GraphNode`'s slot if it has the specified type. See also `remove_valid_right_disconnect_type`.
- `arrange_nodes() -> void`: Rearranges selected nodes in a layout with minimum crossings between connections and uniform horizontal and vertical gap between nodes.
- `attach_graph_element_to_frame(element: StringName, frame: StringName) -> void` *(since 4.3)*: Attaches the `element` `GraphElement` to the `frame` `GraphFrame`.
- `clear_connections() -> void`: Removes all connections between nodes.
- `connect_node(from_node: StringName, from_port: int, to_node: StringName, to_port: int, keep_alive: bool = false) -> int`: Create a connection between the `from_port` of the `from_node` `GraphNode` and the `to_port` of the `to_node` `GraphNode`. If the connection already exists, no connection is created.
- `detach_graph_element_from_frame(element: StringName) -> void` *(since 4.3)*: Detaches the `element` `GraphElement` from the `GraphFrame` it is currently attached to.
- `disconnect_node(from_node: StringName, from_port: int, to_node: StringName, to_port: int) -> void`: Removes the connection between the `from_port` of the `from_node` `GraphNode` and the `to_port` of the `to_node` `GraphNode`. If the connection does not exist, no connection is removed.
- `force_connection_drag_end() -> void`: Ends the creation of the current connection. In other words, if you are dragging a connection you can use this method to abort the process and remove the line that followed your cursor.
- `get_attached_nodes_of_frame(frame: StringName) -> StringName[]` *(since 4.3)*: Returns an array of node names that are attached to the `GraphFrame` with the given name.
- `get_closest_connection_at_point(point: Vector2, max_distance: float = 4.0) -> Dictionary const` *(since 4.3)*: Returns the closest connection to the given point in screen space. If no connection is found within `max_distance` pixels, an empty `Dictionary` is returned.
- `get_connection_count(from_node: StringName, from_port: int) -> int` *(since 4.4)*: Returns the number of connections from `from_port` of `from_node`.
- `get_connection_line(from_node: Vector2, to_node: Vector2) -> PackedVector2Array const`: Returns the points which would make up a connection between `from_node` and `to_node`.
- `get_connection_list_from_node(node: StringName) -> Dictionary[] const` *(since 4.5)*: Returns an `Array` containing a list of all connections for `node`.
- `get_connections_intersecting_with_rect(rect: Rect2) -> Dictionary[] const` *(since 4.3)*: Returns an `Array` containing the list of connections that intersect with the given `Rect2`.
- `get_element_frame(element: StringName) -> GraphFrame` *(since 4.3)*: Returns the `GraphFrame` that contains the `GraphElement` with the given name.
- `get_menu_hbox() -> HBoxContainer` *(since 4.2)*: Gets the `HBoxContainer` that contains the zooming and grid snap controls in the top left of the graph. You can use this method to reposition the toolbar or to add your own custom controls to it.
- `is_node_connected(from_node: StringName, from_port: int, to_node: StringName, to_port: int) -> bool`: Returns `true` if the `from_port` of the `from_node` `GraphNode` is connected to the `to_port` of the `to_node` `GraphNode`.
- `is_valid_connection_type(from_type: int, to_type: int) -> bool const`: Returns whether it's possible to make a connection between two different port types. The port type is defined individually for the left and the right port of each slot with the `GraphNode.set_slot` method.
- `remove_valid_connection_type(from_type: int, to_type: int) -> void`: Disallows the connection between two different port types previously allowed by `add_valid_connection_type`. The port type is defined individually for the left and the right port of each slot with the `GraphNode.set_slot` method.
- `remove_valid_left_disconnect_type(type: int) -> void`: Disallows to disconnect nodes when dragging from the left port of the `GraphNode`'s slot if it has the specified type. Use this to disable a disconnection previously allowed with `add_valid_left_disconnect_type`.
- `remove_valid_right_disconnect_type(type: int) -> void`: Disallows to disconnect nodes when dragging from the right port of the `GraphNode`'s slot if it has the specified type. Use this to disable a disconnection previously allowed with `add_valid_right_disconnect_type`.
- `set_connection_activity(from_node: StringName, from_port: int, to_node: StringName, to_port: int, amount: float) -> void`: Sets the coloration of the connection between `from_node`'s `from_port` and `to_node`'s `to_port` with the color provided in the `activity` theme property. The color is linearly interpolated between the connection color and the activity color using `amount` as weight.
- `set_selected(node: Node) -> void`: Sets the specified `node` as the one selected.

## Signals

- `begin_node_move()`: Emitted at the beginning of a `GraphElement`'s movement.
- `connection_drag_ended()`: Emitted at the end of a connection drag.
- `connection_drag_started(from_node: StringName, from_port: int, is_output: bool)`: Emitted at the beginning of a connection drag.
- `connection_from_empty(to_node: StringName, to_port: int, release_position: Vector2)`: Emitted when user drags a connection from an input port into the empty space of the graph.
- `connection_request(from_node: StringName, from_port: int, to_node: StringName, to_port: int)`: Emitted to the GraphEdit when the connection between the `from_port` of the `from_node` `GraphNode` and the `to_port` of the `to_node` `GraphNode` is attempted to be created.
- `connection_to_empty(from_node: StringName, from_port: int, release_position: Vector2)`: Emitted when user drags a connection from an output port into the empty space of the graph.
- `copy_nodes_request()`: Emitted when this `GraphEdit` captures a `ui_copy` action (`Ctrl + C` by default). In general, this signal indicates that the selected `GraphElement`s should be copied.
- `cut_nodes_request()` *(since 4.4)*: Emitted when this `GraphEdit` captures a `ui_cut` action (`Ctrl + X` by default). In general, this signal indicates that the selected `GraphElement`s should be cut.
- `delete_nodes_request(nodes: StringName[])`: Emitted when this `GraphEdit` captures a `ui_graph_delete` action (`Delete` by default, or `Backspace`/`Delete` on macOS).
- `disconnection_request(from_node: StringName, from_port: int, to_node: StringName, to_port: int)`: Emitted to the GraphEdit when the connection between `from_port` of `from_node` `GraphNode` and `to_port` of `to_node` `GraphNode` is attempted to be removed.
- `duplicate_nodes_request()`: Emitted when this `GraphEdit` captures a `ui_graph_duplicate` action (`Ctrl + D` by default). In general, this signal indicates that the selected `GraphElement`s should be duplicated.
- `end_node_move()`: Emitted at the end of a `GraphElement`'s movement.
- `frame_rect_changed(frame: GraphFrame, new_rect: Rect2)` *(since 4.3)*: Emitted when the `GraphFrame` `frame` is resized to `new_rect`.
- `graph_elements_linked_to_frame_request(elements: Array, frame: StringName)` *(since 4.3)*: Emitted when one or more `GraphElement`s are dropped onto the `GraphFrame` named `frame`, when they were not previously attached to any other one.
- `node_deselected(node: Node)`: Emitted when the given `GraphElement` node is deselected.
- `node_selected(node: Node)`: Emitted when the given `GraphElement` node is selected.
- `paste_nodes_request()`: Emitted when this `GraphEdit` captures a `ui_paste` action (`Ctrl + V` by default). In general, this signal indicates that previously copied `GraphElement`s should be pasted.
- `popup_request(at_position: Vector2)`: Emitted when a popup is requested. Happens on right-clicking in the GraphEdit. `at_position` is the position of the mouse pointer when the signal is sent.
- `scroll_offset_changed(offset: Vector2)`: Emitted when the scroll offset is changed by the user. It will not be emitted when changed in code.

## Constants

- `SCROLL_ZOOMS = 0 [PanningScheme]`: `Mouse Wheel` will zoom, `Ctrl + Mouse Wheel` will move the view.
- `SCROLL_PANS = 1 [PanningScheme]`: `Mouse Wheel` will move the view, `Ctrl + Mouse Wheel` will zoom.
- `GRID_PATTERN_LINES = 0 [GridPattern]` *(since 4.3)*: Draw the grid using solid lines.
- `GRID_PATTERN_DOTS = 1 [GridPattern]` *(since 4.3)*: Draw the grid using dots.

## Removed (do NOT use, old AI training data may still suggest these)

- `arrange_nodes_button_hidden: bool = false` (last seen in 4.1)
- `get_connection_list() -> Dictionary[] const` (last seen in 4.3)
- `get_zoom_hbox() -> HBoxContainer` (last seen in 4.1)
- `snap_distance: int = 20` (last seen in 4.1)
- `use_snap: bool = true` (last seen in 4.1)
