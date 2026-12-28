# ENetConnection (Godot 4.8)

Inherits: `RefCounted`

A wrapper class for an `ENetHost`.

## Methods

- `bandwidth_limit(in_bandwidth: int = 0, out_bandwidth: int = 0) -> void`: Adjusts the bandwidth limits of a host.
- `broadcast(channel: int, packet: PackedByteArray, flags: int) -> void`: Queues a `packet` to be sent to all peers associated with the host over the specified `channel`. See `ENetPacketPeer` `FLAG_*` constants for available packet flags.
- `channel_limit(limit: int) -> void`: Limits the maximum allowed channels of future incoming connections.
- `compress(mode: int) -> void`: Sets the compression method used for network packets. These have different tradeoffs of compression speed versus bandwidth, you may need to test which one works best for your use case if you use compression at all.
- `connect_to_host(address: String, port: int, channels: int = 0, data: int = 0) -> ENetPacketPeer`: Initiates a connection to a foreign `address` using the specified `port` and allocating the requested `channels`. Optional `data` can be passed during connection in the form of a 32 bit integer.
- `create_host(max_peers: int = 32, max_channels: int = 0, in_bandwidth: int = 0, out_bandwidth: int = 0) -> int`: Creates an ENetHost that allows up to `max_peers` connected peers, each allocating up to `max_channels` channels, optionally limiting bandwidth to `in_bandwidth` and `out_bandwidth` (if greater than zero).
- `create_host_bound(bind_address: String, bind_port: int, max_peers: int = 32, max_channels: int = 0, in_bandwidth: int = 0, out_bandwidth: int = 0) -> int`: Creates an ENetHost bound to the given `bind_address` and `bind_port` that allows up to `max_peers` connected peers, each allocating up to `max_channels` channels, optionally limiting bandwidth to `in_bandwidth` and `out_bandwidth` (if greater than zero).
- `destroy() -> void`: Destroys the host and all resources associated with it.
- `dtls_client_setup(hostname: String, client_options: TLSOptions = null) -> int`: Configure this ENetHost to use the custom Godot extension allowing DTLS encryption for ENet clients. Call this before `connect_to_host` to have ENet connect using DTLS validating the server certificate against `hostname`. You can pass the optional `client_options` parameter to customize the trusted certification authorities, or disable the common name verification. See `TLSOptions.client` and `TLSOptions.client_unsafe`.
- `dtls_server_setup(server_options: TLSOptions) -> int`: Configure this ENetHost to use the custom Godot extension allowing DTLS encryption for ENet servers. Call this right after `create_host_bound` to have ENet expect peers to connect using DTLS. See `TLSOptions.server`.
- `flush() -> void`: Sends any queued packets on the host specified to its designated peers.
- `get_local_port() -> int const`: Returns the local port to which this peer is bound.
- `get_max_channels() -> int const`: Returns the maximum number of channels allowed for connected peers.
- `get_peers() -> ENetPacketPeer[]`: Returns the list of peers associated with this host.
- `pop_statistic(statistic: int) -> float`: Returns and resets host statistics.
- `refuse_new_connections(refuse: bool) -> void`: Configures the DTLS server to automatically drop new connections.
- `service(timeout: int = 0) -> Array`: Waits for events on this connection and shuttles packets between the host and its peers, with the given `timeout` (in milliseconds). The returned `Array` will have 4 elements. An `EventType`, the `ENetPacketPeer` which generated the event, the event associated data (if any), the event associated channel (if any). If the generated event is `EVENT_RECEIVE`, the received packet will be queued to the associated `ENetPacketPeer`.
- `socket_send(destination_address: String, destination_port: int, packet: PackedByteArray) -> void` *(since 4.1)*: Sends a `packet` toward a destination from the address and port currently bound by this ENetConnection instance.

## Constants

- `COMPRESS_NONE = 0 [CompressionMode]`: No compression. This uses the most bandwidth, but has the upside of requiring the fewest CPU resources. This option may also be used to make network debugging using tools like Wireshark easier.
- `COMPRESS_RANGE_CODER = 1 [CompressionMode]`: ENet's built-in range encoding. Works well on small packets, but is not the most efficient algorithm on packets larger than 4 KB.
- `COMPRESS_FASTLZ = 2 [CompressionMode]`: `FastLZ` compression. This option uses less CPU resources compared to `COMPRESS_ZLIB`, at the expense of using more bandwidth.
- `COMPRESS_ZLIB = 3 [CompressionMode]`: `Zlib` compression. This option uses less bandwidth compared to `COMPRESS_FASTLZ`, at the expense of using more CPU resources.
- `COMPRESS_ZSTD = 4 [CompressionMode]`: `Zstandard` compression. Note that this algorithm is not very efficient on packets smaller than 4 KB. Therefore, it's recommended to use other compression algorithms in most cases.
- `EVENT_ERROR = -1 [EventType]`: An error occurred during `service`. You will likely need to `destroy` the host and recreate it.
- `EVENT_NONE = 0 [EventType]`: No event occurred within the specified time limit.
- `EVENT_CONNECT = 1 [EventType]`: A connection request initiated by enet_host_connect has completed. The array will contain the peer which successfully connected.
- `EVENT_DISCONNECT = 2 [EventType]`: A peer has disconnected. This event is generated on a successful completion of a disconnect initiated by `ENetPacketPeer.peer_disconnect`, if a peer has timed out, or if a connection request initialized by `connect_to_host` has timed out. The array will contain the peer which disconnected. The data field contains user supplied data describing the disconnection, or 0, if none is available.
- `EVENT_RECEIVE = 3 [EventType]`: A packet has been received from a peer. The array will contain the peer which sent the packet and the channel number upon which the packet was received. The received packet will be queued to the associated `ENetPacketPeer`.
- `HOST_TOTAL_SENT_DATA = 0 [HostStatistic]`: Total data sent.
- `HOST_TOTAL_SENT_PACKETS = 1 [HostStatistic]`: Total UDP packets sent.
- `HOST_TOTAL_RECEIVED_DATA = 2 [HostStatistic]`: Total data received.
- `HOST_TOTAL_RECEIVED_PACKETS = 3 [HostStatistic]`: Total UDP packets received.
