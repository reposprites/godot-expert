# AudioEffectSpectrumAnalyzerInstance (Godot 4.8)

Inherits: `AudioEffectInstance`

Queryable instance of an `AudioEffectSpectrumAnalyzer`.

## Methods

- `get_magnitude_for_frequency_range(from_hz: float, to_hz: float, mode: int = 1) -> Vector2 const`: Returns the magnitude of the frequencies from `from_hz` to `to_hz` in linear energy as a Vector2. The `x` component of the return value represents the left stereo channel, and `y` represents the right channel.

## Constants

- `MAGNITUDE_AVERAGE = 0 [MagnitudeMode]`: Use the average value across the frequency range as magnitude.
- `MAGNITUDE_MAX = 1 [MagnitudeMode]`: Use the maximum value of the frequency range as magnitude.
