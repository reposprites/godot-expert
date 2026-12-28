# Light2D (Godot 4.8)

Inherits: `Node2D`

Casts light in a 2D environment.

## Properties

- `blend_mode: int = 0`: The Light2D's blend mode.
- `color: Color = Color(1, 1, 1, 1)`: The Light2D's `Color`.
- `editor_only: bool = false`: If `true`, Light2D will only appear when editing the scene.
- `enabled: bool = true`: If `true`, Light2D will emit light.
- `energy: float = 1.0`: The Light2D's energy value. The larger the value, the stronger the light.
- `range_item_cull_mask: int = 1`: The layer mask. Only objects with a matching `CanvasItem.light_mask` will be affected by the Light2D. See also `shadow_item_cull_mask`, which affects which objects can cast shadows.
- `range_layer_max: int = 0`: Maximum layer value of objects that are affected by the Light2D.
- `range_layer_min: int = 0`: Minimum layer value of objects that are affected by the Light2D.
- `range_z_max: int = 1024`: Maximum `z` value of objects that are affected by the Light2D.
- `range_z_min: int = -1024`: Minimum `z` value of objects that are affected by the Light2D.
- `shadow_color: Color = Color(0, 0, 0, 0)`: `Color` of shadows cast by the Light2D.
- `shadow_enabled: bool = false`: If `true`, the Light2D will cast shadows.
- `shadow_filter: int = 0`: Shadow filter type.
- `shadow_filter_smooth: float = 0.0`: Smoothing value for shadows. Higher values will result in softer shadows, at the cost of visible streaks that can appear in shadow rendering. `shadow_filter_smooth` only has an effect if `shadow_filter` is `SHADOW_FILTER_PCF5` or `SHADOW_FILTER_PCF13`.
- `shadow_item_cull_mask: int = 1`: The shadow mask. Used with `LightOccluder2D` to cast shadows. Only occluders with a matching `CanvasItem.light_mask` will cast shadows. See also `range_item_cull_mask`, which affects which objects can `receive` the light.

## Methods

- `get_height() -> float const`: Returns the light's height, which is used in 2D normal mapping. See `PointLight2D.height` and `DirectionalLight2D.height`.
- `set_height(height: float) -> void`: Sets the light's height, which is used in 2D normal mapping. See `PointLight2D.height` and `DirectionalLight2D.height`.

## Constants

- `SHADOW_FILTER_NONE = 0 [ShadowFilter]`: No filter applies to the shadow map. This provides hard shadow edges and is the fastest to render. See `shadow_filter`.
- `SHADOW_FILTER_PCF5 = 1 [ShadowFilter]`: Percentage closer filtering (5 samples) applies to the shadow map. This is slower compared to hard shadow rendering. See `shadow_filter`.
- `SHADOW_FILTER_PCF13 = 2 [ShadowFilter]`: Percentage closer filtering (13 samples) applies to the shadow map. This is the slowest shadow filtering mode, and should be used sparingly. See `shadow_filter`.
- `BLEND_MODE_ADD = 0 [BlendMode]`: Adds the value of pixels corresponding to the Light2D to the values of pixels under it. This is the common behavior of a light.
- `BLEND_MODE_SUB = 1 [BlendMode]`: Subtracts the value of pixels corresponding to the Light2D to the values of pixels under it, resulting in inversed light effect.
- `BLEND_MODE_MIX = 2 [BlendMode]`: Mix the value of pixels corresponding to the Light2D to the values of pixels under it by linear interpolation.
