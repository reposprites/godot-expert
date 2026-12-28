# AudioEffectCapture (Godot 4.8)

Inherits: `AudioEffect`

Exposes audio samples from an audio bus in real-time, such that it can be accessed as data.

## Properties

- `buffer_length: float = 0.1`: Length of the internal ring buffer, in seconds. Higher values keep data around for longer, but require more memory. Value can range from 0.01 to 10.

## Methods

- `can_get_buffer(frames: int) -> bool const`: Returns `true` if at least `frames` samples are available to read in the internal ring buffer.
- `clear_buffer() -> void`: Clears the internal ring buffer.
- `get_buffer(frames: int) -> PackedVector2Array`: Gets the next `frames` samples from the internal ring buffer.
- `get_buffer_length_frames() -> int const`: Returns the total size of the internal ring buffer in number of samples.
- `get_discarded_frames() -> int const`: Returns the number of samples discarded from the audio bus due to full buffer.
- `get_frames_available() -> int const`: Returns the number of samples available to read using `get_buffer`.
- `get_pushed_frames() -> int const`: Returns the number of samples inserted from the audio bus.
