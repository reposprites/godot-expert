# OggPacketSequence (Godot 4.8)

Inherits: `Resource`

A sequence of Ogg packets.

## Properties

- `granule_positions: PackedInt64Array = PackedInt64Array()`: Contains the granule positions for each page in this packet sequence.
- `packet_data: Array[] = []`: Contains the raw packets that make up this OggPacketSequence.
- `sampling_rate: float = 0.0`: Holds sample rate information about this sequence. Must be set by another class that actually understands the codec.

## Methods

- `get_length() -> float const`: The length of this stream, in seconds.
