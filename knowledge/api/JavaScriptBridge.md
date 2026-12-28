# JavaScriptBridge (Godot 4.8)

Inherits: `Object`

Singleton that connects the engine with the browser's JavaScript context in Web export.

## Methods

- `create_callback(callable: Callable) -> JavaScriptObject`: Creates a reference to a `Callable` that can be used as a callback by JavaScript. The reference must be kept until the callback happens, or it won't be called at all. See `JavaScriptObject` for usage.
- `create_object(object: String) -> Variant vararg`: Creates a new JavaScript object using the `new` constructor. The `object` must a valid property of the JavaScript `window`. See `JavaScriptObject` for usage.
- `download_buffer(buffer: PackedByteArray, name: String, mime: String = "application/octet-stream") -> void`: Prompts the user to download a file containing the specified `buffer`. The file will have the given `name` and `mime` type.
- `eval(code: String, use_global_execution_context: bool = false) -> Variant`: Execute the string `code` as JavaScript code within the browser window. This is a call to the actual global JavaScript function `eval()`.
- `force_fs_sync() -> void`: Force synchronization of the persistent file system (when enabled).
- `get_interface(interface: String) -> JavaScriptObject`: Returns an interface to a JavaScript object that can be used by scripts. The `interface` must be a valid property of the JavaScript `window`. The callback must accept a single `Array` argument, which will contain the JavaScript `arguments`. See `JavaScriptObject` for usage.
- `is_js_buffer(javascript_object: JavaScriptObject) -> bool` *(since 4.4)*: Returns `true` if the given `javascript_object` is of type `ArrayBuffer`, `DataView`, or one of the many `typed array objects`.
- `js_buffer_to_packed_byte_array(javascript_buffer: JavaScriptObject) -> PackedByteArray` *(since 4.4)*: Returns a copy of `javascript_buffer`'s contents as a `PackedByteArray`. See also `is_js_buffer`.
- `pwa_needs_update() -> bool const`: Returns `true` if a new version of the progressive web app is waiting to be activated.
- `pwa_update() -> int`: Performs the live update of the progressive web app. Forcing the new version to be installed and the page to be reloaded.

## Signals

- `pwa_update_available()`: Emitted when an update for this progressive web app has been detected but is waiting to be activated because a previous version is active. See `pwa_update` to force the update to take place immediately.
