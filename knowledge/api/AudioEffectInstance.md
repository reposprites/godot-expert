# AudioEffectInstance (Godot 4.8)

Inherits: `RefCounted`

Manipulates the audio it receives for a given effect.

## Methods

- `_process(src_buffer: const AudioFrame*, r_dst_buffer: AudioFrame*, frame_count: int) -> void virtual required`: Called by the `AudioServer` to process this effect. When `_process_silence` is not overridden or it returns `false`, this method is called only when the bus is active.
- `_process_silence() -> bool virtual const`: Override this method to customize the processing behavior of this effect instance.
