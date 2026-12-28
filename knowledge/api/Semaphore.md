# Semaphore (Godot 4.8)

Inherits: `RefCounted`

A synchronization mechanism used to control access to a shared resource by `Thread`s.

## Methods

- `post(count: int = 1) -> void`: Lowers the `Semaphore`, allowing one thread in, or more if `count` is specified.
- `try_wait() -> bool`: Like `wait`, but won't block, so if the value is zero, fails immediately and returns `false`. If non-zero, it returns `true` to report success.
- `wait() -> void`: Waits for the `Semaphore`, if its value is zero, blocks until non-zero.
