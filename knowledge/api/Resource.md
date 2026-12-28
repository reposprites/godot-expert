# Resource (Godot 4.8)

Inherits: `RefCounted`

Base class for serializable objects.

## Properties

- `resource_local_to_scene: bool = false`: If `true`, the resource is duplicated for each instance of all scenes using it. At run-time, the resource can be modified in one scene without affecting other instances (see `PackedScene.instantiate`).
- `resource_name: String = ""`: An optional name for this resource. When defined, its value is displayed to represent the resource in the Inspector dock. For built-in scripts, the name is displayed as part of the tab name in the script editor.
- `resource_path: String = ""`: The unique path to this resource. If it has been saved to disk, the value will be its filepath. If the resource is exclusively contained within a scene, the value will be the `PackedScene`'s filepath, followed by a unique identifier.
- `resource_scene_unique_id: String` *(since 4.3)*: A unique identifier relative to this resource's scene. If left empty, the ID is automatically generated when this resource is saved inside a `PackedScene`. If the resource is not inside a scene, this property is empty by default.

## Methods

- `_get_rid() -> RID virtual const`: Override this method to return a custom `RID` when `get_rid` is called.
- `_reset_state() -> void virtual` *(since 4.4)*: For resources that store state in non-exported properties, such as via `Object._validate_property` or `Object._get_property_list`, this method must be implemented to clear them.
- `_set_path_cache(path: String) -> void virtual const` *(since 4.4)*: Override this method to execute additional logic after `set_path_cache` is called on this object.
- `_setup_local_to_scene() -> void virtual` *(since 4.2)*: Override this method to customize the newly duplicated resource created from `PackedScene.instantiate`, if the original's `resource_local_to_scene` is set to `true`.
- `copy_from_resource(resource: Resource) -> int` *(since 4.7)*: Copies the data from `resource` into this resource. Both resources must share the same class.
- `duplicate(deep: bool = false) -> Resource const`: Duplicates this resource, returning a new resource with its `export`ed or `PROPERTY_USAGE_STORAGE` properties copied from the original.
- `duplicate_deep(deep_subresources_mode: int = 1) -> Resource const` *(since 4.5)*: Duplicates this resource, deeply, like `duplicate` when passing `true`, with extra control over how subresources are handled.
- `emit_changed() -> void`: Emits the `changed` signal. This method is called automatically for some built-in resources.
- `generate_scene_unique_id() -> String static` *(since 4.3)*: Generates a unique identifier for a resource to be contained inside a `PackedScene`, based on the current date, time, and a random value. The returned string is only composed of letters (`a` to `y`) and numbers (`0` to `8`). See also `resource_scene_unique_id`.
- `get_id_for_path(path: String) -> String const` *(since 4.4)*: From the internal cache for scene-unique IDs, returns the ID of this resource for the scene at `path`. If there is no entry, an empty string is returned. Useful to keep scene-unique IDs the same when implementing a VCS-friendly custom resource format by extending `ResourceFormatLoader` and `ResourceFormatSaver`.
- `get_local_scene() -> Node const`: If `resource_local_to_scene` is set to `true` and the resource has been loaded from a `PackedScene` instantiation, returns the root `Node` of the scene where this resource is used. Otherwise, returns `null`.
- `get_rid() -> RID const`: Returns the `RID` of this resource (or an empty RID). Many resources (such as `Texture2D`, `Mesh`, and so on) are high-level abstractions of resources stored in a specialized server (`DisplayServer`, `RenderingServer`, etc.), so this function will return the original `RID`.
- `is_built_in() -> bool const` *(since 4.4)*: Returns `true` if the resource is saved on disk as a part of another resource's file.
- `reset_state() -> void` *(since 4.4)*: Makes the resource clear its non-exported properties. See also `_reset_state`. Useful when implementing a custom resource format by extending `ResourceFormatLoader` and `ResourceFormatSaver`.
- `set_id_for_path(path: String, id: String) -> void` *(since 4.4)*: In the internal cache for scene-unique IDs, sets the ID of this resource to `id` for the scene at `path`. If `id` is empty, the cache entry for `path` is cleared. Useful to keep scene-unique IDs the same when implementing a VCS-friendly custom resource format by extending `ResourceFormatLoader` and `ResourceFormatSaver`.
- `set_path_cache(path: String) -> void` *(since 4.4)*: Sets the resource's path to `path` without involving the resource cache. Useful for handling `ResourceFormatLoader.CacheMode` values when implementing a custom resource format by extending `ResourceFormatLoader` and `ResourceFormatSaver`.
- `setup_local_to_scene() -> void` **deprecated** This method should only be called internally.: Calls `_setup_local_to_scene`. If `resource_local_to_scene` is set to `true`, this method is automatically called from `PackedScene.instantiate` by the newly duplicated resource within the scene instance.
- `take_over_path(path: String) -> void`: Sets the `resource_path` to `path`, potentially overriding an existing cache entry for this path. Further attempts to load an overridden resource by path will instead return this resource.

## Signals

- `changed()`: Emitted when the resource changes, usually when one of its properties is modified. See also `emit_changed`.
- `setup_local_to_scene_requested()` **deprecated** This signal is only emitted when the resource is created. Override `_setup_local_to_scene` instead.: Emitted by a newly duplicated resource with `resource_local_to_scene` set to `true`.

## Constants

- `DEEP_DUPLICATE_NONE = 0 [DeepDuplicateMode]` *(since 4.5)*: No subresources at all are duplicated. This is useful even in a deep duplication to have all the arrays and dictionaries duplicated but still pointing to the original resources.
- `DEEP_DUPLICATE_INTERNAL = 1 [DeepDuplicateMode]` *(since 4.5)*: Only subresources without a path or with a scene-local path will be duplicated.
- `DEEP_DUPLICATE_ALL = 2 [DeepDuplicateMode]` *(since 4.5)*: Every subresource found will be duplicated, even if it has a non-local path. In other words, even potentially big resources stored separately will be duplicated.
