# Thread (Godot 4.8)

Inherits: `RefCounted`

A unit of execution in a process.

## Methods

- `get_id() -> String const`: Returns the current `Thread`'s ID, uniquely identifying it among all threads. If the `Thread` has not started running or if `wait_to_finish` has been called, this returns an empty string.
- `is_alive() -> bool const`: Returns `true` if this `Thread` is currently running the provided function. This is useful for determining if `wait_to_finish` can be called without blocking the calling thread.
- `is_main_thread() -> bool static` *(since 4.6)*: Returns `true` if the thread this method was called from is the main thread.
- `is_started() -> bool const`: Returns `true` if this `Thread` has been started. Once started, this will return `true` until it is joined using `wait_to_finish`. For checking if a `Thread` is still executing its task, use `is_alive`.
- `set_thread_safety_checks_enabled(enabled: bool) -> void static` *(since 4.1)*: Sets whether the thread safety checks the engine normally performs in methods of certain classes (e.g., `Node`) should happen `on the current thread`.
- `start(callable: Callable, priority: int = 1) -> int`: Starts a new `Thread` that calls `callable`.
- `wait_to_finish() -> Variant`: Joins the `Thread` and waits for it to finish. Returns the output of the `Callable` passed to `start`.

## Constants

- `PRIORITY_LOW = 0 [Priority]`: A thread running with lower priority than normally.
- `PRIORITY_NORMAL = 1 [Priority]`: A thread with a standard priority.
- `PRIORITY_HIGH = 2 [Priority]`: A thread running with higher priority than normally.
