# PhysicalSkyMaterial (Godot 4.8)

Inherits: `Material`

A material that defines a sky for a `Sky` resource by a set of physical properties.

## Properties

- `energy_multiplier: float = 1.0`: The sky's overall brightness multiplier. Higher values result in a brighter sky.
- `ground_color: Color = Color(0.1, 0.07, 0.034, 1)`: Modulates the `Color` on the bottom half of the sky to represent the ground.
- `mie_coefficient: float = 0.005`: Controls the strength of `Mie scattering` for the sky. Mie scattering results from light colliding with larger particles (like water). On earth, Mie scattering results in a whitish color around the sun and horizon.
- `mie_color: Color = Color(0.69, 0.729, 0.812, 1)`: Controls the `Color` of the `Mie scattering` effect. While not physically accurate, this allows for the creation of alien-looking planets.
- `mie_eccentricity: float = 0.8`: Controls the direction of the `Mie scattering`. A value of `1` means that when light hits a particle it's passing through straight forward. A value of `-1` means that all light is scatter backwards.
- `night_sky: Texture2D`: `Texture2D` for the night sky. This is added to the sky, so if it is bright enough, it may be visible during the day.
- `rayleigh_coefficient: float = 2.0`: Controls the strength of the `Rayleigh scattering`. Rayleigh scattering results from light colliding with small particles. It is responsible for the blue color of the sky.
- `rayleigh_color: Color = Color(0.3, 0.405, 0.6, 1)`: Controls the `Color` of the `Rayleigh scattering`. While not physically accurate, this allows for the creation of alien-looking planets. For example, setting this to a red `Color` results in a Mars-looking atmosphere with a corresponding blue sunset.
- `sun_disk_scale: float = 1.0`: Sets the size of the sun disk. Default value is based on Sol's perceived size from Earth.
- `turbidity: float = 10.0`: Sets the thickness of the atmosphere. High turbidity creates a foggy-looking atmosphere, while a low turbidity results in a clearer atmosphere.
- `use_debanding: bool = true`: If `true`, enables debanding. Debanding adds a small amount of noise which helps reduce banding that appears from the smooth changes in color in the sky.
