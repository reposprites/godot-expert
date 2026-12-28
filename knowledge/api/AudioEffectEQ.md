# AudioEffectEQ (Godot 4.8)

Inherits: `AudioEffect`

Base class for audio equalizers (EQ). Gives you control over frequencies.

## Methods

- `get_band_count() -> int const`: Returns the number of bands of the equalizer.
- `get_band_gain_db(band_idx: int) -> float const`: Returns the band's gain at the specified index, in dB.
- `set_band_gain_db(band_idx: int, volume_db: float) -> void`: Sets band's gain at the specified index, in dB.
