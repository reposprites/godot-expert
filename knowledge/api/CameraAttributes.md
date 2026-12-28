# CameraAttributes (Godot 4.8)

Inherits: `Resource`

Parent class for camera settings.

## Properties

- `auto_exposure_enabled: bool = false`: If `true`, enables the tonemapping auto exposure mode of the scene renderer. If `true`, the renderer will automatically determine the exposure setting to adapt to the scene's illumination and the observed light.
- `auto_exposure_scale: float = 0.4`: The scale of the auto exposure effect. Affects the intensity of auto exposure.
- `auto_exposure_speed: float = 0.5`: The speed of the auto exposure effect. Affects the time needed for the camera to perform auto exposure.
- `exposure_multiplier: float = 1.0`: Multiplier for the exposure amount. A higher value results in a brighter image.
- `exposure_sensitivity: float = 100.0`: Sensitivity of camera sensors, measured in ISO. A higher sensitivity results in a brighter image.
