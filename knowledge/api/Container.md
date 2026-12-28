# Container (Godot 4.8)

Inherits: `Control`

Base class for all GUI containers.

## Properties

- `accessibility_region: bool = false` *(since 4.7)*: If `true`, this container is marked as a region for accessibility. Use `Control.accessibility_name` to give the region a descriptive name. Screen readers can navigate between regions using landmark navigation.
- `mouse_filter: int = 1`
- `propagate_maximum_size: bool = true` *(since 4.7)*

## Methods

- `_get_allowed_size_flags_horizontal() -> PackedInt32Array virtual const`: Implement to return a list of allowed horizontal `Control.SizeFlags` for child nodes. This doesn't technically prevent the usages of any other size flags, if your implementation requires that. This only limits the options available to the user in the Inspector dock.
- `_get_allowed_size_flags_vertical() -> PackedInt32Array virtual const`: Implement to return a list of allowed vertical `Control.SizeFlags` for child nodes. This doesn't technically prevent the usages of any other size flags, if your implementation requires that. This only limits the options available to the user in the Inspector dock.
- `fit_child_in_rect(child: Control, rect: Rect2) -> void`: Fit a child control in a given rect. This is mainly a helper for creating custom container classes.
- `queue_sort() -> void`: Queue resort of the contained children. This is called automatically anyway, but can be called upon request.

## Signals

- `pre_sort_children()`: Emitted when children are going to be sorted.
- `sort_children()`: Emitted when sorting the children is needed.

## Constants

- `NOTIFICATION_PRE_SORT_CHILDREN = 50`: Notification just before children are going to be sorted, in case there's something to process beforehand.
- `NOTIFICATION_SORT_CHILDREN = 51`: Notification for when sorting the children, it must be obeyed immediately.
