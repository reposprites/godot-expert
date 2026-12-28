# RichTextLabel (Godot 4.8)

Inherits: `Control`

A control for displaying text that can contain different font styles, images, and basic formatting.

## Properties

- `autowrap_mode: int = 3`: If set to something other than `TextServer.AUTOWRAP_OFF`, the text gets wrapped inside the node's bounding rectangle.
- `autowrap_trim_flags: int = 192` *(since 4.5)*: Autowrap space trimming flags. See `TextServer.BREAK_TRIM_START_EDGE_SPACES` and `TextServer.BREAK_TRIM_END_EDGE_SPACES` for more info.
- `bbcode_enabled: bool = false`: If `true`, the label uses BBCode formatting.
- `clip_contents: bool = true`
- `context_menu_enabled: bool = false`: If `true`, a right-click displays the context menu.
- `custom_effects: Array = []`: The currently installed custom effects. This is an array of `RichTextEffect`s.
- `deselect_on_focus_loss_enabled: bool = true`: If `true`, the selected text will be deselected when focus is lost.
- `drag_and_drop_selection_enabled: bool = true` *(since 4.2)*: If `true`, allow drag and drop of selected text.
- `fit_content: bool = false`: If `true`, the label's minimum size will be automatically updated to fit its content, matching the behavior of `Label`.
- `focus_mode: int = 3` *(since 4.5)*
- `hint_underlined: bool = true`: If `true`, the label underlines hint tags such as `[hint=description]{text}[/hint]`.
- `horizontal_alignment: int = 0` *(since 4.4)*: Controls the text's horizontal alignment. Supports left, center, right, and fill (also known as justify).
- `justification_flags: int = 163` *(since 4.4)*: Line fill alignment rules.
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `maximum_font_size: int = 60` *(since 4.8)*: The maximum font size used when `resize_font_to_fit` is enabled. If `minimum_font_size` is greater than `maximum_font_size`, the minimum font size takes precedence.
- `meta_underlined: bool = true`: If `true`, the label underlines meta tags such as `{text}`. These tags can call a function when clicked if `meta_clicked` is connected to a function.
- `minimum_font_size: int = 10` *(since 4.8)*: The minimum font size used when `resize_font_to_fit` is enabled. Also determines the minimum vertical size of this `RichTextLabel`, potentially used by a parent `Container`. If `minimum_font_size` is greater than `maximum_font_size`, the minimum font size takes precedence.
- `progress_bar_delay: int = 1000`: The delay after which the loading progress bar is displayed, in milliseconds. Set to `-1` to disable the progress bar entirely.
- `resize_font_to_fit: bool = false` *(since 4.8)*: If `true`, the text size will automatically shrink or grow to fit within the node's bounding rectangle. It will pick the largest font size between `minimum_font_size` and `maximum_font_size` that doesn't cause the text to be truncated.
- `resource_access_flags: int = 3` *(since 4.8)*: The set of locations BBCode is allowed to load resource files from.
- `scroll_active: bool = true`: If `true`, the scrollbar is visible. Setting this to `false` does not block scrolling completely. See `scroll_to_line`.
- `scroll_following: bool = false`: If `true`, the window scrolls down to display new content automatically.
- `scroll_following_visible_characters: bool = false` *(since 4.5)*: If `true`, the window scrolls to display the last visible line when `visible_characters` or `visible_ratio` is changed.
- `selection_enabled: bool = false`: If `true`, the label allows text selection.
- `shortcut_keys_enabled: bool = true`: If `true`, shortcut keys for context menu items are enabled, even if the context menu is disabled.
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `tab_size: int = 4`: The number of spaces associated with a single tab length. Does not affect `\t` in text tags, only indent tags.
- `tab_stops: PackedFloat32Array = PackedFloat32Array()` *(since 4.4)*: Aligns text to the given tab-stops.
- `text: String = ""`: The label's text in BBCode format. Is not representative of manual modifications to the internal tag stack. Erases changes made by other methods when edited.
- `text_direction: int = 0`: Base text writing direction.
- `threaded: bool = false`: If `true`, text processing is done in a background thread.
- `vertical_alignment: int = 0` *(since 4.4)*: Controls the text's vertical alignment. Supports top, center, bottom, and fill.
- `visible_characters: int = -1`: The number of characters to display. If set to `-1`, all characters are displayed. This can be useful when animating the text appearing in a dialog box.
- `visible_characters_behavior: int = 0`: The clipping behavior when `visible_characters` or `visible_ratio` is set.
- `visible_ratio: float = 1.0`: The fraction of characters to display, relative to the total number of characters (see `get_total_character_count`). If set to `1.0`, all characters are displayed. If set to `0.5`, only half of the characters are displayed. This can be useful when animating the text appearing in a dialog box.

