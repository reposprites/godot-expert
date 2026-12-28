# ResourceLoader (Godot 4.8)

Inherits: `Object`

A singleton for loading resource files.

## Methods

- `add_resource_format_loader(format_loader: ResourceFormatLoader, at_front: bool = false) -> void`: Registers a new `ResourceFormatLoader`. The ResourceLoader will use the ResourceFormatLoader as described in `load`.
- `exists(path: String, type_hint: String = "") -> bool`: Returns whether a recognized resource exists for the given `path`.
- `get_cached_ref(path: String) -> Resource` *(since 4.4)*: Returns the cached resource reference for the given `path`.
- `get_dependencies(path: String) -> PackedStringArray`: Returns the dependencies for the resource at the given `path`.
- `get_recognized_extensions_for_type(type: String) -> PackedStringArray`: Returns the list of recognized extensions for a resource type.
- `get_resource_type(path: String) -> String` *(since 4.8)*: Returns the resource type associated with a given resource path.
- `get_resource_uid(path: String) -> int`: Returns the ID associated with a given resource path, or `-1` when no such ID exists.
- `has_cached(path: String) -> bool`: Returns whether a cached resource is available for the given `path`.
- `list_directory(directory_path: String) -> PackedStringArray` *(since 4.4)*: Lists a directory, returning all resources and subdirectories contained within. The resource files have the original file names as visible in the editor before exporting. The directories have `"/"` appended.
- `load(path: String, type_hint: String = "", cache_mode: int = 1) -> Resource`: Loads a resource at the given `path`, caching the result for further access.
- `load_threaded_get(path: String) -> Resource`: Returns the resource loaded by `load_threaded_request`.
- `load_threaded_get_status(path: String, progress: Array = []) -> int`: Returns the status of a threaded loading operation started with `load_threaded_request` for the resource at `path`.
- `load_threaded_request(path: String, type_hint: String = "", use_sub_threads: bool = false, cache_mode: int = 1) -> int`: Loads the resource using threads. If `use_sub_threads` is `true`, multiple threads will be used to load the resource, which makes loading faster, but may affect the main thread (and thus cause game slowdowns).
- `remove_resource_format_loader(format_loader: ResourceFormatLoader) -> void`: Unregisters the given `ResourceFormatLoader`.
- `set_abort_on_missing_resources(abort: bool) -> void`: Changes the behavior on missing sub-resources. The default behavior is to abort loading.

## Constants

- `THREAD_LOAD_INVALID_RESOURCE = 0 [ThreadLoadStatus]`: The resource is invalid, or has not been loaded with `load_threaded_request`.
- `THREAD_LOAD_IN_PROGRESS = 1 [ThreadLoadStatus]`: The resource is still being loaded.
- `THREAD_LOAD_FAILED = 2 [ThreadLoadStatus]`: Some error occurred during loading and it failed.
- `THREAD_LOAD_LOADED = 3 [ThreadLoadStatus]`: The resource was loaded successfully and can be accessed via `load_threaded_get`.
- `CACHE_MODE_IGNORE = 0 [CacheMode]`: Neither the main resource (the one requested to be loaded) nor any of its subresources are retrieved from cache nor stored into it. Dependencies (external resources) are loaded with `CACHE_MODE_REUSE`.
- `CACHE_MODE_REUSE = 1 [CacheMode]`: The main resource (the one requested to be loaded), its subresources, and its dependencies (external resources) are retrieved from cache if present, instead of loaded. Those not cached are loaded and then stored into the cache. The same rules are propagated recursively down the tree of dependencies (external resources).
- `CACHE_MODE_REPLACE = 2 [CacheMode]`: Like `CACHE_MODE_REUSE`, but the cache is checked for the main resource (the one requested to be loaded) as well as for each of its subresources. Those already in the cache, as long as the loaded and cached types match, have their data refreshed from storage into the already existing instances. Otherwise, they are recreated as completely new objects.
- `CACHE_MODE_IGNORE_DEEP = 3 [CacheMode]` *(since 4.3)*: Like `CACHE_MODE_IGNORE`, but propagated recursively down the tree of dependencies (external resources).
- `CACHE_MODE_REPLACE_DEEP = 4 [CacheMode]` *(since 4.3)*: Like `CACHE_MODE_REPLACE`, but propagated recursively down the tree of dependencies (external resources).
