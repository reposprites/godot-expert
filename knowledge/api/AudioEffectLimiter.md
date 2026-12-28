# AudioEffectLimiter (Godot 4.8)

Inherits: `AudioEffect`
**Deprecated**: Use `AudioEffectHardLimiter` instead.

Adds a soft-clip limiter audio effect to an audio bus.

## Properties

- `ceiling_db: float = -0.1`: The waveform's maximum allowed value, in dB. Value can range from -20 to -0.1.
- `soft_clip_db: float = 2.0`: Modifies the volume of the limited waves, in dB. Value can range from 0 to 6.
- `soft_clip_ratio: float = 10.0`: This property has no effect on the audio. Use `AudioEffectHardLimiter` instead, as this Limiter effect is deprecated.
- `threshold_db: float = 0.0`: The volume threshold level from which the limiter begins to be active, in dB. Value can range from -30 to 0.
