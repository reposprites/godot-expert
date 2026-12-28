# PopupMenu (Godot 4.8)

Inherits: `Popup`

A modal window used to display a list of options.

## Properties

- `allow_search: bool = true`: If `true`, allows navigating `PopupMenu` with letter keys.
- `canvas_item_default_texture_filter: int = 4` *(since 4.7)*
- `canvas_item_default_texture_repeat: int = 3` *(since 4.7)*
- `hide_on_checkable_item_selection: bool = true`: If `true`, hides the `PopupMenu` when a checkbox or radio button is selected.
- `hide_on_item_selection: bool = true`: If `true`, hides the `PopupMenu` when an item is selected.
- `hide_on_state_item_selection: bool = false`: If `true`, hides the `PopupMenu` when a state item is selected.
- `item_count: int = 0`: The number of items currently in the list.
- `item_{index}/checkable: int = 0` *(since 4.7)*: The checkable item type of the item at `index`.
- `item_{index}/checked: bool = false` *(since 4.7)*: If `true`, the item at `index` is checked.
- `item_{index}/disabled: bool = false` *(since 4.7)*: If `true`, the item at `index` is disabled.
- `item_{index}/icon: Texture2D` *(since 4.7)*: The icon of the item at `index`.
- `item_{index}/id: int = 0` *(since 4.7)*: The ID of the item at `index`.
- `item_{index}/indeterminate: bool = false` *(since 4.8)*: If `true`, the item at `index` is in an indeterminate state.
- `item_{index}/separator: bool = false` *(since 4.7)*: If `true`, the item at `index` is a separator.
- `item_{index}/text: String = ""` *(since 4.7)*: The text of the item at `index`.
- `prefer_native_menu: bool = false` *(since 4.3)*: If `true`, `MenuBar` will use native menu when supported.
- `search_bar_enabled: bool = false` *(since 4.7)*: If `true`, shows a search bar at the top of the `PopupMenu` for filtering items. See `search_bar_min_item_count` for dynamically controlling its visibility based on the number of items.
- `search_bar_fuzzy_search_enabled: bool = true` *(since 4.7)*: If `true`, enables fuzzy searching in the `PopupMenu` search bar. This allows the search results to include items that almost match the search query, as well items that match the individual characters of the search query, but not in sequence.
- `search_bar_fuzzy_search_max_misses: int = 2` *(since 4.7)*: Sets the maximum number of mismatches allowed in each search result when fuzzy searching is enabled for the `PopupMenu` search bar. Any item with more mismatches will be hidden from the search results.
- `search_bar_min_item_count: int = 0` *(since 4.7)*: Sets the minimum number of items required for the search bar to be visible. `search_bar_enabled` must be `true` for this to have any effect. Separator items are not counted.
- `shrink_height: bool = true` *(since 4.6)*: If `true`, shrinks `PopupMenu` to minimum height when it's shown.
- `shrink_width: bool = true` *(since 4.6)*: If `true`, shrinks `PopupMenu` to minimum width when it's shown.
- `submenu_popup_delay: float = 0.2`: Sets the delay time in seconds for the submenu item to popup on mouse hovering. If the popup menu is added as a child of another (acting as a submenu), it will inherit the delay time of the parent menu item.
- `system_menu_id: int = 0` *(since 4.3)*: If set to one of the values of `NativeMenu.SystemMenus`, this `PopupMenu` is bound to the special system menu. Only one `PopupMenu` can be bound to each special menu at a time.
- `transparent: bool = true` *(since 4.4)*
- `transparent_bg: bool = true` *(since 4.4)*

## Methods

