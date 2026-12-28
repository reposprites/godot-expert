# JSONRPC (Godot 4.8)

Inherits: `Object`

A helper to handle dictionaries which look like JSONRPC documents.

## Methods

- `make_notification(method: String, params: Variant) -> Dictionary`: Returns a dictionary in the form of a JSON-RPC notification. Notifications are one-shot messages which do not expect a response.
- `make_request(method: String, params: Variant, id: Variant) -> Dictionary`: Returns a dictionary in the form of a JSON-RPC request. Requests are sent to a server with the expectation of a response. The ID field is used for the server to specify which exact request it is responding to.
- `make_response(result: Variant, id: Variant) -> Dictionary`: When a server has received and processed a request, it is expected to send a response. If you did not want a response then you need to have sent a Notification instead.
- `make_response_error(code: int, message: String, id: Variant = null) -> Dictionary const`: Creates a response which indicates a previous reply has failed in some way.
- `process_action(action: Variant, recurse: bool = false) -> Variant`: Given a Dictionary which takes the form of a JSON-RPC request: unpack the request and run it. Methods are resolved by looking at the field called "method" and looking for an equivalently named function in the JSONRPC object. If one is found that method is called.
- `process_string(action: String) -> String`
- `set_method(name: String, callback: Callable) -> void` *(since 4.5)*: Registers a callback for the given method name.

## Constants

- `PARSE_ERROR = -32700 [ErrorCode]`: The request could not be parsed as it was not valid by JSON standard (`JSON.parse` failed).
- `INVALID_REQUEST = -32600 [ErrorCode]`: A method call was requested but the request's format is not valid.
- `METHOD_NOT_FOUND = -32601 [ErrorCode]`: A method call was requested but no function of that name existed in the JSONRPC subclass.
- `INVALID_PARAMS = -32602 [ErrorCode]`: A method call was requested but the given method parameters are not valid. Not used by the built-in JSONRPC.
- `INTERNAL_ERROR = -32603 [ErrorCode]`: An internal error occurred while processing the request. Not used by the built-in JSONRPC.

## Removed (do NOT use, old AI training data may still suggest these)

- `set_scope(scope: String, target: Object) -> void` (last seen in 4.4)
