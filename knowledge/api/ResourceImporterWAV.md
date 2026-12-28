# ResourceImporterWAV (Godot 4.8)

Inherits: `ResourceImporter`
New in 4.2

Imports a WAV audio file for playback.

## Properties

- `compress/mode: int = 2`: The compression mode to use on import.
- `edit/loop_begin: int = 0`: The begin loop point to use when `edit/loop_mode` is `Forward`, `Ping-Pong`, or `Backward`. This is set in samples after the beginning of the audio file.
- `edit/loop_end: int = -1`: The end loop point to use when `edit/loop_mode` is `Forward`, `Ping-Pong`, or `Backward`. This is set in samples after the beginning of the audio file. A value of `-1` uses the end of the audio file as the end loop point.
- `edit/loop_mode: int = 0`: Controls how audio should loop.
- `edit/normalize: bool = false`: If `true`, normalize the audio volume so that its peak volume is equal to 0 dB. When enabled, normalization will make audio sound louder depending on its original peak volume.
- `edit/trim: bool = false`: If `true`, automatically trim the beginning and end of the audio if it's lower than -50 dB after normalization (see `edit/normalize`). This prevents having files with silence at the beginning or end, which increases their size unnecessarily and adds latency to the moment they are played back. A fade-in/fade-out period of 500 samples is also used during trimming to avoid audible pops.
- `force/8_bit: bool = false`: If `true`, forces the imported audio to use 8-bit quantization if the source file is 16-bit or higher.
- `force/max_rate: bool = false`: If set to a value greater than `0`, forces the audio's sample rate to be reduced to a value lower than or equal to the value specified in `force/max_rate_hz`.
- `force/max_rate_hz: float = 44100`: The frequency to limit the imported audio sample to (in Hz). Only effective if `force/max_rate` is `true`.
- `force/mono: bool = false`: If `true`, forces the imported audio to be mono if the source file is stereo. This decreases the file size by 50% by merging the two channels into one.
