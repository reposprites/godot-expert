# OpenXRAndroidThreadSettingsExtension (Godot 4.8)

Inherits: `OpenXRExtensionWrapper`
New in 4.6

Wraps the `XR_KHR_android_thread_settings` extension.

## Methods

- `set_application_thread_type(thread_type: int, thread_id: int = 0) -> bool`: Sets the thread type of the given thread, so that the XR runtime can adjust its scheduling priority accordingly.

## Constants

- `THREAD_TYPE_APPLICATION_MAIN = 0 [ThreadType]`: Hints to the XR runtime that the thread is doing time critical CPU tasks.
- `THREAD_TYPE_APPLICATION_WORKER = 1 [ThreadType]`: Hints to the XR runtime that the thread is doing background CPU tasks.
- `THREAD_TYPE_RENDERER_MAIN = 2 [ThreadType]`: Hints to the XR runtime that the thread is doing time critical graphics device tasks.
- `THREAD_TYPE_RENDERER_WORKER = 3 [ThreadType]`: Hints to the XR runtime that the thread is doing background graphics device tasks.
