# OS (Godot 4.8)

Inherits: `Object`

Provides access to common operating system functionalities.

## Properties

- `delta_smoothing: bool = true` *(since 4.1)*: If `true`, the engine filters the time delta measured between each frame, and attempts to compensate for random variation. This only works on systems where V-Sync is active.
- `low_processor_usage_mode: bool = false`: If `true`, the engine optimizes for low processor usage by only refreshing the screen if needed. Can improve battery consumption on mobile.
- `low_processor_usage_mode_sleep_usec: int = 6900`: The amount of sleeping between frames when the low-processor usage mode is enabled, in microseconds. Higher values will result in lower CPU usage. See also `low_processor_usage_mode`.

## Methods

- `add_logger(logger: Logger) -> void` *(since 4.5)*: Add a custom logger to intercept the internal message stream.
- `alert(text: String, title: String = "Alert!") -> void`: Displays a modal dialog box using the host platform's implementation. The engine execution is blocked until the dialog is closed.
- `close_midi_inputs() -> void`: Shuts down the system MIDI driver. Godot will no longer receive `InputEventMIDI`. See also `open_midi_inputs` and `get_connected_midi_inputs`.
- `crash(message: String) -> void`: Crashes the engine (or the editor if called within a `@tool` script). See also `kill`.
- `create_instance(arguments: PackedStringArray) -> int`: Creates a new instance of Godot that runs independently. The `arguments` are used in the given order and separated by a space.
- `create_process(path: String, arguments: PackedStringArray, open_console: bool = false) -> int`: Creates a new process that runs independently of Godot. It will not terminate when Godot terminates. The path specified in `path` must exist and be an executable file or macOS `.app` bundle. The path is resolved based on the current platform. The `arguments` are used in the given order and separated by a space.
- `delay_msec(msec: int) -> void const`: Delays execution of the current thread by `msec` milliseconds. `msec` must be greater than or equal to `0`. Otherwise, `delay_msec` does nothing and prints an error message.
- `delay_usec(usec: int) -> void const`: Delays execution of the current thread by `usec` microseconds. `usec` must be greater than or equal to `0`. Otherwise, `delay_usec` does nothing and prints an error message.
- `execute(path: String, arguments: PackedStringArray, output: Array = [], read_stderr: bool = false, open_console: bool = false) -> int`: Executes the given process in a `blocking` way. The file specified in `path` must exist and be executable. The system path resolution will be used. The `arguments` are used in the given order, separated by spaces, and wrapped in quotes.
- `execute_with_pipe(path: String, arguments: PackedStringArray, blocking: bool = true) -> Dictionary` *(since 4.3)*: Creates a new process that runs independently of Godot with redirected IO. It will not terminate when Godot terminates. The path specified in `path` must exist and be an executable file or macOS `.app` bundle. The path is resolved based on the current platform. The `arguments` are used in the given order and separated by a space.
- `find_keycode_from_string(string: String) -> int const`: Finds the keycode for the given string. The returned values are equivalent to the `Key` constants.
- `get_cache_dir() -> String const`: Returns the `global` cache data directory according to the operating system's standards.
- `get_cmdline_args() -> PackedStringArray`: Returns the command-line arguments passed to the engine, excluding arguments processed by the engine, such as `--headless` and `--fullscreen`.
- `get_cmdline_user_args() -> PackedStringArray`: Returns the command-line user arguments passed to the engine. User arguments are ignored by the engine and reserved for the user. They are passed after the double dash `--` argument. `++` may be used when `--` is intercepted by another program (such as `startx`).
- `get_config_dir() -> String const`: Returns the `global` user configuration directory according to the operating system's standards.
- `get_connected_midi_inputs() -> PackedStringArray`: Returns an array of connected MIDI device names, if they exist. Returns an empty array if the system MIDI driver has not previously been initialized with `open_midi_inputs`. See also `close_midi_inputs`.
- `get_data_dir() -> String const`: Returns the `global` user data directory according to the operating system's standards.
- `get_distribution_name() -> String const`: Returns the name of the distribution for Linux and BSD platforms (e.g. "Ubuntu", "Manjaro", "OpenBSD", etc.).
- `get_entropy(size: int) -> PackedByteArray` *(since 4.3)*: Generates a `PackedByteArray` of cryptographically secure random bytes with given `size`.
- `get_environment(variable: String) -> String const`: Returns the value of the given environment variable, or an empty string if `variable` doesn't exist.
- `get_executable_path() -> String const`: Returns the file path to the current engine executable.
- `get_granted_permissions() -> PackedStringArray const`: On Android devices: Returns the list of dangerous permissions that have been granted.
- `get_keycode_string(code: int) -> String const`: Returns the given keycode as a `String`.
- `get_locale() -> String const`: Returns the host OS locale as a `String` of the form `language_Script_COUNTRY_VARIANT@extra`. Every substring after `language` is optional and may not exist.
- `get_locale_language() -> String const`: Returns the host OS locale's 2 or 3-letter `language code` as a string which should be consistent on all platforms. This is equivalent to extracting the `language` part of the `get_locale` string.
- `get_main_thread_id() -> int const`: Returns the ID of the main thread. See `get_thread_caller_id`.
- `get_memory_info() -> Dictionary const` *(since 4.1)*: Returns a `Dictionary` containing information about the current memory with the following entries:
- `get_model_name() -> String const`: Returns the model name of the current device.
- `get_name() -> String const`: Returns the name of the host platform.
- `get_preferred_locales() -> PackedStringArray const` *(since 4.8)*: Returns an array of locales preferred by the user, in order of preference. Each locale is as a `String` on the form `language_Script_COUNTRY_VARIANT@extra`. Every substring after `language` is optional and may not exist.
- `get_process_exit_code(pid: int) -> int const` *(since 4.3)*: Returns the exit code of a spawned process once it has finished running (see `is_process_running`).
- `get_process_id() -> int const`: Returns the number used by the host machine to uniquely identify this application.
- `get_processor_count() -> int const`: Returns the number of `logical` CPU cores available on the host machine. On CPUs with HyperThreading enabled, this number will be greater than the number of `physical` CPU cores.
- `get_processor_name() -> String const`: Returns the full name of the CPU model on the host machine (e.g. `"Intel(R) Core(TM) i7-6700K CPU @ 4.00GHz"`).
- `get_restart_on_exit_arguments() -> PackedStringArray const`: Returns the list of command line arguments that will be used when the project automatically restarts using `set_restart_on_exit`. See also `is_restart_on_exit_set`.
- `get_static_memory_peak_usage() -> int const`: Returns the maximum amount of static memory used. Only works in debug builds.
- `get_static_memory_usage() -> int const`: Returns the amount of static memory being used by the program in bytes. Only works in debug builds.
- `get_stderr_type() -> int const` *(since 4.4)*: Returns the type of the standard error device.
- `get_stdin_type() -> int const` *(since 4.4)*: Returns the type of the standard input device.
- `get_stdout_type() -> int const` *(since 4.4)*: Returns the type of the standard output device.
- `get_system_ca_certificates() -> String` *(since 4.3)*: Returns the list of certification authorities trusted by the operating system as a string of concatenated certificates in PEM format.
- `get_system_dir(dir: int, shared_storage: bool = true) -> String const`: Returns the path to commonly used folders across different platforms, as defined by `dir`. See the `SystemDir` constants for available locations.
- `get_system_font_path(font_name: String, weight: int = 400, stretch: int = 100, italic: bool = false) -> String const`: Returns the path to the system font file with `font_name` and style. Returns an empty string if no matching fonts found.
- `get_system_font_path_for_text(font_name: String, text: String, locale: String = "", script: String = "", weight: int = 400, stretch: int = 100, italic: bool = false) -> PackedStringArray const`: Returns an array of the system substitute font file paths, which are similar to the font with `font_name` and style for the specified text, locale, and script. Returns an empty array if no matching fonts found.
- `get_system_fonts() -> PackedStringArray const`: Returns the list of font family names available.
- `get_temp_dir() -> String const` *(since 4.4)*: Returns the `global` temporary data directory according to the operating system's standards.
- `get_thread_caller_id() -> int const`: Returns the ID of the current thread. This can be used in logs to ease debugging of multi-threaded applications.
- `get_unique_id() -> String const`: Returns a string that is unique to the device.
- `get_user_data_dir() -> String const`: Returns the absolute directory path where user data is written (the `user://` directory in Godot). The path depends on the project name and `ProjectSettings.application/config/use_custom_user_dir`.
- `get_version() -> String const`: Returns the exact production and build version of the operating system. This is different from the branded version used in marketing. This helps to distinguish between different releases of operating systems, including minor versions, and insider and custom builds.
- `get_version_alias() -> String const` *(since 4.4)*: Returns the branded version used in marketing, followed by the build number (on Windows), the version number (on macOS), or the SDK version and incremental build number (on Android). Examples include `11 (build 22000)`, `Sequoia (15.0.0)`, and `15 (SDK 35 build abc528-11988f)`.
- `get_video_adapter_driver_info() -> PackedStringArray const`: Returns the video adapter driver name and version for the user's currently active graphics card, as a `PackedStringArray`. See also `RenderingServer.get_video_adapter_api_version`.
- `has_environment(variable: String) -> bool const`: Returns `true` if the environment variable with the name `variable` exists.
- `has_feature(tag_name: String) -> bool const`: Returns `true` if the feature for the given feature tag is supported in the currently running instance, depending on the platform, build, etc. Can be used to check whether you're currently running a debug build, on a certain platform or arch, etc. Refer to the `Feature Tags` documentation for more details.
- `is_debug_build() -> bool const`: Returns `true` if the Godot binary used to run the project is a `debug` export template, or when running in the editor.
- `is_keycode_unicode(code: int) -> bool const`: Returns `true` if the input keycode corresponds to a Unicode character. For a list of codes, see the `Key` constants.
- `is_process_running(pid: int) -> bool const`: Returns `true` if the child process ID (`pid`) is still running or `false` if it has terminated. `pid` must be a valid ID generated from `create_process`.
- `is_restart_on_exit_set() -> bool const`: Returns `true` if the project will automatically restart when it exits for any reason, `false` otherwise. See also `set_restart_on_exit` and `get_restart_on_exit_arguments`.
- `is_sandboxed() -> bool const` *(since 4.2)*: Returns `true` if the application is running in the sandbox.
- `is_stdout_verbose() -> bool const`: Returns `true` if the engine was executed with the `--verbose` or `-v` command line argument, or if `ProjectSettings.debug/settings/stdout/verbose_stdout` is `true`. See also `@GlobalScope.print_verbose`.
- `is_userfs_persistent() -> bool const`: Returns `true` if the `user://` file system is persistent, that is, its state is the same after a player quits and starts the game again. Relevant to the Web platform, where this persistence may be unavailable.
- `kill(pid: int) -> int`: Kill (terminate) the process identified by the given process ID (`pid`), such as the ID returned by `execute` in non-blocking mode. See also `crash`.
- `move_to_trash(path: String) -> int const`: Moves the file or directory at the given `path` to the system's recycle bin. See also `DirAccess.remove`.
- `open_midi_inputs() -> void`: Initializes the singleton for the system MIDI driver, allowing Godot to receive `InputEventMIDI`. See also `get_connected_midi_inputs` and `close_midi_inputs`.
- `open_with_program(program_path: String, paths: PackedStringArray) -> int` *(since 4.5)*: Opens one or more files/directories with the specified application. The `program_path` specifies the path to the application to use for opening the files, and `paths` contains an array of file/directory paths to open.
- `read_buffer_from_stdin(buffer_size: int = 1024) -> PackedByteArray` *(since 4.4)*: Reads a user input as raw data from the standard input. This operation can be `blocking`, which causes the window to freeze if `read_buffer_from_stdin` is called on the main thread.
- `read_string_from_stdin(buffer_size: int = 1024) -> String`: Reads a user input as a UTF-8 encoded string from the standard input. This operation can be `blocking`, which causes the window to freeze if `read_string_from_stdin` is called on the main thread.
- `remove_logger(logger: Logger) -> void` *(since 4.5)*: Remove a custom logger added by `add_logger`.
- `request_permission(name: String) -> bool`: Requests permission from the OS for the given `name`. Returns `true` if the permission has already been granted. See also `MainLoop.on_request_permissions_result`.
- `request_permissions() -> bool`: Requests `dangerous` permissions from the OS. Returns `true` if permissions have already been granted. See also `MainLoop.on_request_permissions_result`.
- `revoke_granted_permissions() -> void` *(since 4.2)*: On macOS (sandboxed applications only), this function clears list of user selected folders accessible to the application.
- `set_environment(variable: String, value: String) -> void const`: Sets the value of the environment variable `variable` to `value`. The environment variable will be set for the Godot process and any process executed with `execute` after running `set_environment`. The environment variable will `not` persist to processes run after the Godot process was terminated.
- `set_restart_on_exit(restart: bool, arguments: PackedStringArray = PackedStringArray()) -> void`: If `restart` is `true`, restarts the project automatically when it is exited with `SceneTree.quit` or `Node.NOTIFICATION_WM_CLOSE_REQUEST`. Command-line `arguments` can be supplied. To restart the project with the same command line arguments as originally used to run the project, pass `get_cmdline_args` as the value for `arguments`.
- `set_thread_name(name: String) -> int`: Assigns the given name to the current thread. Returns `ERR_UNAVAILABLE` if unavailable on the current platform.
- `set_use_file_access_save_and_swap(enabled: bool) -> void`: If `enabled` is `true`, when opening a file for writing, a temporary file is used in its place. When closed, it is automatically applied to the target file.
- `shell_open(uri: String) -> int`: Requests the OS to open a resource identified by `uri` with the most appropriate program. For example:
- `shell_show_in_file_manager(file_or_dir_path: String, open_folder: bool = true) -> int` *(since 4.1)*: Requests the OS to open the file manager, navigate to the given `file_or_dir_path` and select the target file or folder.
- `unset_environment(variable: String) -> void const`: Removes the given environment variable from the current environment, if it exists. The `variable` name cannot be empty or include the `=` character. The environment variable will be removed for the Godot process and any process executed with `execute` after running `unset_environment`. The removal of the environment variable will `not` persist to processes run after the Godot process was terminated.

