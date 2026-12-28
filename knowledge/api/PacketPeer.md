# PacketPeer (Godot 4.8)

Inherits: `RefCounted`

Abstraction and base class for packet-based protocols.

## Properties

- `encode_buffer_max_size: int = 8388608`: Maximum buffer size allowed when encoding `Variant`s. Raise this value to support heavier memory allocations.

## Methods

- `get_available_packet_count() -> int const`: Returns the number of packets currently available in the ring-buffer.
- `get_packet() -> PackedByteArray`: Gets a raw packet.
- `get_packet_error() -> int const`: Returns the error state of the last packet received (via `get_packet` and `get_var`).
- `get_var(allow_objects: bool = false) -> Variant`: Gets a Variant. If `allow_objects` is `true`, decoding objects is allowed.
- `put_packet(buffer: PackedByteArray) -> int`: Sends a raw packet.
- `put_var(var: Variant, full_objects: bool = false) -> int`: Sends a `Variant` as a packet. If `full_objects` is `true`, encoding objects is allowed (and can potentially include code).