## Methods

- `add_hr(width: int = 90, height: int = 2, color: Color = Color(1, 1, 1, 1), alignment: int = 1, width_in_percent: bool = true, height_in_percent: bool = false) -> void` *(since 4.5)*: Adds a horizontal rule that can be used to separate content.
- `add_image(image: Texture2D, width: float = 0, height: float = 0, color: Color = Color(1, 1, 1, 1), inline_align: int = 5, region: Rect2 = Rect2(0, 0, 0, 0), key: Variant = null, pad: bool = false, tooltip: String = "", width_unit: int = 0, height_unit: int = 0, alt_text: String = "") -> void`: Adds an image's opening and closing tags to the tag stack, optionally providing a `width` and `height` to resize the image, a `color` to tint the image and a `region` to only use parts of the image.
- `add_text(text: String) -> void`: Adds raw non-BBCode-parsed text to the tag stack.
- `append_text(bbcode: String) -> void`: Parses `bbcode` and adds tags to the tag stack as needed.
- `clear() -> void`: Clears the tag stack, causing the label to display nothing.
- `deselect() -> void`: Clears the current selection.
- `get_character_line(character: int) -> int`: Returns the line number of the character position provided. Line and character numbers are both zero-indexed.
- `get_character_paragraph(character: int) -> int`: Returns the paragraph number of the character position provided. Paragraph and character numbers are both zero-indexed.
- `get_content_height() -> int const`: Returns the height of the content.
- `get_content_width() -> int const`: Returns the width of the content.
- `get_line_count() -> int const`: Returns the total number of lines in the text. Wrapped text is counted as multiple lines.
- `get_line_height(line: int) -> int const` *(since 4.5)*: Returns the height of the line found at the provided index.
- `get_line_offset(line: int) -> float`: Returns the vertical offset of the line found at the provided index.
- `get_line_range(line: int) -> Vector2i` *(since 4.4)*: Returns the indexes of the first and last visible characters for the given `line`, as a `Vector2i`.
- `get_line_width(line: int) -> int const` *(since 4.5)*: Returns the width of the line found at the provided index.
- `get_menu() -> PopupMenu const`: Returns the `PopupMenu` of this `RichTextLabel`. By default, this menu is displayed when right-clicking on the `RichTextLabel`.
- `get_paragraph_count() -> int const`: Returns the total number of paragraphs (newlines or `p` tags in the tag stack's text tags). Considers wrapped text as one paragraph.
- `get_paragraph_offset(paragraph: int) -> float`: Returns the vertical offset of the paragraph found at the provided index.
- `get_parsed_text() -> String const`: Returns the text without BBCode mark-up.
- `get_rendered_font_size() -> int const` *(since 4.8)*: Returns the font size that is currently used for rendering. When `resize_font_to_fit` is enabled, this returns the automatically calculated font size. Otherwise, it returns the theme font size.
- `get_selected_text() -> String const`: Returns the current selection text. Does not include BBCodes.
- `get_selection_from() -> int const`: Returns the current selection's first character index if a selection is active, `-1` otherwise. Does not include BBCodes.
- `get_selection_line_offset() -> float const` *(since 4.4)*: Returns the current selection's vertical line offset if a selection is active, `-1.0` otherwise.
- `get_selection_to() -> int const`: Returns the current selection's last character index if a selection is active, `-1` otherwise. Does not include BBCodes.
- `get_total_character_count() -> int const`: Returns the total number of characters from text tags. Does not include BBCodes.
- `get_v_scroll_bar() -> VScrollBar`: Returns the vertical scrollbar.
- `get_visible_content_rect() -> Rect2i const` *(since 4.5)*: Returns the bounding rectangle of the visible content.
- `get_visible_line_count() -> int const`: Returns the number of visible lines.
- `get_visible_paragraph_count() -> int const`: Returns the number of visible paragraphs. A paragraph is considered visible if at least one of its lines is visible.
- `install_effect(effect: Variant) -> void`: Installs a custom effect. This can also be done in the Inspector through the `custom_effects` property. `effect` should be a valid `RichTextEffect`.
- `invalidate_paragraph(paragraph: int) -> bool` *(since 4.3)*: Invalidates `paragraph` and all subsequent paragraphs cache.
- `is_finished() -> bool const` *(since 4.4)*: If `threaded` is enabled, returns `true` if the background thread has finished text processing, otherwise always returns `true`.
- `is_menu_visible() -> bool const`: Returns whether the menu is visible. Use this instead of `get_menu().visible` to improve performance (so the creation of the menu is avoided).
- `is_ready() -> bool const` **deprecated** Use `is_finished` instead.: If `threaded` is enabled, returns `true` if the background thread has finished text processing, otherwise always returns `true`.
- `menu_option(option: int) -> void`: Executes a given action as defined in the `MenuItems` enum.
- `newline() -> void`: Adds a newline tag to the tag stack.
- `parse_bbcode(bbcode: String) -> void`: The assignment version of `append_text`. Clears the tag stack and inserts the new content.
- `parse_expressions_for_values(expressions: PackedStringArray) -> Dictionary`: Parses BBCode parameter `expressions` into a dictionary.
- `pop() -> void`: Terminates the current tag. Use after `push_*` methods to close BBCodes manually. Does not need to follow `add_*` methods.
- `pop_all() -> void` *(since 4.2)*: Terminates all tags opened by `push_*` methods.
- `pop_context() -> void` *(since 4.2)*: Terminates tags opened after the last `push_context` call (including context marker), or all tags if there's no context marker on the stack.
- `push_bgcolor(bgcolor: Color) -> void`: Adds a `` tag to the tag stack.
- `push_bold() -> void`: Adds a `[font]` tag with a bold font to the tag stack. This is the same as adding a `` tag if not currently in a `` tag.
- `push_bold_italics() -> void`: Adds a `[font]` tag with a bold italics font to the tag stack.
- `push_cell() -> void`: Adds a `[cell]` tag to the tag stack. Must be inside a `[table]` tag. See `push_table` for details. Use `set_table_column_expand` to set column expansion ratio, `set_cell_border_color` to set cell border, `set_cell_row_background_color` to set cell background, `set_cell_size_override` to override cell size, and `set_cell_padding` to set padding.
- `push_color(color: Color) -> void`: Adds a `[color]` tag to the tag stack.
- `push_context() -> void` *(since 4.2)*: Adds a context marker to the tag stack. See `pop_context`.
- `push_customfx(effect: RichTextEffect, env: Dictionary) -> void`: Adds a custom effect tag to the tag stack. The effect does not need to be in `custom_effects`. The environment is directly passed to the effect.
- `push_dropcap(string: String, font: Font, size: int, dropcap_margins: Rect2 = Rect2(0, 0, 0, 0), color: Color = Color(1, 1, 1, 1), outline_size: int = 0, outline_color: Color = Color(0, 0, 0, 0)) -> void`: Adds a `[dropcap]` tag to the tag stack. Drop cap (dropped capital) is a decorative element at the beginning of a paragraph that is larger than the rest of the text.
- `push_fgcolor(fgcolor: Color) -> void`: Adds a `[fgcolor]` tag to the tag stack.
- `push_font(font: Font, font_size: int = 0) -> void`: Adds a `[font]` tag to the tag stack. Overrides default fonts for its duration.
- `push_font_size(font_size: int) -> void`: Adds a `[font_size]` tag to the tag stack. Overrides default font size for its duration.
- `push_hint(description: String) -> void`: Adds a `[hint]` tag to the tag stack. Same as BBCode `[hint=something]{text}[/hint]`.
- `push_indent(level: int) -> void`: Adds an `` tag to the tag stack. Multiplies `level` by current `tab_size` to determine new margin length.
- `push_italics() -> void`: Adds a `[font]` tag with an italics font to the tag stack. This is the same as adding an `` tag if not currently in a `` tag.
- `push_language(language: String) -> void` *(since 4.2)*: Adds language code used for text shaping algorithm and Open-Type font features.
- `push_list(level: int, type: int, capitalize: bool, bullet: String = "•") -> void`: Adds `[ol]` or `` tag to the tag stack. Multiplies `level` by current `tab_size` to determine new margin length.
- `push_meta(data: Variant, underline_mode: int = 1, tooltip: String = "") -> void`: Adds a meta tag to the tag stack. Similar to the BBCode `{text}`, but supports non-`String` metadata types.
- `push_mono() -> void`: Adds a `[font]` tag with a monospace font to the tag stack.
- `push_normal() -> void`: Adds a `[font]` tag with a normal font to the tag stack.
- `push_outline_color(color: Color) -> void`: Adds a `[outline_color]` tag to the tag stack. Adds text outline for its duration.
- `push_outline_size(outline_size: int) -> void`: Adds a `[outline_size]` tag to the tag stack. Overrides default text outline size for its duration.
- `push_paragraph(alignment: int, base_direction: int = 0, language: String = "", st_parser: int = 0, justification_flags: int = 163, tab_stops: PackedFloat32Array = PackedFloat32Array()) -> void`: Adds a `[p]` tag to the tag stack.
- `push_strikethrough(color: Color = Color(0, 0, 0, 0)) -> void`: Adds a `[s]` tag to the tag stack. If `color`'s alpha value is `0.0`, the current font's color with its alpha multiplied by `strikethrough_alpha` is used.
- `push_table(columns: int, inline_align: int = 0, align_to_row: int = -1, name: String = "") -> void`: Adds a `[table=columns,inline_align]` tag to the tag stack. Use `set_table_column_expand` to set column expansion ratio. Use `push_cell` to add cells. `name` is used as the table name for assistive apps.
- `push_underline(color: Color = Color(0, 0, 0, 0)) -> void`: Adds a `` tag to the tag stack. If `color`'s alpha value is `0.0`, the current font's color with its alpha multiplied by `underline_alpha` is used.
- `reload_effects() -> void` *(since 4.5)*: Reloads custom effects. Useful when `custom_effects` is modified manually.
- `remove_paragraph(paragraph: int, no_invalidate: bool = false) -> bool`: Removes a paragraph of content from the label. Returns `true` if the paragraph exists.
- `scroll_to_line(line: int) -> void`: Scrolls the window's top line to match `line`.
- `scroll_to_paragraph(paragraph: int) -> void`: Scrolls the window's top line to match the first line of the `paragraph`.
- `scroll_to_selection() -> void`: Scrolls to the beginning of the current selection.
- `select_all() -> void`: Selects all the text.
- `set_cell_border_color(color: Color) -> void`: Sets the color of a table cell's border.
- `set_cell_padding(padding: Rect2) -> void`: Sets inner padding of a table cell.
- `set_cell_row_background_color(odd_row_bg: Color, even_row_bg: Color) -> void`: Sets the color of a table cell. Separate colors for alternating rows can be specified.
- `set_cell_size_override(min_size: Vector2, max_size: Vector2) -> void`: Sets minimum and maximum size overrides for a table cell.
- `set_table_column_expand(column: int, expand: bool, ratio: int = 1, shrink: bool = true) -> void`: Edits the selected column's expansion options. If `expand` is `true`, the column expands in proportion to its expansion ratio versus the other columns' ratios.
- `set_table_column_name(column: int, name: String) -> void` *(since 4.5)*: Sets table column name for assistive apps.
- `update_image(key: Variant, mask: int, image: Texture2D, width: float = 0, height: float = 0, color: Color = Color(1, 1, 1, 1), inline_align: int = 5, region: Rect2 = Rect2(0, 0, 0, 0), pad: bool = false, tooltip: String = "", width_unit: int = 0, height_unit: int = 0) -> void` *(since 4.2)*: Updates the existing images with the key `key`. Only properties specified by `mask` bits are updated. See `add_image`.

## Signals

- `finished()`: Triggered when the document is fully loaded.
- `meta_clicked(meta: Variant)`: Triggered when the user clicks on content between meta (URL) tags. If the meta is defined in BBCode, e.g. `Text`, then the parameter for this signal will always be a `String` type. If a particular type or an object is desired, the `push_meta` method must be used to manually insert the data into the tag stack. Alternatively, you can convert the `String` input to the desired type based on its contents (such as calling `JSON.parse` on it).
- `meta_hover_ended(meta: Variant)`: Triggers when the mouse exits a meta tag.
- `meta_hover_started(meta: Variant)`: Triggers when the mouse enters a meta tag.

## Constants

- `LIST_NUMBERS = 0 [ListType]`: Each list item has a number marker.
- `LIST_LETTERS = 1 [ListType]`: Each list item has a letter marker.
- `LIST_ROMAN = 2 [ListType]`: Each list item has a Roman numeral marker.
- `LIST_DOTS = 3 [ListType]`: Each list item has a filled circle marker.
- `MENU_COPY = 0 [MenuItems]`: Copies the selected text.
- `MENU_SELECT_ALL = 1 [MenuItems]`: Selects the whole `RichTextLabel` text.
- `MENU_MAX = 2 [MenuItems]`: Represents the size of the `MenuItems` enum.
- `META_UNDERLINE_NEVER = 0 [MetaUnderline]` *(since 4.3)*: The meta tag does not display an underline, even if `meta_underlined` is `true`.
- `META_UNDERLINE_ALWAYS = 1 [MetaUnderline]` *(since 4.3)*: If `meta_underlined` is `true`, the meta tag always displays an underline.
- `META_UNDERLINE_ON_HOVER = 2 [MetaUnderline]` *(since 4.3)*: If `meta_underlined` is `true`, the meta tag displays an underline when hovered by the mouse cursor.
- `UPDATE_TEXTURE = 1 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image texture.
- `UPDATE_SIZE = 2 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image size.
- `UPDATE_COLOR = 4 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image color.
- `UPDATE_ALIGNMENT = 8 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image inline alignment.
- `UPDATE_REGION = 16 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image texture region.
- `UPDATE_PAD = 32 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image padding.
- `UPDATE_TOOLTIP = 64 [ImageUpdateMask]` *(since 4.2)*: If this bit is set, `update_image` changes image tooltip.
- `UPDATE_WIDTH_UNIT = 128 [ImageUpdateMask]` *(since 4.7)*: If this bit is set, `update_image` changes the units used to calculate image size.
- `RESOURCE_ACCESS_RESOURCES = 1 [ResourceAccessFlag]` *(since 4.8)*: Allows accessing files under the `Resource` path (`res://`).
- `RESOURCE_ACCESS_USERDATA = 2 [ResourceAccessFlag]` *(since 4.8)*: Allows accessing files under the user data path (`user://`).
- `RESOURCE_ACCESS_FILESYSTEM = 4 [ResourceAccessFlag]` *(since 4.8)*: Allows accessing files on the whole local file system.
- `RESOURCE_ACCESS_PIPE = 8 [ResourceAccessFlag]` *(since 4.8)*: Allows accessing named pipes (`pipe://`).
- `RESOURCE_ACCESS_NETWORK = 16 [ResourceAccessFlag]` *(since 4.8)*: Allows accessing files on network shares.
- `IMAGE_UNIT_PIXEL = 0 [ImageUnit]` *(since 4.7)*: Image size is given in pixels.
- `IMAGE_UNIT_PERCENT = 1 [ImageUnit]` *(since 4.7)*: Image size is given as a percentage of the `RichTextLabel`'s width.
- `IMAGE_UNIT_EM = 2 [ImageUnit]` *(since 4.7)*: Image size is given as a multiplier of the surrounding font size.

## Removed (do NOT use, old AI training data may still suggest these)

- `UPDATE_WIDTH_IN_PERCENT = 128 [ImageUpdateMask]` (last seen in 4.6)
