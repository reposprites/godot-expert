# AudioEffectReverb (Godot 4.8)

Inherits: `AudioEffect`

Adds a reverberation audio effect to an audio bus.

## Properties

- `damping: float = 0.5`: Defines how reflective the imaginary room's walls are. The more reflective, the more high frequency content the reverb has. Value can range from 0 to 1.
- `dry: float = 1.0`: The volume ratio of the original audio. At 0, only the modified audio is outputted. Value can range from 0 to 1.
- `hipass: float = 0.0`: High-pass filter allows frequencies higher than a certain cutoff threshold and attenuates frequencies lower than the cutoff threshold. Value can range from 0 to 1.
- `predelay_feedback: float = 0.4`: Gain of early reflection copies. At higher values, early reflection copies are louder and ring out for longer. Value can range from 0 to 1.
- `predelay_msec: float = 150.0`: Time between the original audio and the early reflections of the reverb signal, in milliseconds. Value can range from 20 to 500.
- `room_size: float = 0.8`: Dimensions of simulated room. Bigger means more echoes. Value can range from 0 to 1.
- `spread: float = 1.0`: Widens or narrows the stereo image of the reverb tail. At 1, it fully widens. Value can range from 0 to 1.
- `wet: float = 0.5`: The volume ratio of the modified audio. At 0, only the original audio is outputted. Value can range from 0 to 1.
