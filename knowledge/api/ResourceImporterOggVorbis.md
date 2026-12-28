# ResourceImporterOggVorbis (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports an Ogg Vorbis audio file for playback.

## Properties

- `bar_beats: int = 4`: The number of beats within a single bar in the audio track. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.
- `beat_count: int = 0`: The length of the audio track, in beats. The actual duration of the audio file might be longer than what is indicated by this property. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.
- `bpm: float = 0`: The tempo of the audio track, measured in beats per minute. This should match the BPM measure that was used to compose the track. This is only relevant for music that wishes to make use of interactive music functionality, not sound effects.
- `loop: bool = false`: If enabled, the audio will begin playing either from the beginning or from `loop_offset`, after playback ends by either reaching the end of the audio or reaching the end of the last beat according to the amount specified in `beat_count`.
- `loop_offset: float = 0`: Determines where audio will start to loop after playback reaches the end of the audio. This can be used to only loop a part of the audio file, which is useful for some ambient sounds or music. The value is determined in seconds relative to the beginning of the audio. A value of `0.0` will loop the entire audio file.

## Methods

- `load_from_buffer(stream_data: PackedByteArray) -> AudioStreamOggVorbis static` **deprecated** Use `AudioStreamOggVorbis.load_from_buffer` instead.: Creates a new `AudioStreamOggVorbis` instance from the given buffer. The buffer must contain Ogg Vorbis data.
- `load_from_file(path: String) -> AudioStreamOggVorbis static` **deprecated** Use `AudioStreamOggVorbis.load_from_file` instead.: Creates a new `AudioStreamOggVorbis` instance from the given file path. The file must be in Ogg Vorbis format.
