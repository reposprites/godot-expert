# WebSocketPeer (Godot 4.8)

Inherits: `PacketPeer`

A WebSocket connection.

## Properties

- `handshake_headers: PackedStringArray = PackedStringArray()`: The extra HTTP headers to be sent during the WebSocket handshake.
- `heartbeat_interval: float = 0.0` *(since 4.4)*: The interval (in seconds) at which the peer will automatically send WebSocket "ping" control frames. When set to `0`, no "ping" control frames will be sent.
- `inbound_buffer_size: int = 65535`: The size of the input buffer in bytes (roughly the maximum amount of memory that will be allocated for the inbound packets).
- `max_queued_packets: int = 4096`: The maximum amount of packets that will be allowed in the queues (both inbound and outbound).
- `outbound_buffer_size: int = 65535`: The size of the input buffer in bytes (roughly the maximum amount of memory that will be allocated for the outbound packets).
- `supported_protocols: PackedStringArray = PackedStringArray()`: The WebSocket sub-protocols allowed during the WebSocket handshake.

## Methods

- `accept_stream(stream: StreamPeer) -> int`: Accepts a peer connection performing the HTTP handshake as a WebSocket server. The `stream` must be a valid TCP stream retrieved via `TCPServer.take_connection`, or a TLS stream accepted via `StreamPeerTLS.accept_stream`.
- `close(code: int = 1000, reason: String = "") -> void`: Closes this WebSocket connection.
- `connect_to_url(url: String, tls_client_options: TLSOptions = null) -> int`: Connects to the given URL. TLS certificates will be verified against the hostname when connecting using the `wss://` protocol. You can pass the optional `tls_client_options` parameter to customize the trusted certification authorities, or disable the common name verification. See `TLSOptions.client` and `TLSOptions.client_unsafe`.
- `get_close_code() -> int const`: Returns the received WebSocket close frame status code, or `-1` when the connection was not cleanly closed. Only call this method when `get_ready_state` returns `STATE_CLOSED`.
- `get_close_reason() -> String const`: Returns the received WebSocket close frame status reason string. Only call this method when `get_ready_state` returns `STATE_CLOSED`.
- `get_connected_host() -> String const`: Returns the IP address of the connected peer.
- `get_connected_port() -> int const`: Returns the remote port of the connected peer.
- `get_current_outbound_buffered_amount() -> int const`: Returns the current amount of data in the outbound websocket buffer. `Note:` Web exports use WebSocket.bufferedAmount, while other platforms use an internal buffer.
- `get_ready_state() -> int const`: Returns the ready state of the connection.
- `get_requested_url() -> String const`: Returns the URL requested by this peer. The URL is derived from the `url` passed to `connect_to_url` or from the HTTP headers when acting as server (i.e. when using `accept_stream`).
- `get_selected_protocol() -> String const`: Returns the selected WebSocket sub-protocol for this connection or an empty string if the sub-protocol has not been selected yet.
- `poll() -> void`: Updates the connection state and receive incoming packets. Call this function regularly to keep it in a clean state.
- `send(message: PackedByteArray, write_mode: int = 1) -> int`: Sends the given `message` using the desired `write_mode`. When sending a `String`, prefer using `send_text`.
- `send_text(message: String) -> int`: Sends the given `message` using WebSocket text mode. Prefer this method over `PacketPeer.put_packet` when interacting with third-party text-based API (e.g. when using `JSON` formatted messages).
- `set_no_delay(enabled: bool) -> void`: Disable Nagle's algorithm on the underlying TCP socket (default). See `StreamPeerTCP.set_no_delay` for more information.
- `was_string_packet() -> bool const`: Returns `true` if the last received packet was sent as a text payload. See `WriteMode`.

## Constants

- `WRITE_MODE_TEXT = 0 [WriteMode]`: Specifies that WebSockets messages should be transferred as text payload (only valid UTF-8 is allowed).
- `WRITE_MODE_BINARY = 1 [WriteMode]`: Specifies that WebSockets messages should be transferred as binary payload (any byte combination is allowed).
- `STATE_CONNECTING = 0 [State]`: Socket has been created. The connection is not yet open.
- `STATE_OPEN = 1 [State]`: The connection is open and ready to communicate.
- `STATE_CLOSING = 2 [State]`: The connection is in the process of closing. This means a close request has been sent to the remote peer but confirmation has not been received.
- `STATE_CLOSED = 3 [State]`: The connection is closed or couldn't be opened.
