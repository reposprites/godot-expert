# Input (Godot 4.8)

Inherits: `Object`

A singleton for handling inputs.

## Properties

- `emulate_mouse_from_touch: bool` *(since 4.3)*: If `true`, sends mouse input events when tapping or swiping on the touchscreen. See also `ProjectSettings.input_devices/pointing/emulate_mouse_from_touch`.
- `emulate_touch_from_mouse: bool` *(since 4.3)*: If `true`, sends touch input events when clicking or dragging the mouse. See also `ProjectSettings.input_devices/pointing/emulate_touch_from_mouse`.
- `ignore_joypad_on_unfocused_application: bool` *(since 4.7)*: If `true`, joypad input (including motion sensors) and LED light changes will be ignored and joypad vibration will be stopped when the application is not focused.
- `mouse_mode: int`: Controls the mouse mode.
- `use_accumulated_input: bool`: If `true`, similar input events sent by the operating system are accumulated. When input accumulation is enabled, all input events generated during a frame will be merged and emitted when the frame is done rendering. Therefore, this limits the number of input method calls per second to the rendering FPS.

## Methods

- `action_press(action: StringName, strength: float = 1.0) -> void`: Simulates pressing the specified input action.
- `action_release(action: StringName) -> void`: Releases the specified input action, if the action is currently pressed.
- `add_joy_mapping(mapping: String, update_existing: bool = false) -> void`: Adds a new joypad mapping entry (in SDL format) to the mapping database, and optionally updates the already connected devices.
- `clear_joy_motion_sensors_calibration(device: int) -> void` *(since 4.7)*: Clears the calibration information for the specified joypad's motion sensors, if it has any and if they were calibrated.
- `flush_buffered_events() -> void`: Sends all buffered input events to the game loop. These events may have been buffered as a result of accumulated input (`use_accumulated_input`) or agile input flushing (`ProjectSettings.input_devices/buffering/agile_event_flushing`).
- `get_accelerometer() -> Vector3 const`: Returns the acceleration in m/s² of the device's accelerometer sensor, if the device has one. Otherwise, the method returns `Vector3.ZERO`.
- `get_action_raw_strength(action: StringName, exact_match: bool = false) -> float const`: Returns a value between `0.0` and `1.0` representing the raw intensity of the given action, ignoring the action's deadzone. In most cases, you should use `get_action_strength` instead.
- `get_action_strength(action: StringName, exact_match: bool = false) -> float const`: Returns a value between `0.0` and `1.0` representing the intensity of the given action. In a joypad, for example, the further away the axis (analog sticks or L2, R2 triggers) is from the dead zone, the closer the value will be to `1.0`. If the action is mapped to a control that has no axis such as the keyboard, the value returned will be `0.0` or `1.0`.
- `get_axis(negative_action: StringName, positive_action: StringName) -> float const`: Returns axis input value by specifying two actions, one negative and one positive.
- `get_connected_joypads() -> int[]`: Returns an `Array` containing the device IDs of all currently connected joypads.
- `get_current_cursor_shape() -> int const`: Returns the currently assigned cursor shape.
- `get_device_orientation() -> Quaternion const` *(since 4.8)*: Returns the device's orientation as a `Quaternion`, using hardware-level sensor fusion for stable, drift-free results. If the device does not support orientation sensing, the method returns `Quaternion.IDENTITY`.
- `get_gravity() -> Vector3 const`: Returns the gravity in m/s² of the device's accelerometer sensor, if the device has one. Otherwise, the method returns `Vector3.ZERO`.
- `get_gyroscope() -> Vector3 const`: Returns the rotation rate in rad/s around a device's X, Y, and Z axes of the gyroscope sensor, if the device has one. Otherwise, the method returns `Vector3.ZERO`.
- `get_joy_accelerometer(device: int) -> Vector3 const` *(since 4.7)*: Returns the acceleration, including the force of gravity, in m/s² of the joypad's accelerometer sensor, if the joypad has one and it's currently enabled. Otherwise, the method returns `Vector3.ZERO`. See also `get_joy_gravity` and `set_joy_motion_sensors_enabled`.
- `get_joy_axis(device: int, axis: int) -> float const`: Returns the current value of the joypad axis at index `axis`.
- `get_joy_gravity(device: int) -> Vector3 const` *(since 4.7)*: Returns the gravity in m/s² of the joypad's accelerometer sensor, if the joypad has one and it's currently enabled. Otherwise, the method returns `Vector3.ZERO`. See also `get_joy_accelerometer` and `set_joy_motion_sensors_enabled`.
- `get_joy_guid(device: int) -> String const`: Returns an SDL-compatible device GUID on platforms that use gamepad remapping, e.g. `030000004c050000c405000000010000`. Returns an empty string if it cannot be found. Godot uses SDL's internal mappings, supplemented by community-contributed mappings, to determine gamepad names and mappings based on this GUID.
- `get_joy_gyroscope(device: int) -> Vector3 const` *(since 4.7)*: Returns the rotation rate in rad/s around a joypad's X, Y, and Z axes of the gyroscope sensor, if the joypad has one and it's currently enabled. Otherwise, the method returns `Vector3.ZERO`. See also `set_joy_motion_sensors_enabled`.
- `get_joy_info(device: int) -> Dictionary const` *(since 4.2)*: Returns a dictionary with extra platform-specific information about the device, e.g. the raw gamepad name from the OS or the Steam Input index.
- `get_joy_motion_sensors_calibration(device: int) -> Dictionary const` *(since 4.7)*: Returns the calibration information about the specified joypad's motion sensors in the form of a `Dictionary`, if it has any and if they have been calibrated, otherwise returns an empty `Dictionary`.
- `get_joy_motion_sensors_rate(device: int) -> float const` *(since 4.7)*: Returns the joypad's motion sensor rate in Hz, if the joypad has motion sensors and they're currently enabled. See also `set_joy_motion_sensors_enabled`.
- `get_joy_name(device: int) -> String`: Returns the name of the joypad at the specified device index, e.g. `PS4 Controller`. Godot uses the `SDL game controller database` to determine gamepad names.
- `get_joy_num_touchpads(device: int) -> int const` *(since 4.8)*: Returns the number of touchpads on the specified joypad, if it has any. Otherwise, the method returns `0`.
- `get_joy_touchpad_finger_position(device: int, finger: int, touchpad: int = 0) -> Vector2 const` *(since 4.8)*: Returns the position of the specified finger on the specified touchpad on the joypad. The X and Y values, if the specified finger is touching the specified touchpad, are in the range from `0.0` to `1.0`, with `(0.0, 0.0)` representing the top-left corner of the touchpad and `(1.0, 1.0)` representing the bottom-right corner.
- `get_joy_touchpad_finger_pressure(device: int, finger: int, touchpad: int = 0) -> float const` *(since 4.8)*: Returns the pressure of the specified finger on the specified touchpad on the joypad. The return value, if the specified finger is touching the specified touchpad, is in the range from `0.0` to `1.0`.
- `get_joy_touchpad_fingers(device: int, touchpad: int = 0) -> PackedInt32Array const` *(since 4.8)*: Returns an array of finger IDs that are currently touching the specified touchpad on the joypad. If the joypad doesn't have the specified touchpad or no fingers are currently touching this touchpad, this method returns an empty array.
- `get_joy_vibration_duration(device: int) -> float`: Returns the duration of the current vibration effect in seconds.
- `get_joy_vibration_remaining_duration(device: int) -> float` *(since 4.7)*: Returns the remaining duration of the current vibration effect in seconds.
- `get_joy_vibration_strength(device: int) -> Vector2`: Returns the strength of the joypad vibration: x is the strength of the weak motor, and y is the strength of the strong motor.
- `get_last_mouse_screen_velocity() -> Vector2` *(since 4.3)*: Returns the last mouse velocity in screen coordinates. To provide a precise and jitter-free velocity, mouse velocity is only calculated every 0.1s. Therefore, mouse velocity will lag mouse movements.
- `get_last_mouse_velocity() -> Vector2`: Returns the last mouse velocity. To provide a precise and jitter-free velocity, mouse velocity is only calculated every 0.1s. Therefore, mouse velocity will lag mouse movements.
- `get_magnetometer() -> Vector3 const`: Returns the magnetic field strength in micro-Tesla for all axes of the device's magnetometer sensor, if the device has one. Otherwise, the method returns `Vector3.ZERO`.
- `get_mouse_button_mask() -> int const`: Returns mouse buttons as a bitmask. If multiple mouse buttons are pressed at the same time, the bits are added together. Equivalent to `DisplayServer.mouse_get_button_state`.
- `get_vector(negative_x: StringName, positive_x: StringName, negative_y: StringName, positive_y: StringName, deadzone: float = -1.0) -> Vector2 const`: Returns an input vector by specifying four actions for the positive and negative X and Y axes.
- `has_joy_light(device: int) -> bool const` *(since 4.6)*: Returns `true` if the joypad has an LED light that can change colors and/or brightness. See also `set_joy_light`.
- `has_joy_motion_sensors(device: int) -> bool const` *(since 4.7)*: Returns `true` if the joypad has motion sensors (gyroscope and/or accelerometer).
- `has_joy_vibration(device: int) -> bool const` *(since 4.7)*: Returns `true` if the joypad supports vibration. See also `start_joy_vibration`.
- `is_action_just_pressed(action: StringName, exact_match: bool = false) -> bool const`: Returns `true` when the user has `started` pressing the action event in the current frame or physics tick. It will only return `true` on the frame or tick that the user pressed down the button.
- `is_action_just_pressed_by_event(action: StringName, event: InputEvent, exact_match: bool = false) -> bool const` *(since 4.5)*: Returns `true` when the user has `started` pressing the action event in the current frame or physics tick, and the first event that triggered action press in the current frame/physics tick was `event`. It will only return `true` on the frame or tick that the user pressed down the button.
- `is_action_just_released(action: StringName, exact_match: bool = false) -> bool const`: Returns `true` when the user `stops` pressing the action event in the current frame or physics tick. It will only return `true` on the frame or tick that the user releases the button.
- `is_action_just_released_by_event(action: StringName, event: InputEvent, exact_match: bool = false) -> bool const` *(since 4.5)*: Returns `true` when the user `stops` pressing the action event in the current frame or physics tick, and the first event that triggered action release in the current frame/physics tick was `event`. It will only return `true` on the frame or tick that the user releases the button.
- `is_action_pressed(action: StringName, exact_match: bool = false) -> bool const`: Returns `true` if you are pressing the action event.
- `is_anything_pressed() -> bool const`: Returns `true` if any action, key, joypad button, or mouse button is being pressed. This will also return `true` if any action is simulated via code by calling `action_press`.
- `is_joy_button_pressed(device: int, button: int) -> bool const`: Returns `true` if you are pressing the joypad button at index `button`.
- `is_joy_known(device: int) -> bool`: Returns `true` if the system knows the specified device. This means that it sets all button and axis indices. Unknown joypads are not expected to match these constants, but you can still retrieve events from them.
- `is_joy_motion_sensors_auto_calibration_enabled(device: int) -> bool const` *(since 4.8)*: Returns `true` if automatic calibration is enabled on the joypad's motion sensors. Automatic calibration is enabled by default. See also `set_joy_motion_sensors_auto_calibration_enabled`.
- `is_joy_motion_sensors_calibrated(device: int) -> bool const` *(since 4.7)*: Returns `true` if the joypad's motion sensors have been calibrated.
- `is_joy_motion_sensors_calibrating(device: int) -> bool const` *(since 4.7)*: Returns `true` if the joypad's motion sensors are currently being manually calibrated.
- `is_joy_motion_sensors_enabled(device: int) -> bool const` *(since 4.7)*: Returns `true` if the requested joypad has motion sensors (gyroscope and/or accelerometer) and they are currently enabled. See also `set_joy_motion_sensors_enabled` and `has_joy_motion_sensors`.
- `is_joy_vibrating(device: int) -> bool` *(since 4.7)*: Returns `true` if the joypad is still vibrating after a call to `start_joy_vibration`.
- `is_key_label_pressed(keycode: int) -> bool const`: Returns `true` if you are pressing the key with the `keycode` printed on it. You can pass a `Key` constant or any Unicode character code.
- `is_key_pressed(keycode: int) -> bool const`: Returns `true` if you are pressing the Latin key in the current keyboard layout. You can pass a `Key` constant.
- `is_mouse_button_pressed(button: int) -> bool const`: Returns `true` if you are pressing the mouse button specified with `MouseButton`.
- `is_physical_key_pressed(keycode: int) -> bool const`: Returns `true` if you are pressing the key in the physical location on the 101/102-key US QWERTY keyboard. You can pass a `Key` constant.
- `parse_input_event(event: InputEvent) -> void`: Feeds an `InputEvent` to the game. Can be used to artificially trigger input events from code. Also generates `Node._input` calls.
- `remove_joy_mapping(guid: String) -> void`: Removes all mappings from the internal database that match the given GUID. All currently connected joypads that use this GUID will become unmapped.
- `set_accelerometer(value: Vector3) -> void`: Sets the acceleration value of the accelerometer sensor. Can be used for debugging on devices without a hardware sensor, for example in an editor on a PC.
- `set_custom_mouse_cursor(image: Resource, shape: int = 0, hotspot: Vector2 = Vector2(0, 0)) -> void`: Sets a custom mouse cursor image, which is only visible inside the game window, for the given mouse `shape`. The hotspot can also be specified. Passing `null` to the image parameter resets to the system cursor.
- `set_default_cursor_shape(shape: int = 0) -> void`: Sets the default cursor shape to be used in the viewport instead of `CURSOR_ARROW`.
- `set_device_orientation(value: Quaternion) -> void` *(since 4.8)*: Sets the device orientation quaternion. Can be used for debugging on devices without a hardware sensor, for example in an editor on a PC.
- `set_gravity(value: Vector3) -> void`: Sets the gravity value of the accelerometer sensor. Can be used for debugging on devices without a hardware sensor, for example in an editor on a PC.
- `set_gyroscope(value: Vector3) -> void`: Sets the value of the rotation rate of the gyroscope sensor. Can be used for debugging on devices without a hardware sensor, for example in an editor on a PC.
- `set_joy_light(device: int, color: Color) -> void` *(since 4.6)*: Sets the joypad's LED light, if available, to the specified color. See also `has_joy_light`.
- `set_joy_motion_sensors_auto_calibration_enabled(device: int, enable: bool) -> void` *(since 4.8)*: Enables or disables automatic calibration of the joypad's gyroscope. Automatic calibration is enabled by default, so most games don't need to call this or perform any calibration.
- `set_joy_motion_sensors_calibration(device: int, calibration_info: Dictionary) -> void` *(since 4.7)*: Sets the specified joypad's calibration information. See also `get_joy_motion_sensors_calibration`.
- `set_joy_motion_sensors_enabled(device: int, enable: bool) -> void` *(since 4.7)*: Enables or disables the motion sensors (gyroscope and/or accelerometer), if available, on the specified joypad.
- `set_magnetometer(value: Vector3) -> void`: Sets the value of the magnetic field of the magnetometer sensor. Can be used for debugging on devices without a hardware sensor, for example in an editor on a PC.
- `should_ignore_device(vendor_id: int, product_id: int) -> bool const` *(since 4.1)*: Queries whether an input device should be ignored or not. Devices can be ignored by setting the environment variable `SDL_GAMECONTROLLER_IGNORE_DEVICES`. See `SDL documentation` for more information.
- `start_joy_motion_sensors_calibration(device: int) -> void` *(since 4.7)*: Starts the process of manually calibrating the specified joypad's gyroscope, if it has one.
- `start_joy_vibration(device: int, weak_magnitude: float, strong_magnitude: float, duration: float = 0) -> void`: Starts vibrating the joypad. See also `has_joy_vibration` and `is_joy_vibrating`.
- `stop_joy_motion_sensors_calibration(device: int) -> void` *(since 4.7)*: Stops the manual calibration process of the specified joypad's motion sensors.
- `stop_joy_vibration(device: int) -> void`: Stops the vibration of the joypad started with `start_joy_vibration`.
- `vibrate_handheld(duration_ms: int = 500, amplitude: float = -1.0) -> void`: Starts vibrating the handheld device for the specified duration in milliseconds.
- `warp_mouse(position: Vector2) -> void`: Sets the mouse position to the specified vector, provided in pixels and relative to an origin at the upper left corner of the currently focused Window Manager game window.

