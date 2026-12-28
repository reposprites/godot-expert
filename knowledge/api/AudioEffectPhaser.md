# AudioEffectPhaser (Godot 4.8)

Inherits: `AudioEffect`

Adds a phaser audio effect to an audio bus.

## Properties

- `depth: float = 1.0`: Intensity of the effect. Value can range from 0.1 to 4.0.
- `feedback: float = 0.7`: The volume ratio of the filtered audio that is fed back to the all-pass filters. The higher the value, the sharper and louder the peak filters created by the effect. Value can range from 0.1 to 0.9.
- `range_max_hz: float = 1600.0`: Determines the maximum frequency affected by the low-frequency oscillator modulations, in Hz. Value can range from 10 to 10000.
- `range_min_hz: float = 440.0`: Determines the minimum frequency affected by the low-frequency oscillator modulations, in Hz. Value can range from 10 to 10000.
- `rate_hz: float = 0.5`: Adjusts the rate in Hz at which the effect sweeps up and down across the frequency range. Value can range from 0.01 to 20.
