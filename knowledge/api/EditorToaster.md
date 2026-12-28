# EditorToaster (Godot 4.8)

Inherits: `HBoxContainer`
New in 4.4

Manages toast notifications within the editor.

## Methods

- `push_toast(message: String, severity: int = 0, tooltip: String = "") -> void`: Pushes a toast notification to the editor for display.

## Constants

- `SEVERITY_INFO = 0 [Severity]`: Toast will display with an INFO severity.
- `SEVERITY_WARNING = 1 [Severity]`: Toast will display with a WARNING severity and have a corresponding color.
- `SEVERITY_ERROR = 2 [Severity]`: Toast will display with an ERROR severity and have a corresponding color.
