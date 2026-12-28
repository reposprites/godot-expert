# EngineProfiler (Godot 4.8)

Inherits: `RefCounted`

Base class for creating custom profilers.

## Methods

- `_add_frame(data: Array) -> void virtual`: Called when data is added to profiler using `EngineDebugger.profiler_add_frame_data`.
- `_tick(frame_time: float, process_time: float, physics_time: float, physics_frame_time: float) -> void virtual`: Called once every engine iteration when the profiler is active with information about the current frame. All time values are in seconds. Lower values represent faster processing times and are therefore considered better.
- `_toggle(enable: bool, options: Array) -> void virtual`: Called when the profiler is enabled/disabled, along with a set of `options`.
