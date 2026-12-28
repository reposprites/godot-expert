# ENetPacketPeer (Godot 4.8)

Inherits: `PacketPeer`

A wrapper class for an `ENetPeer`.

## Methods

- `get_channels() -> int const`: Returns the number of channels allocated for communication with peer.
- `get_packet_flags() -> int const` *(since 4.4)*: Returns the ENet flags of the next packet in the received queue. See `FLAG_*` constants for available packet flags. Note that not all flags are replicated from the sending peer to the receiving peer.
- `get_remote_address() -> String const`: Returns the IP address of this peer.
- `get_remote_port() -> int const`: Returns the remote port of this peer.
- `get_state() -> int const`: Returns the current peer state.
- `get_statistic(statistic: int) -> float`: Returns the requested `statistic` for this peer.
- `is_active() -> bool const`: Returns `true` if the peer is currently active (i.e. the associated `ENetConnection` is still valid).
- `peer_disconnect(data: int = 0) -> void`: Request a disconnection from a peer. An `ENetConnection.EVENT_DISCONNECT` will be generated during `ENetConnection.service` once the disconnection is complete.
- `peer_disconnect_later(data: int = 0) -> void`: Request a disconnection from a peer, but only after all queued outgoing packets are sent. An `ENetConnection.EVENT_DISCONNECT` will be generated during `ENetConnection.service` once the disconnection is complete.
- `peer_disconnect_now(data: int = 0) -> void`: Force an immediate disconnection from a peer. No `ENetConnection.EVENT_DISCONNECT` will be generated. The foreign peer is not guaranteed to receive the disconnect notification, and is reset immediately upon return from this function.
- `ping() -> void`: Sends a ping request to a peer. ENet automatically pings all connected peers at regular intervals, however, this function may be called to ensure more frequent ping requests.
- `ping_interval(ping_interval: int) -> void`: Sets the `ping_interval` in milliseconds at which pings will be sent to a peer. Pings are used both to monitor the liveness of the connection and also to dynamically adjust the throttle during periods of low traffic so that the throttle has reasonable responsiveness during traffic spikes. The default ping interval is `500` milliseconds.
- `reset() -> void`: Forcefully disconnects a peer. The foreign host represented by the peer is not notified of the disconnection and will timeout on its connection to the local host.
- `send(channel: int, packet: PackedByteArray, flags: int) -> int`: Queues a `packet` to be sent over the specified `channel`. See `FLAG_*` constants for available packet flags.
- `set_timeout(timeout: int, timeout_min: int, timeout_max: int) -> void`: Sets the timeout parameters for a peer. The timeout parameters control how and when a peer will timeout from a failure to acknowledge reliable traffic. Timeout values are expressed in milliseconds.
- `throttle_configure(interval: int, acceleration: int, deceleration: int) -> void`: Configures throttle parameter for a peer.

## Constants

- `STATE_DISCONNECTED = 0 [PeerState]`: The peer is disconnected.
- `STATE_CONNECTING = 1 [PeerState]`: The peer is currently attempting to connect.
- `STATE_ACKNOWLEDGING_CONNECT = 2 [PeerState]`: The peer has acknowledged the connection request.
- `STATE_CONNECTION_PENDING = 3 [PeerState]`: The peer is currently connecting.
- `STATE_CONNECTION_SUCCEEDED = 4 [PeerState]`: The peer has successfully connected, but is not ready to communicate with yet (`STATE_CONNECTED`).
- `STATE_CONNECTED = 5 [PeerState]`: The peer is currently connected and ready to communicate with.
- `STATE_DISCONNECT_LATER = 6 [PeerState]`: The peer is expected to disconnect after it has no more outgoing packets to send.
- `STATE_DISCONNECTING = 7 [PeerState]`: The peer is currently disconnecting.
- `STATE_ACKNOWLEDGING_DISCONNECT = 8 [PeerState]`: The peer has acknowledged the disconnection request.
- `STATE_ZOMBIE = 9 [PeerState]`: The peer has lost connection, but is not considered truly disconnected (as the peer didn't acknowledge the disconnection request).
- `PEER_PACKET_LOSS = 0 [PeerStatistic]`: Mean packet loss of reliable packets as a ratio with respect to the `PACKET_LOSS_SCALE`.
- `PEER_PACKET_LOSS_VARIANCE = 1 [PeerStatistic]`: Packet loss variance.
- `PEER_PACKET_LOSS_EPOCH = 2 [PeerStatistic]`: The time at which packet loss statistics were last updated (in milliseconds since the connection started). The interval for packet loss statistics updates is 10 seconds, and at least one packet must have been sent since the last statistics update.
- `PEER_ROUND_TRIP_TIME = 3 [PeerStatistic]`: Mean packet round trip time for reliable packets.
- `PEER_ROUND_TRIP_TIME_VARIANCE = 4 [PeerStatistic]`: Variance of the mean round trip time.
- `PEER_LAST_ROUND_TRIP_TIME = 5 [PeerStatistic]`: Last recorded round trip time for a reliable packet.
- `PEER_LAST_ROUND_TRIP_TIME_VARIANCE = 6 [PeerStatistic]`: Variance of the last trip time recorded.
- `PEER_PACKET_THROTTLE = 7 [PeerStatistic]`: The peer's current throttle status.
- `PEER_PACKET_THROTTLE_LIMIT = 8 [PeerStatistic]`: The maximum number of unreliable packets that should not be dropped. This value is always greater than or equal to `1`. The initial value is equal to `PACKET_THROTTLE_SCALE`.
- `PEER_PACKET_THROTTLE_COUNTER = 9 [PeerStatistic]`: Internal value used to increment the packet throttle counter. The value is hardcoded to `7` and cannot be changed. You probably want to look at `PEER_PACKET_THROTTLE_ACCELERATION` instead.
- `PEER_PACKET_THROTTLE_EPOCH = 10 [PeerStatistic]`: The time at which throttle statistics were last updated (in milliseconds since the connection started). The interval for throttle statistics updates is `PEER_PACKET_THROTTLE_INTERVAL`.
- `PEER_PACKET_THROTTLE_ACCELERATION = 11 [PeerStatistic]`: The throttle's acceleration factor. Higher values will make ENet adapt to fluctuating network conditions faster, causing unrelaible packets to be sent `more` often. The default value is `2`.
- `PEER_PACKET_THROTTLE_DECELERATION = 12 [PeerStatistic]`: The throttle's deceleration factor. Higher values will make ENet adapt to fluctuating network conditions faster, causing unrelaible packets to be sent `less` often. The default value is `2`.
- `PEER_PACKET_THROTTLE_INTERVAL = 13 [PeerStatistic]`: The interval over which the lowest mean round trip time should be measured for use by the throttle mechanism (in milliseconds). The default value is `5000`.
- `PACKET_LOSS_SCALE = 65536`: The reference scale for packet loss. See `get_statistic` and `PEER_PACKET_LOSS`.
- `PACKET_THROTTLE_SCALE = 32`: The reference value for throttle configuration. The default value is `32`. See `throttle_configure`.
- `FLAG_RELIABLE = 1`: Mark the packet to be sent as reliable.
- `FLAG_UNSEQUENCED = 2`: Mark the packet to be sent unsequenced (unreliable).
- `FLAG_UNRELIABLE_FRAGMENT = 8`: Mark the packet to be sent unreliable even if the packet is too big and needs fragmentation (increasing the chance of it being dropped).
