# WebRTCPeerConnectionExtension (Godot 4.8)

Inherits: `WebRTCPeerConnection`



## Methods

- `_add_ice_candidate(sdp_mid_name: String, sdp_mline_index: int, sdp_name: String) -> int virtual required`
- `_close() -> void virtual required`
- `_create_data_channel(label: String, config: Dictionary) -> WebRTCDataChannel virtual required`
- `_create_offer() -> int virtual required`
- `_get_connection_state() -> int virtual required const`
- `_get_gathering_state() -> int virtual required const`
- `_get_signaling_state() -> int virtual required const`
- `_initialize(config: Dictionary) -> int virtual required`
- `_poll() -> int virtual required`
- `_set_local_description(type: String, sdp: String) -> int virtual required`
- `_set_remote_description(type: String, sdp: String) -> int virtual required`
