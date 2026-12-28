# Shortcut (Godot 4.8)

Inherits: `Resource`

A shortcut for binding input.

## Properties

- `events: Array = []`: The shortcut's `InputEvent` array.

## Methods

- `get_as_text() -> String const`: Returns the shortcut's first valid `InputEvent` as a `String`.
- `has_valid_event() -> bool const`: Returns whether `events` contains an `InputEvent` which is valid.
- `matches_event(event: InputEvent) -> bool const`: Returns whether any `InputEvent` in `events` equals `event`. This uses `InputEvent.is_match` to compare events.
