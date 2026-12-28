# StreamPeerTLS (Godot 4.8)

Inherits: `StreamPeer`

A stream peer that handles TLS connections.

## Methods

- `accept_stream(stream: StreamPeer, server_options: TLSOptions) -> int`: Accepts a peer connection as a server using the given `server_options`. See `TLSOptions.server`.
- `connect_to_stream(stream: StreamPeer, common_name: String, client_options: TLSOptions = null) -> int`: Connects to a peer using an underlying `StreamPeer` `stream` and verifying the remote certificate is correctly signed for the given `common_name`. You can pass the optional `client_options` parameter to customize the trusted certification authorities, or disable the common name verification. See `TLSOptions.client` and `TLSOptions.client_unsafe`.
- `disconnect_from_stream() -> void`: Disconnects from host.
- `get_status() -> int const`: Returns the status of the connection.
- `get_stream() -> StreamPeer const`: Returns the underlying `StreamPeer` connection, used in `accept_stream` or `connect_to_stream`.
- `poll() -> void`: Poll the connection to check for incoming bytes. Call this right before `StreamPeer.get_available_bytes` for it to work properly.

## Constants

- `STATUS_DISCONNECTED = 0 [Status]`: A status representing a `StreamPeerTLS` that is disconnected.
- `STATUS_HANDSHAKING = 1 [Status]`: A status representing a `StreamPeerTLS` during handshaking.
- `STATUS_CONNECTED = 2 [Status]`: A status representing a `StreamPeerTLS` that is connected to a host.
- `STATUS_ERROR = 3 [Status]`: A status representing a `StreamPeerTLS` in error state.
- `STATUS_ERROR_HOSTNAME_MISMATCH = 4 [Status]`: An error status that shows a mismatch in the TLS certificate domain presented by the host and the domain requested for validation.
