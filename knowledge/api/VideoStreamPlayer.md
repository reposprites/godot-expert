# VideoStreamPlayer (Godot 4.8)

Inherits: `Control`

A control used for video playback.

## Properties

- `audio_track: int = 0`: The embedded audio track to play.
- `autoplay: bool = false`: If `true`, playback starts when the scene loads.
- `buffering_msec: int = 500`: Amount of time in milliseconds to store in buffer while playing.
- `bus: StringName = &"Master"`: Audio bus to use for sound playback.
- `expand: bool = false`: If `true`, the video scales to the control size. Otherwise, the control minimum size will be automatically adjusted to match the video stream's dimensions.
- `loop: bool = false` *(since 4.2)*: If `true`, the video restarts when it reaches its end.
- `paused: bool = false`: If `true`, the video is paused.
- `speed_scale: float = 1.0` *(since 4.5)*: The stream's current speed scale. `1.0` is the normal speed, while `2.0` is double speed and `0.5` is half speed. A speed scale of `0.0` pauses the video, similar to setting `paused` to `true`.
- `stream: VideoStream`: The assigned video stream. See description for supported formats.
- `stream_position: float`: The current position of the stream, in seconds.
- `volume: float`: Audio volume as a linear value.
- `volume_db: float = 0.0`: Audio volume in dB.

## Methods

- `get_stream_length() -> float const` *(since 4.2)*: The length of the current stream, in seconds.
- `get_stream_name() -> String const`: Returns the video stream's name, or `"<No Stream>"` if no video stream is assigned.
- `get_video_texture() -> Texture2D const`: Returns the video playback texture.
- `is_playing() -> bool const`: Returns `true` if the video is playing.
- `play() -> void`: Starts the video playback from the beginning, unless the video is already playing.
- `stop() -> void`: Stops the video playback and sets the stream position to 0.

## Signals

- `finished()`: Emitted when playback is finished.
