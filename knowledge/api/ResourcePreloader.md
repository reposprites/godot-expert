# ResourcePreloader (Godot 4.8)

Inherits: `Node`

A node used to preload sub-resources inside a scene.

## Methods

- `add_resource(name: StringName, resource: Resource) -> void`: Adds a resource to the preloader with the given `name`. If a resource with the given `name` already exists, the new resource will be renamed to "`name` N" where N is an incrementing number starting from 2.
- `get_resource(name: StringName) -> Resource const`: Returns the resource associated to `name`.
- `get_resource_list() -> PackedStringArray const`: Returns the list of resources inside the preloader.
- `has_resource(name: StringName) -> bool const`: Returns `true` if the preloader contains a resource associated to `name`.
- `remove_resource(name: StringName) -> void`: Removes the resource associated to `name` from the preloader.
- `rename_resource(name: StringName, newname: StringName) -> void`: Renames a resource inside the preloader from `name` to `newname`.
