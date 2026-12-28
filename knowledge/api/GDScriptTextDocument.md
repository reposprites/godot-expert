# GDScriptTextDocument (Godot 4.8)

Inherits: `RefCounted`
New in 4.7
**Deprecated**: 

Document related language server functionality.

## Methods

- `completion(params: Dictionary) -> Array` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `declaration(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `definition(params: Dictionary) -> Array` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `didChange(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `didClose(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `didOpen(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `didSave(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `documentLink(params: Dictionary) -> Array` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `documentSymbol(params: Dictionary) -> Array` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `hover(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `nativeSymbol(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `prepareRename(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `references(params: Dictionary) -> Array` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `rename(params: Dictionary) -> Dictionary` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `resolve(params: Dictionary) -> Dictionary` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `show_native_symbol_in_editor(symbol_id: String) -> void` **deprecated** Use `ScriptEditor.goto_help` instead.
- `signatureHelp(params: Dictionary) -> Variant` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.
- `willSaveWaitUntil(params: Variant) -> void` **deprecated** Accessing LSP endpoints directly might lead to unwanted side effects. Connect to the server via TCP, like a regular language server client.

## Removed (do NOT use, old AI training data may still suggest these)

- `codeLens(params: Dictionary) -> Array` (last seen in 4.7)
- `colorPresentation(params: Dictionary) -> Array` (last seen in 4.7)
- `foldingRange(params: Dictionary) -> Array` (last seen in 4.7)
