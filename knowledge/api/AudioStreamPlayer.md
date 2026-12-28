# AudioStreamPlayer (Godot 4.8)

Inherits: `Node`

A node for audio playback.

## Properties

- `autoplay: bool = false`: If `true`, this node calls `play` when entering the tree.
- `bus: StringName = &"Master"`: The target bus name. All sounds from this node will be playing on this bus.
- `max_polyphony: int = 1`: The maximum number of sounds this node can play at the same time. Calling `play` after this value is reached will cut off the oldest sounds.
- `mix_target: int = 0`: The mix target channels. Has no effect when two speakers or less are detected (see `AudioServer.SpeakerMode`).
- `pitch_scale: float = 1.0`: The audio's pitch and tempo, as a multiplier of the `stream`'s sample rate. A value of `2.0` doubles the audio's pitch, while a value of `0.5` halves the pitch.
- `playback_type: int = 0` *(since 4.3)*: The playback type of the stream player. If set other than to the default value, it will force that playback type.
- `playing: bool = false`: If `true`, this node is playing sounds. Setting this property has the same effect as `play` and `stop`.
- `stream: AudioStream`: The `AudioStream` resource to be played. Setting this property stops all currently playing sounds. If left empty, the `AudioStreamPlayer` does not work.
- `stream_paused: bool = false`: If `true`, the sounds are paused. Setting `stream_paused` to `false` resumes all sounds.
- `volume_db: float = 0.0`: Volume of sound, in decibels. This is an offset of the `stream`'s volume.
- `volume_linear: float` *(since 4.4)*: Volume of sound, as a linear value.

## Methods

- `get_playback_position() -> float`: Returns the position in the `AudioStream` of the latest sound, in seconds. Returns `0.0` if no sounds are playing.
- `get_stream_playback() -> AudioStreamPlayback`: Returns the latest `AudioStreamPlayback` of this node, usually the most recently created by `play`. If no sounds are playing, this method fails and returns an empty playback.
- `has_stream_playback() -> bool`: Returns `true` if any sound is active, even if `stream_paused` is set to `true`. See also `playing` and `get_stream_playback`.
- `play(from_position: float = 0.0) -> void`: Plays a sound from the beginning, or the given `from_position` in seconds.
- `seek(to_position: float) -> void`: Restarts all sounds to be played from the given `to_position`, in seconds. Does nothing if no sounds are playing.
- `stop() -> void`: Stops all sounds from this node.

## Signals

- `finished()`: Emitted when a sound finishes playing without interruptions. This signal is `not` emitted when calling `stop`, or when exiting the tree while sounds are playing.

## Constants

- `MIX_TARGET_STEREO = 0 [MixTarget]`: The audio will be played only on the first channel. This is the default.
- `MIX_TARGET_SURROUND = 1 [MixTarget]`: The audio will be played on all surround channels.
- `MIX_TARGET_CENTER = 2 [MixTarget]`: The audio will be played on the second channel, which is usually the center.
