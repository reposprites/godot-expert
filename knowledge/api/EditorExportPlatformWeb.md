# EditorExportPlatformWeb (Godot 4.8)

Inherits: `EditorExportPlatform`
New in 4.1

Exporter for the Web.

## Properties

- `custom_template/debug: String`: File path to the custom export template used for debug builds. If left empty, the default template is used.
- `custom_template/release: String`: File path to the custom export template used for release builds. If left empty, the default template is used.
- `html/canvas_resize_policy: int`: Determines how the canvas should be resized by Godot.
- `html/custom_html_shell: String`: The custom HTML page that wraps the exported web build. If left empty, the default HTML shell is used.
- `html/experimental_virtual_keyboard: bool`: If `true`, embeds support for a virtual keyboard into the web page, which is shown when necessary on touchscreen devices.
- `html/export_icon: bool`: If `true`, the project icon will be used as the favicon for this application's web page.
- `html/focus_canvas_on_start: bool`: If `true`, the canvas will be focused as soon as the application is loaded, if the browser window is already in focus.
- `html/head_include: String`: Additional HTML tags to include inside the `<head>`, such as `<meta>` tags.
- `progressive_web_app/background_color: Color`: The background color used behind the web application.
- `progressive_web_app/display: int`: The `display mode` to use for this progressive web application. Different browsers and platforms may not behave the same.
- `progressive_web_app/enabled: bool`: If `true`, turns this web build into a `progressive web application` (PWA).
- `progressive_web_app/ensure_cross_origin_isolation_headers: bool` *(since 4.3)*: When enabled, the progressive web app will make sure that each request has cross-origin isolation headers (COEP/COOP).
- `progressive_web_app/icon_144x144: String`: File path to the smallest icon for this web application. If not defined, defaults to the project icon.
- `progressive_web_app/icon_180x180: String`: File path to the small icon for this web application. If not defined, defaults to the project icon.
- `progressive_web_app/icon_512x512: String`: File path to the largest icon for this web application. If not defined, defaults to the project icon.
- `progressive_web_app/offline_page: String`: The page to display, should the server hosting the page not be available. This page is saved in the client's machine.
- `progressive_web_app/orientation: int`: The orientation to use when the web application is run through a mobile device.
- `threads/emscripten_pool_size: int` *(since 4.5)*: The number of threads that emscripten will allocate at startup. A smaller value will allocate fewer threads and consume fewer system resources, but you may run the risk of running out of threads in the pool and needing to allocate more threads at run time which may cause a deadlock.
- `threads/godot_pool_size: int` *(since 4.5)*: Override for the default size of the `WorkerThreadPool`. This setting is used when `ProjectSettings.threading/worker_pool/max_threads` size is set to `-1` (which it is by default). This size must be smaller than `threads/emscripten_pool_size` otherwise deadlocks may occur.
- `variant/extensions_support: bool`: If `true` enables `GDExtension` support for this web build.
- `variant/thread_support: bool` *(since 4.3)*: If `true`, the exported game will support threads. It requires `a "cross-origin isolated" website`, which may be difficult to set up and is limited for security reasons (such as not being able to communicate with third-party websites).
- `vram_texture_compression/for_desktop: bool`: If `true`, allows textures to be optimized for desktop through the S3TC/BPTC algorithm.
- `vram_texture_compression/for_mobile: bool`: If `true` allows textures to be optimized for mobile through the ETC2/ASTC algorithm.
