# Timer (Godot 4.8)

Inherits: `Node`

A countdown timer.

## Properties

- `autostart: bool = false`: If `true`, the timer will start immediately when it enters the scene tree.
- `ignore_time_scale: bool = false` *(since 4.4)*: If `true`, the timer will ignore `Engine.time_scale` and update with the real, elapsed time.
- `one_shot: bool = false`: If `true`, the timer will stop after reaching the end. Otherwise, as by default, the timer will automatically restart.
- `paused: bool`: If `true`, the timer is paused. A paused timer does not process until this property is set back to `false`, even when `start` is called. See also `stop`.
- `process_callback: int = 1`: Specifies when the timer is updated during the main loop.
- `time_left: float`: The timer's remaining time in seconds. This is always `0` if the timer is stopped.
- `wait_time: float = 1.0`: The time required for the timer to end, in seconds. This property can also be set every time `start` is called.

## Methods

- `is_stopped() -> bool const`: Returns `true` if the timer is stopped or has not started.
- `start(time_sec: float = -1) -> void`: Starts the timer, or resets the timer if it was started already. Fails if the timer is not inside the scene tree. If `time_sec` is greater than `0`, this value is used for the `wait_time`.
- `stop() -> void`: Stops the timer. See also `paused`. Unlike `start`, this can safely be called if the timer is not inside the scene tree.

## Signals

- `timeout()`: Emitted when the timer reaches the end.

## Constants

- `TIMER_PROCESS_PHYSICS = 0 [TimerProcessCallback]`: Update the timer every physics process frame (see `Node.NOTIFICATION_INTERNAL_PHYSICS_PROCESS`).
- `TIMER_PROCESS_IDLE = 1 [TimerProcessCallback]`: Update the timer every process (rendered) frame (see `Node.NOTIFICATION_INTERNAL_PROCESS`).
