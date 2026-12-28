# TabContainer (Godot 4.8)

Inherits: `Container`

A container that creates a tab for each child control, displaying only the active tab's control.

## Properties

- `all_tabs_in_front: bool` **deprecated** Due to internal changes this doesn't do anything anymore, as they're always in front.: This doesn't do anything.
- `clip_tabs: bool = true`: If `true`, tabs overflowing this node's width will be hidden, displaying two navigation buttons instead. Otherwise, this node's minimum size is updated so that all tabs are visible.
- `current_tab: int = -1`: The current tab index. When set, this index's `Control` node's `visible` property is set to `true` and all others are set to `false`.
- `deselect_enabled: bool = false` *(since 4.3)*: If `true`, all tabs can be deselected so that no tab is selected. Click on the `current_tab` to deselect it.
- `drag_to_rearrange_enabled: bool = false`: If `true`, tabs can be rearranged with mouse drag.
- `switch_on_drag_hover: bool = true` *(since 4.6)*: If `true`, hovering over a tab while dragging something will switch to that tab. Does not have effect when hovering another tab to rearrange.
- `tab_alignment: int = 0`: The position at which tabs will be placed.
- `tab_focus_mode: int = 2` *(since 4.2)*: The focus access mode for the internal `TabBar` node.
- `tab_sizing: int = 0` *(since 4.8)*: The sizing strategy used to determine tab widths.
- `tab_{index}/disabled: bool = false` *(since 4.7)*: If `true`, the tab at `index` is disabled.
- `tab_{index}/hidden: bool = false` *(since 4.7)*: If `true`, the tab at `index` is hidden.
- `tab_{index}/icon: Texture2D` *(since 4.7)*: The title text of the tab at `index`.
- `tab_{index}/title: String = ""` *(since 4.7)*: The tooltip text of the tab at `index`.
- `tabs_position: int = 0` *(since 4.3)*: The horizontal alignment of the tabs.
- `tabs_rearrange_group: int = -1`: `TabContainer`s with the same rearrange group ID will allow dragging the tabs between them. Enable drag with `drag_to_rearrange_enabled`.
- `tabs_visible: bool = true`: If `true`, tabs are visible. If `false`, tabs' content and titles are hidden.
- `use_hidden_tabs_for_min_size: bool = false`: If `true`, child `Control` nodes that are hidden have their minimum size take into account in the total, instead of only the currently visible one.

## Methods

