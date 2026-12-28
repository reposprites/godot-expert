# PacketPeerDTLS (Godot 4.8)

Inherits: `PacketPeer`

DTLS packet peer.

## Methods

- `connect_to_peer(packet_peer: PacketPeerUDP, hostname: String, client_options: TLSOptions = null) -> int`: Connects a `packet_peer` beginning the DTLS handshake using the underlying `PacketPeerUDP` which must be connected (see `PacketPeerUDP.connect_to_host`). You can optionally specify the `client_options` to be used while verifying the TLS connections. See `TLSOptions.client` and `TLSOptions.client_unsafe`.
- `disconnect_from_peer() -> void`: Disconnects this peer, terminating the DTLS session.
- `get_status() -> int const`: Returns the status of the connection.
- `poll() -> void`: Poll the connection to check for incoming packets. Call this frequently to update the status and keep the connection working.

## Constants

- `STATUS_DISCONNECTED = 0 [Status]`: A status representing a `PacketPeerDTLS` that is disconnected.
- `STATUS_HANDSHAKING = 1 [Status]`: A status representing a `PacketPeerDTLS` that is currently performing the handshake with a remote peer.
- `STATUS_CONNECTED = 2 [Status]`: A status representing a `PacketPeerDTLS` that is connected to a remote peer.
- `STATUS_ERROR = 3 [Status]`: A status representing a `PacketPeerDTLS` in a generic error state.
- `STATUS_ERROR_HOSTNAME_MISMATCH = 4 [Status]`: An error status that shows a mismatch in the DTLS certificate domain presented by the host and the domain requested for validation.
