# MenuBar (Godot 4.8)

Inherits: `Control`

A horizontal menu bar that creates a menu for each `PopupMenu` child.

## Properties

- `flat: bool = false`: Flat `MenuBar` don't display item decoration.
- `focus_mode: int = 3` *(since 4.5)*
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `prefer_global_menu: bool = true`: If `true`, `MenuBar` will use system global menu when supported.
- `start_index: int = -1`: Position order in the global menu to insert `MenuBar` items at. All menu items in the `MenuBar` are always inserted as a continuous range. Menus with lower `start_index` are inserted first. Menus with `start_index` equal to `-1` are inserted last.
- `switch_on_hover: bool = true`: If `true`, when the cursor hovers above menu item, it will close the current `PopupMenu` and open the other one.
- `text_direction: int = 0`: Base text writing direction.

## Methods

- `get_menu_count() -> int const`: Returns number of menu items.
- `get_menu_popup(menu: int) -> PopupMenu const`: Returns `PopupMenu` associated with menu item.
- `get_menu_title(menu: int) -> String const`: Returns menu item title.
- `get_menu_tooltip(menu: int) -> String const`: Returns menu item tooltip.
- `is_menu_disabled(menu: int) -> bool const`: Returns `true` if the menu item is disabled.
- `is_menu_hidden(menu: int) -> bool const`: Returns `true` if the menu item is hidden.
- `is_native_menu() -> bool const`: Returns `true` if the current system's global menu is supported and used by this `MenuBar`.
- `set_disable_shortcuts(disabled: bool) -> void`: If `true`, shortcuts are disabled and cannot be used to trigger the button.
- `set_menu_disabled(menu: int, disabled: bool) -> void`: If `true`, menu item is disabled.
- `set_menu_hidden(menu: int, hidden: bool) -> void`: If `true`, menu item is hidden.
- `set_menu_title(menu: int, title: String) -> void`: Sets menu item title.
- `set_menu_tooltip(menu: int, tooltip: String) -> void`: Sets menu item tooltip.
