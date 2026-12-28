# EditorExportPlatform (Godot 4.8)

Inherits: `RefCounted`

Identifies a supported export platform, and internally provides the functionality of exporting to that platform.

## Methods

- `add_message(type: int, category: String, message: String) -> void` *(since 4.4)*: Adds a message to the export log that will be displayed when exporting ends.
- `clear_messages() -> void` *(since 4.4)*: Clears the export log.
- `create_preset() -> EditorExportPreset` *(since 4.4)*: Create a new preset for this platform.
- `export_pack(preset: EditorExportPreset, debug: bool, path: String, flags: int = 0) -> int` *(since 4.4)*: Creates a PCK archive at `path` for the specified `preset`.
- `export_pack_patch(preset: EditorExportPreset, debug: bool, path: String, patches: PackedStringArray = PackedStringArray(), flags: int = 0) -> int` *(since 4.4)*: Creates a patch PCK archive at `path` for the specified `preset`, containing only the files that have changed since the last patch.
- `export_project(preset: EditorExportPreset, debug: bool, path: String, flags: int = 0, notify: bool = true) -> int` *(since 4.4)*: Creates a full project at `path` for the specified `preset`. If `notify` is `true`, plugins using `EditorExportPlugin._export_begin` will be called during the process.
- `export_project_files(preset: EditorExportPreset, debug: bool, save_cb: Callable, shared_cb: Callable = Callable()) -> int` *(since 4.4)*: Exports project files for the specified preset. This method can be used to implement custom export format, other than PCK and ZIP. One of the callbacks is called for each exported file.
- `export_zip(preset: EditorExportPreset, debug: bool, path: String, flags: int = 0) -> int` *(since 4.4)*: Create a ZIP archive at `path` for the specified `preset`.
- `export_zip_patch(preset: EditorExportPreset, debug: bool, path: String, patches: PackedStringArray = PackedStringArray(), flags: int = 0) -> int` *(since 4.4)*: Create a patch ZIP archive at `path` for the specified `preset`, containing only the files that have changed since the last patch.
- `find_export_template(template_file_name: String) -> Dictionary const` *(since 4.4)*: Locates export template for the platform, and returns `Dictionary` with the following keys: `path: String` and `error: String`. This method is provided for convenience and custom export platforms aren't required to use it or keep export templates stored in the same way official templates are.
- `gen_export_flags(flags: int) -> PackedStringArray` *(since 4.4)*: Generates array of command line arguments for the default export templates for the debug flags and editor settings.
- `get_current_presets() -> Array const` *(since 4.4)*: Returns array of `EditorExportPreset`s for this platform.
- `get_forced_export_files(preset: EditorExportPreset = null) -> PackedStringArray static` *(since 4.4)*: Returns array of core file names that always should be exported regardless of preset config.
- `get_internal_export_files(preset: EditorExportPreset, debug: bool) -> Dictionary` *(since 4.4)*: Returns additional files that should always be exported regardless of preset configuration, and are not part of the project source. The returned `Dictionary` contains filename keys (`String`) and their corresponding raw data (`PackedByteArray`).
- `get_message_category(index: int) -> String const` *(since 4.4)*: Returns the message category for the message with the given `index`.
- `get_message_count() -> int const` *(since 4.4)*: Returns the number of messages in the export log.
- `get_message_text(index: int) -> String const` *(since 4.4)*: Returns the text for the message with the given `index`.
- `get_message_type(index: int) -> int const` *(since 4.4)*: Returns the type for the message with the given `index`.
- `get_os_name() -> String const` *(since 4.2)*: Returns the name of the export operating system handled by this `EditorExportPlatform` class, as a friendly string. Possible return values are `Windows`, `Linux`, `macOS`, `Android`, `iOS`, and `Web`.
- `get_worst_message_type() -> int const` *(since 4.4)*: Returns most severe message type currently present in the export log.
- `save_pack(preset: EditorExportPreset, debug: bool, path: String, embed: bool = false) -> Dictionary` *(since 4.4)*: Saves PCK archive and returns `Dictionary` with the following keys: `result: Error`, `so_files: Array` (array of the shared/static objects which contains dictionaries with the following keys: `path: String`, `tags: PackedStringArray`, and `target_folder: String`).
- `save_pack_patch(preset: EditorExportPreset, debug: bool, path: String) -> Dictionary` *(since 4.4)*: Saves patch PCK archive and returns `Dictionary` with the following keys: `result: Error`, `so_files: Array` (array of the shared/static objects which contains dictionaries with the following keys: `path: String`, `tags: PackedStringArray`, and `target_folder: String`).
- `save_zip(preset: EditorExportPreset, debug: bool, path: String) -> Dictionary` *(since 4.4)*: Saves ZIP archive and returns `Dictionary` with the following keys: `result: Error`, `so_files: Array` (array of the shared/static objects which contains dictionaries with the following keys: `path: String`, `tags: PackedStringArray`, and `target_folder: String`).
- `save_zip_patch(preset: EditorExportPreset, debug: bool, path: String) -> Dictionary` *(since 4.4)*: Saves patch ZIP archive and returns `Dictionary` with the following keys: `result: Error`, `so_files: Array` (array of the shared/static objects which contains dictionaries with the following keys: `path: String`, `tags: PackedStringArray`, and `target_folder: String`).
- `ssh_push_to_remote(host: String, port: String, scp_args: PackedStringArray, src_file: String, dst_file: String) -> int const` *(since 4.4)*: Uploads specified file over SCP protocol to the remote host.
- `ssh_run_on_remote(host: String, port: String, ssh_arg: PackedStringArray, cmd_args: String, output: Array = [], port_fwd: int = -1) -> int const` *(since 4.4)*: Executes specified command on the remote host via SSH protocol and returns command output in the `output`.
- `ssh_run_on_remote_no_wait(host: String, port: String, ssh_args: PackedStringArray, cmd_args: String, port_fwd: int = -1) -> int const` *(since 4.4)*: Executes specified command on the remote host via SSH protocol and returns process ID (on the remote host) without waiting for command to finish.

