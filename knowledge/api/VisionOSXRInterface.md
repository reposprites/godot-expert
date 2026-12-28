# VisionOSXRInterface (Godot 4.8)

Inherits: `XRInterface`
New in 4.8

visionOS XR implementation for rendering in immersive mode, hand tracking, and controller tracking.

## Properties

- `immersion_style: int = 0`: Immersion style of the immersive scene. Its initial value comes from the `EditorExportPlatformVisionOS.application/immersion_style` export setting.
- `persistent_system_overlays: int = 0`: Visibility of the system overlays, such as the Home indicator. Its initial value comes from the `ProjectSettings.xr/visionos/persistent_system_overlays` project setting. See `persistentSystemOverlays(_:)`.
- `upper_limb_visibility: int = 0`: Visibility of the user's upper limbs. Its initial value comes from the `ProjectSettings.xr/visionos/upper_limb_visibility` project setting. See `upperLimbVisibility(_:)`.
- `xr_play_area_mode: int = 3`

## Constants

- `IMMERSION_STYLE_FULL = 0 [ImmersionStyle]`: The rendered content replaces the passthrough view of the real environment.
- `IMMERSION_STYLE_MIXED = 1 [ImmersionStyle]`: The rendered content is displayed along with the passthrough view of the real environment.
- `IMMERSION_STYLE_PROGRESSIVE = 2 [ImmersionStyle]`: The rendered content is displayed in a portal whose immersion level the user controls with the Digital Crown.
- `VISIBILITY_AUTOMATIC = 0 [Visibility]`: The system decides whether the element is visible.
- `VISIBILITY_VISIBLE = 1 [Visibility]`: The element is visible.
- `VISIBILITY_HIDDEN = 2 [Visibility]`: The element is hidden.
