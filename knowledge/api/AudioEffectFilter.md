# AudioEffectFilter (Godot 4.8)

Inherits: `AudioEffect`

Base class for filters. Use effects that inherit this class instead of using it directly.

## Properties

- `cutoff_hz: float = 2000.0`: Frequency threshold for the filter, in Hz. Value can range from 1 to 20500.
- `db: int = 0`: Steepness of the cutoff curve in dB per octave (twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`), also known as the "order" of the filter. Higher orders have a more aggressive cutoff.
- `gain: float = 1.0`: Gain of the frequencies affected by the filter. This property is only available for `AudioEffectLowShelfFilter` and `AudioEffectHighShelfFilter`. Value can range from 0 to 4.
- `resonance: float = 0.5`: Gain at or directly next to the `cutoff_hz` frequency threshold. Value can range from 0 to 1.

## Constants

- `FILTER_6DB = 0 [FilterDB]`: Cutting off at 6 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.
- `FILTER_12DB = 1 [FilterDB]`: Cutting off at 12 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.
- `FILTER_18DB = 2 [FilterDB]`: Cutting off at 18 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.
- `FILTER_24DB = 3 [FilterDB]`: Cutting off at 24 dB per octave. One octave is twice the frequency above `cutoff_hz`, or half the frequency below `cutoff_hz`.
