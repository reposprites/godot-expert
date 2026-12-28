# AudioStreamOggVorbis (Godot 4.8)

Inherits: `AudioStream`

A class representing an Ogg Vorbis audio stream.

## Properties

- `bar_beats: int = 4`: The number of beats within a single bar in the audio track.
- `beat_count: int = 0`: The length of the audio track, in beats. The actual duration of the audio file might be longer than what is indicated by this property. It defines the end of the audio for looping, `AudioStreamPlaylist`, and `AudioStreamInteractive`.
- `bpm: float = 0.0`: The tempo of the audio track, measured in beats per minute.
- `loop: bool = false`: If `true`, the stream will play again from the specified `loop_offset` once it reaches the end of the audio track, or once it reaches the end of the last beat according to the amount specified in `beat_count`. Useful for ambient sounds and background music.
- `loop_offset: float = 0.0`: Time in seconds at which the stream starts after being looped.
- `packet_sequence: OggPacketSequence`: Contains the raw Ogg data for this stream.
- `tags: Dictionary = {}` *(since 4.5)*: Contains user-defined tags if found in the Ogg Vorbis data.

## Methods

- `load_from_buffer(stream_data: PackedByteArray) -> AudioStreamOggVorbis static` *(since 4.2)*: Creates a new `AudioStreamOggVorbis` instance from the given buffer. The buffer must contain Ogg Vorbis data.
- `load_from_file(path: String) -> AudioStreamOggVorbis static` *(since 4.2)*: Creates a new `AudioStreamOggVorbis` instance from the given file path. The file must be in Ogg Vorbis format.
