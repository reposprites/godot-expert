# Tree (Godot 4.8)

Inherits: `Control`

A control used to show a set of internal `TreeItem`s in a hierarchical structure.

## Properties

- `allow_reselect: bool = false`: If `true`, the currently selected cell may be selected again.
- `allow_rmb_select: bool = false`: If `true`, a right mouse button click can select items.
- `allow_search: bool = true` *(since 4.1)*: If `true`, allows navigating the `Tree` with letter keys through incremental search.
- `auto_tooltip: bool = true` *(since 4.4)*: If `true`, tree items with no tooltip assigned display their text as their tooltip. See also `TreeItem.get_tooltip_text` and `TreeItem.get_button_tooltip_text`.
- `clip_contents: bool = true`
- `column_titles_visible: bool = false`: If `true`, column titles are visible.
- `columns: int = 1`: The number of columns.
- `drop_mode_flags: int = 0`: The drop mode as an OR combination of flags. See `DropModeFlags` constants. Once dropping is done, reverts to `DROP_MODE_DISABLED`. Setting this during `Control._can_drop_data` is recommended.
- `enable_drag_unfolding: bool = true` *(since 4.6)*: If `true`, tree items will unfold when hovered over during a drag-and-drop. The delay for when this happens is dictated by `dragging_unfold_wait_msec`.
- `enable_recursive_folding: bool = true`: If `true`, recursive folding is enabled for this `Tree`. Holding down `Shift` while clicking the fold arrow or using `ui_right`/`ui_left` shortcuts collapses or uncollapses the `TreeItem` and all its descendants.
- `focus_mode: int = 2`
- `hide_folding: bool = false`: If `true`, the folding arrow is hidden.
- `hide_root: bool = false`: If `true`, the tree's root is hidden.
- `scroll_hint_mode: int = 0` *(since 4.6)*: The way which scroll hints (indicators that show that the content can still be scrolled in a certain direction) will be shown.
- `scroll_horizontal_enabled: bool = true`: If `true`, enables horizontal scrolling.
- `scroll_vertical_enabled: bool = true`: If `true`, enables vertical scrolling.
- `select_mode: int = 0`: Allows single or multiple selection. See the `SelectMode` constants.
- `tile_scroll_hint: bool = false` *(since 4.6)*: If `true`, the scroll hint texture will be tiled instead of stretched. See `scroll_hint_mode`.

## Methods

- `clear() -> void`: Clears the tree. This removes all items.
- `create_item(parent: TreeItem = null, index: int = -1) -> TreeItem`: Creates an item in the tree and adds it as a child of `parent`, which can be either a valid `TreeItem` or `null`.
- `deselect_all() -> void`: Deselects all tree items (rows and columns). In `SELECT_MULTI` mode also removes selection cursor.
- `edit_selected(force_edit: bool = false) -> bool`: Edits the selected tree item as if it was clicked.
- `ensure_cursor_is_visible() -> void`: Makes the currently focused cell visible.
- `get_button_id_at_position(position: Vector2) -> int const`: Returns the button ID at `position`, or -1 if no button is there.
- `get_column_at_position(position: Vector2) -> int const`: Returns the column index at `position`, or -1 if no item is there.
- `get_column_expand_ratio(column: int) -> int const`: Returns the expand ratio assigned to the column.
- `get_column_title(column: int) -> String const`: Returns the column's title.
- `get_column_title_alignment(column: int) -> int const` *(since 4.1)*: Returns the column title alignment.
- `get_column_title_direction(column: int) -> int const`: Returns column title base writing direction.
- `get_column_title_language(column: int) -> String const`: Returns column title language code.
- `get_column_title_tooltip_text(column: int) -> String const` *(since 4.6)*: Returns the column title's tooltip text.
- `get_column_width(column: int) -> int const`: Returns the column's width in pixels.
- `get_custom_drawing_canvas_item() -> RID const` *(since 4.7)*: Returns the internal canvas item designated for custom drawing. See `TreeItem.set_custom_draw_callback`.
- `get_custom_popup_rect() -> Rect2 const`: Returns the rectangle for custom popups. Helper to create custom cell controls that display a popup. See `TreeItem.set_cell_mode`.
- `get_drop_section_at_position(position: Vector2) -> int const`: Returns the drop section at `position`, as permitted by enabled `DropModeFlags`.
- `get_edited() -> TreeItem const`: Returns the currently edited item. Can be used with `item_edited` to get the item that was modified.
- `get_edited_column() -> int const`: Returns the column for the currently edited item.
- `get_item_area_rect(item: TreeItem, column: int = -1, button_index: int = -1) -> Rect2 const`: Returns the rectangle area for the specified `TreeItem`. If `column` is specified, only get the position and size of that column, otherwise get the rectangle containing all columns. If a button index is specified, the rectangle of that button will be returned.
- `get_item_at_position(position: Vector2) -> TreeItem const`: Returns the tree item at the specified position (relative to the tree origin position).
- `get_next_selected(from: TreeItem) -> TreeItem`: Returns the next selected `TreeItem` after the given one, or `null` if the end is reached.
- `get_pressed_button() -> int const`: Returns the last pressed button's index.
- `get_root() -> TreeItem const`: Returns the tree's root item, or `null` if the tree is empty.
- `get_scroll() -> Vector2 const`: Returns the current scrolling position.
- `get_selected() -> TreeItem const`: Returns the currently focused item, or `null` if no item is focused.
- `get_selected_column() -> int const`: Returns the currently focused column, or -1 if no column is focused.
- `is_column_clipping_content(column: int) -> bool const`: Returns `true` if the column has enabled clipping (see `set_column_clip_content`).
- `is_column_expanding(column: int) -> bool const`: Returns `true` if the column has enabled expanding (see `set_column_expand`).
- `scroll_to_item(item: TreeItem, center_on_item: bool = false) -> void`: Causes the `Tree` to jump to the specified `TreeItem`.
- `set_column_clip_content(column: int, enable: bool) -> void`: Allows to enable clipping for column's content, making the content size ignored.
- `set_column_custom_minimum_width(column: int, min_width: int) -> void`: Overrides the calculated minimum width of a column. It can be set to `0` to restore the default behavior. Columns that have the "Expand" flag will use their "min_width" in a similar fashion to `Control.size_flags_stretch_ratio`.
- `set_column_expand(column: int, expand: bool) -> void`: If `true`, the column will have the "Expand" flag of `Control`. Columns that have the "Expand" flag will use their expand ratio in a similar fashion to `Control.size_flags_stretch_ratio` (see `set_column_expand_ratio`).
- `set_column_expand_ratio(column: int, ratio: int) -> void`: Sets the relative expand ratio for a column. See `set_column_expand`.
- `set_column_title(column: int, title: String) -> void`: Sets the title of a column.
- `set_column_title_alignment(column: int, title_alignment: int) -> void` *(since 4.1)*: Sets the column title alignment. Note that `@GlobalScope.HORIZONTAL_ALIGNMENT_FILL` is not supported for column titles.
- `set_column_title_direction(column: int, direction: int) -> void`: Sets column title base writing direction.
- `set_column_title_language(column: int, language: String) -> void`: Sets the language code of the given `column`'s title to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.
- `set_column_title_tooltip_text(column: int, tooltip_text: String) -> void` *(since 4.6)*: Sets the column title's tooltip text.
- `set_selected(item: TreeItem, column: int) -> void`: Selects the specified `TreeItem` and column.

