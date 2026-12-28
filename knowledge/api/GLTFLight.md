# GLTFLight (Godot 4.8)

Inherits: `Resource`

Represents a glTF light.

## Properties

- `color: Color = Color(1, 1, 1, 1)`: The `Color` of the light in linear space. Defaults to white. A black color causes the light to have no effect.
- `inner_cone_angle: float = 0.0`: The inner angle of the cone in a spotlight. Must be less than or equal to the outer cone angle.
- `intensity: float = 1.0`: The intensity of the light. This is expressed in candelas (lumens per steradian) for point and spot lights, and lux (lumens per m²) for directional lights. When creating a Godot light, this value is converted to a unitless multiplier.
- `light_type: String = ""`: The type of the light. The values accepted by Godot are "point", "spot", and "directional", which correspond to Godot's `OmniLight3D`, `SpotLight3D`, and `DirectionalLight3D` respectively.
- `outer_cone_angle: float = 0.7853982`: The outer angle of the cone in a spotlight. Must be greater than or equal to the inner angle.
- `range: float = inf`: The range of the light, beyond which the light has no effect. glTF lights with no range defined behave like physical lights (which have infinite range). When creating a Godot light, the range is clamped to `4096.0`.

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFLight static`: Creates a new GLTFLight instance by parsing the given `Dictionary`.
- `from_node(light_node: Light3D) -> GLTFLight static`: Create a new GLTFLight instance from the given Godot `Light3D` node.
- `get_additional_data(extension_name: StringName) -> Variant` *(since 4.3)*
- `set_additional_data(extension_name: StringName, additional_data: Variant) -> void` *(since 4.3)*
- `to_dictionary() -> Dictionary const`: Serializes this GLTFLight instance into a `Dictionary`.
- `to_node() -> Light3D const`: Converts this GLTFLight instance into a Godot `Light3D` node.