## Constants

- `RENDERING_DRIVER_VULKAN = 0 [RenderingDriver]` **deprecated** This constant is not used by the engine.: The Vulkan rendering driver. It requires Vulkan 1.0 support and automatically uses features from Vulkan 1.1, 1.2, and 1.3 if available.
- `RENDERING_DRIVER_OPENGL3 = 1 [RenderingDriver]` **deprecated** This constant is not used by the engine.: The OpenGL 3 rendering driver. It uses OpenGL 3.3 Core Profile on desktop platforms, OpenGL ES 3.0 on mobile devices, and WebGL 2.0 on Web.
- `RENDERING_DRIVER_D3D12 = 2 [RenderingDriver]` *(since 4.3)* **deprecated** This constant is not used by the engine.: The Direct3D 12 rendering driver. It requires the 12_0 feature level and Shader Model 6.0 support.
- `RENDERING_DRIVER_METAL = 3 [RenderingDriver]` *(since 4.4)* **deprecated** This constant is not used by the engine.: The Metal rendering driver.
- `SYSTEM_DIR_DESKTOP = 0 [SystemDir]`: Refers to the Desktop directory path.
- `SYSTEM_DIR_DCIM = 1 [SystemDir]`: Refers to the DCIM (Digital Camera Images) directory path.
- `SYSTEM_DIR_DOCUMENTS = 2 [SystemDir]`: Refers to the Documents directory path.
- `SYSTEM_DIR_DOWNLOADS = 3 [SystemDir]`: Refers to the Downloads directory path.
- `SYSTEM_DIR_MOVIES = 4 [SystemDir]`: Refers to the Movies (or Videos) directory path.
- `SYSTEM_DIR_MUSIC = 5 [SystemDir]`: Refers to the Music directory path.
- `SYSTEM_DIR_PICTURES = 6 [SystemDir]`: Refers to the Pictures directory path.
- `SYSTEM_DIR_RINGTONES = 7 [SystemDir]`: Refers to the Ringtones directory path.
- `STD_HANDLE_INVALID = 0 [StdHandleType]` *(since 4.4)*: Standard I/O device is invalid. No data can be received from or sent to these standard I/O devices.
- `STD_HANDLE_CONSOLE = 1 [StdHandleType]` *(since 4.4)*: Standard I/O device is a console. This typically occurs when Godot is run from a terminal with no redirection. This is also used for all standard I/O devices when running Godot from the editor, at least on desktop platforms.
- `STD_HANDLE_FILE = 2 [StdHandleType]` *(since 4.4)*: Standard I/O device is a regular file. This typically occurs with redirection from a terminal, e.g. `godot > stdout.txt`, `godot < stdin.txt` or `godot > stdout_stderr.txt 2>&1`.
- `STD_HANDLE_PIPE = 3 [StdHandleType]` *(since 4.4)*: Standard I/O device is a FIFO/pipe. This typically occurs with pipe usage from a terminal, e.g. `echo "Hello" | godot`.
- `STD_HANDLE_UNKNOWN = 4 [StdHandleType]` *(since 4.4)*: Standard I/O device type is unknown.
