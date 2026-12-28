# AudioStreamSynchronized (Godot 4.8)

Inherits: `AudioStream`
New in 4.3

Stream that can be fitted with sub-streams, which will be played in-sync.

## Properties

- `stream_count: int = 0`: Set the total amount of streams that will be played back synchronized.

## Methods

- `get_sync_stream(stream_index: int) -> AudioStream const`: Get one of the synchronized streams, by index.
- `get_sync_stream_volume(stream_index: int) -> float const`: Get the volume of one of the synchronized streams, by index.
- `set_sync_stream(stream_index: int, audio_stream: AudioStream) -> void`: Set one of the synchronized streams, by index.
- `set_sync_stream_volume(stream_index: int, volume_db: float) -> void`: Set the volume of one of the synchronized streams, by index.

## Constants

- `MAX_STREAMS = 32`: Maximum amount of streams that can be synchronized.
