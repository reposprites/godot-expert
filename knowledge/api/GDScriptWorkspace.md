# GDScriptWorkspace (Godot 4.8)

Inherits: `RefCounted`
New in 4.7

Workspace related language server functionality.

## Methods

- `apply_new_signal(obj: Object, function: String, args: PackedStringArray) -> void` **deprecated** Might result in unwanted side effects for connected clients.
- `didDeleteFiles(params: Dictionary) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `generate_script_api(path: String) -> Dictionary`: Returns the interface of the script in a machine-readable format.
- `get_file_path(uri: String) -> String`: Converts a URI to a file path.
- `get_file_uri(path: String) -> String const`: Converts a file path to a URI.
- `parse_local_script(path: String) -> int` **deprecated** Might result in unwanted side effects for connected clients.
- `parse_script(path: String, content: String) -> int` **deprecated** Might result in unwanted side effects for connected clients.
- `publish_diagnostics(path: String) -> void` **deprecated** Might result in unwanted side effects for connected clients.
