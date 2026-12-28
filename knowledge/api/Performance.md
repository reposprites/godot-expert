# Performance (Godot 4.8)

Inherits: `Object`

Exposes performance-related data.

## Methods

- `add_custom_monitor(id: StringName, callable: Callable, arguments: Array = [], type: int = 0) -> void`: Adds a custom monitor with the name `id`. You can specify the category of the monitor using slash delimiters in `id` (for example: `"Game/NumberOfNPCs"`). If there is more than one slash delimiter, then the default category is used. The default category is `"Custom"`. Prints an error if given `id` is already present.
- `get_custom_monitor(id: StringName) -> Variant`: Returns the value of custom monitor with given `id`. The callable is called to get the value of custom monitor. See also `has_custom_monitor`. Prints an error if the given `id` is absent.
- `get_custom_monitor_names() -> StringName[]`: Returns the names of active custom monitors in an `Array`.
- `get_custom_monitor_types() -> PackedInt32Array` *(since 4.6)*: Returns the `MonitorType` values of active custom monitors in an `Array`.
- `get_monitor(monitor: int) -> float const`: Returns the value of one of the available built-in monitors. You should provide one of the `Monitor` constants as the argument, like this:
- `get_monitor_modification_time() -> int`: Returns the last tick in which custom monitor was added/removed (in microseconds since the engine started). This is set to `Time.get_ticks_usec` when the monitor is updated.
- `has_custom_monitor(id: StringName) -> bool`: Returns `true` if custom monitor with the given `id` is present, `false` otherwise.
- `remove_custom_monitor(id: StringName) -> void`: Removes the custom monitor with given `id`. Prints an error if the given `id` is already absent.

## Constants