- `get_current_tab_control() -> Control const`: Returns the child `Control` node located at the active tab index.
- `get_popup() -> Popup const`: Returns the `Popup` node instance if one has been set already with `set_popup`.
- `get_previous_tab() -> int const`: Returns the previously active tab index.
- `get_tab_bar() -> TabBar const` *(since 4.2)*: Returns the `TabBar` contained in this container.
- `get_tab_button_icon(tab_idx: int) -> Texture2D const`: Returns the button icon from the tab at index `tab_idx`.
- `get_tab_control(tab_idx: int) -> Control const`: Returns the `Control` node from the tab at index `tab_idx`.
- `get_tab_count() -> int const`: Returns the number of tabs.
- `get_tab_icon(tab_idx: int) -> Texture2D const`: Returns the `Texture2D` for the tab at index `tab_idx` or `null` if the tab has no `Texture2D`.
- `get_tab_icon_max_width(tab_idx: int) -> int const` *(since 4.3)*: Returns the maximum allowed width of the icon for the tab at index `tab_idx`.
- `get_tab_idx_at_point(point: Vector2) -> int const`: Returns the index of the tab at local coordinates `point`. Returns `-1` if the point is outside the control boundaries or if there's no tab at the queried position.
- `get_tab_idx_from_control(control: Control) -> int const`: Returns the index of the tab tied to the given `control`. The control must be a child of the `TabContainer`.
- `get_tab_metadata(tab_idx: int) -> Variant const` *(since 4.1)*: Returns the metadata value set to the tab at index `tab_idx` using `set_tab_metadata`. If no metadata was previously set, returns `null` by default.
- `get_tab_title(tab_idx: int) -> String const`: Returns the title of the tab at index `tab_idx`. Tab titles default to the name of the indexed child node, but this can be overridden with `set_tab_title`.
- `get_tab_tooltip(tab_idx: int) -> String const` *(since 4.3)*: Returns the tooltip text of the tab at index `tab_idx`.
- `is_tab_disabled(tab_idx: int) -> bool const`: Returns `true` if the tab at index `tab_idx` is disabled.
- `is_tab_hidden(tab_idx: int) -> bool const`: Returns `true` if the tab at index `tab_idx` is hidden.
- `select_next_available() -> bool` *(since 4.2)*: Selects the first available tab with greater index than the currently selected. Returns `true` if tab selection changed.
- `select_previous_available() -> bool` *(since 4.2)*: Selects the first available tab with lower index than the currently selected. Returns `true` if tab selection changed.
- `set_popup(popup: Node) -> void`: If set on a `Popup` node instance, a popup menu icon appears in the top-right corner of the `TabContainer` (setting it to `null` will make it go away). Clicking it will expand the `Popup` node.
- `set_tab_button_icon(tab_idx: int, icon: Texture2D) -> void`: Sets the button icon from the tab at index `tab_idx`.
- `set_tab_disabled(tab_idx: int, disabled: bool) -> void`: If `disabled` is `true`, disables the tab at index `tab_idx`, making it non-interactable.
- `set_tab_hidden(tab_idx: int, hidden: bool) -> void`: If `hidden` is `true`, hides the tab at index `tab_idx`, making it disappear from the tab area.
- `set_tab_icon(tab_idx: int, icon: Texture2D) -> void`: Sets an icon for the tab at index `tab_idx`.
- `set_tab_icon_max_width(tab_idx: int, width: int) -> void` *(since 4.3)*: Sets the maximum allowed width of the icon for the tab at index `tab_idx`. This limit is applied on top of the default size of the icon and on top of `icon_max_width`. The height is adjusted according to the icon's ratio.
- `set_tab_metadata(tab_idx: int, metadata: Variant) -> void` *(since 4.1)*: Sets the metadata value for the tab at index `tab_idx`, which can be retrieved later using `get_tab_metadata`.
- `set_tab_title(tab_idx: int, title: String) -> void`: Sets a custom title for the tab at index `tab_idx` (tab titles default to the name of the indexed child node). Set it back to the child's name to make the tab default to it again.
- `set_tab_tooltip(tab_idx: int, tooltip: String) -> void` *(since 4.3)*: Sets a custom tooltip text for tab at index `tab_idx`.

## Signals

- `active_tab_rearranged(idx_to: int)` *(since 4.1)*: Emitted when the active tab is rearranged via mouse drag. See `drag_to_rearrange_enabled`.
- `pre_popup_pressed()`: Emitted when the `TabContainer`'s `Popup` button is clicked. See `set_popup` for details.
- `tab_button_pressed(tab: int)`: Emitted when the user clicks on the button icon on this tab.
- `tab_changed(tab: int)`: Emitted when switching to another tab.
- `tab_clicked(tab: int)` *(since 4.1)*: Emitted when a tab is clicked, even if it is the current tab.
- `tab_hovered(tab: int)` *(since 4.1)*: Emitted when a tab is hovered by the mouse.
- `tab_selected(tab: int)`: Emitted when a tab is selected via click, directional input, or script, even if it is the current tab.

## Constants

- `POSITION_TOP = 0 [TabPosition]` *(since 4.3)*: Places the tab bar at the top.
- `POSITION_BOTTOM = 1 [TabPosition]` *(since 4.3)*: Places the tab bar at the bottom. The tab bar's `StyleBox` will be flipped vertically.
- `POSITION_MAX = 2 [TabPosition]` *(since 4.3)*: Represents the size of the `TabPosition` enum.
