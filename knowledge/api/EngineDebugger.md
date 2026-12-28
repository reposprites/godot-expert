# EngineDebugger (Godot 4.8)

Inherits: `Object`

Exposes the internal debugger.

## Methods

- `clear_breakpoints() -> void` *(since 4.3)*: Clears all breakpoints.
- `debug(can_continue: bool = true, is_error_breakpoint: bool = false) -> void` *(since 4.3)*: Starts a debug break in script execution, optionally specifying whether the program can continue based on `can_continue` and whether the break was due to a breakpoint.
- `get_depth() -> int const` *(since 4.3)*: Returns the current debug depth.
- `get_lines_left() -> int const` *(since 4.3)*: Returns the number of lines that remain.
- `has_capture(name: StringName) -> bool`: Returns `true` if a capture with the given name is present otherwise `false`.
- `has_profiler(name: StringName) -> bool`: Returns `true` if a profiler with the given name is present otherwise `false`.
- `insert_breakpoint(line: int, source: StringName) -> void` *(since 4.3)*: Inserts a new breakpoint with the given `source` and `line`.
- `is_active() -> bool`: Returns `true` if the debugger is active otherwise `false`.
- `is_breakpoint(line: int, source: StringName) -> bool const` *(since 4.3)*: Returns `true` if the given `source` and `line` represent an existing breakpoint.
- `is_profiling(name: StringName) -> bool`: Returns `true` if a profiler with the given name is present and active otherwise `false`.
- `is_skipping_breakpoints() -> bool const` *(since 4.3)*: Returns `true` if the debugger is skipping breakpoints otherwise `false`.
- `line_poll() -> void` *(since 4.3)*: Forces a processing loop of debugger events. The purpose of this method is just processing events every now and then when the script might get too busy, so that bugs like infinite loops can be caught.
- `profiler_add_frame_data(name: StringName, data: Array) -> void`: Calls the `add` callable of the profiler with given `name` and `data`.
- `profiler_enable(name: StringName, enable: bool, arguments: Array = []) -> void`: Calls the `toggle` callable of the profiler with given `name` and `arguments`. Enables/Disables the same profiler depending on `enable` argument.
- `register_message_capture(name: StringName, callable: Callable) -> void`: Registers a message capture with given `name`. If `name` is "my_message" then messages starting with "my_message:" will be called with the given callable.
- `register_profiler(name: StringName, profiler: EngineProfiler) -> void`: Registers a profiler with the given `name`. See `EngineProfiler` for more information.
- `remove_breakpoint(line: int, source: StringName) -> void` *(since 4.3)*: Removes a breakpoint with the given `source` and `line`.
- `script_debug(language: ScriptLanguage, can_continue: bool = true, is_error_breakpoint: bool = false) -> void` *(since 4.3)*: Starts a debug break in script execution, optionally specifying whether the program can continue based on `can_continue` and whether the break was due to a breakpoint.
- `send_message(message: String, data: Array) -> void`: Sends a message with given `message` and `data` array.
- `set_depth(depth: int) -> void` *(since 4.3)*: Sets the current debugging depth.
- `set_lines_left(lines: int) -> void` *(since 4.3)*: Sets the current debugging lines that remain.
- `unregister_message_capture(name: StringName) -> void`: Unregisters the message capture with given `name`.
- `unregister_profiler(name: StringName) -> void`: Unregisters a profiler with given `name`.
