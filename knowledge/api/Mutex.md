# Mutex (Godot 4.8)

Inherits: `RefCounted`

A binary `Semaphore` for synchronization of multiple `Thread`s.

## Methods

- `lock() -> void`: Locks this `Mutex`, blocks until it is unlocked by the current owner.
- `try_lock() -> bool`: Tries locking this `Mutex`, but does not block. Returns `true` on success, `false` otherwise.
- `unlock() -> void`: Unlocks this `Mutex`, leaving it to other threads.
