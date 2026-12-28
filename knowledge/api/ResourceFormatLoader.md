# ResourceFormatLoader (Godot 4.8)

Inherits: `RefCounted`

Loads a specific resource type from a file.

## Methods

- `_exists(path: String) -> bool virtual const`
- `_get_classes_used(path: String) -> PackedStringArray virtual const`
- `_get_dependencies(path: String, add_types: bool) -> PackedStringArray virtual const`: Should return the dependencies for the resource at the given `path`. Each dependency is a string composed of one to three sections separated by `::`, with trailing empty sections omitted:
- `_get_recognized_extensions() -> PackedStringArray virtual const`: Gets the list of extensions for files this loader is able to read.
- `_get_resource_script_class(path: String) -> String virtual const`: Returns the script class name associated with the `Resource` under the given `path`. If the resource has no script or the script isn't a named class, it should return `""`.
- `_get_resource_type(path: String) -> String virtual const`: Gets the class name of the resource associated with the given path. If the loader cannot handle it, it should return `""`.
- `_get_resource_uid(path: String) -> int virtual const`: Should return the unique ID for the resource associated with the given path. If this method is not overridden, a `.uid` file is generated along with the resource file, containing the unique ID.
- `_handles_type(type: StringName) -> bool virtual const`: Tells which resource class this loader can load.
- `_load(path: String, original_path: String, use_sub_threads: bool, cache_mode: int) -> Variant virtual required const`: Loads a resource when the engine finds this loader to be compatible. If the loaded resource is the result of an import, `original_path` will target the source file. Returns a `Resource` object on success, or an `Error` constant in case of failure.
- `_recognize_path(path: String, type: StringName) -> bool virtual const`: Tells whether or not this loader should load a resource from its resource path for a given type.
- `_rename_dependencies(path: String, renames: Dictionary) -> int virtual const`: If implemented, renames dependencies within the given resource and saves it. `renames` is a dictionary `{ String => String }` mapping old dependency paths to new paths.

## Constants

- `CACHE_MODE_IGNORE = 0 [CacheMode]`: Neither the main resource (the one requested to be loaded) nor any of its subresources are retrieved from cache nor stored into it. Dependencies (external resources) are loaded with `CACHE_MODE_REUSE`.
- `CACHE_MODE_REUSE = 1 [CacheMode]`: The main resource (the one requested to be loaded), its subresources, and its dependencies (external resources) are retrieved from cache if present, instead of loaded. Those not cached are loaded and then stored into the cache. The same rules are propagated recursively down the tree of dependencies (external resources).
- `CACHE_MODE_REPLACE = 2 [CacheMode]`: Like `CACHE_MODE_REUSE`, but the cache is checked for the main resource (the one requested to be loaded) as well as for each of its subresources. Those already in the cache, as long as the loaded and cached types match, have their data refreshed from storage into the already existing instances. Otherwise, they are recreated as completely new objects.
- `CACHE_MODE_IGNORE_DEEP = 3 [CacheMode]` *(since 4.3)*: Like `CACHE_MODE_IGNORE`, but propagated recursively down the tree of dependencies (external resources).
- `CACHE_MODE_REPLACE_DEEP = 4 [CacheMode]` *(since 4.3)*: Like `CACHE_MODE_REPLACE`, but propagated recursively down the tree of dependencies (external resources).
