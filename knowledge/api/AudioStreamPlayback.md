# AudioStreamPlayback (Godot 4.8)

Inherits: `RefCounted`

Meta class for playing back audio.

## Methods

- `_get_loop_count() -> int virtual const`: Overridable method. Should return how many times this audio stream has looped. Most built-in playbacks always return `0`.
- `_get_parameter(name: StringName) -> Variant virtual const` *(since 4.3)*: Return the current value of a playback parameter by name (see `AudioStream._get_parameter_list`).
- `_get_playback_position() -> float virtual required const`: Overridable method. Should return the current progress along the audio stream, in seconds.
- `_is_playing() -> bool virtual required const`: Overridable method. Should return `true` if this playback is active and playing its audio stream.
- `_mix(buffer: AudioFrame*, rate_scale: float, frames: int) -> int virtual required`: Override this method to customize how the audio stream is mixed. This method is called even if the playback is not active.
- `_seek(position: float) -> void virtual`: Override this method to customize what happens when seeking this audio stream at the given `position`, such as by calling `AudioStreamPlayer.seek`.
- `_set_parameter(name: StringName, value: Variant) -> void virtual` *(since 4.3)*: Set the current value of a playback parameter by name (see `AudioStream._get_parameter_list`).
- `_start(from_pos: float) -> void virtual required`: Override this method to customize what happens when the playback starts at the given position, such as by calling `AudioStreamPlayer.play`.
- `_stop() -> void virtual required`: Override this method to customize what happens when the playback is stopped, such as by calling `AudioStreamPlayer.stop`.
- `_tag_used_streams() -> void virtual`: Overridable method. Called whenever the audio stream is mixed if the playback is active and `AudioServer.set_enable_tagging_used_audio_streams` has been set to `true`. Editor plugins may use this method to "tag" the current position along the audio stream and display it in a preview.
- `get_loop_count() -> int const` *(since 4.4)*: Returns the number of times the stream has looped.
- `get_playback_position() -> float const` *(since 4.4)*: Returns the current position in the stream, in seconds.
- `get_sample_playback() -> AudioSamplePlayback const` *(since 4.3)*: Returns the `AudioSamplePlayback` associated with this `AudioStreamPlayback` for playing back the audio sample of this stream.
- `is_playing() -> bool const` *(since 4.4)*: Returns `true` if the stream is playing.
- `mix_audio(rate_scale: float, frames: int) -> PackedVector2Array` *(since 4.4)*: Mixes up to `frames` of audio from the stream from the current position, at a rate of `rate_scale`, advancing the stream.
- `seek(time: float = 0.0) -> void` *(since 4.4)*: Seeks the stream at the given `time`, in seconds.
- `set_sample_playback(playback_sample: AudioSamplePlayback) -> void` *(since 4.3)*: Associates `AudioSamplePlayback` to this `AudioStreamPlayback` for playing back the audio sample of this stream.
- `start(from_pos: float = 0.0) -> void` *(since 4.4)*: Starts the stream from the given `from_pos`, in seconds.
- `stop() -> void` *(since 4.4)*: Stops the stream.
