# EditorDebuggerPlugin (Godot 4.8)

Inherits: `RefCounted`

A base class to implement debugger plugins.

## Methods

- `_breakpoint_set_in_tree(script: Script, line: int, enabled: bool) -> void virtual` *(since 4.3)*: Override this method to be notified when a breakpoint is set in the editor.
- `_breakpoints_cleared_in_tree() -> void virtual` *(since 4.3)*: Override this method to be notified when all breakpoints are cleared in the editor.
- `_capture(message: String, data: Array, session_id: int) -> bool virtual`: Override this method to process incoming messages. The `session_id` is the ID of the `EditorDebuggerSession` that received the `message`. Use `get_session` to retrieve the session. This method should return `true` if the message is recognized.
- `_goto_script_line(script: Script, line: int) -> void virtual` *(since 4.3)*: Override this method to be notified when a breakpoint line has been clicked in the debugger breakpoint panel.
- `_has_capture(capture: String) -> bool virtual const`: Override this method to enable receiving messages from the debugger. If `capture` is "my_message" then messages starting with "my_message:" will be passed to the `_capture` method.
- `_setup_session(session_id: int) -> void virtual`: Override this method to be notified whenever a new `EditorDebuggerSession` is created. Note that the session may be inactive during this stage.
- `get_session(id: int) -> EditorDebuggerSession`: Returns the `EditorDebuggerSession` with the given `id`.
- `get_sessions() -> Array`: Returns an array of `EditorDebuggerSession` currently available to this debugger plugin.
