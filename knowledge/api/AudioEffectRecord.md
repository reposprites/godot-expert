# AudioEffectRecord (Godot 4.8)

Inherits: `AudioEffect`

Audio effect used for recording the sound from an audio bus.

## Properties

- `format: int = 1`: Specifies the format in which the sample will be recorded.

## Methods

- `get_recording() -> AudioStreamWAV const`: Returns the recorded sample.
- `is_recording_active() -> bool const`: Returns whether the recording is active or not.
- `set_recording_active(record: bool) -> void`: If `true`, the sound will be recorded. Note that restarting the recording will remove the previously recorded sample.