- `TIME_FPS = 0 [Monitor]`: The number of frames rendered in the last second. This metric is only updated once per second, even if queried more often. `Higher is better.`
- `TIME_PROCESS = 1 [Monitor]`: Time it took to complete one frame, in seconds. `Lower is better.`
- `TIME_PHYSICS_PROCESS = 2 [Monitor]`: Time it took to complete one physics frame, in seconds. `Lower is better.`
- `TIME_NAVIGATION_PROCESS = 3 [Monitor]`: Time it took to complete one navigation step, in seconds. This includes navigation map updates as well as agent avoidance calculations. `Lower is better.`
- `MEMORY_STATIC = 4 [Monitor]`: Static memory currently used, in bytes. Not available in release builds. `Lower is better.`
- `MEMORY_STATIC_MAX = 5 [Monitor]`: Available static memory. Not available in release builds. `Lower is better.`
- `MEMORY_MESSAGE_BUFFER_MAX = 6 [Monitor]`: Largest amount of memory the message queue buffer has used, in bytes. The message queue is used for deferred functions calls and notifications. `Lower is better.`
- `OBJECT_COUNT = 7 [Monitor]`: Number of objects currently instantiated (including nodes). `Lower is better.`
- `OBJECT_RESOURCE_COUNT = 8 [Monitor]`: Number of resources currently used. `Lower is better.`
- `OBJECT_NODE_COUNT = 9 [Monitor]`: Number of nodes currently instantiated in the scene tree. This also includes the root node. `Lower is better.`
- `OBJECT_ORPHAN_NODE_COUNT = 10 [Monitor]`: Number of orphan nodes, i.e. nodes which are not parented to a node of the scene tree. `Lower is better.`
- `RENDER_TOTAL_OBJECTS_IN_FRAME = 11 [Monitor]`: The total number of objects in the last rendered frame. This metric doesn't include culled objects (either via hiding nodes, frustum culling or occlusion culling). `Lower is better.`
- `RENDER_TOTAL_PRIMITIVES_IN_FRAME = 12 [Monitor]`: The total number of vertices or indices rendered in the last rendered frame. This metric doesn't include primitives from culled objects (either via hiding nodes, frustum culling or occlusion culling). Due to the depth prepass and shadow passes, the number of primitives is always higher than the actual number of vertices in the scene (typically double or triple the original vertex count). `Lower is better.`
- `RENDER_TOTAL_DRAW_CALLS_IN_FRAME = 13 [Monitor]`: The total number of draw calls performed in the last rendered frame. This metric doesn't include culled objects (either via hiding nodes, frustum culling or occlusion culling), since they do not result in draw calls. `Lower is better.`
- `RENDER_VIDEO_MEM_USED = 14 [Monitor]`: The amount of video memory used (texture and vertex memory combined, in bytes). Since this metric also includes miscellaneous allocations, this value is always greater than the sum of `RENDER_TEXTURE_MEM_USED` and `RENDER_BUFFER_MEM_USED`. `Lower is better.`
- `RENDER_TEXTURE_MEM_USED = 15 [Monitor]`: The amount of texture memory used (in bytes). `Lower is better.`
- `RENDER_BUFFER_MEM_USED = 16 [Monitor]`: The amount of render buffer memory used (in bytes). `Lower is better.`
- `PHYSICS_2D_ACTIVE_OBJECTS = 17 [Monitor]`: Number of active `RigidBody2D` nodes in the game. `Lower is better.`
- `PHYSICS_2D_COLLISION_PAIRS = 18 [Monitor]`: Number of collision pairs in the 2D physics engine. `Lower is better.`
- `PHYSICS_2D_ISLAND_COUNT = 19 [Monitor]`: Number of islands in the 2D physics engine. `Lower is better.`
- `PHYSICS_3D_ACTIVE_OBJECTS = 20 [Monitor]`: Number of active `RigidBody3D` and `VehicleBody3D` nodes in the game. `Lower is better.`
- `PHYSICS_3D_COLLISION_PAIRS = 21 [Monitor]`: Number of collision pairs in the 3D physics engine. `Lower is better.`
- `PHYSICS_3D_ISLAND_COUNT = 22 [Monitor]`: Number of islands in the 3D physics engine. `Lower is better.`
- `AUDIO_OUTPUT_LATENCY = 23 [Monitor]`: Output latency of the `AudioServer`. Equivalent to calling `AudioServer.get_output_latency`, it is not recommended to call this every frame.
- `NAVIGATION_ACTIVE_MAPS = 24 [Monitor]`: Number of active navigation maps in `NavigationServer2D` and `NavigationServer3D`. This also includes the empty default navigation maps created by `World2D` and `World3D` instances.
- `NAVIGATION_REGION_COUNT = 25 [Monitor]`: Number of active navigation regions in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_AGENT_COUNT = 26 [Monitor]`: Number of active navigation agents processing avoidance in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_LINK_COUNT = 27 [Monitor]`: Number of active navigation links in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_POLYGON_COUNT = 28 [Monitor]`: Number of navigation mesh polygons in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_EDGE_COUNT = 29 [Monitor]`: Number of navigation mesh polygon edges in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_EDGE_MERGE_COUNT = 30 [Monitor]`: Number of navigation mesh polygon edges that were merged due to edge key overlap in `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_EDGE_CONNECTION_COUNT = 31 [Monitor]`: Number of polygon edges that are considered connected by edge proximity `NavigationServer2D` and `NavigationServer3D`.
- `NAVIGATION_EDGE_FREE_COUNT = 32 [Monitor]`: Number of navigation mesh polygon edges that could not be merged in `NavigationServer2D` and `NavigationServer3D`. The edges still may be connected by edge proximity or with links.
- `NAVIGATION_OBSTACLE_COUNT = 33 [Monitor]` *(since 4.4)*: Number of active navigation obstacles in the `NavigationServer2D` and `NavigationServer3D`.
- `PIPELINE_COMPILATIONS_CANVAS = 34 [Monitor]` *(since 4.4)*: Number of pipeline compilations that were triggered by the 2D canvas renderer.
- `PIPELINE_COMPILATIONS_MESH = 35 [Monitor]` *(since 4.4)*: Number of pipeline compilations that were triggered by loading meshes. These compilations will show up as longer loading times the first time a user runs the game and the pipeline is required.
- `PIPELINE_COMPILATIONS_SURFACE = 36 [Monitor]` *(since 4.4)*: Number of pipeline compilations that were triggered by building the surface cache before rendering the scene. These compilations will show up as a stutter when loading a scene the first time a user runs the game and the pipeline is required.
- `PIPELINE_COMPILATIONS_DRAW = 37 [Monitor]` *(since 4.4)*: Number of pipeline compilations that were triggered while drawing the scene. These compilations will show up as stutters during gameplay the first time a user runs the game and the pipeline is required.
- `PIPELINE_COMPILATIONS_SPECIALIZATION = 38 [Monitor]` *(since 4.4)*: Number of pipeline compilations that were triggered to optimize the current scene. These compilations are done in the background and should not cause any stutters whatsoever.
- `NAVIGATION_2D_ACTIVE_MAPS = 39 [Monitor]` *(since 4.5)*: Number of active navigation maps in the `NavigationServer2D`. This also includes the empty default navigation maps created by `World2D` instances.
- `NAVIGATION_2D_REGION_COUNT = 40 [Monitor]` *(since 4.5)*: Number of active navigation regions in the `NavigationServer2D`.
- `NAVIGATION_2D_AGENT_COUNT = 41 [Monitor]` *(since 4.5)*: Number of active navigation agents processing avoidance in the `NavigationServer2D`.
- `NAVIGATION_2D_LINK_COUNT = 42 [Monitor]` *(since 4.5)*: Number of active navigation links in the `NavigationServer2D`.
- `NAVIGATION_2D_POLYGON_COUNT = 43 [Monitor]` *(since 4.5)*: Number of navigation mesh polygons in the `NavigationServer2D`.
- `NAVIGATION_2D_EDGE_COUNT = 44 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges in the `NavigationServer2D`.
- `NAVIGATION_2D_EDGE_MERGE_COUNT = 45 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges that were merged due to edge key overlap in the `NavigationServer2D`.
- `NAVIGATION_2D_EDGE_CONNECTION_COUNT = 46 [Monitor]` *(since 4.5)*: Number of polygon edges that are considered connected by edge proximity `NavigationServer2D`.
- `NAVIGATION_2D_EDGE_FREE_COUNT = 47 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges that could not be merged in the `NavigationServer2D`. The edges still may be connected by edge proximity or with links.
- `NAVIGATION_2D_OBSTACLE_COUNT = 48 [Monitor]` *(since 4.5)*: Number of active navigation obstacles in the `NavigationServer2D`.
- `NAVIGATION_3D_ACTIVE_MAPS = 49 [Monitor]` *(since 4.5)*: Number of active navigation maps in the `NavigationServer3D`. This also includes the empty default navigation maps created by `World3D` instances.
- `NAVIGATION_3D_REGION_COUNT = 50 [Monitor]` *(since 4.5)*: Number of active navigation regions in the `NavigationServer3D`.
- `NAVIGATION_3D_AGENT_COUNT = 51 [Monitor]` *(since 4.5)*: Number of active navigation agents processing avoidance in the `NavigationServer3D`.
- `NAVIGATION_3D_LINK_COUNT = 52 [Monitor]` *(since 4.5)*: Number of active navigation links in the `NavigationServer3D`.
- `NAVIGATION_3D_POLYGON_COUNT = 53 [Monitor]` *(since 4.5)*: Number of navigation mesh polygons in the `NavigationServer3D`.
- `NAVIGATION_3D_EDGE_COUNT = 54 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges in the `NavigationServer3D`.
- `NAVIGATION_3D_EDGE_MERGE_COUNT = 55 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges that were merged due to edge key overlap in the `NavigationServer3D`.
- `NAVIGATION_3D_EDGE_CONNECTION_COUNT = 56 [Monitor]` *(since 4.5)*: Number of polygon edges that are considered connected by edge proximity `NavigationServer3D`.
- `NAVIGATION_3D_EDGE_FREE_COUNT = 57 [Monitor]` *(since 4.5)*: Number of navigation mesh polygon edges that could not be merged in the `NavigationServer3D`. The edges still may be connected by edge proximity or with links.
- `NAVIGATION_3D_OBSTACLE_COUNT = 58 [Monitor]` *(since 4.5)*: Number of active navigation obstacles in the `NavigationServer3D`.
- `RENDER_STREAMING_TEXTURE_MEM_USED = 59 [Monitor]` *(since 4.8)*: The amount of memory used by texture streaming (in bytes). This represents the current VRAM usage of streamed textures at their currently loaded mipmap levels.
- `MONITOR_MAX = 60 [Monitor]`: Represents the size of the `Monitor` enum.
- `MONITOR_TYPE_QUANTITY = 0 [MonitorType]` *(since 4.6)*: Monitor output is formatted as an integer value.
- `MONITOR_TYPE_MEMORY = 1 [MonitorType]` *(since 4.6)*: Monitor output is formatted as computer memory. Submitted values should represent a number of bytes.
- `MONITOR_TYPE_TIME = 2 [MonitorType]` *(since 4.6)*: Monitor output is formatted as time in milliseconds. Submitted values should represent a time in seconds (not milliseconds).
- `MONITOR_TYPE_PERCENTAGE = 3 [MonitorType]` *(since 4.6)*: Monitor output is formatted as a percentage. Submitted values should represent a fractional value rather than the percentage directly, e.g. `0.5` for `50.00%`.
