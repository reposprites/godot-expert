# PanoramaSkyMaterial (Godot 4.8)

Inherits: `Material`

A material that provides a special texture to a `Sky`, usually an HDR panorama.

## Properties

- `energy_multiplier: float = 1.0` *(since 4.3)*: The sky's overall brightness multiplier. Higher values result in a brighter sky.
- `filter: bool = true`: A boolean value to determine if the background texture should be filtered or not.
- `panorama: Texture2D`: `Texture2D` to be applied to the `PanoramaSkyMaterial`.
