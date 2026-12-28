# AudioEffectSpectrumAnalyzer (Godot 4.8)

Inherits: `AudioEffect`

Creates an `AudioEffectInstance` which performs frequency analysis and exposes results to be accessed in real-time.

## Properties

- `buffer_length: float = 2.0`: The length of the buffer to keep, in seconds. Higher values keep data around for longer, but require more memory. Value can range from 0.1 to 4.
- `fft_size: int = 2`: The size of the `Fast Fourier transform` buffer. Higher values smooth out the spectrum analysis over time, but have greater latency. The effects of this higher latency are especially noticeable with sudden amplitude changes.

## Constants

- `FFT_SIZE_256 = 0 [FFTSize]`: Use a buffer of 256 samples for the Fast Fourier transform. Lowest latency, but least stable over time.
- `FFT_SIZE_512 = 1 [FFTSize]`: Use a buffer of 512 samples for the Fast Fourier transform. Low latency, but less stable over time.
- `FFT_SIZE_1024 = 2 [FFTSize]`: Use a buffer of 1024 samples for the Fast Fourier transform. This is a compromise between latency and stability over time.
- `FFT_SIZE_2048 = 3 [FFTSize]`: Use a buffer of 2048 samples for the Fast Fourier transform. High latency, but stable over time.
- `FFT_SIZE_4096 = 4 [FFTSize]`: Use a buffer of 4096 samples for the Fast Fourier transform. Highest latency, but most stable over time.
- `FFT_SIZE_MAX = 5 [FFTSize]`: Represents the size of the `FFTSize` enum.

## Removed (do NOT use, old AI training data may still suggest these)

- `tap_back_pos: float = 0.01` (last seen in 4.6)
