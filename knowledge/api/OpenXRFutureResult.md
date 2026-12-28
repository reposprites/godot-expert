# OpenXRFutureResult (Godot 4.8)

Inherits: `RefCounted`
New in 4.5

Result object tracking the asynchronous result of an OpenXR Future object.

## Methods

- `cancel_future() -> void`: Cancel this future, this will interrupt and stop the asynchronous function.
- `get_future() -> int const`: Return the `XrFutureEXT` value this result relates to.
- `get_result_value() -> Variant const`: Returns the result value of our asynchronous function (if set by the extension). The type of this result value depends on the function being called. Consult the documentation of the relevant function.
- `get_status() -> int const`: Returns the status of this result.
- `set_result_value(result_value: Variant) -> void`: Stores the result value we expose to the user.

## Signals

- `completed(result: OpenXRFutureResult)`: Emitted when the asynchronous function is finished or has been cancelled.

## Constants

- `RESULT_RUNNING = 0 [ResultStatus]`: The asynchronous function is running.
- `RESULT_FINISHED = 1 [ResultStatus]`: The asynchronous function has finished.
- `RESULT_CANCELLED = 2 [ResultStatus]`: The asynchronous function has been cancelled.
