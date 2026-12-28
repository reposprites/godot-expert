# NavigationMeshGenerator (Godot 4.8)

Inherits: `Object`
**Deprecated**: 

Helper class for creating and clearing navigation meshes.

## Methods

- `bake(navigation_mesh: NavigationMesh, root_node: Node) -> void` **deprecated** This method is deprecated due to core threading changes. To upgrade existing code, first create a `NavigationMeshSourceGeometryData3D` resource. Use this resource with `parse_source_geometry_data` to parse the `SceneTree` for nodes that should contribute to the navigation mesh baking. The `SceneTree` parsing needs to happen on the main thread. After the parsing is finished use the resource with `bake_from_source_geometry_data` to bake a navigation mesh.: Bakes the `navigation_mesh` with source geometry collected starting from the `root_node`.
- `bake_from_source_geometry_data(navigation_mesh: NavigationMesh, source_geometry_data: NavigationMeshSourceGeometryData3D, callback: Callable = Callable()) -> void` *(since 4.1)*: Bakes the provided `navigation_mesh` with the data from the provided `source_geometry_data`. After the process is finished the optional `callback` will be called.
- `clear(navigation_mesh: NavigationMesh) -> void`: Removes all polygons and vertices from the provided `navigation_mesh` resource.
- `parse_source_geometry_data(navigation_mesh: NavigationMesh, source_geometry_data: NavigationMeshSourceGeometryData3D, root_node: Node, callback: Callable = Callable()) -> void` *(since 4.1)*: Parses the `SceneTree` for source geometry according to the properties of `navigation_mesh`. Updates the provided `source_geometry_data` resource with the resulting data. The resource can then be used to bake a navigation mesh with `bake_from_source_geometry_data`. After the process is finished the optional `callback` will be called.
