# AudioStream (Godot 4.8)

Inherits: `Resource`

Base class for audio streams.

## Methods

- `_get_bar_beats() -> int virtual const` *(since 4.4)*: Override this method to return the bar beats of this stream.
- `_get_beat_count() -> int virtual const`: Overridable method. Should return the total number of beats of this audio stream. Used by the engine to determine the position of every beat.
- `_get_bpm() -> float virtual const`: Overridable method. Should return the tempo of this audio stream, in beats per minute (BPM). Used by the engine to determine the position of every beat.
- `_get_length() -> float virtual const`: Override this method to customize the returned value of `get_length`. Should return the length of this audio stream, in seconds.
- `_get_parameter_list() -> Dictionary[] virtual const` *(since 4.3)*: Return the controllable parameters of this stream. This array contains dictionaries with a property info description format (see `Object.get_property_list`). Additionally, the default value for this parameter must be added tho each dictionary in "default_value" field.
- `_get_stream_name() -> String virtual const` **deprecated** This method is not used by the engine.: Override this method to customize the name assigned to this audio stream.
- `_get_tags() -> Dictionary virtual const` *(since 4.5)*: Override this method to customize the tags for this audio stream. Should return a `Dictionary` of strings with the tag as the key and its content as the value.
- `_has_loop() -> bool virtual const` *(since 4.4)*: Override this method to return `true` if this stream has a loop.
- `_instantiate_playback() -> AudioStreamPlayback virtual required const`: Override this method to customize the returned value of `instantiate_playback`. Should return a new `AudioStreamPlayback` created when the stream is played (such as by an `AudioStreamPlayer`).
- `_is_monophonic() -> bool virtual const`: Override this method to customize the returned value of `is_monophonic`. Should return `true` if this audio stream only supports one channel.
- `can_be_sampled() -> bool const` *(since 4.3)*: Returns if the current `AudioStream` can be used as a sample. Only static streams can be sampled.
- `generate_sample() -> AudioSample const` *(since 4.3)*: Generates an `AudioSample` based on the current stream.
- `get_length() -> float const`: Returns the length of the audio stream in seconds. If this stream is an `AudioStreamRandomizer`, returns the length of the last played stream. If this stream has an indefinite length (such as for `AudioStreamGenerator` and `AudioStreamMicrophone`), returns `0.0`.
- `instantiate_playback() -> AudioStreamPlayback`: Returns a newly created `AudioStreamPlayback` intended to play this audio stream. Useful for when you want to extend `_instantiate_playback` but call `instantiate_playback` from an internally held AudioStream subresource. An example of this can be found in the source code for `AudioStreamRandomPitch::instantiate_playback`.
- `is_meta_stream() -> bool const` *(since 4.3)*: Returns `true` if the stream is a collection of other streams, `false` otherwise.
- `is_monophonic() -> bool const`: Returns `true` if this audio stream only supports one channel (`monophony`), or `false` if the audio stream supports two or more channels (`polyphony`).

## Signals

- `parameter_list_changed()` *(since 4.3)*: Signal to be emitted to notify when the parameter list changed.
