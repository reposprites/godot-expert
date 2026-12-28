# AudioEffectDistortion (Godot 4.8)

Inherits: `AudioEffect`

Adds a distortion audio effect to an audio bus.

## Properties

- `drive: float = 0.0`: Distortion intensity. Controls how much of the input audio is affected by the distortion curve by moving from a linear function to a nonlinear one. Value can range from 0 to 1.
- `keep_hf_hz: float = 16000.0`: High-pass filter, in Hz. Frequencies higher than this value will not be affected by the distortion. Value can range from 1 to 20000.
- `mode: int = 0`: Distortion type. Changes the nonlinear function used to distort the waveform. See `Mode`.
- `post_gain: float = 0.0`: Gain after the effect, in dB. Value can range from -80 to 24.
- `pre_gain: float = 0.0`: Gain before the effect, in dB. Value can range from -60 to 60.

## Constants

- `MODE_CLIP = 0 [Mode]`: Flattens the waveform at 0 dB in a sharp manner. `drive` increases amplitude of samples exponentially. This mode functions as a hard clipper if `drive` is set to 0, and is the only mode that clips audio signals at 0 dB.
- `MODE_ATAN = 1 [Mode]`: Flattens the waveform in a smooth manner, following an arctangent curve. The audio decreases in volume, before flattening peaks to `PI * 4.0` (linear value), if it was normalized beforehand.
- `MODE_LOFI = 2 [Mode]`: Decreases audio bit depth to achieve a low-resolution audio signal, going from 16-bit to 2-bit. Can be used to emulate the sound of early digital audio devices.
- `MODE_OVERDRIVE = 3 [Mode]`: Emulates the warm distortion produced by a field effect transistor, which is commonly used in solid-state musical instrument amplifiers. `drive` has no effect in this mode.
- `MODE_WAVESHAPE = 4 [Mode]`: Flattens the waveform in a smooth manner, until it reaches a sharp peak at `drive = 1`, following a generic absolute sigmoid function.
