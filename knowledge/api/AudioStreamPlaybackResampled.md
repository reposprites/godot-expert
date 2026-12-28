# AudioStreamPlaybackResampled (Godot 4.8)

Inherits: `AudioStreamPlayback`

Playback class used for resampled `AudioStream`s.

## Methods

- `_get_stream_sampling_rate() -> float virtual required const`: Returns an `AudioStream`'s sample rate, in Hz. Used to perform resampling.
- `_mix_resampled(dst_buffer: AudioFrame*, frame_count: int) -> int virtual required`: Called by `begin_resample` to mix an `AudioStream` to `AudioServer.get_mix_rate`. Uses `_get_stream_sampling_rate` as the source sample rate. Returns the number of mixed frames.
- `begin_resample() -> void`: Called when an `AudioStream` is played. Clears the cubic interpolation history and starts mixing by calling `_mix_resampled`.
