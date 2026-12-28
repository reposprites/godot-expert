# AudioStreamMP3 (Godot 4.8)

Inherits: `AudioStream`

MP3 audio stream driver.

## Properties

- `bar_beats: int = 4`: The number of beats within a single bar in the audio track.
- `beat_count: int = 0`: The length of the audio track, in beats. The actual duration of the audio file might be longer than what is indicated by this property. It defines the end of the audio for looping, `AudioStreamPlaylist`, and `AudioStreamInteractive`.
- `bpm: float = 0.0`: The tempo of the audio track, measured in beats per minute.
- `data: PackedByteArray = PackedByteArray()`: Contains the audio data in bytes.
- `loop: bool = false`: If `true`, the stream will play again from the specified `loop_offset` once it reaches the end of the audio track, or once it reaches the end of the last beat according to the amount specified in `beat_count`. Useful for ambient sounds and background music.
- `loop_offset: float = 0.0`: Time in seconds at which the stream starts after being looped.

## Methods

- `load_from_buffer(stream_data: PackedByteArray) -> AudioStreamMP3 static` *(since 4.4)*: Creates a new `AudioStreamMP3` instance from the given buffer. The buffer must contain MP3 data.
- `load_from_file(path: String) -> AudioStreamMP3 static` *(since 4.4)*: Creates a new `AudioStreamMP3` instance from the given file path. The file must be in MP3 format.