## Signals

- `joy_connection_changed(device: int, connected: bool)`: Emitted when a joypad device has been connected or disconnected.

## Constants

- `MOUSE_MODE_VISIBLE = 0 [MouseMode]`: Makes the mouse cursor visible if it is hidden.
- `MOUSE_MODE_HIDDEN = 1 [MouseMode]`: Makes the mouse cursor hidden if it is visible.
- `MOUSE_MODE_CAPTURED = 2 [MouseMode]`: Captures the mouse. The mouse will be hidden and its position locked at the center of the window manager's window.
- `MOUSE_MODE_CONFINED = 3 [MouseMode]`: Confines the mouse cursor to the game window, and make it visible.
- `MOUSE_MODE_CONFINED_HIDDEN = 4 [MouseMode]`: Confines the mouse cursor to the game window, and make it hidden.
- `MOUSE_MODE_MAX = 5 [MouseMode]` *(since 4.4)*: Max value of the `MouseMode`.
- `CURSOR_ARROW = 0 [CursorShape]`: Arrow cursor. Standard, default pointing cursor.
- `CURSOR_IBEAM = 1 [CursorShape]`: I-beam cursor. Usually used to show where the text cursor will appear when the mouse is clicked.
- `CURSOR_POINTING_HAND = 2 [CursorShape]`: Pointing hand cursor. Usually used to indicate the pointer is over a link or other interactable item.
- `CURSOR_CROSS = 3 [CursorShape]`: Cross cursor. Typically appears over regions in which a drawing operation can be performed or for selections.
- `CURSOR_WAIT = 4 [CursorShape]`: Wait cursor. Indicates that the application is busy performing an operation, and that it cannot be used during the operation (e.g. something is blocking its main thread).
- `CURSOR_BUSY = 5 [CursorShape]`: Busy cursor. Indicates that the application is busy performing an operation, and that it is still usable during the operation.
- `CURSOR_DRAG = 6 [CursorShape]`: Drag cursor. Usually displayed when dragging something.
- `CURSOR_CAN_DROP = 7 [CursorShape]`: Can drop cursor. Usually displayed when dragging something to indicate that it can be dropped at the current position.
- `CURSOR_FORBIDDEN = 8 [CursorShape]`: Forbidden cursor. Indicates that the current action is forbidden (for example, when dragging something) or that the control at a position is disabled.
- `CURSOR_VSIZE = 9 [CursorShape]`: Vertical resize mouse cursor. A double-headed vertical arrow. It tells the user they can resize the window or the panel vertically.
- `CURSOR_HSIZE = 10 [CursorShape]`: Horizontal resize mouse cursor. A double-headed horizontal arrow. It tells the user they can resize the window or the panel horizontally.
- `CURSOR_BDIAGSIZE = 11 [CursorShape]`: Window resize mouse cursor. The cursor is a double-headed arrow that goes from the bottom left to the top right. It tells the user they can resize the window or the panel both horizontally and vertically.
- `CURSOR_FDIAGSIZE = 12 [CursorShape]`: Window resize mouse cursor. The cursor is a double-headed arrow that goes from the top left to the bottom right, the opposite of `CURSOR_BDIAGSIZE`. It tells the user they can resize the window or the panel both horizontally and vertically.
- `CURSOR_MOVE = 13 [CursorShape]`: Move cursor. Indicates that something can be moved.
- `CURSOR_VSPLIT = 14 [CursorShape]`: Vertical split mouse cursor. On Windows, it's the same as `CURSOR_VSIZE`.
- `CURSOR_HSPLIT = 15 [CursorShape]`: Horizontal split mouse cursor. On Windows, it's the same as `CURSOR_HSIZE`.
- `CURSOR_HELP = 16 [CursorShape]`: Help cursor. Usually a question mark.
