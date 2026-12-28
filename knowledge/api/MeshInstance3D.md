# MeshInstance3D (Godot 4.8)

Inherits: `GeometryInstance3D`

Node that instances meshes into a scenario.

## Properties

- `mesh: Mesh`: The `Mesh` resource for the instance.
- `skeleton: NodePath = NodePath("")`: `NodePath` to the `Skeleton3D` associated with the instance.
- `skin: Skin`: The `Skin` to be used by this instance.

## Methods

- `bake_mesh_from_current_blend_shape_mix(existing: ArrayMesh = null) -> ArrayMesh` *(since 4.3)*: Takes a snapshot from the current `ArrayMesh` with all blend shapes applied according to their current weights and bakes it to the provided `existing` mesh. If no `existing` mesh is provided a new `ArrayMesh` is created, baked and returned. Mesh surface materials are not copied.
- `bake_mesh_from_current_skeleton_pose(existing: ArrayMesh = null) -> ArrayMesh` *(since 4.4)*: Takes a snapshot of the current animated skeleton pose of the skinned mesh and bakes it to the provided `existing` mesh. If no `existing` mesh is provided a new `ArrayMesh` is created, baked, and returned. Requires a skeleton with a registered skin to work. Blendshapes are ignored. Mesh surface materials are not copied.
- `create_convex_collision(clean: bool = true, simplify: bool = false) -> void`: This helper creates a `StaticBody3D` child node with a `ConvexPolygonShape3D` collision shape calculated from the mesh geometry. It's mainly used for testing.
- `create_debug_tangents() -> void`: This helper creates a `MeshInstance3D` child node with gizmos at every vertex calculated from the mesh geometry. It's mainly used for testing.
- `create_multiple_convex_collisions(settings: MeshConvexDecompositionSettings = null) -> void`: This helper creates a `StaticBody3D` child node with multiple `ConvexPolygonShape3D` collision shapes calculated from the mesh geometry via convex decomposition. The convex decomposition operation can be controlled with parameters from the optional `settings`.
- `create_trimesh_collision() -> void`: This helper creates a `StaticBody3D` child node with a `ConcavePolygonShape3D` collision shape calculated from the mesh geometry. It's mainly used for testing.
- `find_blend_shape_by_name(name: StringName) -> int`: Returns the index of the blend shape with the given `name`. Returns `-1` if no blend shape with this name exists, including when `mesh` is `null`.
- `get_active_material(surface: int) -> Material const`: Returns the `Material` that will be used by the `Mesh` when drawing. This can return the `GeometryInstance3D.material_override`, the surface override `Material` defined in this `MeshInstance3D`, or the surface `Material` defined in the `mesh`. For example, if `GeometryInstance3D.material_override` is used, all surfaces will return the override material.
- `get_blend_shape_count() -> int const`: Returns the number of blend shapes available. Produces an error if `mesh` is `null`.
- `get_blend_shape_value(blend_shape_idx: int) -> float const`: Returns the value of the blend shape at the given `blend_shape_idx`. Returns `0.0` and produces an error if `mesh` is `null` or doesn't have a blend shape at that index.
- `get_skin_reference() -> SkinReference const` *(since 4.3)*: Returns the internal `SkinReference` containing the skeleton's `RID` attached to this RID. See also `Resource.get_rid`, `SkinReference.get_skeleton`, and `RenderingServer.instance_attach_skeleton`.
- `get_surface_override_material(surface: int) -> Material const`: Returns the override `Material` for the specified `surface` of the `Mesh` resource. See also `get_surface_override_material_count`.
- `get_surface_override_material_count() -> int const`: Returns the number of surface override materials. This is equivalent to `Mesh.get_surface_count`. See also `get_surface_override_material`.
- `set_blend_shape_value(blend_shape_idx: int, value: float) -> void`: Sets the value of the blend shape at `blend_shape_idx` to `value`. Produces an error if `mesh` is `null` or doesn't have a blend shape at that index.
- `set_surface_override_material(surface: int, material: Material) -> void`: Sets the override `material` for the specified `surface` of the `Mesh` resource. This material is associated with this `MeshInstance3D` rather than with `mesh`.
