# OptionButton (Godot 4.8)

Inherits: `Button`

A button that brings up a dropdown with selectable options when pressed.

## Properties

- `action_mode: int = 0`
- `alignment: int = 0`
- `allow_reselect: bool = false` *(since 4.1)*: If `true`, the currently selected item can be selected again.
- `fit_to_longest_item: bool = true`: If `true`, minimum size will be determined by the longest item's width, instead of the currently selected one's. It will also take the popup's margins into account, making the button match its total width.
- `item_count: int = 0`: The number of items to select from.
- `popup/item_{index}/disabled: bool = false` *(since 4.7)*: If `true`, the item at `index` is disabled.
- `popup/item_{index}/icon: Texture2D` *(since 4.7)*: The icon of the item at `index`.
- `popup/item_{index}/id: int = 0` *(since 4.7)*: The ID of the item at `index`.
- `popup/item_{index}/separator: bool = false` *(since 4.7)*: If `true`, the item at `index` is a separator.
- `popup/item_{index}/text: String = ""` *(since 4.7)*: The text of the item at `index`.
- `search_bar_enabled: bool = false` *(since 4.7)*: If `true`, shows a search bar at the top of the `PopupMenu` for filtering items. See `search_bar_min_item_count` for dynamically controlling its visibility based on the number of items.
- `search_bar_fuzzy_search_enabled: bool = true` *(since 4.7)*: If `true`, enables fuzzy searching in the `PopupMenu` search bar. This allows the search results to include items that almost match the search query, as well items that match the individual characters of the search query, but not in sequence.
- `search_bar_fuzzy_search_max_misses: int = 2` *(since 4.7)*: Sets the maximum number of mismatches allowed in each search result when fuzzy searching is enabled for the `PopupMenu` search bar. Any item with more mismatches will be hidden from the search results.
- `search_bar_min_item_count: int = 0` *(since 4.7)*: Sets the minimum number of items required for the `PopupMenu` search bar to be visible. `search_bar_enabled` must be `true` for this to have any effect.
- `selected: int = -1`: The index of the currently selected item, or `-1` if no item is selected.
- `toggle_mode: bool = true`

## Methods

- `add_icon_item(texture: Texture2D, label: String, id: int = -1) -> void`: Adds an item, with a `texture` icon, text `label` and (optionally) `id`. If no `id` is passed, the item index will be used as the item's ID. New items are appended at the end.
- `add_item(label: String, id: int = -1) -> void`: Adds an item, with text `label` and (optionally) `id`. If no `id` is passed, the item index will be used as the item's ID. New items are appended at the end.
- `add_separator(text: String = "") -> void`: Adds a separator to the list of items. Separators help to group items, and can optionally be given a `text` header. A separator also gets an index assigned, and is appended at the end of the item list.
- `clear() -> void`: Clears all the items in the `OptionButton`.
- `get_item_auto_translate_mode(idx: int) -> int const` *(since 4.5)*: Returns the auto translate mode of the item at index `idx`.
- `get_item_icon(idx: int) -> Texture2D const`: Returns the icon of the item at index `idx`.
- `get_item_id(idx: int) -> int const`: Returns the ID of the item at index `idx`.
- `get_item_index(id: int) -> int const`: Returns the index of the item with the given `id`.
- `get_item_metadata(idx: int) -> Variant const`: Retrieves the metadata of an item. Metadata may be any type and can be used to store extra information about an item, such as an external string ID.
- `get_item_text(idx: int) -> String const`: Returns the text of the item at index `idx`.
- `get_item_tooltip(idx: int) -> String const`: Returns the tooltip of the item at index `idx`.
- `get_popup() -> PopupMenu const`: Returns the `PopupMenu` contained in this button.
- `get_selectable_item(from_last: bool = false) -> int const`: Returns the index of the first item which is not disabled, or marked as a separator. If `from_last` is `true`, the items will be searched in reverse order.
- `get_selected_id() -> int const`: Returns the ID of the selected item, or `-1` if no item is selected.
- `get_selected_metadata() -> Variant const`: Gets the metadata of the selected item. Metadata for items can be set using `set_item_metadata`.
- `has_selectable_items() -> bool const`: Returns `true` if this button contains at least one item which is not disabled, or marked as a separator.
- `is_item_disabled(idx: int) -> bool const`: Returns `true` if the item at index `idx` is disabled.
- `is_item_separator(idx: int) -> bool const`: Returns `true` if the item at index `idx` is marked as a separator.
- `remove_item(idx: int) -> void`: Removes the item at index `idx`.
- `select(idx: int) -> void`: Selects an item by index and makes it the current item. This will work even if the item is disabled.
- `set_disable_shortcuts(disabled: bool) -> void` *(since 4.2)*: If `true`, shortcuts are disabled and cannot be used to trigger the button.
- `set_item_auto_translate_mode(idx: int, mode: int) -> void` *(since 4.5)*: Sets the auto translate mode of the item at index `idx`.
- `set_item_disabled(idx: int, disabled: bool) -> void`: Sets whether the item at index `idx` is disabled.
- `set_item_icon(idx: int, texture: Texture2D) -> void`: Sets the icon of the item at index `idx`.
- `set_item_id(idx: int, id: int) -> void`: Sets the ID of the item at index `idx`.
- `set_item_metadata(idx: int, metadata: Variant) -> void`: Sets the metadata of an item. Metadata may be of any type and can be used to store extra information about an item, such as an external string ID.
- `set_item_text(idx: int, text: String) -> void`: Sets the text of the item at index `idx`.
- `set_item_tooltip(idx: int, tooltip: String) -> void`: Sets the tooltip of the item at index `idx`.
- `show_popup() -> void`: Adjusts popup position and sizing for the `OptionButton`, then shows the `PopupMenu`. Prefer this over using `get_popup().popup()`.

## Signals

- `item_focused(index: int)`: Emitted when the user navigates to an item using the `ProjectSettings.input/ui_up` or `ProjectSettings.input/ui_down` input actions. The index of the item focused is passed as argument.
- `item_selected(index: int)`: Emitted when the current item has been changed by the user. The index of the item selected is passed as argument.
