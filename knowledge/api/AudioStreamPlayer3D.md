# AudioStreamPlayer3D (Godot 4.8)

Inherits: `Node3D`

Plays positional sound in 3D space.

## Properties

- `area_mask: int = 0`: Determines which `Area3D` layers affect the sound for reverb and audio bus effects. Areas can be used to redirect `AudioStream`s so that they play in a certain audio bus. An example of how you might use this is making a "water" area so that sounds played in the water are redirected through an audio bus to make them sound like they are being played underwater.
- `attenuation_filter_cutoff_hz: float = 5000.0`: The cutoff frequency of the attenuation low-pass filter, in Hz. A sound above this frequency is attenuated more than a sound below this frequency. To disable this effect, set this to `20500` as this frequency is above the human hearing limit.
- `attenuation_filter_db: float = -24.0`: Amount how much the filter affects the loudness, in decibels.
- `attenuation_model: int = 0`: Decides if audio should get quieter with distance linearly, quadratically, logarithmically, or not be affected by distance, effectively disabling attenuation.
- `autoplay: bool = false`: If `true`, audio plays when the AudioStreamPlayer3D node is added to scene tree.
- `bus: StringName = &"Master"`: The bus on which this audio is playing.
- `doppler_tracking: int = 0`: Decides in which step the Doppler effect should be calculated.
- `emission_angle_degrees: float = 45.0`: The angle in which the audio reaches a listener unattenuated.
- `emission_angle_enabled: bool = false`: If `true`, the audio should be attenuated according to the direction of the sound.
- `emission_angle_filter_attenuation_db: float = -12.0`: Attenuation factor used if listener is outside of `emission_angle_degrees` and `emission_angle_enabled` is set, in decibels.
- `max_db: float = 3.0`: Sets the absolute maximum of the sound level, in decibels.
- `max_distance: float = 0.0`: The distance past which the sound can no longer be heard at all. Only has an effect if set to a value greater than `0.0`. `max_distance` works in tandem with `unit_size`. However, unlike `unit_size` whose behavior depends on the `attenuation_model`, `max_distance` always works in a linear fashion. This can be used to prevent the `AudioStreamPlayer3D` from requiring audio mixing when the listener is far away, which saves CPU resources.
- `max_polyphony: int = 1`: The maximum number of sounds this node can play at the same time. Playing additional sounds after this value is reached will cut off the oldest sounds.
- `panning_strength: float = 1.0`: Scales the panning strength for this node by multiplying the base `ProjectSettings.audio/general/3d_panning_strength` by this factor. If the product is `0.0` then stereo panning is disabled and the volume is the same for all channels. If the product is `1.0` then one of the channels will be muted when the sound is located exactly to the left (or right) of the listener.
- `pitch_scale: float = 1.0`: The pitch and the tempo of the audio, as a multiplier of the audio sample's sample rate.
- `playback_type: int = 0` *(since 4.3)*: The playback type of the stream player. If set other than to the default value, it will force that playback type.
- `playing: bool = false`: If `true`, audio is playing or is queued to be played (see `play`).
- `stream: AudioStream`: The `AudioStream` resource to be played.
- `stream_paused: bool = false`: If `true`, the playback is paused. You can resume it by setting `stream_paused` to `false`.
- `unit_size: float = 10.0`: The factor for the attenuation effect. Higher values make the sound audible over a larger distance.
- `volume_db: float = 0.0`: The base sound level before attenuation, in decibels.
- `volume_linear: float` *(since 4.4)*: The base sound level before attenuation, as a linear value.

## Methods

- `get_playback_position() -> float`: Returns the position in the `AudioStream`.
- `get_stream_playback() -> AudioStreamPlayback`: Returns the `AudioStreamPlayback` object associated with this `AudioStreamPlayer3D`.
- `has_stream_playback() -> bool`: Returns whether the `AudioStreamPlayer` can return the `AudioStreamPlayback` object or not.
- `play(from_position: float = 0.0) -> void`: Queues the audio to play on the next physics frame, from the given position `from_position`, in seconds.
- `seek(to_position: float) -> void`: Sets the position from which audio will be played, in seconds.
- `stop() -> void`: Stops the audio.

## Signals

- `finished()`: Emitted when the audio stops playing.

## Constants

- `ATTENUATION_INVERSE_DISTANCE = 0 [AttenuationModel]`: Attenuation of loudness according to linear distance.
- `ATTENUATION_INVERSE_SQUARE_DISTANCE = 1 [AttenuationModel]`: Attenuation of loudness according to squared distance.
- `ATTENUATION_LOGARITHMIC = 2 [AttenuationModel]`: Attenuation of loudness according to logarithmic distance.
- `ATTENUATION_DISABLED = 3 [AttenuationModel]`: No attenuation of loudness according to distance. The sound will still be heard positionally, unlike an `AudioStreamPlayer`. `ATTENUATION_DISABLED` can be combined with a `max_distance` value greater than `0.0` to achieve linear attenuation clamped to a sphere of a defined size.
- `DOPPLER_TRACKING_DISABLED = 0 [DopplerTracking]`: Disables doppler tracking.
- `DOPPLER_TRACKING_IDLE_STEP = 1 [DopplerTracking]`: Executes doppler tracking during process frames (see `Node.NOTIFICATION_INTERNAL_PROCESS`).
- `DOPPLER_TRACKING_PHYSICS_STEP = 2 [DopplerTracking]`: Executes doppler tracking during physics frames (see `Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS`).
