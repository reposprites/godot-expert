# AudioEffectCompressor (Godot 4.8)

Inherits: `AudioEffect`

Adds a downward compressor audio effect to an audio bus.

## Properties

- `attack_us: float = 20.0`: Compressor's reaction time when the audio exceeds the volume threshold level, in microseconds. Value can range from 20 to 2000.
- `gain: float = 0.0`: Gain of the audio signal, in dB. Value can range from -20 to 20.
- `mix: float = 1.0`: Balance between the original audio and the compressed audio. Value can range from 0 (totally dry) to 1 (totally wet).
- `ratio: float = 4.0`: Amount of compression applied to the audio once it passes the volume threshold level. The higher the ratio, the stronger the compression applied to audio signals that pass the volume threshold level. Value can range from 1 to 48.
- `release_ms: float = 250.0`: Compressor's delay time to stop decreasing the volume after the it falls below the volume threshold level, in milliseconds. Value can range from 20 to 2000.
- `sidechain: StringName = &""`: Audio bus to use for the volume threshold detection.
- `threshold: float = 0.0`: The volume level above which compression is applied to the audio, in dB. Value can range from -60 to 0.
