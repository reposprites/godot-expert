# WebSocketMultiplayerPeer (Godot 4.8)

Inherits: `MultiplayerPeer`

Base class for WebSocket server and client.

## Properties

- `handshake_headers: PackedStringArray = PackedStringArray()`: The extra headers to use during handshake. See `WebSocketPeer.handshake_headers` for more details.
- `handshake_timeout: float = 3.0`: The maximum time each peer can stay in a connecting state before being dropped.
- `inbound_buffer_size: int = 65535`: The inbound buffer size for connected peers. See `WebSocketPeer.inbound_buffer_size` for more details.
- `max_queued_packets: int = 4096`: The maximum number of queued packets for connected peers. See `WebSocketPeer.max_queued_packets` for more details.
- `outbound_buffer_size: int = 65535`: The outbound buffer size for connected peers. See `WebSocketPeer.outbound_buffer_size` for more details.
- `supported_protocols: PackedStringArray = PackedStringArray()`: The supported WebSocket sub-protocols. See `WebSocketPeer.supported_protocols` for more details.

## Methods

- `create_client(url: String, tls_client_options: TLSOptions = null) -> int`: Starts a new multiplayer client connecting to the given `url`. TLS certificates will be verified against the hostname when connecting using the `wss://` protocol. You can pass the optional `tls_client_options` parameter to customize the trusted certification authorities, or disable the common name verification. See `TLSOptions.client` and `TLSOptions.client_unsafe`.
- `create_server(port: int, bind_address: String = "*", tls_server_options: TLSOptions = null) -> int`: Starts a new multiplayer server listening on the given `port`. You can optionally specify a `bind_address`, and provide valid `tls_server_options` to use TLS. See `TLSOptions.server`.
- `get_peer(peer_id: int) -> WebSocketPeer const`: Returns the `WebSocketPeer` associated to the given `peer_id`.
- `get_peer_address(id: int) -> String const`: Returns the IP address of the given peer.
- `get_peer_port(id: int) -> int const`: Returns the remote port of the given peer.
