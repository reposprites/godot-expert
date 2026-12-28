# AudioEffectHardLimiter (Godot 4.8)

Inherits: `AudioEffect`
New in 4.3

Adds a limiter audio effect to an audio bus.

## Properties

- `ceiling_db: float = -0.3`: The waveform's maximum allowed value, in dB. This value can range from -24 to 0.
- `pre_gain_db: float = 0.0`: Gain before limiting, in dB. Value can range from -24 to 24.
- `release: float = 0.1`: Time it takes in seconds for the gain reduction to fully release. Value can range from 0.01 to 3.