## Signals

- `button_clicked(item: TreeItem, column: int, id: int, mouse_button_index: int)`: Emitted when a button on the tree was pressed (see `TreeItem.add_button`).
- `cell_selected()`: Emitted when a cell is selected.
- `check_propagated_to_item(item: TreeItem, column: int)`: Emitted when `TreeItem.propagate_check` is called. Connect to this signal to process the items that are affected when `TreeItem.propagate_check` is invoked. The order that the items affected will be processed is as follows: the item that invoked the method, children of that item, and finally parents of that item.
- `column_title_clicked(column: int, mouse_button_index: int)`: Emitted when a column's title is clicked with either `MOUSE_BUTTON_LEFT` or `MOUSE_BUTTON_RIGHT`.
- `custom_item_clicked(mouse_button_index: int)`: Emitted when an item with `TreeItem.CELL_MODE_CUSTOM` is clicked with a mouse button.
- `custom_popup_edited(arrow_clicked: bool)`: Emitted when a cell with the `TreeItem.CELL_MODE_CUSTOM` is clicked to be edited.
- `empty_clicked(click_position: Vector2, mouse_button_index: int)`: Emitted when a mouse button is clicked in the empty space of the tree.
- `item_activated()`: Emitted when an item is double-clicked, or selected with a `ui_accept` input event (e.g. using `Enter` or `Space` on the keyboard).
- `item_collapsed(item: TreeItem)`: Emitted when an item is expanded or collapsed by clicking on the folding arrow or through code.
- `item_edited()`: Emitted when an item is edited.
- `item_icon_double_clicked()`: Emitted when an item's icon is double-clicked. For a signal that emits when any part of the item is double-clicked, see `item_activated`.
- `item_mouse_selected(mouse_position: Vector2, mouse_button_index: int)`: Emitted when an item is selected with a mouse button.
- `item_selected()`: Emitted when an item is selected.
- `multi_selected(item: TreeItem, column: int, selected: bool)`: Emitted instead of `item_selected` if `select_mode` is set to `SELECT_MULTI`.
- `nothing_selected()`: Emitted when a left mouse button click does not select any item.

## Constants

- `SELECT_SINGLE = 0 [SelectMode]`: Allows selection of a single cell at a time. From the perspective of items, only a single item is allowed to be selected. And there is only one column selected in the selected item.
- `SELECT_ROW = 1 [SelectMode]`: Allows selection of a single row at a time. From the perspective of items, only a single items is allowed to be selected. And all the columns are selected in the selected item.
- `SELECT_MULTI = 2 [SelectMode]`: Allows selection of multiple cells at the same time. From the perspective of items, multiple items are allowed to be selected. And there can be multiple columns selected in each selected item.
- `DROP_MODE_DISABLED = 0 [DropModeFlags]`: Disables all drop sections.
- `DROP_MODE_ON_ITEM = 1 [DropModeFlags]`: Enables the "on item" drop section. This drop section covers the entire item.
- `DROP_MODE_INBETWEEN = 2 [DropModeFlags]`: Enables "above item" and "below item" drop sections. The "above item" drop section covers the top half of the item, while the "below item" drop section covers the bottom half, and extends downward to the left of any children.
- `SCROLL_HINT_MODE_DISABLED = 0 [ScrollHintMode]` *(since 4.6)*: Scroll hints will never be shown.
- `SCROLL_HINT_MODE_BOTH = 1 [ScrollHintMode]` *(since 4.6)*: Scroll hints will be shown at the top and bottom.
- `SCROLL_HINT_MODE_TOP = 2 [ScrollHintMode]` *(since 4.6)*: Only the top scroll hint will be shown.
- `SCROLL_HINT_MODE_BOTTOM = 3 [ScrollHintMode]` *(since 4.6)*: Only the bottom scroll hint will be shown.
