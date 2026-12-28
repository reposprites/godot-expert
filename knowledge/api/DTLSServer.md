# DTLSServer (Godot 4.8)

Inherits: `RefCounted`

Helper class to implement a DTLS server.

## Methods

- `setup(server_options: TLSOptions) -> int`: Setup the DTLS server to use the given `server_options`. See `TLSOptions.server`.
- `take_connection(udp_peer: PacketPeerUDP) -> PacketPeerDTLS`: Try to initiate the DTLS handshake with the given `udp_peer` which must be already connected (see `PacketPeerUDP.connect_to_host`).
