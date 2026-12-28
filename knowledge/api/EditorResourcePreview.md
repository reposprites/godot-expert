# EditorResourcePreview (Godot 4.8)

Inherits: `Node`

A node used to generate previews of resources or files.

## Methods

- `add_preview_generator(generator: EditorResourcePreviewGenerator) -> void`: Create an own, custom preview generator.
- `check_for_invalidation(path: String) -> void`: Check if the resource changed, if so, it will be invalidated and the corresponding signal emitted.
- `queue_edited_resource_preview(resource: Resource, receiver: Object, receiver_func: StringName, userdata: Variant) -> void`: Queue the `resource` being edited for preview. Once the preview is ready, the `receiver`'s `receiver_func` will be called. The `receiver_func` must take the following four arguments: `String` path, `Texture2D` preview, `Texture2D` thumbnail_preview, `Variant` userdata. `userdata` can be anything, and will be returned when `receiver_func` is called.
- `queue_resource_preview(path: String, receiver: Object, receiver_func: StringName, userdata: Variant) -> void`: Queue a resource file located at `path` for preview. Once the preview is ready, the `receiver`'s `receiver_func` will be called. The `receiver_func` must take the following four arguments: `String` path, `Texture2D` preview, `Texture2D` thumbnail_preview, `Variant` userdata. `userdata` can be anything, and will be returned when `receiver_func` is called.
- `remove_preview_generator(generator: EditorResourcePreviewGenerator) -> void`: Removes a custom preview generator.

## Signals

- `preview_invalidated(path: String)`: Emitted if a preview was invalidated (changed). `path` corresponds to the path of the preview.
