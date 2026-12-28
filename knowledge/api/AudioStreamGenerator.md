# AudioStreamGenerator (Godot 4.8)

Inherits: `AudioStream`

An audio stream with utilities for procedural sound generation.

## Properties

- `buffer_length: float = 0.5`: The length of the buffer to generate (in seconds). Lower values result in less latency, but require the script to generate audio data faster, resulting in increased CPU usage and more risk for audio cracking if the CPU can't keep up.
- `mix_rate: float = 44100.0`: The sample rate to use (in Hz). Higher values are more demanding for the CPU to generate, but result in better quality.
- `mix_rate_mode: int = 2` *(since 4.4)*: Mixing rate mode. If set to `MIX_RATE_CUSTOM`, `mix_rate` is used, otherwise current `AudioServer` mixing rate is used.

## Constants

- `MIX_RATE_OUTPUT = 0 [AudioStreamGeneratorMixRate]` *(since 4.4)*: Current `AudioServer` output mixing rate.
- `MIX_RATE_INPUT = 1 [AudioStreamGeneratorMixRate]` *(since 4.4)*: Current `AudioServer` input mixing rate.
- `MIX_RATE_CUSTOM = 2 [AudioStreamGeneratorMixRate]` *(since 4.4)*: Custom mixing rate, specified by `mix_rate`.
- `MIX_RATE_MAX = 3 [AudioStreamGeneratorMixRate]` *(since 4.4)*: Maximum value for the mixing rate mode enum.
