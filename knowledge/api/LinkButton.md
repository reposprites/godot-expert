# LinkButton (Godot 4.8)

Inherits: `BaseButton`

A button that represents a link.

## Properties

- `ellipsis_char: String = "…"` *(since 4.6)*: Ellipsis character used for text clipping.
- `focus_mode: int = 3`
- `language: String = ""`: Language code used for line-breaking and text shaping algorithms. If left empty, the current locale is used instead.
- `mouse_default_cursor_shape: int = 2`
- `structured_text_bidi_override: int = 0`: Set BiDi algorithm override for the structured text.
- `structured_text_bidi_override_options: Array = []`: Set additional options for BiDi override.
- `text: String = ""`: The button's text that will be displayed inside the button's area.
- `text_direction: int = 0`: Base text writing direction.
- `text_overrun_behavior: int = 0` *(since 4.6)*: Sets the clipping behavior when the text exceeds the node's bounding rectangle.
- `underline: int = 0`: The underline mode to use for the text.
- `uri: String = ""`: The `URI` for this `LinkButton`. If set to a valid URI, pressing the button opens the URI using the operating system's default program for the protocol (via `OS.shell_open`). HTTP and HTTPS URLs open the default web browser.

## Constants

- `UNDERLINE_MODE_ALWAYS = 0 [UnderlineMode]`: The LinkButton will always show an underline at the bottom of its text.
- `UNDERLINE_MODE_ON_HOVER = 1 [UnderlineMode]`: The LinkButton will show an underline at the bottom of its text when the mouse cursor is over it.
- `UNDERLINE_MODE_NEVER = 2 [UnderlineMode]`: The LinkButton will never show an underline at the bottom of its text.
