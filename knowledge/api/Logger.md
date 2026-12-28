# Logger (Godot 4.8)

Inherits: `RefCounted`
New in 4.5

Custom logger to receive messages from the internal error/warning stream.

## Methods

- `_log_error(function: String, file: String, line: int, code: String, rationale: String, editor_notify: bool, error_type: int, script_backtraces: ScriptBacktrace[]) -> void virtual`: Called when an error is logged. The error provides the `function`, `file`, and `line` that it originated from, as well as either the `code` that generated the error or a `rationale`.
- `_log_message(message: String, error: bool) -> void virtual`: Called when a message is logged. If `error` is `true`, then this message was meant to be sent to `stderr`.

## Constants

- `ERROR_TYPE_ERROR = 0 [ErrorType]`: The message received is an error.
- `ERROR_TYPE_WARNING = 1 [ErrorType]`: The message received is a warning.
- `ERROR_TYPE_SCRIPT = 2 [ErrorType]`: The message received is a script error.
- `ERROR_TYPE_SHADER = 3 [ErrorType]`: The message received is a shader error.
