# StreamPeerGZIP (Godot 4.8)

Inherits: `StreamPeer`

A stream peer that handles GZIP and deflate compression/decompression.

## Methods

- `clear() -> void`: Clears this stream, resetting the internal state.
- `finish() -> int`: Finalizes the stream, compressing any buffered chunk left.
- `start_compression(use_deflate: bool = false, buffer_size: int = 65535) -> int`: Start the stream in compression mode with the given `buffer_size`, if `use_deflate` is `true` uses deflate instead of GZIP.
- `start_decompression(use_deflate: bool = false, buffer_size: int = 65535) -> int`: Start the stream in decompression mode with the given `buffer_size`, if `use_deflate` is `true` uses deflate instead of GZIP.
