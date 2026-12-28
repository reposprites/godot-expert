# FoldableContainer (Godot 4.8)

Inherits: `Container`
New in 4.5

A container that can be expanded/collapsed.

## Properties

- `focus_mode: int = 2`
- `foldable_group: FoldableGroup`: The `FoldableGroup` associated with the container. When multiple `FoldableContainer` nodes share the same group, only one of them is allowed to be unfolded.
- `folded: bool = false`: If `true`, the container will become folded and will hide all its children.
- `language: String = ""`: Language code used for text shaping algorithms. If left empty, the current locale is used instead.
- `mouse_filter: int = 0`
- `title: String = ""`: The container's title text.
- `title_alignment: int = 0`: Title's horizontal text alignment.
- `title_position: int = 0`: Title's position.
- `title_text_direction: int = 0`: Title text writing direction.
- `title_text_overrun_behavior: int = 0`: Defines the behavior of the title when the text is longer than the available space.

## Methods

- `add_title_bar_control(control: Control) -> void`: Adds a `Control` that will be placed next to the container's title, obscuring the clickable area. Prime usage is adding `Button` nodes, but it can be any `Control`.
- `expand() -> void`: Expands the container and emits `folding_changed`.
- `fold() -> void`: Folds the container and emits `folding_changed`.
- `get_title_bar_control(index: int) -> Control const` *(since 4.8)*: Returns the title bar `Control` at the given `index`, or `null` if the index is out of bounds.
- `get_title_bar_control_count() -> int const` *(since 4.8)*: Returns the number of controls added to the title bar via `add_title_bar_control`.
- `remove_title_bar_control(control: Control) -> void`: Removes a `Control` added with `add_title_bar_control`. The node is not freed automatically, you need to use `Node.queue_free`.

## Signals

- `folding_changed(is_folded: bool)`: Emitted when the container is folded/expanded.

## Constants

- `POSITION_TOP = 0 [TitlePosition]`: Makes the title appear at the top of the container.
- `POSITION_BOTTOM = 1 [TitlePosition]`: Makes the title appear at the bottom of the container. Also makes all StyleBoxes flipped vertically.
