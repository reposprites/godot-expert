# AudioStreamWAV (Godot 4.8)

Inherits: `AudioStream`

Stores audio data loaded from WAV files.

## Properties

- `data: PackedByteArray = PackedByteArray()`: Contains the audio data in bytes.
- `format: int = 0`: Audio format.
- `loop_begin: int = 0`: The loop start point (in number of samples, relative to the beginning of the stream).
- `loop_end: int = 0`: The loop end point (in number of samples, relative to the beginning of the stream).
- `loop_mode: int = 0`: The loop mode.
- `mix_rate: int = 44100`: The sample rate for mixing this audio. Higher values require more storage space, but result in better quality.
- `stereo: bool = false`: If `true`, audio is stereo.
- `tags: Dictionary = {}` *(since 4.5)*: Contains user-defined tags if found in the WAV data.

## Methods

- `load_from_buffer(stream_data: PackedByteArray, options: Dictionary = {}) -> AudioStreamWAV static` *(since 4.4)*: Creates a new `AudioStreamWAV` instance from the given buffer. The buffer must contain WAV data.
- `load_from_file(path: String, options: Dictionary = {}) -> AudioStreamWAV static` *(since 4.4)*: Creates a new `AudioStreamWAV` instance from the given file path. The file must be in WAV format.
- `save_to_wav(path: String) -> int`: Saves the AudioStreamWAV as a WAV file to `path`. Samples with IMA ADPCM or Quite OK Audio formats can't be saved.

## Constants

- `FORMAT_8_BITS = 0 [Format]`: 8-bit PCM audio codec.
- `FORMAT_16_BITS = 1 [Format]`: 16-bit PCM audio codec.
- `FORMAT_IMA_ADPCM = 2 [Format]`: Audio is lossily compressed as IMA ADPCM.
- `FORMAT_QOA = 3 [Format]` *(since 4.3)*: Audio is lossily compressed as `Quite OK Audio`.
- `LOOP_DISABLED = 0 [LoopMode]`: Audio does not loop.
- `LOOP_FORWARD = 1 [LoopMode]`: Audio loops the data between `loop_begin` and `loop_end`, playing forward only.
- `LOOP_PINGPONG = 2 [LoopMode]`: Audio loops the data between `loop_begin` and `loop_end`, playing back and forth.
- `LOOP_BACKWARD = 3 [LoopMode]`: Audio loops the data between `loop_begin` and `loop_end`, playing backward only.
