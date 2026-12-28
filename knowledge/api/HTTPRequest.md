# HTTPRequest (Godot 4.8)

Inherits: `Node`

A node with the ability to send HTTP(S) requests.

## Properties

- `accept_gzip: bool = true`: If `true`, this header will be added to each request: `Accept-Encoding: gzip, deflate` telling servers that it's okay to compress response bodies.
- `append_to_download_file: bool = false` *(since 4.8)*: If `true` and the server responds with HTTP status code `206 Partial Content`, the response body will be appended to the existing `download_file` instead of overwriting it. If the server responds with `200 OK` (e.g. if it does not support range requests), the file will be overwritten as usual.
- `body_size_limit: int = -1`: Maximum allowed size for response bodies. If the response body is compressed, this will be used as the maximum allowed size for the decompressed body.
- `download_chunk_size: int = 65536`: The size of the buffer used and maximum bytes to read per iteration. See `HTTPClient.read_chunk_size`.
- `download_file: String = ""`: The file to download into. Will output any received file into it.
- `keep_partial_download: bool = false` *(since 4.8)*: If `true`, the partially downloaded file set via `download_file` will not be deleted when the request fails or is canceled. This allows resuming an interrupted download later by sending a new request with an HTTP `Range` header and `append_to_download_file` set to `true`.
- `max_redirects: int = 8`: Maximum number of allowed redirects.
- `timeout: float = 0.0`: The duration to wait before a request times out, in seconds (independent of `Engine.time_scale`). If `timeout` is set to `0.0`, the request will never time out.
- `use_threads: bool = false`: If `true`, multithreading is used to improve performance.

## Methods

- `cancel_request() -> void`: Cancels the current request.
- `get_body_size() -> int const`: Returns the response body length.
- `get_downloaded_bytes() -> int const`: Returns the number of bytes this HTTPRequest downloaded.
- `get_http_client_status() -> int const`: Returns the current status of the underlying `HTTPClient`.
- `request(url: String, custom_headers: PackedStringArray = PackedStringArray(), method: int = 0, request_data: String = "") -> int`: Creates request on the underlying `HTTPClient`. If there is no configuration errors, it tries to connect using `HTTPClient.connect_to_host` and passes parameters onto `HTTPClient.request`.
- `request_raw(url: String, custom_headers: PackedStringArray = PackedStringArray(), method: int = 0, request_data_raw: PackedByteArray = PackedByteArray()) -> int`: Creates request on the underlying `HTTPClient` using a raw array of bytes for the request body. If there is no configuration errors, it tries to connect using `HTTPClient.connect_to_host` and passes parameters onto `HTTPClient.request`.
- `set_http_proxy(host: String, port: int) -> void`: Sets the proxy server for HTTP requests.
- `set_https_proxy(host: String, port: int) -> void`: Sets the proxy server for HTTPS requests.
- `set_tls_options(client_options: TLSOptions) -> void`: Sets the `TLSOptions` to be used when connecting to an HTTPS server. See `TLSOptions.client`.

## Signals

- `request_completed(result: int, response_code: int, headers: PackedStringArray, body: PackedByteArray)`: Emitted when a request is completed.

## Constants

- `RESULT_SUCCESS = 0 [Result]`: Request successful.
- `RESULT_CHUNKED_BODY_SIZE_MISMATCH = 1 [Result]`: Request failed due to a mismatch between the expected and actual chunked body size during transfer. Possible causes include network errors, server misconfiguration, or issues with chunked encoding.
- `RESULT_CANT_CONNECT = 2 [Result]`: Request failed while connecting.
- `RESULT_CANT_RESOLVE = 3 [Result]`: Request failed while resolving.
- `RESULT_CONNECTION_ERROR = 4 [Result]`: Request failed due to connection (read/write) error.
- `RESULT_TLS_HANDSHAKE_ERROR = 5 [Result]`: Request failed on TLS handshake.
- `RESULT_NO_RESPONSE = 6 [Result]`: Request does not have a response (yet).
- `RESULT_BODY_SIZE_LIMIT_EXCEEDED = 7 [Result]`: Request exceeded its maximum size limit, see `body_size_limit`.
- `RESULT_BODY_DECOMPRESS_FAILED = 8 [Result]`: Request failed due to an error while decompressing the response body. Possible causes include unsupported or incorrect compression format, corrupted data, or incomplete transfer.
- `RESULT_REQUEST_FAILED = 9 [Result]`: Request failed (currently unused).
- `RESULT_DOWNLOAD_FILE_CANT_OPEN = 10 [Result]`: HTTPRequest couldn't open the download file.
- `RESULT_DOWNLOAD_FILE_WRITE_ERROR = 11 [Result]`: HTTPRequest couldn't write to the download file.
- `RESULT_REDIRECT_LIMIT_REACHED = 12 [Result]`: Request reached its maximum redirect limit, see `max_redirects`.
- `RESULT_TIMEOUT = 13 [Result]`: Request failed due to a timeout. If you expect requests to take a long time, try increasing the value of `timeout` or setting it to `0.0` to remove the timeout completely.
