# MainLoop (Godot 4.8)

Inherits: `Object`

Abstract base class for the game's main loop.

## Methods

- `_finalize() -> void virtual`: Called before the program exits.
- `_initialize() -> void virtual`: Called once during initialization.
- `_physics_process(delta: float) -> bool virtual`: Called each physics tick. `delta` is the logical time between physics ticks in seconds and is equal to `Engine.time_scale` / `Engine.physics_ticks_per_second`. Equivalent to `Node._physics_process`.
- `_process(delta: float) -> bool virtual`: Called on each idle frame, prior to rendering, and after physics ticks have been processed. `delta` is the time between frames in seconds. Equivalent to `Node._process`.

## Signals

- `on_request_permissions_result(permission: String, granted: bool)`: Emitted when a user responds to a permission request.

## Constants

- `NOTIFICATION_OS_MEMORY_WARNING = 2009`: Notification received from the OS when the application is exceeding its allocated memory.
- `NOTIFICATION_TRANSLATION_CHANGED = 2010`: Notification received when translations may have changed. Can be triggered by the user changing the locale. Can be used to respond to language changes, for example to change the UI strings on the fly. Useful when working with the built-in translation support, like `Object.tr`.
- `NOTIFICATION_WM_ABOUT = 2011`: Notification received from the OS when a request for "About" information is sent.
- `NOTIFICATION_CRASH = 2012`: Notification received from Godot's crash handler when the engine is about to crash.
- `NOTIFICATION_OS_IME_UPDATE = 2013`: Notification received from the OS when an update of the Input Method Engine occurs (e.g. change of IME cursor position or composition string).
- `NOTIFICATION_APPLICATION_RESUMED = 2014`: Notification received from the OS when the application is resumed.
- `NOTIFICATION_APPLICATION_PAUSED = 2015`: Notification received from the OS when the application is paused.
- `NOTIFICATION_APPLICATION_FOCUS_IN = 2016`: Notification received from the OS when the application is focused, i.e. when changing the focus from the OS desktop or a thirdparty application to any open window of the Godot instance.
- `NOTIFICATION_APPLICATION_FOCUS_OUT = 2017`: Notification received from the OS when the application is defocused, i.e. when changing the focus from any open window of the Godot instance to the OS desktop or a thirdparty application.
- `NOTIFICATION_TEXT_SERVER_CHANGED = 2018`: Notification received when text server is changed.
- `NOTIFICATION_APPLICATION_PIP_MODE_ENTERED = 2019` *(since 4.7)*: Notification received when the application enters picture-in-picture mode.
- `NOTIFICATION_APPLICATION_PIP_MODE_EXITED = 2020` *(since 4.7)*: Notification received when the application exits picture-in-picture mode.
