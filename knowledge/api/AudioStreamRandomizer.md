# AudioStreamRandomizer (Godot 4.8)

Inherits: `AudioStream`

Wraps a pool of audio streams with pitch and volume shifting.

## Properties

- `playback_mode: int = 0`: Controls how this AudioStreamRandomizer picks which AudioStream to play next.
- `random_pitch: float = 1.0`: The largest possible frequency multiplier of the random pitch variation. Pitch will be randomly chosen within a range of `1.0 / random_pitch` and `random_pitch`. A value of `1.0` means no variation. A value of `2.0` means pitch will be randomized between double and half.
- `random_pitch_semitones: float = 0.0` *(since 4.6)*: The largest possible distance, in semitones, of the random pitch variation. A value of `0.0` means no variation.
- `random_volume_offset_db: float = 0.0`: The intensity of random volume variation. Volume will be increased or decreased by a random value up to `random_volume_offset_db`. A value of `0.0` means no variation. A value of `3.0` means volume will be randomized between `-3.0 dB` and `+3.0 dB`.
- `stream_{index}/stream: AudioStream` *(since 4.7)*: The `AudioStream` at `index`.
- `stream_{index}/weight: float = 1.0` *(since 4.7)*: The probability weight of the `AudioStream` at `index`.
- `streams_count: int = 0`: The number of streams in the stream pool.

## Methods

- `add_stream(index: int, stream: AudioStream, weight: float = 1.0) -> void`: Insert a stream at the specified index. If the index is less than zero, the insertion occurs at the end of the underlying pool.
- `get_stream(index: int) -> AudioStream const`: Returns the stream at the specified index.
- `get_stream_probability_weight(index: int) -> float const`: Returns the probability weight associated with the stream at the given index.
- `move_stream(index_from: int, index_to: int) -> void`: Move a stream from one index to another.
- `remove_stream(index: int) -> void`: Remove the stream at the specified index.
- `set_stream(index: int, stream: AudioStream) -> void`: Set the AudioStream at the specified index.
- `set_stream_probability_weight(index: int, weight: float) -> void`: Set the probability weight of the stream at the specified index. The higher this value, the more likely that the randomizer will choose this stream during random playback modes.

## Constants

- `PLAYBACK_RANDOM_NO_REPEATS = 0 [PlaybackMode]`: Pick a stream at random according to the probability weights chosen for each stream, but avoid playing the same stream twice in a row whenever possible. If only 1 sound is present in the pool, the same sound will always play, effectively allowing repeats to occur.
- `PLAYBACK_RANDOM = 1 [PlaybackMode]`: Pick a stream at random according to the probability weights chosen for each stream. If only 1 sound is present in the pool, the same sound will always play.
- `PLAYBACK_SEQUENTIAL = 2 [PlaybackMode]`: Play streams in the order they appear in the stream pool. If only 1 sound is present in the pool, the same sound will always play.
