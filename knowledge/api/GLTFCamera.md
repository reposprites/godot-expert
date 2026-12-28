# GLTFCamera (Godot 4.8)

Inherits: `Resource`

Represents a glTF camera.

## Properties

- `depth_far: float = 4000.0`: The distance to the far culling boundary for this camera relative to its local Z axis, in meters. This maps to glTF's `zfar` property.
- `depth_near: float = 0.05`: The distance to the near culling boundary for this camera relative to its local Z axis, in meters. This maps to glTF's `znear` property.
- `fov: float = 1.3089969`: The FOV of the camera. This class and glTF define the camera FOV in radians, while Godot uses degrees. This maps to glTF's `yfov` property. This value is only used for perspective cameras, when `perspective` is `true`.
- `perspective: bool = true`: If `true`, the camera is in perspective mode. Otherwise, the camera is in orthographic/orthogonal mode. This maps to glTF's camera `type` property. See `Camera3D.projection` and the glTF spec for more information.
- `size_mag: float = 0.5`: The size of the camera. This class and glTF define the camera size magnitude as a radius in meters, while Godot defines it as a diameter in meters. This maps to glTF's `ymag` property. This value is only used for orthographic/orthogonal cameras, when `perspective` is `false`.

## Methods

- `from_dictionary(dictionary: Dictionary) -> GLTFCamera static`: Creates a new GLTFCamera instance by parsing the given `Dictionary`.
- `from_node(camera_node: Camera3D) -> GLTFCamera static`: Create a new GLTFCamera instance from the given Godot `Camera3D` node.
- `to_dictionary() -> Dictionary const`: Serializes this GLTFCamera instance into a `Dictionary`.
- `to_node() -> Camera3D const`: Converts this GLTFCamera instance into a Godot `Camera3D` node.
