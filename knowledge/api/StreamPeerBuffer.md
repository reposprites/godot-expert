# StreamPeerBuffer (Godot 4.8)

Inherits: `StreamPeer`

A stream peer used to handle binary data streams.

## Properties

- `data_array: PackedByteArray = PackedByteArray()`: The underlying data buffer. Setting this value resets the cursor.

## Methods

- `clear() -> void`: Clears the `data_array` and resets the cursor.
- `duplicate() -> StreamPeerBuffer const`: Returns a new `StreamPeerBuffer` with the same `data_array` content.
- `get_position() -> int const`: Returns the current cursor position.
- `get_size() -> int const`: Returns the size of `data_array`.
- `resize(size: int) -> void`: Resizes the `data_array`. This `doesn't` update the cursor.
- `seek(position: int) -> void`: Moves the cursor to the specified position. `position` must be a valid index of `data_array`.