## Constants

- `EXPORT_MESSAGE_NONE = 0 [ExportMessageType]` *(since 4.4)*: Invalid message type used as the default value when no type is specified.
- `EXPORT_MESSAGE_INFO = 1 [ExportMessageType]` *(since 4.4)*: Message type for informational messages that have no effect on the export.
- `EXPORT_MESSAGE_WARNING = 2 [ExportMessageType]` *(since 4.4)*: Message type for warning messages that should be addressed but still allow to complete the export.
- `EXPORT_MESSAGE_ERROR = 3 [ExportMessageType]` *(since 4.4)*: Message type for error messages that must be addressed and fail the export.
- `DEBUG_FLAG_DUMB_CLIENT = 1 [DebugFlags]` *(since 4.4)*: Flag is set if the remotely debugged project is expected to use the remote file system. If set, `gen_export_flags` will append `--remote-fs` and `--remote-fs-password` (if `EditorSettings.filesystem/file_server/password` is defined) command line arguments to the returned list.
- `DEBUG_FLAG_REMOTE_DEBUG = 2 [DebugFlags]` *(since 4.4)*: Flag is set if remote debug is enabled. If set, `gen_export_flags` will append `--remote-debug` and `--breakpoints` (if breakpoints are selected in the script editor or added by the plugin) command line arguments to the returned list.
- `DEBUG_FLAG_REMOTE_DEBUG_LOCALHOST = 4 [DebugFlags]` *(since 4.4)*: Flag is set if remotely debugged project is running on the localhost. If set, `gen_export_flags` will use `localhost` instead of `EditorSettings.network/debug/remote_host` as remote debugger host.
- `DEBUG_FLAG_VIEW_COLLISIONS = 8 [DebugFlags]` *(since 4.4)*: Flag is set if the "Visible Collision Shapes" remote debug option is enabled. If set, `gen_export_flags` will append the `--debug-collisions` command line argument to the returned list.
- `DEBUG_FLAG_VIEW_NAVIGATION = 16 [DebugFlags]` *(since 4.4)*: Flag is set if the "Visible Navigation" remote debug option is enabled. If set, `gen_export_flags` will append the `--debug-navigation` command line argument to the returned list.
