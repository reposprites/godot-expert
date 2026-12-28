# GDScriptLanguageProtocol (Godot 4.8)

Inherits: `JSONRPC`
New in 4.7

GDScript language server.

## Methods

- `get_text_document() -> GDScriptTextDocument` **deprecated** `GDScriptTextDocument` is deprecated.: Returns the language server's `GDScriptTextDocument` instance.
- `get_workspace() -> GDScriptWorkspace`: Returns the language server's `GDScriptWorkspace` instance.
- `initialize(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `initialized(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `is_initialized() -> bool const`: Returns `true` if the language server was initialized by a language server client, `false` otherwise.
- `is_smart_resolve_enabled() -> bool const`: Returns `true` if the language server is providing the smart resolve feature, `false` otherwise. The feature can be configured through the editor settings.
- `notify_client(method: String, params: Variant = null, client_id: int = -1) -> void` **deprecated** Might result in unwanted side effects for connected clients.
- `on_client_connected() -> int` **deprecated** Might result in unwanted side effects for connected clients.
- `on_client_disconnected(client_id: int) -> void` **deprecated** Might result in unwanted side effects for connected clients.
