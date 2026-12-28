# ResourceSaver (Godot 4.8)

Inherits: `Object`

A singleton for saving `Resource`s to the filesystem.

## Methods

- `add_resource_format_saver(format_saver: ResourceFormatSaver, at_front: bool = false) -> void`: Registers a new `ResourceFormatSaver`. The ResourceSaver will use the ResourceFormatSaver as described in `save`.
- `get_recognized_extensions(type: Resource) -> PackedStringArray`: Returns the list of extensions available for saving a resource of a given type.
- `get_resource_id_for_path(path: String, generate: bool = false) -> int` *(since 4.4)*: Returns the resource ID for the given path. If `generate` is `true`, a new resource ID will be generated if one for the path is not found. If `generate` is `false` and the path is not found, `ResourceUID.INVALID_ID` is returned.
- `remove_resource_format_saver(format_saver: ResourceFormatSaver) -> void`: Unregisters the given `ResourceFormatSaver`.
- `save(resource: Resource, path: String = "", flags: int = 0) -> int`: Saves a resource to disk to the given path, using a `ResourceFormatSaver` that recognizes the resource object. If `path` is empty, `ResourceSaver` will try to use `Resource.resource_path`.
- `set_uid(resource: String, uid: int) -> int` *(since 4.5)*: Sets the UID of the given `resource` path to `uid`. You can generate a new UID using `ResourceUID.create_id`.

## Constants

- `FLAG_NONE = 0 [SaverFlags]`: No resource saving option.
- `FLAG_RELATIVE_PATHS = 1 [SaverFlags]`: Save the resource with a path relative to the scene which uses it.
- `FLAG_BUNDLE_RESOURCES = 2 [SaverFlags]`: Bundles external resources.
- `FLAG_CHANGE_PATH = 4 [SaverFlags]`: Changes the `Resource.resource_path` of the saved resource to match its new location.
- `FLAG_OMIT_EDITOR_PROPERTIES = 8 [SaverFlags]`: Do not save editor-specific metadata (identified by their `__editor` prefix).
- `FLAG_SAVE_BIG_ENDIAN = 16 [SaverFlags]`: Save as big endian (see `FileAccess.big_endian`).
- `FLAG_COMPRESS = 32 [SaverFlags]`: Compress the resource on save using `FileAccess.COMPRESSION_ZSTD`. Only available for binary resource types.
- `FLAG_REPLACE_SUBRESOURCE_PATHS = 64 [SaverFlags]`: Take over the paths of the saved subresources (see `Resource.take_over_path`).
