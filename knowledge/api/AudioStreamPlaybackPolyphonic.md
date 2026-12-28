# AudioStreamPlaybackPolyphonic (Godot 4.8)

Inherits: `AudioStreamPlayback`

Playback instance for `AudioStreamPolyphonic`.

## Methods

- `is_stream_playing(stream: int) -> bool const`: Returns `true` if the stream associated with the given integer ID is still playing. Check `play_stream` for information on when this ID becomes invalid.
- `play_stream(stream: AudioStream, from_offset: float = 0, volume_db: float = 0, pitch_scale: float = 1.0, playback_type: int = 0, bus: StringName = &"Master") -> int`: Play an `AudioStream` at a given offset, volume, pitch scale, playback type, and bus. Playback starts immediately.
- `set_stream_pitch_scale(stream: int, pitch_scale: float) -> void`: Change the stream pitch scale. The `stream` argument is an integer ID returned by `play_stream`.
- `set_stream_volume(stream: int, volume_db: float) -> void`: Change the stream volume (in db). The `stream` argument is an integer ID returned by `play_stream`.
- `stop_stream(stream: int) -> void`: Stop a stream. The `stream` argument is an integer ID returned by `play_stream`, which becomes invalid after calling this function.

## Constants

- `INVALID_ID = -1`: Returned by `play_stream` in case it could not allocate a stream for playback.