- `activate_item_by_event(event: InputEvent, for_global_only: bool = false) -> bool` *(since 4.2)*: Checks the provided `event` against the `PopupMenu`'s shortcuts and accelerators, and activates the first item with matching events. If `for_global_only` is `true`, only shortcuts and accelerators with `global` set to `true` will be called.
- `add_check_item(label: String, id: int = -1, accel: int = 0) -> void`: Adds a new checkable item with text `label`.
- `add_check_shortcut(shortcut: Shortcut, id: int = -1, global: bool = false) -> void`: Adds a new checkable item and assigns the specified `Shortcut` to it. Sets the label of the checkbox to the `Shortcut`'s name.
- `add_icon_check_item(texture: Texture2D, label: String, id: int = -1, accel: int = 0) -> void`: Adds a new checkable item with text `label` and icon `texture`.
- `add_icon_check_shortcut(texture: Texture2D, shortcut: Shortcut, id: int = -1, global: bool = false) -> void`: Adds a new checkable item and assigns the specified `Shortcut` and icon `texture` to it. Sets the label of the checkbox to the `Shortcut`'s name.
- `add_icon_item(texture: Texture2D, label: String, id: int = -1, accel: int = 0) -> void`: Adds a new item with text `label` and icon `texture`.
- `add_icon_radio_check_item(texture: Texture2D, label: String, id: int = -1, accel: int = 0) -> void`: Same as `add_icon_check_item`, but uses a radio check button.
- `add_icon_radio_check_shortcut(texture: Texture2D, shortcut: Shortcut, id: int = -1, global: bool = false) -> void`: Same as `add_icon_check_shortcut`, but uses a radio check button.
- `add_icon_shortcut(texture: Texture2D, shortcut: Shortcut, id: int = -1, global: bool = false, allow_echo: bool = false) -> void`: Adds a new item and assigns the specified `Shortcut` and icon `texture` to it. Sets the label of the checkbox to the `Shortcut`'s name.
- `add_item(label: String, id: int = -1, accel: int = 0) -> void`: Adds a new item with text `label`.
- `add_multistate_item(label: String, max_states: int, default_state: int = 0, id: int = -1, accel: int = 0) -> void`: Adds a new multistate item with text `label`.
- `add_radio_check_item(label: String, id: int = -1, accel: int = 0) -> void`: Adds a new radio check button with text `label`.
- `add_radio_check_shortcut(shortcut: Shortcut, id: int = -1, global: bool = false) -> void`: Adds a new radio check button and assigns a `Shortcut` to it. Sets the label of the checkbox to the `Shortcut`'s name.
- `add_separator(label: String = "", id: int = -1) -> void`: Adds a separator between items. Separators also occupy an index, which you can set by using the `id` parameter.
- `add_shortcut(shortcut: Shortcut, id: int = -1, global: bool = false, allow_echo: bool = false) -> void`: Adds a `Shortcut`.
- `add_submenu_item(label: String, submenu: String, id: int = -1) -> void` **deprecated** Prefer using `add_submenu_node_item` instead.: Adds an item that will act as a submenu of the parent `PopupMenu` node when clicked. The `submenu` argument must be the name of an existing `PopupMenu` that has been added as a child to this node. This submenu will be shown when the item is clicked, hovered for long enough, or activated using the `ui_select` or `ui_right` input actions.
- `add_submenu_node_item(label: String, submenu: PopupMenu, id: int = -1) -> void` *(since 4.3)*: Adds an item that will act as a submenu of the parent `PopupMenu` node when clicked. This submenu will be shown when the item is clicked, hovered for long enough, or activated using the `ui_select` or `ui_right` input actions.
- `clear(free_submenus: bool = false) -> void`: Removes all items from the `PopupMenu`. If `free_submenus` is `true`, the submenu nodes are automatically freed.
- `get_focused_item() -> int const`: Returns the index of the currently focused item. Returns `-1` if no item is focused.
- `get_item_accelerator(index: int) -> int const`: Returns the accelerator of the item at the given `index`. An accelerator is a keyboard shortcut that can be pressed to trigger the menu button even if it's not currently open. The return value is an integer which is generally a combination of `KeyModifierMask`s and `Key`s using bitwise OR such as `KEY_MASK_CTRL | KEY_A` (`Ctrl + A`). If no accelerator is defined for the specified `index`, `get_item_accelerator` returns `0` (corresponding to `@GlobalScope.KEY_NONE`).
- `get_item_auto_translate_mode(index: int) -> int const` *(since 4.5)*: Returns the auto translate mode of the item at the given `index`.
- `get_item_icon(index: int) -> Texture2D const`: Returns the icon of the item at the given `index`.
- `get_item_icon_max_width(index: int) -> int const` *(since 4.1)*: Returns the maximum allowed width of the icon for the item at the given `index`.
- `get_item_icon_modulate(index: int) -> Color const` *(since 4.1)*: Returns a `Color` modulating the item's icon at the given `index`.
- `get_item_id(index: int) -> int const`: Returns the ID of the item at the given `index`.
- `get_item_indent(index: int) -> int const`: Returns the horizontal offset of the item at the given `index`.
- `get_item_index(id: int) -> int const`: Returns the index of the item containing the specified `id`. The index is automatically assigned to each item by the engine when added and represents the order items will be displayed.
- `get_item_language(index: int) -> String const`: Returns item's text language code.
- `get_item_metadata(index: int) -> Variant const`: Returns the metadata of the specified item, which might be of any type. You can set it with `set_item_metadata`, which provides a simple way of assigning context data to items.
- `get_item_multistate(index: int) -> int const` *(since 4.3)*: Returns the state of the item at the given `index`.
- `get_item_multistate_max(index: int) -> int const` *(since 4.3)*: Returns the max states of the item at the given `index`.
- `get_item_shortcut(index: int) -> Shortcut const`: Returns the `Shortcut` associated with the item at the given `index`.
- `get_item_submenu(index: int) -> String const` **deprecated** Prefer using `get_item_submenu_node` instead.: Returns the submenu name of the item at the given `index`. See `add_submenu_item` for more info on how to add a submenu.
- `get_item_submenu_node(index: int) -> PopupMenu const` *(since 4.3)*: Returns the submenu of the item at the given `index`, or `null` if no submenu was added. See `add_submenu_node_item` for more info on how to add a submenu.
- `get_item_text(index: int) -> String const`: Returns the text of the item at the given `index`.
- `get_item_text_direction(index: int) -> int const`: Returns item's text base writing direction.
- `get_item_tooltip(index: int) -> String const`: Returns the tooltip associated with the item at the given `index`.
- `is_item_checkable(index: int) -> bool const`: Returns `true` if the item at the given `index` is checkable in some way, i.e. if it has a checkbox or radio button.
- `is_item_checked(index: int) -> bool const`: Returns `true` if the item at the given `index` is checked.
- `is_item_disabled(index: int) -> bool const`: Returns `true` if the item at the given `index` is disabled. When it is disabled it can't be selected, or its action invoked.
- `is_item_indeterminate(index: int) -> bool const` *(since 4.8)*: Returns `true` if the item at the given `index` is in an indeterminate state. This only applies to checkable items and is represented visually by a horizontal line instead of a checkmark or radio button.
- `is_item_radio_checkable(index: int) -> bool const`: Returns `true` if the item at the given `index` has radio button-style checkability.
- `is_item_separator(index: int) -> bool const`: Returns `true` if the item is a separator. If it is, it will be displayed as a line. See `add_separator` for more info on how to add a separator.
- `is_item_shortcut_disabled(index: int) -> bool const`: Returns `true` if the specified item's shortcut is disabled.
- `is_native_menu() -> bool const` *(since 4.3)*: Returns `true` if the system native menu is supported and currently used by this `PopupMenu`.
- `is_system_menu() -> bool const` *(since 4.3)*: Returns `true` if the menu is bound to the special system menu.
- `remove_item(index: int) -> void`: Removes the item at the given `index` from the menu.
- `scroll_to_item(index: int) -> void`: Moves the scroll view to make the item at the given `index` visible.
- `set_focused_item(index: int) -> void`: Sets the currently focused item as the given `index`.
- `set_item_accelerator(index: int, accel: int) -> void`: Sets the accelerator of the item at the given `index`. An accelerator is a keyboard shortcut that can be pressed to trigger the menu button even if it's not currently open. `accel` is generally a combination of `KeyModifierMask`s and `Key`s using bitwise OR such as `KEY_MASK_CTRL | KEY_A` (`Ctrl + A`).
- `set_item_as_checkable(index: int, enable: bool) -> void`: Sets whether the item at the given `index` has a checkbox. If `false`, sets the type of the item to plain text.
- `set_item_as_radio_checkable(index: int, enable: bool) -> void`: Sets the type of the item at the given `index` to radio button. If `false`, sets the type of the item to plain text.
- `set_item_as_separator(index: int, enable: bool) -> void`: Mark the item at the given `index` as a separator, which means that it would be displayed as a line. If `false`, sets the type of the item to plain text.
- `set_item_auto_translate_mode(index: int, mode: int) -> void` *(since 4.5)*: Sets the auto translate mode of the item at the given `index`.
- `set_item_checked(index: int, checked: bool) -> void`: Sets the checkstate status of the item at the given `index`.
- `set_item_disabled(index: int, disabled: bool) -> void`: Enables/disables the item at the given `index`. When it is disabled, it can't be selected and its action can't be invoked.
- `set_item_icon(index: int, icon: Texture2D) -> void`: Replaces the `Texture2D` icon of the item at the given `index`.
- `set_item_icon_max_width(index: int, width: int) -> void` *(since 4.1)*: Sets the maximum allowed width of the icon for the item at the given `index`. This limit is applied on top of the default size of the icon and on top of `icon_max_width`. The height is adjusted according to the icon's ratio.
- `set_item_icon_modulate(index: int, modulate: Color) -> void` *(since 4.1)*: Sets a modulating `Color` of the item's icon at the given `index`.
- `set_item_id(index: int, id: int) -> void`: Sets the `id` of the item at the given `index`.
- `set_item_indent(index: int, indent: int) -> void`: Sets the horizontal offset of the item at the given `index`.
- `set_item_indeterminate(index: int, indeterminate: bool) -> void` *(since 4.8)*: Sets the indeterminate status of the item at the given `index`. This only applies to checkable items and is represented visually by a horizontal line instead of a checkmark or radio button.
- `set_item_index(index: int, target_index: int) -> void` *(since 4.7)*: Changes the index of the item at index `index` to be at index `target_index`. This can be used to move an item above other items. The moved item will keep the same ID, even if it was generated from the original index.
- `set_item_language(index: int, language: String) -> void`: Sets the language code of the text for the item at the given index to `language`. This is used for line-breaking and text shaping algorithms. If `language` is empty, the current locale is used.
- `set_item_metadata(index: int, metadata: Variant) -> void`: Sets the metadata of an item, which may be of any type. You can later get it with `get_item_metadata`, which provides a simple way of assigning context data to items.
- `set_item_multistate(index: int, state: int) -> void`: Sets the state of a multistate item. See `add_multistate_item` for details.
- `set_item_multistate_max(index: int, max_states: int) -> void` *(since 4.3)*: Sets the max states of a multistate item. See `add_multistate_item` for details.
- `set_item_shortcut(index: int, shortcut: Shortcut, global: bool = false) -> void`: Sets a `Shortcut` for the item at the given `index`.
- `set_item_shortcut_disabled(index: int, disabled: bool) -> void`: Disables the `Shortcut` of the item at the given `index`.
- `set_item_submenu(index: int, submenu: String) -> void` **deprecated** Prefer using `set_item_submenu_node` instead.: Sets the submenu of the item at the given `index`. The submenu is the name of a child `PopupMenu` node that would be shown when the item is clicked.
- `set_item_submenu_node(index: int, submenu: PopupMenu) -> void` *(since 4.3)*: Sets the submenu of the item at the given `index`. The submenu is a `PopupMenu` node that would be shown when the item is clicked. It must either be a child of this `PopupMenu` or has no parent (in which case it will be automatically added as a child). If the `submenu` popup has another parent, this method will fail.
- `set_item_text(index: int, text: String) -> void`: Sets the text of the item at the given `index`.
- `set_item_text_direction(index: int, direction: int) -> void`: Sets item's text base writing direction.
- `set_item_tooltip(index: int, tooltip: String) -> void`: Sets the `String` tooltip of the item at the given `index`.
- `toggle_item_checked(index: int) -> void`: Toggles the check state of the item at the given `index`.
- `toggle_item_multistate(index: int) -> void`: Cycle to the next state of a multistate item. See `add_multistate_item` for details.

## Signals

- `id_focused(id: int)`: Emitted when the user navigated to an item of some `id` using the `ProjectSettings.input/ui_up` or `ProjectSettings.input/ui_down` input action.
- `id_pressed(id: int)`: Emitted when an item of some `id` is pressed. Also emitted when its accelerator is activated on macOS.
- `index_pressed(index: int)`: Emitted when an item of some `index` is pressed. Also emitted when its accelerator is activated on macOS.
- `menu_changed()`: Emitted when any item is added, modified or removed.
